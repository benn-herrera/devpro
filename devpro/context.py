"""`Render`, the one parameter a render receives, the selection and the devpro settings file that
build it, and the settings file's reader, its validation and the map's parse. Composes no text."""

import functools
import re
import tomllib
from collections.abc import Mapping
from dataclasses import dataclass, field
from fnmatch import fnmatchcase
from pathlib import Path
from typing import cast

from devpro.components import Components, selection
from devpro.definitions import discover
from devpro.errors import InputError
from devpro.family import Family
from devpro.harness import Harness
from devpro.loading import load
from devpro.vocabulary import CATEGORIES, Anchor, Category, Kind

CategoryMap = Mapping[Category, str]
INHERIT_MODEL = "inherit"
DEFAULT_HARNESS = "claude"
DEFAULT_FAMILY = "claude"
SETTINGS_FILE = Path(".config/devpro/devpro.toml")
"""The devpro settings file, below the home directory, where `--config-file` names none."""
MODEL_MAP_TABLE = "model-map"
"""A harness's map is its dotted subtable: `[<harness>.model-map]`."""
AGENT_PINS_TABLE = "agent-pins"
"""A harness's agent pins are its second dotted subtable: `[<harness>.agent-pins]`."""
PRIMARY_PIN_KEY = "primary"
STEP_DOWN_PIN_KEY = "step-down"
"""The two keys a pins entry's inline table names."""
INSTALL_KEY = "install"
COMPONENTS_KEY = "components"
"""The two keys a harness's `[<harness>]` table carries."""


def parse_category_map(spec: str, *, supplier: str, separator: str = ",") -> dict[Category, str]:
    """`spec`, the text form of a category map, as a total map in CATEGORIES order: `separator`-separated
    `<glob>=<model>` entries, each glob matched against the six category names and its model assigned to
    every category it matches, later entries silently overwriting earlier ones. `supplier` leads every
    refusal: the provenance of the spec. The settings file reads its entries joined by a newline, a
    separator no glob or model holds.

    There is no per-category fallback to the family or to anything else. An entry matching no category is
    refused, and a spec leaving a category unnamed at its end is refused. Values are not validated here:
    the harness's shape check runs on the rendered text (`build_render`).
    """
    named: dict[str, str] = {}
    for raw in spec.split(separator):
        entry = raw.strip()
        glob, sep, value = entry.partition("=")
        glob, value = glob.strip(), value.strip()
        if not sep or not glob or not value or "=" in value:
            raise InputError(f"{supplier}: '{entry}' is not a <glob>=<model> entry")
        if any(part.split() != [part] for part in (glob, value)):
            raise InputError(f"{supplier}: '{entry}' contains whitespace inside a glob or a model")
        matched = [category for category in CATEGORIES if fnmatchcase(category, glob)]
        if not matched:
            raise InputError(f"{supplier}: '{entry}' names no category — categories are {', '.join(CATEGORIES)}")
        named.update((category, value) for category in matched)
    missing = [category for category in CATEGORIES if category not in named]
    if missing:
        raise InputError(
            f"{supplier}: names no value for {', '.join(missing)} — a map names every category "
            f"({','.join(f'{category}=<value>' for category in CATEGORIES)})"
        )
    return {category: named[category] for category in CATEGORIES}


def map_spec(mapping: CategoryMap) -> str:
    """`stem-architect=…,stem-expert=…,stem-mechanical=…,comm-architect=…,comm-expert=…,comm-mechanical=…`,
    always CATEGORIES order."""
    return ",".join(f"{category}={mapping[category]}" for category in CATEGORIES)


def pins_spec(agent_pins: Mapping[str, "AgentPin"]) -> tuple[str, str]:
    """The primary and the step-down pins as `name=model` lists, comma-joined in the mapping's order,
    each `none` where empty."""
    primary = ",".join(f"{name}={pin.primary}" for name, pin in agent_pins.items() if pin.primary is not None)
    step_down = ",".join(f"{name}={pin.step_down}" for name, pin in agent_pins.items() if pin.step_down is not None)
    return primary or "none", step_down or "none"


@dataclass(frozen=True)
class Render:
    """The one parameter a render receives: harness, selection, family, the invocation's category map,
    the pins its shipped agents carry, and the category and pin of the definition being rendered.
    `harness` is the harness as given; `bound_harness` is it bound to the selection's one name, for every
    value a `{plugin}` template fills."""

    harness: Harness
    plugin: Components
    family: Family
    category_map: CategoryMap  # effective category -> member; total
    # shipped agent name -> the last pins entry matching it, in name order
    agent_pins: Mapping[str, "AgentPin"] = field(default_factory=dict)
    category: Category | None = None  # render_definition binds it
    pin: "AgentPin | None" = None  # the seated definition's own entry of agent_pins; the seat binds it
    scope: str = ""  # the agents file's scope name; render_agents_file binds it

    def __post_init__(self) -> None:
        """Refuse a non-total map, a category outside the vocabulary, or a family member override no
        category reaches (family categories ∪ category_map ∪ the primary pins)."""
        if set(self.category_map) != set(CATEGORIES):
            raise InputError(f"a category map must name exactly {', '.join(CATEGORIES)}")
        if self.category is not None and self.category not in CATEGORIES:
            raise InputError(f"category '{self.category}' is not one of {', '.join(CATEGORIES)}")
        reachable = set(self.family.categories.values()) | set(self.category_map.values())
        reachable |= {pin.primary for pin in self.agent_pins.values() if pin.primary is not None}
        declared = {member for overlay in self.family.overlays.values() for member in overlay.members}
        unreachable = sorted(declared - reachable)
        if unreachable:
            raise InputError(
                f"family '{self.family.name}' overrides member(s) no category reaches: {', '.join(unreachable)} — "
                f"reachable members are {', '.join(sorted(reachable))}"
            )

    @functools.cached_property
    def bound_harness(self) -> Harness:
        """The harness bound to this render's one name (`Harness.bound`)."""
        return self.harness.bound(self.plugin.name)

    def rendered_model(self, value: str) -> str:
        """`value`, a member or a pin, as rendered text: "inherit" renders harness.inherit_text."""
        return self.harness.inherit_text if value == INHERIT_MODEL else value

    def model(self, category: Category) -> str:
        """The category's rendered model text."""
        return self.rendered_model(self.category_map[category])

    @property
    def member(self) -> str:
        """The seated definition's tuning member: its primary pin where one is set, else its category's
        member. Only a seat with a category has one."""
        primary = None if self.pin is None else self.pin.primary
        return primary if primary is not None else self.category_map[cast(Category, self.category)]

    def overlay(self, anchor: Anchor) -> str:
        """The anchor's text: the seat's member override, else family-wide text, else "" (category None:
        family-wide only)."""
        overlay = self.family.overlays.get(anchor)
        if overlay is None:
            return ""
        if self.category is not None and self.member in overlay.members:
            return overlay.members[self.member]
        return overlay.text or ""

    @property
    def step_down_model(self) -> str:
        """The step-down model text: for a definition that declares a category, its step-down pin's
        rendered text where one is set, else its own discipline's mechanical member's; for one that
        declares none, both disciplines' as `stem-mechanical=<text>, comm-mechanical=<text>`. A side whose
        text is the harness's inherit text is omitted, and the value is empty where every side is."""
        if self.category is not None:
            step_down = None if self.pin is None else self.pin.step_down
            if step_down is not None:
                text = self.rendered_model(step_down)
            else:
                # A discipline's mechanical member: the prefix of this category's own, one of the six.
                text = self.model(cast(Category, f"{self.category.rsplit('-', 1)[0]}-mechanical"))
            return "" if text == self.harness.inherit_text else text
        sides = []
        for name in ("stem-mechanical", "comm-mechanical"):
            text = self.model(name)
            if text != self.harness.inherit_text:
                sides.append(f"{name}={text}")
        return ", ".join(sides)

    @property
    def step_down_model_term(self) -> str:
        """The words "step-down model" where the harness takes model settings, else ""."""
        return "step-down model" if self.harness.takes_model_settings else ""

    @property
    def step_down_application_term(self) -> str:
        """The words "step-down application" where the harness takes model settings, else ""."""
        return "step-down application" if self.harness.takes_model_settings else ""

    @property
    def stock(self) -> tuple[Category, ...]:
        """Categories, in CATEGORIES order, whose category_map member has no member override anywhere in
        the family."""
        tuned = {member for overlay in self.family.overlays.values() for member in overlay.members}
        return tuple(category for category in CATEGORIES if self.category_map[category] not in tuned)


def harnesses() -> dict[str, Harness]:
    """Every harness this installation knows, by name, in name order."""
    return cast(dict[str, Harness], load("devpro.harnesses", "HARNESS"))


def harness_named(name: str) -> Harness:
    """The harness `name` loads as; an unknown name is refused, listing the names there are."""
    known = harnesses()
    if name not in known:
        raise InputError(f"unknown harness '{name}' — harnesses are {', '.join(known)}")
    return known[name]


def families() -> dict[str, Family]:
    """Every model family this installation knows, by name, in name order."""
    return cast(dict[str, Family], load("devpro.families", "FAMILY"))


def _bare_category_spec_expanded(harness: Harness, spec: str) -> str:
    """`spec`, or `*=<spec>` where the harness reads a bare value as the whole map — a non-empty value
    holding neither `=` nor `,`, so `inherit` but not `inherit,stem-*=omlx/X`."""
    if not harness.bare_category_spec_is_all or "=" in spec or "," in spec or not spec.strip():
        return spec
    return f"*={spec}"


@dataclass(frozen=True)
class MapSupply:
    """A category map the devpro settings file supplied, and the provenance every refusal names it by."""

    category_map: CategoryMap
    supplier: str


@dataclass(frozen=True)
class AgentPin:
    """One agent-pins entry: its glob over agent definition names and the models it pins, each None where
    the entry names none — at least one is set."""

    glob: str
    primary: str | None
    step_down: str | None


@dataclass(frozen=True)
class PinsSupply:
    """The agent pins the devpro settings file supplied, in file order, and the provenance every refusal
    names them by."""

    pins: tuple[AgentPin, ...]
    supplier: str


@dataclass(frozen=True)
class HarnessSettings:
    """One harness the devpro settings file names: its `install` and `components` values as written, each
    None where the file sets none, its map, where it has a model-map table, and its pins, where it has an
    agent-pins table."""

    install: str | None
    supply: MapSupply | None
    components: str | None
    pins: PinsSupply | None


def read_settings(config_file: str | None) -> tuple[dict[str, HarnessSettings] | None, Path | None]:
    """`(settings, path)`: the harnesses the devpro settings file names, in name order, each with its
    `install` and `components` values as written and its map parsed. `settings` is an empty mapping where
    the file is there and names no harness, and None where no file is there to read at all; `path` is the
    file's path as this read took it, or None beside a None `settings`. The file is the one `config_file`
    names, taken as given, or the default under the home directory where no file is named: a missing
    default file is no config, an explicitly named file that does not exist is refused, naming the path.

    The file's shape is validated here, so both render and install refuse on it: a key at its top level
    that is no harness's name is refused, naming the key and the harnesses, and so is a subtable of a
    harness's table that is neither its model-map nor its agent-pins table, and a key in a settings table
    that is no setting of it, naming the model-map and agent-pins tables an entry belongs in, and either setting holding a value
    that is no string. A quoted dotted top-level key is one such key: `["claude.model-map"]` is a table
    named `claude.model-map`, not the map `[claude]` nests, and is refused. A map table's entries join, in
    file order, into the category spec `parse_category_map` parses, its refusals leading with the table
    they came from. An agent-pins table's entries are read in file order (`_agent_pins`). The values are
    read as written and judged no further: `devpro.install.install` judges `install` where it consumes it,
    and `build_render` the component list.
    """
    path = _settings_file(config_file)
    if path is None:
        return None, None
    known = harnesses()
    document = _settings_parser(path)
    unknown = [key for key in document if key not in known]
    for key, table in document.items():
        if not isinstance(table, dict):
            continue
        unknown += [
            f"{key}.{inner}"
            for inner, nested in table.items()
            if isinstance(nested, dict) and inner not in (MODEL_MAP_TABLE, AGENT_PINS_TABLE)
        ]
    if unknown:
        raise InputError(
            f"devpro settings file '{path}', table '[{unknown[0]}]': no harness names it — a table is "
            f"'[<harness>]', '[<harness>.{MODEL_MAP_TABLE}]' or '[<harness>.{AGENT_PINS_TABLE}]' for "
            f"{', '.join(known)}, and no key outside one"
        )
    settings: dict[str, HarnessSettings] = {}
    for name in known:
        table = document.get(name)
        if not isinstance(table, dict):
            continue
        supply = None
        if (map_table := table.get(MODEL_MAP_TABLE)) is not None:
            supplier = f"devpro settings file '{path}', table '[{name}.{MODEL_MAP_TABLE}]'"
            entries = _settings_entries(map_table, path=path, table=f"{name}.{MODEL_MAP_TABLE}")
            supply = MapSupply(
                category_map=parse_category_map(entries, supplier=supplier, separator="\n"), supplier=supplier
            )
        pins = None
        if (pins_table := table.get(AGENT_PINS_TABLE)) is not None:
            pins = _agent_pins(pins_table, path=path, table=f"{name}.{AGENT_PINS_TABLE}")
        install, components = _settings_values(table, path=path, name=name)
        settings[name] = HarnessSettings(install=install, supply=supply, components=components, pins=pins)
    return settings, path


def _settings_file(config_file: str | None) -> Path | None:
    """The settings file to read: `config_file` as given, refused where no file is there, or the default
    under the home directory, None where it is absent."""
    if config_file is not None:
        named = Path(config_file)
        if not named.is_file():
            raise InputError(
                f"--config-file '{config_file}' names no file — name a settings file that exists, or omit the "
                f"flag for ~/.config/devpro/devpro.toml"
            )
        return named
    default = Path.home() / SETTINGS_FILE
    return default if default.is_file() else None


def _settings_parser(path: Path) -> dict[str, object]:
    """`path` parsed as TOML. A file that does not parse — a repeated glob key among the parse errors,
    `tomllib` names its position — is refused, naming the file and the line."""
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except UnicodeError as exc:
        raise InputError(f"devpro settings file '{path}' is not UTF-8 text: {exc}") from exc
    except tomllib.TOMLDecodeError as exc:
        raise InputError(f"devpro settings file '{path}' does not parse: {exc}") from exc


def _settings_values(table: Mapping[str, object], *, path: Path, name: str) -> tuple[str | None, str | None]:
    """`[<name>]`'s `install` and `components` values as written, each None where the key is absent; a key
    that is no setting of the harness is refused, naming the keys a harness's table takes and the
    model-map and agent-pins tables the other keys belong in, and so is either setting holding a value that is no
    string, naming the key and the value's type."""
    legal = (INSTALL_KEY, COMPONENTS_KEY, MODEL_MAP_TABLE, AGENT_PINS_TABLE)
    for key in table:
        if key not in legal:
            raise InputError(
                f"devpro settings file '{path}', table '[{name}]': '{key}' is no setting of it — a "
                f"harness's settings are {', '.join(legal)}; map entries belong in "
                f"'[{name}.{MODEL_MAP_TABLE}]' and agent pins in '[{name}.{AGENT_PINS_TABLE}]'"
            )
    for key in (INSTALL_KEY, COMPONENTS_KEY):
        value = table.get(key)
        if value is not None and not isinstance(value, str):
            raise InputError(
                f"devpro settings file '{path}', table '[{name}]': '{key}' names a value that is no string — "
                f"{key} is a string, and this one is of type {type(value).__name__}"
            )
    install, components = table.get(INSTALL_KEY), table.get(COMPONENTS_KEY)
    return (
        install if isinstance(install, str) else None,
        components if isinstance(components, str) else None,
    )


def _settings_entries(entries: object, *, path: Path, table: str) -> str:
    """A model-map table's entries as `parse_category_map`'s spec, in file order. A value that is no
    string — a number, a nested table — is refused, naming where it sits."""
    if not isinstance(entries, dict):
        raise InputError(f"devpro settings file '{path}', table '[{table}]': it is no table of entries")
    spec = []
    for glob, model in entries.items():
        if not isinstance(model, str):
            raise InputError(
                f"devpro settings file '{path}', table '[{table}]': '{glob}' names a value that is no model — "
                f"a model is a string"
            )
        spec.append(f"{glob}={model}")
    return "\n".join(spec)


def _agent_pins(entries: object, *, path: Path, table: str) -> PinsSupply:
    """An agent-pins table's entries, in file order. A string value is the primary pin alone; an inline
    table names `primary`, `step-down` or both, each a string. Any other value — a number, an empty table,
    a table naming another key or holding a value that is no string — is refused, naming where it sits and
    what makes it no pin: the value's type, the table's emptiness, or the first key naming neither
    slot or holding no string. Globs and models are judged no further here: the render matches the globs and shape-checks the
    models."""
    where = f"devpro settings file '{path}', table '[{table}]'"
    if not isinstance(entries, dict):
        raise InputError(f"{where}: it is no table of entries")
    legal = (PRIMARY_PIN_KEY, STEP_DOWN_PIN_KEY)
    pins = []
    for glob, value in entries.items():
        if isinstance(value, str):
            pins.append(AgentPin(glob=glob, primary=value, step_down=None))
            continue
        cause = _no_pin_cause(value, legal)
        if cause is not None:
            raise InputError(
                f"{where}: '{glob}' names a value that is no pin — a pin is a model string, or a table naming "
                f"{' or '.join(legal)} or both, each a model string, and {cause}"
            )
        pins.append(AgentPin(glob=glob, primary=value.get(PRIMARY_PIN_KEY), step_down=value.get(STEP_DOWN_PIN_KEY)))
    return PinsSupply(pins=tuple(pins), supplier=where)


def _no_pin_cause(value: object, legal: tuple[str, ...]) -> str | None:
    """Why a non-string agent-pins value is no pin, or None where it is one: the value's type, the table's
    emptiness, or the first key naming neither slot or holding no string."""
    if not isinstance(value, dict):
        return f"this one is of type {type(value).__name__}"
    if not value:
        return "this one is an empty table"
    for key, model in value.items():
        if key not in legal:
            return f"this one names '{key}'"
        if not isinstance(model, str):
            return f"its '{key}' is of type {type(model).__name__}"
    return None


def _shipped_agent_pins(supply: PinsSupply, plugin: Components) -> dict[str, AgentPin]:
    """Each agent `plugin` ships that a pin's glob matches, in name order, mapped to the last entry
    matching it. Globs match every discovered agent's declared name, so an entry matching no agent at all
    is refused, naming the glob, while one matching only agents this render does not ship is not."""
    agents = [defn.name for _, entries in discover() for defn in entries if defn.kind is Kind.AGENT]
    matched: dict[str, AgentPin] = {}
    for pin in supply.pins:
        names = [name for name in agents if fnmatchcase(name, pin.glob)]
        if not names:
            raise InputError(
                f"{supply.supplier}: '{pin.glob}' names no agent — a glob matches agent "
                f"definition names as their definitions declare them, without the plugin's namespace"
            )
        matched.update((name, pin) for name in names)
    return {name: matched[name] for name in sorted(matched) if plugin.ships(name)}


def build_render(
    *, harness: str, components: str, family: str, supply: MapSupply | None = None, pins: PinsSupply | None = None
) -> Render:
    """The CLI's Render. Unknown harness/family names are refused, listing the names there are (a
    path-shaped --family included), and so is a component list naming no optional component, or a
    component whose member list names a definition discovery does not find (`components.selection`). The
    map comes from `supply`, the devpro settings file's for this harness, where the read gave one;
    otherwise from the harness's `default_category_spec` — a bare value read as `*=<value>` where the
    harness reads it so — and otherwise from the family. `pins`, the settings file's agent pins for this
    harness, apply over that map whichever supplied it (`_shipped_agent_pins`). Under a harness whose
    takes_model_settings is false, every category's model text and every pinned value of a shipped agent
    other than inherit is refused, naming the harness and the value, and for a category the category and
    its supplier, for a pin the agent, the slot, the pins' supplier and the entry; the model_pattern
    checks never run there. Under any other harness every category's model text is checked against harness.model_pattern, refusing with category, value, supplier and
    model_shape, and every pinned value of a shipped agent, refusing with the agent, the slot, the value, the pins'
    supplier and the entry."""
    loaded_harness = harness_named(harness)
    loaded_components = selection(components)
    known_families = families()
    if family not in known_families:
        raise InputError(f"--family '{family}' names no family — families are {', '.join(known_families)}")
    loaded = known_families[family]
    if supply is not None:
        category_map, supplier = supply.category_map, supply.supplier
    elif loaded_harness.default_category_spec is not None:
        supplier = f"the harness '{harness}' default category spec"
        defaulted = _bare_category_spec_expanded(loaded_harness, loaded_harness.default_category_spec)
        category_map = parse_category_map(defaulted, supplier=supplier)
    else:
        category_map, supplier = dict(loaded.categories), f"the family '{family}' categories (--family)"
    agent_pins: dict[str, AgentPin] = {}
    pins_supplier = ""
    if pins is not None:
        agent_pins, pins_supplier = _shipped_agent_pins(pins, loaded_components), pins.supplier
    render = Render(
        harness=loaded_harness,
        plugin=loaded_components,
        family=loaded,
        category_map=category_map,
        agent_pins=agent_pins,
    )
    if not render.harness.takes_model_settings:
        for category, text in category_map.items():
            if text != INHERIT_MODEL:
                raise InputError(
                    f"harness '{harness}' takes no model settings, yet model '{text}' is named at category {category}, "
                    f"supplied by {supplier} — under this harness every model setting is {INHERIT_MODEL}"
                )
        for name, pin in agent_pins.items():
            for slot, pinned in ((PRIMARY_PIN_KEY, pin.primary), (STEP_DOWN_PIN_KEY, pin.step_down)):
                if pinned is not None and pinned != INHERIT_MODEL:
                    raise InputError(
                        f"harness '{harness}' takes no model settings, yet model '{pinned}' is named at agent '{name}', "
                        f"slot '{slot}', pinned by {pins_supplier}, entry '{pin.glob}' — under this harness every "
                        f"model setting is {INHERIT_MODEL}"
                    )
        return render
    # Harness.__post_init__ requires a pattern of every harness that takes model settings.
    pattern = cast(re.Pattern[str], render.harness.model_pattern)
    shape = render.harness.model_shape
    for category, text in category_map.items():
        if pattern.fullmatch(text) is None:
            raise InputError(
                f"harness '{harness}' does not accept model '{text}' at category {category}, supplied by {supplier} — "
                f"a model for this harness is {shape}"
            )
    for name, pin in agent_pins.items():
        for slot, pinned in ((PRIMARY_PIN_KEY, pin.primary), (STEP_DOWN_PIN_KEY, pin.step_down)):
            if pinned is not None and pattern.fullmatch(pinned) is None:
                raise InputError(
                    f"harness '{harness}' does not accept model '{pinned}' at agent '{name}', slot '{slot}', pinned by "
                    f"{pins_supplier}, entry '{pin.glob}' — a model for this harness is {shape}"
                )
    return render
