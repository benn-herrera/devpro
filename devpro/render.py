"""The renderer: every definition a render ships to its file text, its banner, the
files a harness renders beside them, and the writer. Holds no prose, knows no
individual definition, fills a body's placeholders in one pass and never rescans
what it filled, and writes the rendered definitions and harness files."""

import dataclasses
import functools
import importlib.util
import os
import re
from collections.abc import Iterable
from pathlib import Path, PurePosixPath
from typing import cast

from devpro import __version__
from devpro.components import Components
from devpro.context import DEFAULT_FAMILY, Render, map_spec, pins_spec
from devpro.definition import Definition, SkillFile
from devpro.definitions import discover
from devpro.errors import InputError
from devpro.family import Family
from devpro.harness import AgentFields, FrontmatterForm, Harness, HarnessFile, ShippedDefinition, quoted
from devpro.identity import GENERATED_MARK
from devpro.loading import load
from devpro.vocabulary import (
    ALL,
    AgentsFileText,
    Anchor,
    HarnessText,
    Kind,
    OptionalHarnessText,
    PluginText,
    Tools,
    TuningText,
    hole,
    optional_reference,
    reference,
)

GENERATED_NOTICE = "do not edit here: request changes to devpro."
PLACEHOLDER = re.compile(r"@![a-z0-9.-]+!@")


def keyed_by_path(
    discovered: Iterable[tuple[str, tuple[Definition, ...]]],
) -> tuple[tuple[str, Definition], ...]:
    """(defining module's dotted name, Definition) for every entry, sorted by output path; any path a
    definition produces — its own output or a supporting file's — produced twice is refused, naming both
    modules."""
    entries = [(module, defn) for module, group in discovered for defn in group]
    shown: dict[PurePosixPath, str] = {}
    for module, defn in entries:
        for path in defn.output_paths:
            if path in shown:
                raise InputError(f"output '{path}' is produced by both {shown[path]} and {module}")
            shown[path] = module
    return tuple(sorted(entries, key=lambda entry: entry[1].output_path))


def definitions() -> tuple[tuple[str, Definition], ...]:
    """Every discovered definition but the agents file, which has no output path, as keyed_by_path gives
    it. The duplicate check runs over all of them, so a collision a definition outside a render's shipped
    set takes part in is refused by every render rather than only by one that ships it."""
    return keyed_by_path(
        (module, tuple(defn for defn in entries if defn.kind is not Kind.AGENTS_FILE)) for module, entries in discover()
    )


def seated(defn: Definition, ctx: Render) -> Render:
    """`ctx` seated for `defn`: bound to its category and, where `ctx.agent_pins` holds one, its pin."""
    return dataclasses.replace(ctx, category=defn.category, pin=ctx.agent_pins.get(defn.name))


def _definition_reference(prefix: str, name: str) -> str:
    """A definition's reference: `prefix`, then `name`. Every reference a render spells is built through
    this function."""
    return prefix + name


def _frontmatter_name(defn: Definition, ctx: Render) -> str:
    """The `name` `defn`'s frontmatter carries: its reference where `ctx.harness.name_is_reference` holds,
    else its bare name."""
    if ctx.harness.name_is_reference:
        return _definition_reference(ctx.bound_harness.reference_prefix, defn.name)
    return defn.name


def agent_fields(defn: Definition, ctx: Render) -> AgentFields:
    """Map an agent through ctx.harness: name the frontmatter name `_frontmatter_name` chooses; description
    filled as `filled_description` fills it; model the rendered text of the seat's member (`Render.member`);
    tools to spellings (None for ALL), refusing a restricted list that spells to nothing; governed as the
    de-duplicated image of ctx.harness.tools in table order."""
    table = ctx.harness.tools
    # An agent's `tools` and `category` are non-None by `Definition.__post_init__`'s refusal.
    tools = cast(Tools, defn.tools)
    spellings = None if tools is ALL else tuple(spelling for tool in tools for spelling in table[tool])
    if spellings == ():
        raise InputError(f"agent '{defn.name}': no tool it names has an equivalent under harness '{ctx.harness.name}'")
    seat = seated(defn, ctx)
    return AgentFields(
        name=_frontmatter_name(defn, ctx),
        description=filled_description(defn, ctx),
        model=seat.rendered_model(seat.member),
        color=defn.color,
        tools=spellings,
        governed=tuple(dict.fromkeys(spelling for spellings in table.values() for spelling in spellings)),
    )


def generated_text(module: str) -> str:
    """`!GENERATED! from <module path> — ` + GENERATED_NOTICE: the banner's payload, which each carrier
    surrounds its own way. The module path is repository-relative, built out of the dotted module name and
    never out of __file__: a module's `.py` file, or a package's directory."""
    spec = importlib.util.find_spec(module)
    suffix = "/" if spec is not None and spec.submodule_search_locations is not None else ".py"
    return f"{GENERATED_MARK}{'/'.join(module.split('.'))}{suffix} — {GENERATED_NOTICE}"


def generated_line(module: str) -> str:
    """`# ` and the generated payload: the frontmatter and copied-file carrier's first line."""
    return f"# {generated_text(module)}"


def tuning_table(ctx: Render) -> str:
    """The tuning table: the render's family, its effective category map, the stock list, the shipped
    agents' primary and step-down pins as `name=model` lists in name order, and its harness, a key=value
    line each. One per install, written at the install destination's root as `tuning.md`; no rendered
    definition carries it."""
    primary, step_down = pins_spec(ctx.agent_pins)
    return (
        f"- family={ctx.family.name}\n"
        f"- category-map={map_spec(ctx.category_map)}\n"
        f"- stock={','.join(ctx.stock) or 'none'}\n"
        f"- pins={primary}\n"
        f"- step-down-pins={step_down}\n"
        f"- harness={ctx.harness.name}\n"
    )


def _field_lines(defn: Definition, ctx: Render, *, form: FrontmatterForm) -> tuple[str, ...]:
    if defn.kind is Kind.AGENT:
        return form.agent(agent_fields(defn, ctx))
    if defn.kind is Kind.DOCUMENT:
        return form.document
    if defn.kind is Kind.SKILL:
        return (f"name: {_frontmatter_name(defn, ctx)}", f"description: {quoted(filled_description(defn, ctx))}")
    return ()


def _frontmatter(defn: Definition, ctx: Render, *, module: str, form: FrontmatterForm) -> str:
    """The opening fence, the banner line, the kind's field lines, the closing fence, then the blank line
    before the body, which a command omits."""
    fields = "".join(line + "\n" for line in _field_lines(defn, ctx, form=form))
    gap = "" if defn.kind is Kind.COMMAND else "\n"
    return f"---\n{generated_line(module)}\n{fields}---\n{gap}"


def _comment_banner(*, module: str) -> str:
    """The banner line as an HTML comment, then the blank line before the body: the carrier of a file
    holding no frontmatter."""
    return f"<!-- {generated_text(module)} -->\n\n"


@functools.cache
def _referents() -> dict[str, str]:
    """The reference hole of every discovered definition, the agents file included, mapped to its name;
    built once, so discovery runs once rather than on every fill."""
    return {reference(named.name): named.name for _, entries in discover() for named in entries}


@functools.cache
def _references(prefix: str, shipped: frozenset[str]) -> dict[str, str]:
    """For a render shipping the definitions `shipped`, the value of each reference hole it can fill: a
    plain or optional reference to a shipped definition is `prefix` and its name, and an optional
    reference to any other discovered definition is "". A plain reference to a definition not shipped
    has no value."""
    values: dict[str, str] = {}
    for name in _referents().values():
        if name in shipped:
            values[reference(name)] = values[optional_reference(name)] = _definition_reference(prefix, name)
        else:
            values[optional_reference(name)] = ""
    return values


def filled_text(body: str, defn: Definition, ctx: Render, *, where: str) -> str:
    """`body` with every placeholder filled in one pass: a harness text from ctx.bound_harness, the
    plugin's name from ctx.plugin and its project install's wrapper from ctx.bound_harness, an anchor from
    the overlay of the render seated for the definition (`seated`; "" where the family fills none), the
    step-down model and the step-down terms from that seat for every kind, a reference to a definition
    the render ships as ctx.bound_harness.reference_prefix and its name, and for the agents file alone its
    scope name and the package version. A paragraph that fills to nothing is dropped with its blank
    line, so an unfilled anchor standing as its own paragraph leaves no empty one. A paragraph whose
    source holds a tuning hole or an optional harness text that fills to "", or an optional reference
    to a definition the render does not ship, is dropped whole, whatever else it says — except in a table,
    a paragraph every line of which opens with `|`, where such a placeholder in a body row below the
    delimiter row drops that row alone; one in the header or delimiter row drops the table. Likewise in a
    list, a paragraph whose first line opens with `- `, split into items at each line that opens with
    `- `: such a placeholder on any line of an item drops that item alone, and the list goes only where
    every item drops. A plain reference to a definition the render does not ship is refused, naming `where` and the
    definition; so is a placeholder-shaped span naming no key, and so is the MCP tool prefix under a
    harness whose prefix is empty — it has no MCP client — naming `where` and the harness. Filled text is not rescanned.
    """
    seat = seated(defn, ctx)
    shipped = frozenset(name for name in _referents().values() if ctx.plugin.ships(name))
    values = {hole(part): ctx.bound_harness.text(part) for part in (*HarnessText, *OptionalHarnessText)}
    values.update({hole(anchor): seat.overlay(anchor) for anchor in Anchor})
    values[hole(TuningText.STEP_DOWN_MODEL)] = seat.step_down_model
    values[hole(TuningText.STEP_DOWN_MODEL_TERM)] = seat.step_down_model_term
    values[hole(TuningText.STEP_DOWN_APPLICATION_TERM)] = seat.step_down_application_term
    values[hole(PluginText.NAME)] = ctx.plugin.name
    values[hole(PluginText.PROJECT_WRAPPER)] = ctx.bound_harness.project_wrapper
    references = _references(ctx.bound_harness.reference_prefix, shipped)
    values.update(references)
    if defn.kind is Kind.AGENTS_FILE:
        values[hole(AgentsFileText.SCOPE_NAME)] = ctx.scope
        values[hole(AgentsFileText.VERSION)] = __version__
    drops_whole = {hole(part) for part in (*TuningText, *OptionalHarnessText) if not values[hole(part)]}
    drops_whole.update(placeholder for placeholder, text in references.items() if not text)

    def value(match: re.Match[str]) -> str:
        if match[0] == hole(HarnessText.MCP_TOOL_PREFIX) and not values[match[0]]:
            raise InputError(f"{where}: names an MCP tool, and harness '{ctx.bound_harness.name}' has no MCP client")
        if match[0] in values:
            return values[match[0]]
        if match[0] in _referents():
            raise InputError(f"{where}: references '{_referents()[match[0]]}', which this render does not ship")
        raise InputError(f"{where}: unknown placeholder {match[0]}")

    def drops(source: str) -> bool:
        return not drops_whole.isdisjoint(PLACEHOLDER.findall(source))

    def kept(paragraph: str) -> str | None:
        lines = paragraph.split("\n")
        if all(line.startswith("|") for line in lines) and not drops("\n".join(lines[:2])):
            filled_lines = [PLACEHOLDER.sub(value, line) for line in lines]
            return "\n".join(text for text, line in zip(filled_lines, lines) if not drops(line))
        if lines[0].startswith("- "):
            starts = [index for index, line in enumerate(lines) if line.startswith("- ")]
            items = ["\n".join(lines[start:end]) for start, end in zip(starts, [*starts[1:], len(lines)])]
            filled_items = [PLACEHOLDER.sub(value, item) for item in items]
            return "\n".join(text for text, item in zip(filled_items, items) if not drops(item)) or None
        text = PLACEHOLDER.sub(value, paragraph)
        return text if (text or not paragraph) and not drops(paragraph) else None

    return "\n\n".join(text for text in map(kept, body.split("\n\n")) if text is not None)


def filled_body(defn: Definition, ctx: Render) -> str:
    """The definition's own body, filled as `filled_text` fills it and named as the definition it belongs
    to."""
    return filled_text(defn.body, defn, ctx, where=f"definition '{defn.name}'")


def filled_description(defn: Definition, ctx: Render) -> str:
    """The definition's description, filled as `filled_text` fills a body and named as the definition's
    description; only an agent's and a skill's are rendered, and each has one."""
    return filled_text(cast(str, defn.description), defn, ctx, where=f"definition '{defn.name}' description")


def render_definition(defn: Definition, ctx: Render, *, module: str) -> str:
    """The file text: the frontmatter, or the comment banner under a harness whose definition form is a
    registry, then the filled body and one final newline."""
    form = ctx.harness.definition_form
    if isinstance(form, FrontmatterForm):
        opening = _frontmatter(defn, ctx, module=module, form=form)
    else:
        opening = _comment_banner(module=module)
    return f"{opening}{filled_body(defn, ctx)}\n"


def render_skill_file(defn: Definition, file: SkillFile, ctx: Render, *, module: str) -> str:
    """A skill's supporting file: the comment banner, the filled body, and one final newline. Nothing about
    how the file reads depends on the banner."""
    where = str(defn.file_output_path(file))
    return f"{_comment_banner(module=module)}{filled_text(file.body, defn, ctx, where=where)}\n"


def rendered_definitions(ctx: Render) -> tuple[tuple[str, Definition], ...]:
    """The definitions `render_all` renders, as `definitions` gives them: those `ctx.plugin` ships, the
    selection's members and every definition no component names."""
    return tuple(entry for entry in definitions() if ctx.plugin.ships(entry[1].name))


def shipped_definitions(ctx: Render) -> tuple[ShippedDefinition, ...]:
    """Every definition `rendered_definitions` keeps, in the general form a harness-rendered file reads."""
    return tuple(
        ShippedDefinition(
            name=defn.name,
            reference=_definition_reference(ctx.bound_harness.reference_prefix, defn.name),
            kind=defn.kind,
            path=str(defn.output_path),
            description=None if defn.description is None else filled_description(defn, ctx),
            agent=agent_fields(defn, ctx) if defn.kind is Kind.AGENT else None,
        )
        for _, defn in rendered_definitions(ctx)
    )


def harness_file_text(file: HarnessFile, ctx: Render) -> str:
    """`file`'s whole text for this render: built from the bound plugin's name and the definitions it
    ships."""
    return file.text(ctx.plugin.name, shipped_definitions(ctx))


def shipped_harness_files(ctx: Render) -> tuple[HarnessFile, ...]:
    """Every file `ctx.bound_harness` renders into the output root whose owner, where it names one, this
    render ships."""
    return tuple(file for file in ctx.bound_harness.harness_files if file.owner is None or ctx.plugin.ships(file.owner))


def harness_renders(ctx: Render) -> tuple[tuple[PurePosixPath, str], ...]:
    """(path, text) for every file `shipped_harness_files` names, sorted by path; empty for a harness that
    renders none."""
    return tuple(
        sorted((PurePosixPath(file.path), harness_file_text(file, ctx)) for file in shipped_harness_files(ctx))
    )


def render_all(ctx: Render) -> tuple[tuple[PurePosixPath, str], ...]:
    """(output path, text) for every file every definition `rendered_definitions` keeps produces — a
    definition's own output, then each of its supporting files — and then the files `ctx.harness`
    renders of its own, sorted by path."""
    rendered: list[tuple[PurePosixPath, str]] = []
    for module, defn in rendered_definitions(ctx):
        rendered.append((defn.output_path, render_definition(defn, ctx, module=module)))
        rendered += [
            (defn.file_output_path(file), render_skill_file(defn, file, ctx, module=module)) for file in defn.files
        ]
    rendered += harness_renders(ctx)
    return tuple(sorted(rendered))


GLOBAL_SCOPE = "Global"


def in_user_dir(harness: Harness, directory: Path) -> bool:
    """A relative user directory is resolved against `directory`, so mage's `.` is the destination
    itself; an absolute one is unaffected, since joining with an absolute path yields it."""
    return (directory / harness.user_dir).resolve() == directory.resolve()


def scope_name(harness: Harness, directory: Path) -> str:
    """`Global` in the harness's user directory, otherwise the directory's own name."""
    return GLOBAL_SCOPE if in_user_dir(harness, directory) else Path(os.path.normpath(directory.absolute())).name


def render_agents_file(harness: Harness, plugin: Components, *, scope: str) -> str:
    """The harness agents file as a fresh file holds it for the selection `plugin`: the agents-file
    definition's body filled for `harness` bound to the selection's name and for `scope`, under the
    default family's own categories, whatever the invocation's tuning and with no harness model-shape
    check, then one final newline."""
    [defn] = [defn for _, entries in discover() for defn in entries if defn.kind is Kind.AGENTS_FILE]
    family = cast(dict[str, Family], load("devpro.families", "FAMILY"))[DEFAULT_FAMILY]
    ctx = Render(harness=harness, plugin=plugin, family=family, category_map=dict(family.categories), scope=scope)
    return filled_body(defn, ctx) + "\n"


def write_text_verbatim(path: Path, text: str) -> None:
    """Write `text` to `path` as utf-8 with no newline translation."""
    with path.open("w", encoding="utf-8", newline="") as stream:
        stream.write(text)


def appended_paragraph(text: str, paragraph: str) -> str:
    """`text` unchanged, then `paragraph` after one blank line, ending with a newline."""
    if not text:
        return f"{paragraph}\n"
    if text.endswith("\n\n"):
        return f"{text}{paragraph}\n"
    if text.endswith("\n"):
        return f"{text}\n{paragraph}\n"
    return f"{text}\n\n{paragraph}\n"


def write_renders(out: Path, renders: Iterable[tuple[PurePosixPath, str]]) -> list[Path]:
    """Write each text under `out` (an existing directory, else InputError) as utf-8 with no newline
    translation, creating parents and overwriting; return the paths written."""
    if not out.is_dir():
        raise InputError(f"output root '{out}' is not an existing directory")
    written = []
    for relative, text in renders:
        target = out.joinpath(*relative.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        write_text_verbatim(target, text)
        written.append(target)
    return written
