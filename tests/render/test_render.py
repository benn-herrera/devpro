import dataclasses
import difflib
import json
import re
from collections import Counter
from collections.abc import Callable, Iterator
from fnmatch import fnmatch
from pathlib import Path
from typing import NamedTuple

import pytest

import devpro
from devpro import clauses, render
from devpro.components import NAME, selection
from devpro.context import DEFAULT_FAMILY, Render, build_render, families, harness_named, harnesses
from devpro.definition import Definition
from devpro.errors import InputError
from devpro.harness import (
    DISPATCH_HEADER_SENTENCE,
    NESTED_DISPATCH_SENTENCE,
    RESUMED_DISPATCH_SENTENCE,
    Harness,
)
from devpro.harnesses import a0lite, claude
from devpro.identity import GENERATED_MARK
from devpro.render import agent_fields
from devpro.vocabulary import CATEGORIES, Kind, Tool, hole, optional_reference, reference
from tests.conftest import carrier_and_body, frontmatter_fields
from tests.logcheck import Logged, expect_one
from tests.render.conftest import SLOTS, SharedRenders

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# A run of this many consecutive words found twice in one prompt is a repeated passage.
REPEAT_RUN_WORDS = 15
# The most lines a rendered definition, a supporting file aside, holds after its banner line.
LINE_CAP = 500


class RenderedFile(NamedTuple):
    """A rendered definition's path below its slot's root, and whether it is a skill's supporting file."""

    path: Path
    supporting: bool


def rendered_files(root: Path) -> list[RenderedFile]:
    """Every `.md` file under `root`'s `agents/`, `commands/` and `skills/`; a file under
    `skills/<name>/` other than its `SKILL.md` is a supporting file."""
    found = []
    for top in ("agents", "commands", "skills"):
        for path in sorted((root / top).rglob("*.md")):
            relative = path.relative_to(root)
            entry = relative.parts[0] == "skills" and relative.parts[2:] == ("SKILL.md",)
            found.append(RenderedFile(relative, relative.parts[0] == "skills" and not entry))
    return found


def _texts(root: Path) -> dict[Path, str]:
    return {entry.path: (root / entry.path).read_text(encoding="utf-8") for entry in rendered_files(root)}


def _shipped(slot: str) -> list[Definition]:
    """The definitions the slot's render ships. The shipped set does not depend on the family, and the
    default family is the one every harness accepts without a settings supply."""
    stated = SLOTS[slot]
    ctx = build_render(harness=stated.harness, components=stated.components, family=DEFAULT_FAMILY)
    return [defn for _, defn in render.rendered_definitions(ctx)]


def _mark_line(text: str, where: object) -> str:
    line = next((line for line in text.splitlines() if GENERATED_MARK in line), None)
    assert line is not None, where
    return line


def _below_banner(text: str, where: object) -> list[str]:
    """The lines of `text` after the one holding the generated banner."""
    lines = text.splitlines()
    marked = [index for index, line in enumerate(lines) if GENERATED_MARK in line]
    assert marked, where
    return lines[marked[0] + 1 :]


def _changes(before: list[str], after: list[str]) -> list[tuple[str, int, int, int, int]]:
    """The `difflib` opcodes that turn the lines `before` into the lines `after`, `equal` ones left out."""
    matcher = difflib.SequenceMatcher(None, before, after, autojunk=False)
    return [opcode for opcode in matcher.get_opcodes() if opcode[0] != "equal"]


def test_restricted_tools_rendering_empty_is_refused() -> None:
    defn = Definition(
        name="probe",
        body="Probe body.",
        kind=Kind.AGENT,
        description="Probe agent.",
        tools=(Tool.LSP,),
        category="stem-expert",
    )
    ctx = build_render(harness="mage", components="", family="claude")
    with pytest.raises(InputError, match=r"'probe'.*'mage'"):
        agent_fields(defn, ctx)


def test_an_a0lite_harness_needs_every_text_but_its_tool_prefix() -> None:
    with pytest.raises(InputError, match="a0lite"):
        dataclasses.replace(a0lite.HARNESS, display_name="")


def _project_documents_lines(root: Path) -> list[str]:
    (path,) = root.rglob("skills/development/references/project-documents.md")
    return path.read_text(encoding="utf-8").splitlines()


def test_the_cold_read_list_renders_under_every_harness(shared_renders: SharedRenders) -> None:
    claude = _project_documents_lines(shared_renders.slots["claude"])
    rule = next(index for index, line in enumerate(claude) if line.startswith("- Write a brief"))
    following = []
    for line in claude[rule + 1 :]:
        if not line:
            break
        if line.startswith("- "):
            following.append(line)
    assert following
    for slot, root in shared_renders.slots.items():
        assert set(following) <= set(_project_documents_lines(root)), slot


def _development_skill(root: Path) -> Path:
    (skill,) = root.rglob("skills/development/SKILL.md")
    return skill


def _development_skill_lines(root: Path) -> list[str]:
    return _development_skill(root).read_text(encoding="utf-8").splitlines()


def _development_texts(root: Path) -> dict[Path, str]:
    """The `development` skill's rendered `SKILL.md` and every file under its `references/`, by path."""
    skill = _development_skill(root)
    paths = [skill, *(path for path in (skill.parent / "references").rglob("*") if path.is_file())]
    return {path: path.read_text(encoding="utf-8") for path in paths}


def test_the_step_down_terms_render_only_where_the_harness_takes_model_settings(
    shared_renders: SharedRenders,
) -> None:
    for slot, root in shared_renders.slots.items():
        texts = _development_texts(root)
        if slot == "a0lite":
            assert not [path for path, text in texts.items() if "step-down" in text.casefold()]
        else:
            together = "\n".join(texts.values())
            assert "step-down model" in together, slot
            assert "step-down application" in together, slot
    claude_skill = _development_skill_lines(shared_renders.slots["claude"])
    a0lite_skill = _development_skill_lines(shared_renders.slots["a0lite"])
    for opening in ("- Rate each dispatch", "- Each package's `Rating` cell", "- A plan states a package's rating"):
        (line,) = [line for line in claude_skill if line.startswith(opening)]
        assert line in a0lite_skill, opening


def test_the_step_down_terms_follow_takes_model_settings() -> None:
    family = families()[DEFAULT_FAMILY]

    def terms(harness: Harness) -> tuple[str, str]:
        ctx = Render(harness=harness, plugin=selection(""), family=family, category_map=dict(family.categories))
        return ctx.step_down_model_term, ctx.step_down_application_term

    assert terms(dataclasses.replace(claude.HARNESS, takes_model_settings=False)) == ("", "")
    assert terms(claude.HARNESS) == ("step-down model", "step-down application")


def _development_section(root: Path, heading: str) -> str:
    """The `development` skill's rendered section under the line equal to `heading`, up to the next `## `."""
    section: list[str] = []
    inside = False
    for line in _development_skill_lines(root):
        if line.startswith("## "):
            inside = line == heading
        if inside:
            section.append(line)
    return "\n".join(section)


def test_each_dispatch_rule_renders_in_its_development_section(shared_renders: SharedRenders) -> None:
    for slot, root in shared_renders.slots.items():
        harness = harness_named(SLOTS[slot].harness)
        plan_status = _development_section(root, "## Plan status")
        dispatch = _development_section(root, "## Dispatch")
        assert harness.dispatch_form_rule in plan_status, slot
        if harness.dispatch_launch_rule:
            assert harness.dispatch_launch_rule in dispatch, slot
        if SLOTS[slot].harness == "a0lite":
            assert harness.dispatch_launch_rule, slot
        assert NESTED_DISPATCH_SENTENCE in plan_status, slot
        if SLOTS[slot].harness in {"claude", "a0lite"}:
            assert DISPATCH_HEADER_SENTENCE in plan_status, slot
        if SLOTS[slot].harness in {"mage", "opencode"}:
            assert RESUMED_DISPATCH_SENTENCE in plan_status, slot
        if SLOTS[slot].harness == "opencode":
            assert "no-doc-or-ticket" in plan_status, slot


def _refusal(
    case: str,
    settings_text: str,
    change: list[str],
    values: tuple[str, ...],
    *,
    names_one_of: tuple[str, ...] = (),
    names_none_of: tuple[str, ...] = (),
) -> pytest.ParameterSet:
    """One refusal case. `{settings}` is the case's settings file and `{tmp}` the test's `tmp_path`, in
    the change and the values; `names_one_of` asks the record, case-folded, to name at least one of them
    as a whole word too, and `names_none_of` asks it to contain none of them."""
    return pytest.param(settings_text, change, values, names_one_of, names_none_of, id=case)


REFUSALS = [
    _refusal("config-file-missing", "", ["--config-file={tmp}/absent.toml"], ("{tmp}/absent.toml",)),
    _refusal("toml-unparsable", "[claude\n", [], ("{settings}", "line 1")),
    _refusal("unknown-harness-table", "[vscode]\n", [], ("vscode", *harnesses())),
    _refusal("entry-outside-its-table", '[claude]\nmodel = "opus"\n', [], ("model-map", "agent-pins")),
    _refusal("map-entry-matches-nothing", '[claude.model-map]\n"nope-*" = "opus"\n', [], ()),
    _refusal("map-leaves-a-category", '[claude.model-map]\n"stem-*" = "opus"\n', [], ()),
    _refusal(
        "map-model-misshapen",
        '[claude.model-map]\n"*" = "gpt-4"\n',
        [],
        ("gpt-4", "{settings}"),
        names_one_of=CATEGORIES,
    ),
    _refusal(
        "pin-of-a-type",
        '[claude.agent-pins]\n"architect" = 3\n',
        [],
        ("[claude.agent-pins]", "architect"),
        names_one_of=("int", "integer"),
    ),
    _refusal(
        "pin-slot-unknown",
        '[claude.agent-pins]\n"architect" = { primary = "opus", fallback = "haiku" }\n',
        [],
        ("fallback",),
    ),
    _refusal("pin-matches-no-agent", '[claude.agent-pins]\n"nobody" = "opus"\n', [], ("nobody",)),
    _refusal(
        "pin-model-misshapen",
        '[claude.agent-pins]\n"architect" = { step-down = "gpt-4" }\n',
        [],
        ("architect", "step-down", "gpt-4", "{settings}"),
    ),
    _refusal("component-unknown", "", ["--components=nope"], ("kbase",)),
    _refusal("kbase-under-a0lite", "", ["--harness=a0lite", "--components=kbase"], ("a0lite", "kbase")),
    _refusal(
        "a0lite-map-names-a-model",
        '[a0lite.model-map]\n"*" = "imp/q"\n',
        ["--harness=a0lite"],
        ("a0lite", "imp/q", "{settings}"),
        names_one_of=CATEGORIES,
    ),
    _refusal(
        "a0lite-pin-names-a-model",
        '[a0lite.agent-pins]\n"architect" = "imp/q"\n',
        ["--harness=a0lite"],
        ("a0lite", "architect", "primary", "imp/q", "{settings}"),
    ),
    _refusal(
        "a0lite-step-down-pin-names-a-model",
        '[a0lite.agent-pins]\n"architect" = { step-down = "imp/q" }\n',
        ["--harness=a0lite"],
        ("a0lite", "architect", "step-down", "imp/q", "{settings}"),
    ),
    _refusal(
        "a0lite-map-names-a-misshapen-model",
        '[a0lite.model-map]\n"*" = "sonnet"\n',
        ["--harness=a0lite"],
        ("a0lite", "sonnet"),
        names_none_of=("a model for this harness is",),
    ),
    _refusal("family-unknown", "", ["--family=nope"], ()),
    _refusal("harness-unknown", "", ["--harness=vscode"], ()),
    _refusal("out-missing", "", ["--out", "{tmp}/missing"], ()),
]


@pytest.mark.parametrize(("settings_text", "change", "values", "names_one_of", "names_none_of"), REFUSALS)
def test_render_refusals_write_nothing(
    settings_text: str,
    change: list[str],
    values: tuple[str, ...],
    names_one_of: tuple[str, ...],
    names_none_of: tuple[str, ...],
    tmp_path: Path,
    run_verb: RunVerb,
    logged: Logged,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A refusal of the operator's input exits 2, logs its one `error` record naming the values SPEC.md
    gives it, and writes nothing."""
    monkeypatch.setenv("DEVPRO_DEV", "1")
    settings = tmp_path / "devpro.toml"
    settings.write_text(settings_text, encoding="utf-8")
    out = tmp_path / "out"
    out.mkdir()
    named = {"settings": str(settings), "tmp": str(tmp_path)}
    argv = ["dev-render", "--out", str(out), "--harness=claude", f"--config-file={settings}"]
    status, _, _ = run_verb([*argv, *(part.format(**named) for part in change)])
    assert status == 2
    message = expect_one(logged, "error", *(value.format(**named) for value in values))
    if names_one_of:
        assert any(re.search(rf"\b{re.escape(name)}\b", message.casefold()) for name in names_one_of), message
    assert not any(name in message for name in names_none_of), message
    assert not any(out.iterdir())
    assert not (tmp_path / "missing").exists()


def test_step_down_model_omits_each_inherit_side(shared_renders: SharedRenders) -> None:
    texts = {slot: list(_texts(shared_renders.slots[slot]).values()) for slot in ("claude", "mage", "opencode")}
    assert any("stem-mechanical=sonnet, comm-mechanical=sonnet" in text for text in texts["claude"])
    assert any("stem-mechanical=haiku" in text for text in texts["mage"])
    assert not any("comm-mechanical=" in text for text in texts["mage"])
    assert not any("stem-mechanical=" in text or "comm-mechanical=" in text for text in texts["opencode"])


def test_references_carry_the_harness_namespace(shared_renders: SharedRenders) -> None:
    """Every reference is the plugin's name, `:` or `-`, then a shipped name. Literals such as
    `devpro-dispatch`, `devpro-help` and `.devpro-temp` match no shipped name, so they never count as
    references."""
    for slot, wanted in (("claude", ":"), ("mage", ":"), ("opencode", "-"), ("a0lite", "-")):
        root = shared_renders.slots[slot]
        shipped = [path.stem for path in (root / "agents").glob("*.md")]
        shipped += [path.name for path in (root / "skills").iterdir() if path.is_dir()]
        names = "|".join(re.escape(name) for name in sorted(shipped, key=len, reverse=True))
        pattern = re.compile(rf"{re.escape(NAME)}([:-])({names})\b")
        matches = [match for text in _texts(root).values() for match in pattern.finditer(text)]
        separators = Counter(match.group(1) for match in matches)
        assert separators[wanted] > 0, slot
        assert set(separators) == {wanted}, (slot, [match.group(0) for match in matches if match.group(1) != wanted])
        if slot == "opencode":
            registry = json.loads((root / "registry.json").read_text(encoding="utf-8"))
            ids = {record["id"] for kind in ("agents", "commands", "skills") for record in registry[kind]}
            assert {match.group(0) for match in matches} <= ids


def test_tuning_text_only_adds_at_anchors(shared_renders: SharedRenders) -> None:
    assert not families()["claude"].overlays, "a claude overlay makes the claude render more than the base text"
    overlays = families()["gemma-4"].overlays
    overlay_texts = {
        text for overlay in overlays.values() for text in (overlay.text, *overlay.members.values()) if text is not None
    }
    sources: dict[Path, str] = {}
    for defn in _shipped("claude-gemma-4"):
        sources[Path(defn.output_path)] = defn.body
        sources.update((Path(defn.file_output_path(file)), file.body) for file in defn.files)
    holes = [hole(anchor) for anchor in overlays]
    carried = {path: sum(body.count(placeholder) for placeholder in holes) for path, body in sources.items()}
    carrying = {path: count for path, count in carried.items() if count}
    base = {path: _below_banner(text, path) for path, text in _texts(shared_renders.slots["claude"]).items()}
    tuned = {path: _below_banner(text, path) for path, text in _texts(shared_renders.slots["claude-gemma-4"]).items()}
    assert base.keys() == tuned.keys()
    differing = {path for path in base if base[path] != tuned[path]}
    assert differing, "gemma-4 fills an anchor, so some file differs"
    assert differing == carrying.keys(), (sorted(differing), sorted(carrying))
    for path in differing:
        changes = _changes(base[path], tuned[path])
        assert {tag for tag, *_ in changes} == {"insert"}, (path, changes)
        assert len(changes) == carrying[path], (path, changes)
        for _, _, _, start, end in changes:
            block = "\n".join(tuned[path][start:end]).strip("\n")
            assert block in overlay_texts, (path, block)


def test_a_component_only_adds(shared_renders: SharedRenders) -> None:
    with_kbase, without = shared_renders.slots["claude"], shared_renders.slots["claude-no-kbase"]
    paths = {
        root: {path.relative_to(root) for path in root.rglob("*") if path.is_file()} for root in (with_kbase, without)
    }
    added = paths[with_kbase] - paths[without]
    assert all(path.parts[:2] == ("skills", "kbase") or path == Path(".mcp.json") for path in added), added
    assert not paths[without] - paths[with_kbase]
    base, component = _texts(without), _texts(with_kbase)
    differing = [path for path in base if path in component and base[path] != component[path]]
    assert differing
    for path in differing:
        lines = component[path].splitlines()
        for tag, _, _, start, end in _changes(base[path].splitlines(), lines):
            assert tag == "insert", (path, tag)
            paragraphs = [part for part in "\n".join(lines[start:end]).split("\n\n") if part.strip()]
            assert all("kbase" in paragraph for paragraph in paragraphs), (path, paragraphs)


TABLE_HEAD = ["| Name | Use |", "| --- | --- |"]
TABLE_ROWS = ["| one | first |", f"| two | {optional_reference('kbase')} |"]
PARAGRAPH = "A paragraph after the table."
LIST_ITEMS = [
    "- first item",
    f"- second item\n  continues here\n  - nested, see {optional_reference('kbase')}",
    "- third item",
]


@pytest.mark.parametrize(
    ("body", "expected", "refusal_names"),
    [
        pytest.param(
            "\n".join([*TABLE_HEAD, *TABLE_ROWS, "", PARAGRAPH]),
            "\n".join([*TABLE_HEAD, TABLE_ROWS[0], "", PARAGRAPH]),
            (),
            id="body-row-drops-the-row",
        ),
        pytest.param(
            "\n".join([f"| Name | {optional_reference('kbase')} |", TABLE_HEAD[1], TABLE_ROWS[0], "", PARAGRAPH]),
            PARAGRAPH,
            (),
            id="header-row-drops-the-table",
        ),
        pytest.param(
            "\n".join([*LIST_ITEMS, "", PARAGRAPH]),
            "\n".join([LIST_ITEMS[0], LIST_ITEMS[2], "", PARAGRAPH]),
            (),
            id="list-item-drops-the-item",
        ),
        pytest.param(
            "\n".join([f"- one {optional_reference('kbase')}", f"- two {optional_reference('kbase')}", "", PARAGRAPH]),
            PARAGRAPH,
            (),
            id="every-item-drops-the-list",
        ),
        pytest.param(
            "\n".join(["A lead-in line.", "- first item", f"- second {optional_reference('kbase')}", "", PARAGRAPH]),
            PARAGRAPH,
            (),
            id="lead-in-paragraph-drops-whole",
        ),
        pytest.param(f"See {reference('kbase')}.", None, ("probe", "kbase"), id="plain-reference-refused"),
        pytest.param("Holds @!zzz-nope!@ here.", None, ("probe", "@!zzz-nope!@"), id="unknown-span-refused"),
    ],
)
def test_a_placeholder_drops_its_row_item_or_table_or_is_refused(
    body: str, expected: str | None, refusal_names: tuple[str, ...]
) -> None:
    ctx = build_render(harness="claude", components="", family="claude")
    probe = Definition(name="probe", body=body, kind=Kind.SKILL, description="Probe skill.")
    if expected is not None:
        assert render.filled_body(probe, ctx) == expected
        return
    with pytest.raises(InputError) as refused:
        render.filled_body(probe, ctx)
    assert all(name in str(refused.value) for name in refusal_names), refused.value


def test_a_definition_naming_an_mcp_tool_needs_an_mcp_client() -> None:
    ctx = build_render(harness="a0lite", components="", family="claude")
    probe = Definition(
        name="probe", body=f"Call {clauses.MCP_TOOL_PREFIX}query.", kind=Kind.SKILL, description="Probe skill."
    )
    with pytest.raises(InputError, match=r"'probe'.*a0lite"):
        render.filled_body(probe, ctx)


@pytest.mark.parametrize("devpro_dev", [None, "0"], ids=["unset", "zero"])
def test_maintainer_verbs_exist_only_under_devpro_dev(
    devpro_dev: str | None, tmp_path: Path, run_verb: RunVerb, monkeypatch: pytest.MonkeyPatch
) -> None:
    if devpro_dev is None:
        monkeypatch.delenv("DEVPRO_DEV", raising=False)
    else:
        monkeypatch.setenv("DEVPRO_DEV", devpro_dev)
    out = tmp_path / "out"
    out.mkdir()
    agents_file = tmp_path / "agents-file.md"
    assert run_verb(["dev-render", "--out", str(out), "--harness=claude"])[0] == 2
    assert run_verb(["render-agents-file", "claude", str(agents_file)])[0] == 2
    assert not any(out.iterdir())
    assert not agents_file.exists()
    status, usage, _ = run_verb(["--help"])
    assert status == 0
    choices = re.search(r"\{([^}]*)\}", usage)
    assert choices is not None, usage
    verbs = {verb.strip() for verb in choices.group(1).split(",")}
    assert "install" in verbs
    assert not verbs & {"dev-render", "render-agents-file", "harness"}


def test_a_rendered_body_stands_without_its_carrier(shared_renders: SharedRenders) -> None:
    for slot in ("claude", "mage", "a0lite"):
        root = shared_renders.slots[slot]
        for path in sorted((root / "agents").glob("*.md")):
            carrier, body = carrier_and_body(path.read_text(encoding="utf-8"))
            carrier_lines, body_lines = carrier.splitlines(), body.splitlines()
            assert carrier_lines[0] == "---" and GENERATED_MARK in carrier_lines[1], (slot, path)
            assert any(line.strip() for line in body_lines), (slot, path)
            assert not any(GENERATED_MARK in line for line in body_lines), (slot, path)
            for model_line in (line for line in carrier_lines if line.startswith("model:")):
                assert model_line not in body_lines, (slot, path)
    for path, text in _texts(shared_renders.slots["opencode"]).items():
        assert not text.startswith("---"), path
        carrier, body = carrier_and_body(text)
        assert carrier.startswith("<!--") and GENERATED_MARK in carrier, path
        assert any(line.strip() for line in body.splitlines()), path
        assert not any(GENERATED_MARK in line for line in body.splitlines()), path


def test_dispatch_fields_sit_in_frontmatter_or_registry(shared_renders: SharedRenders) -> None:
    mage_inherit = harness_named("mage").inherit_text
    for slot in ("claude", "mage", "a0lite"):
        name_prefix = f"{NAME}-" if slot == "a0lite" else ""
        root = shared_renders.slots[slot]
        for agent in (defn for defn in _shipped(slot) if defn.kind is Kind.AGENT):
            path = root / agent.output_path
            assert path.is_file(), (slot, agent.name, path)
            fields = frontmatter_fields(path.read_text(encoding="utf-8"))
            assert {"name", "description"} <= fields.keys(), (slot, agent.name, fields)
            assert fields["name"] == name_prefix + agent.name and fields["description"], (slot, agent.name, fields)
            if slot == "a0lite":
                assert fields.keys() == {"name", "description"}, (slot, agent.name, fields)
                continue
            if slot == "claude":
                pinned = fnmatch(agent.name, "*-coder") and agent.name != "python-coder"
                wanted = "haiku" if pinned else "sonnet"
            else:
                wanted = "haiku" if agent.category == "stem-mechanical" else mage_inherit
            assert ("model" in fields) == bool(wanted), (slot, agent.name, fields)
            if wanted:
                assert fields["model"] == wanted, (slot, agent.name, fields["model"])
        for skill in sorted(path for path in (root / "skills").iterdir() if path.is_dir()):
            fields = frontmatter_fields((skill / "SKILL.md").read_text(encoding="utf-8"))
            assert fields.keys() == {"name", "description"}, (slot, skill.name, fields)
            assert fields["name"] == name_prefix + skill.name, (slot, skill.name)
    root = shared_renders.slots["opencode"]
    registry = json.loads((root / "registry.json").read_text(encoding="utf-8"))
    records = {kind: {record["id"]: record for record in registry[kind]} for kind in ("agents", "skills")}
    opencode_inherit = harness_named("opencode").inherit_text
    for agent in (defn for defn in _shipped("opencode") if defn.kind is Kind.AGENT):
        record = records["agents"].get(f"{NAME}-{agent.name}")
        assert record is not None, agent.name
        assert record["description"] and record["mode"] == "subagent", record
        assert ("model" in record) == bool(opencode_inherit), record
    for skill in (path for path in (root / "skills").iterdir() if path.is_dir()):
        assert records["skills"][f"{NAME}-{skill.name}"]["description"], skill.name


DESCRIPTION_CAP = 500


def test_no_skill_description_passes_the_cap(shared_renders: SharedRenders) -> None:
    for slot, root in shared_renders.slots.items():
        if slot == "opencode":
            registry = json.loads((root / "registry.json").read_text(encoding="utf-8"))
            descriptions = {record["id"]: record["description"] for record in registry["skills"]}
        else:
            descriptions = {
                path.name: frontmatter_fields((path / "SKILL.md").read_text(encoding="utf-8"))["description"]
                for path in (root / "skills").iterdir()
                if path.is_dir()
            }
        assert descriptions, slot
        too_long = {name: len(text) for name, text in descriptions.items() if len(text) > DESCRIPTION_CAP}
        assert not too_long, (slot, too_long)


def _words(text: str) -> list[str]:
    """The text case-folded, every character that is not a letter or a digit read as a space, split into words."""
    return "".join(char if char.isalnum() else " " for char in text.casefold()).split()


def _windows(words: list[str]) -> Iterator[tuple[str, ...]]:
    return (tuple(words[start : start + REPEAT_RUN_WORDS]) for start in range(len(words) - REPEAT_RUN_WORDS + 1))


def test_no_prompt_repeats_a_passage(shared_renders: SharedRenders) -> None:
    repeats = []
    for slot, root in shared_renders.slots.items():
        agents_file = shared_renders.agents_files[slot]
        agents_windows = Counter(_windows(_words(agents_file.read_text(encoding="utf-8"))))
        for path, text in _texts(root).items():
            _, body = carrier_and_body(text)
            assert not re.search(
                r"^@\S", body, re.MULTILINE
            ), f"{slot}/{path} carries an `@<path>` line: the test must now follow reached definitions"
            counts = Counter(_windows(_words(body))) + agents_windows
            repeats += [(" ".join(run), f"{slot}/{path}", agents_file.name) for run, n in counts.items() if n > 1]
    assert not repeats, "\n".join(f"{file} with {agents}: {phrase}" for phrase, file, agents in repeats)


def test_every_banner_names_its_source(shared_renders: SharedRenders) -> None:
    checkout = Path(devpro.__file__).resolve().parent.parent
    definitions = checkout / "devpro" / "definitions"
    for slot in ("claude", "mage", "opencode", "a0lite"):
        for path, text in _texts(shared_renders.slots[slot]).items():
            carrier, _ = carrier_and_body(text)
            tokens = _mark_line(carrier, (slot, path)).split()
            named = [
                token
                for token in tokens
                if not Path(token).is_absolute()
                and (checkout / token).exists()
                and definitions in (checkout / token).resolve().parents
            ]
            assert named, (slot, path, tokens)


def test_no_rendered_definition_passes_the_line_cap(shared_renders: SharedRenders) -> None:
    for slot in ("claude", "claude-gemma-4", "mage", "opencode", "a0lite"):
        for entry in rendered_files(shared_renders.slots[slot]):
            if entry.supporting:
                continue
            text = (shared_renders.slots[slot] / entry.path).read_text(encoding="utf-8")
            below = len(_below_banner(text, (slot, entry.path)))
            assert below <= LINE_CAP, (slot, entry.path, below)


AGENT_CONTENT_FIXTURE = Path(__file__).with_name("agent_content_baseline.json")


def _normalized(text: str) -> str:
    return " ".join(text.split())


def _body_paragraphs(text: str) -> list[str]:
    """The blank-line-delimited paragraphs of a rendered definition's body, whitespace-normalized."""
    _, body = carrier_and_body(text)
    return [_normalized(block) for block in re.split(r"\n\s*\n", body) if block.strip()]


def _shared_paragraph_groups(paragraphs_by_agent: dict[str, list[str]]) -> dict[str, list[str]]:
    """Every normalized paragraph carried by at least two agents, with its sorted agent filenames."""
    members: dict[str, set[str]] = {}
    for agent, paragraphs in paragraphs_by_agent.items():
        for paragraph in set(paragraphs):
            members.setdefault(paragraph, set()).add(agent)
    return {paragraph: sorted(agents) for paragraph, agents in members.items() if len(agents) >= 2}


def _removed_paragraphs(fixture: dict, agent: str) -> tuple[set[str], set[str]]:
    """The agent's wholly removed paragraphs and mixed source paragraphs across all units."""
    whole: set[str] = set()
    mixed: set[str] = set()
    for unit in fixture["removed"].values():
        entry = unit.get(agent)
        if entry is None:
            continue
        whole.update(entry["paragraphs"])
        mixed.update(mixed_entry["source"] for mixed_entry in entry["mixed"])
    return whole, mixed


def test_agent_content_preserves_shared_and_local_rules(shared_renders: SharedRenders) -> None:
    fixture = json.loads(AGENT_CONTENT_FIXTURE.read_text(encoding="utf-8"))
    agents = fixture["agents"]
    baseline = {agent: fixture["baseline"][agent]["paragraphs"] for agent in agents}

    shared = _shared_paragraph_groups(baseline)
    assert len(fixture["shared_groups"]) == 59
    assert {group["paragraph"]: group["agents"] for group in fixture["shared_groups"]} == shared

    current = {
        agent: _body_paragraphs((shared_renders.slots["a0lite"] / "agents" / agent).read_text(encoding="utf-8"))
        for agent in agents
    }
    current_sets = {agent: set(paragraphs) for agent, paragraphs in current.items()}
    removed = {agent: _removed_paragraphs(fixture, agent) for agent in agents}

    for agent in agents:
        whole, mixed = removed[agent]
        expected_retained = [
            paragraph for paragraph in baseline[agent] if paragraph not in whole and paragraph not in mixed
        ]
        assert fixture["retained"][agent] == expected_retained, agent
        missing = [paragraph for paragraph in expected_retained if paragraph not in current_sets[agent]]
        assert not missing, (agent, missing)

    for group in fixture["shared_groups"]:
        for agent in group["agents"]:
            assert group["paragraph"] in set(baseline[agent]), (agent, group["paragraph"][:100])
            if group["paragraph"] in removed[agent][0]:
                # An intended removal (the two shared section headings): test 2 asserts its absence.
                continue
            assert group["paragraph"] in current_sets[agent], (agent, group["paragraph"][:100])

    for unit, by_agent in fixture["protected_fragments"].items():
        for agent, fragments in by_agent.items():
            body = _normalized(
                carrier_and_body((shared_renders.slots["a0lite"] / "agents" / agent).read_text(encoding="utf-8"))[1]
            )
            for fragment in fragments:
                assert fragment in body, (unit, agent, fragment[:100])


def test_agent_content_removes_domain_exposition(shared_renders: SharedRenders) -> None:
    fixture = json.loads(AGENT_CONTENT_FIXTURE.read_text(encoding="utf-8"))
    current = {
        agent: _body_paragraphs((shared_renders.slots["a0lite"] / "agents" / agent).read_text(encoding="utf-8"))
        for agent in fixture["agents"]
    }
    current_sets = {agent: set(paragraphs) for agent, paragraphs in current.items()}
    bodies = {
        agent: _normalized(
            carrier_and_body((shared_renders.slots["a0lite"] / "agents" / agent).read_text(encoding="utf-8"))[1]
        )
        for agent in fixture["agents"]
    }

    for unit, by_agent in fixture["removed"].items():
        for agent, entry in by_agent.items():
            for paragraph in entry["paragraphs"]:
                assert paragraph not in current_sets[agent], (unit, agent, paragraph[:100])
            for mixed in entry["mixed"]:
                for fragment in mixed["fragments"]:
                    assert fragment not in bodies[agent], (unit, agent, fragment[:100])


def _advance_fence(fence: tuple[str, int] | None, line: str) -> tuple[tuple[str, int] | None, bool]:
    """The fence state after `line` and whether `line` is a fence line, by CommonMark's rules: a backtick
    fence opens only when no backtick follows its run, and a fence closes only on a bare run of its
    character at least as long as the opener."""
    if fence is None:
        opener = re.match(r"^\s*(`{3,}(?=[^`]*$)|~{3,})", line)
        if opener:
            run = opener.group(1)
            return (run[0], len(run)), True
        return None, False
    closer = re.match(r"^\s*(`+|~+)\s*$", line)
    if closer and closer.group(1)[0] == fence[0] and len(closer.group(1)) >= fence[1]:
        return None, True
    return fence, False


def _body_headings(text: str) -> list[tuple[int, str]]:
    """The `(level, text)` headings outside fenced code blocks in a rendered body."""
    _, body = carrier_and_body(text)
    headings: list[tuple[int, str]] = []
    fence: tuple[str, int] | None = None
    for line in body.splitlines():
        fence, is_fence_line = _advance_fence(fence, line)
        if is_fence_line or fence is not None:
            continue
        heading = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if heading:
            headings.append((len(heading.group(1)), heading.group(2)))
    return headings


def _empty_level_two_sections(text: str) -> list[str]:
    """The `##` headings outside fenced code whose body has no content before the next level-1/2 heading."""
    _, body = carrier_and_body(text)
    lines = body.splitlines()
    headings: list[tuple[int, int, str]] = []
    fence: tuple[str, int] | None = None
    for index, line in enumerate(lines):
        fence, is_fence_line = _advance_fence(fence, line)
        if is_fence_line or fence is not None:
            continue
        heading = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if heading:
            headings.append((index, len(heading.group(1)), heading.group(2)))

    empty = []
    for position, (index, level, title) in enumerate(headings):
        if level != 2:
            continue
        end = next(
            (later for later, later_level, _ in headings[position + 1 :] if later_level <= 2),
            len(lines),
        )
        if not any(line.strip() for line in lines[index + 1 : end]):
            empty.append(title)
    return empty


def test_heading_fence_detection_follows_backtick_info_strings() -> None:
    carrier = "---\nname: x\n---\n"
    inline = carrier + "## Before\ntext\n```def f():```\nmore\n## After\ntext\n"
    fenced = carrier + "## Before\ntext\n```python\n```not a close\n## Not a heading\n```\n## After\ntext\n"
    for text in (inline, fenced):
        assert _body_headings(text) == [(2, "Before"), (2, "After")]
        assert _empty_level_two_sections(text) == []


def test_agent_content_section_headings_follow_content(shared_renders: SharedRenders) -> None:
    fixture = json.loads(AGENT_CONTENT_FIXTURE.read_text(encoding="utf-8"))
    for agent in fixture["agents"]:
        text = (shared_renders.slots["a0lite"] / "agents" / agent).read_text(encoding="utf-8")
        headings = _body_headings(text)
        for heading in fixture["headings_present"][agent]:
            assert (heading["level"], heading["text"]) in headings, (agent, heading)
        for heading in fixture["headings_absent"][agent]:
            assert (heading["level"], heading["text"]) not in headings, (agent, heading)
        assert not _empty_level_two_sections(text), (agent, _empty_level_two_sections(text))


def test_retired_c_clause_definitions_and_comment_are_gone() -> None:
    clause_source = Path(clauses.__file__).read_text(encoding="utf-8")
    definition_sources = {
        name: Path(clauses.__file__).with_name("definitions").joinpath("agents", name).read_text(encoding="utf-8")
        for name in ("c_coder.py", "cpp_coder.py")
    }
    for name in ("data_race_frame", "TSAN_VISIBILITY", "USERSPACE_C_HAZARDS"):
        assert not hasattr(clauses, name), name
        assert name not in clause_source, name
        for source_name, source in definition_sources.items():
            assert name not in source, (source_name, name)
    assert "Hazards of C and C++ as the language defines them" not in clause_source
