"""page data keys• deco• legend• IIFE/prefix lanes"""

import json
import re
import subprocess
from pathlib import Path

import pytest

from devpro.components import NAME
from devpro.profiler.pages.index import INDEX, index_html
from devpro.profiler.pages.presentation import AGENT_PREFIX_LINE, AGENT_PREFIX_MARK, SHARED_CSS
from devpro.profiler.pages.session import DECO_INLINE, ansi_colors, contexts_of
from devpro.profiler.read import (
    AGENT_PLUGIN,
    DISPATCH_HUES,
    call_label,
    dispatch_hues,
    dispatcher_of,
    dispatches,
    read_sessions,
)

from .conftest import (
    _PACKAGE_ROOT,
    LAYER_LINK,
    _fetch,
    _inline_script_bodies,
    _opens_an_iife,
    _run,
    _serve,
    _write_store,
)


def test_the_standalone_render_carries_the_shared_layer_and_the_legend_once(tmp_path: Path, _wrapper: Path) -> None:
    """The page `tree --format html` prints carries the presentation layer's own text, inlined whole,
    and the frame band's legend exactly once — the deco the served page carries as its own text,
    here the render's: the standalone page names no view active to a live dashboard, so its band
    heads with the legend alone, no dispatcher and no way back. A render that inlines a second layer,
    or carries the legend twice, is the reskin the shared layer forbids."""
    project = tmp_path / "project"
    project.mkdir()
    (project / ".git").mkdir()
    _write_store(project, ".profiler-claude", "s-claude", "2026-01-01T00:00:00.000Z", harness="claude")

    printed = _run(_wrapper, "tree", "s-claude", "--format", "html", cwd=project)

    assert printed.returncode == 0, printed.stderr
    assert SHARED_CSS in printed.stdout
    assert printed.stdout.count("How to read this") == 1
    assert 'class="site-nav' in printed.stdout and 'class="frame-band' in printed.stdout


def test_the_standalone_render_carries_the_decoration_its_pages_script_reads(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a `tree --format html` page whose own script calls
    the deco's notation, `globalThis.devproFormat`, while the page carries neither the deco's link
    nor its text — a file cannot link a server's origin, so the page's script throws before the
    diagram and every time draw, and the page it prints is a table of nothing.

    The render inlines the deco's text where the served page links the file, and the page's script
    reads the global from it."""
    project = tmp_path / "project"
    project.mkdir()
    (project / ".git").mkdir()
    _write_store(project, ".profiler-claude", "s-claude", "2026-01-01T00:00:00.000Z", harness="claude")

    printed = _run(_wrapper, "tree", "s-claude", "--format", "html", cwd=project)

    assert printed.returncode == 0, printed.stderr
    assert DECO_INLINE in printed.stdout
    assert '<script src="/profiler/deco.js"></script>' not in printed.stdout
    assert "const { localDay, clock, dur, scaled } = globalThis.devproFormat;" in printed.stdout


def test_every_page_script_wraps_its_body_in_an_iife() -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `view.html`'s script stood at the page's top level,
    its helpers — `padTwo`, `localDay`, `localClock` — in the global scope classic scripts share with
    the deco's, so the next helper of one of those names would redeclare a `const` and the session
    page would draw nothing. Every script the pages run wraps its body in an IIFE; the shipped pages
    carrying an inline script are `view.html` and the `INDEX` template, and the scripts they load by
    file — the deco and the board's — are in the same shared scope and wrap theirs the same way. The
    deco is the one exception to the bare IIFE, and it is the one name the design makes public: the
    notation the pages call, `globalThis.devproFormat`."""
    pages = {
        "view.html": (_PACKAGE_ROOT / "devpro" / "profiler" / "view.html").read_text(encoding="utf-8"),
        "INDEX": INDEX,
    }
    for name, page in pages.items():
        bodies = _inline_script_bodies(page)
        assert bodies, f"{name} carries no inline script"
        assert all(_opens_an_iife(body) for body in bodies), f"{name}'s script does not open an IIFE"
    for name in ("devpro/profiler/deco.js", "devpro/kanban/assets/board.js"):
        assert _opens_an_iife((_PACKAGE_ROOT / name).read_text(encoding="utf-8")), f"{name} does not open an IIFE"
    deco = (_PACKAGE_ROOT / "devpro" / "profiler" / "deco.js").read_text(encoding="utf-8")
    assert re.findall(r"^globalThis\.(\w+)", deco, re.M) == ["devproFormat"], "the deco publishes one name"


def test_the_served_index_links_the_shared_layers_own_text(tmp_path: Path, _wrapper: Path) -> None:
    """`/profiler/` names the board's stylesheet at the path the board panel serves it: the index
    carries no copy of the layer itself, and its one stylesheet link is the board panel's link line.
    A profiler page carrying a palette of its own is the second reskin the design forbids, the board
    and the profiler showing two identities for one site; a link to a path nothing serves is a page
    styled by nothing."""
    project = tmp_path / "project"
    project.mkdir()
    (project / ".devpro-temp").mkdir()
    _write_store(project, ".profiler-claude", "s-claude", "2026-01-01T00:00:00.000Z", harness="claude")

    with _serve(cwd=project) as url:
        index = _fetch(f"{url}profiler/")
        [linked] = re.findall(r'<link rel="stylesheet" href="([^"]+)">', index)

    assert LAYER_LINK == f'<link rel="stylesheet" href="{linked}">'
    assert SHARED_CSS not in index


def test_a_dispatching_calls_context_wears_the_dispatchs_color(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a context a dispatching call opens takes the page's
    sequence hue — the first fresh context's 1 — where the applied pairs wear the dispatch's own
    color, the palette hue the dispatch's rank derivation names, so one color on every surface the
    dispatch shows. The page's remaining contexts keep the sequence hues from 1 up, skipping the
    root's, and a dispatched child's page root wears the dispatch's hue, read through the dispatcher's
    own page's context."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)

    def record(**fields: object) -> str:
        return json.dumps({"v": 5, "harness": "opencode", **fields}) + "\n"

    (store / "s-earlier.jsonl").write_text(
        record(
            at="2026-01-01T00:00:00.000Z",
            session="s-earlier",
            tool="subagent",
            name="devpro-coder",
            child_agent_id="c-closed",
            ok=True,
        ),
        encoding="utf-8",
    )
    (store / "c-closed.jsonl").write_text(
        record(
            at="2026-01-01T00:00:30.000Z",
            session="c-closed",
            event="experimental.idle",
            background=0,
        ),
        encoding="utf-8",
    )
    (store / "s-parent.jsonl").write_text(
        record(
            at="2026-01-01T00:00:05.000Z",
            session="s-parent",
            tool="subagent",
            name="devpro-coder",
            child_agent_id="c-open",
            ok=True,
        )
        + record(
            at="2026-01-01T00:00:06.000Z",
            session="s-parent",
            tool="shell",
            name="ls",
            agent_id="a-ghost",
            ok=True,
        ),
        encoding="utf-8",
    )

    sessions = read_sessions(project)
    hues = dispatch_hues(sessions)
    parent = next(session for session in sessions if session["id"] == "s-parent")
    contexts, _ = contexts_of(parent["records"], hues_by_dispatch=hues)

    # The closed dispatch still holds rank 0, so `c-open`'s rank gives hue 2 — the sequence's first
    # fresh hue, 1, is the defect. The ghost, no dispatch's context, takes that sequence hue.
    assert hues == {"c-closed": 1, "c-open": 2}
    assert {context["id"]: context["hue"] for context in contexts} == {"main": 0, "c-open": 2, "a-ghost": 1}

    dispatcher = dispatcher_of("c-open", sessions, contexts_of=contexts_of, hues=hues)
    assert dispatcher is not None and dispatcher.hue == 2


def test_the_self_naming_guards_read_one_predicate_under_either_harness(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `_dispatched` gated on `harness == "opencode"` and
    `dispatcher_of` asked nothing, so a claude record carrying `child_agent_id == session` opened no
    dispatch while the session's page still named the dispatcher `dispatches` read from its own
    records — the two sites disagreeing on the same record.

    `s-parent` dispatched `s-open` and is itself dispatched by `s-grand`; `s-claude` carries a claude
    record whose `child_agent_id` is its own session, and no other record names it. `self_naming` is
    the one predicate all three reads answer by: neither a dispatch's map nor the dispatch history
    holds the session, and its page names no dispatcher. The two records naming another session read
    as before — the check that a guard could not have been satisfied by dropping the harness clause
    alone, which would keep a claude agent id in the session map."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)

    def write(owner: str, **fields: object) -> None:
        (store / f"{owner}.jsonl").write_text(
            json.dumps({"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:00.000Z", "ok": True, **fields}) + "\n",
            encoding="utf-8",
        )

    write("s-open", session="s-open", tool="Bash", name="ls")
    write("s-parent", session="s-parent", tool="subagent", name="devpro-coder", child_agent_id="s-open")
    write("s-grand", session="s-grand", tool="subagent", name="devpro-architect", child_agent_id="s-parent")
    write(
        "s-claude",
        harness="claude",
        session="s-claude",
        tool="Agent",
        name="devpro-coder",
        child_agent_id="s-claude",
    )

    sessions = read_sessions(project)
    hues = dispatch_hues(sessions)

    assert "s-claude" not in hues
    assert "s-claude" not in dispatches(sessions)
    assert dispatcher_of("s-claude", sessions, contexts_of=contexts_of, hues=hues) is None
    assert {child: parent for child, (parent, _, _) in dispatches(sessions).items()} == {
        "s-open": "s-parent",
        "s-parent": "s-grand",
    }


def test_a_pages_remaining_context_skips_the_hues_its_dispatch_contexts_wear() -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the sequence skipped only the root's hue, so a
    context no dispatch opened took the hue a dispatch context on the same page wears — here the
    dispatch `c-open` wears hue 1 and the ghost, the page's first remaining context, took 1 beside it,
    two conversations in one color. The remaining contexts skip every hue a dispatch context on the
    page wears while any hue remains."""
    records = [
        {"at": "2026-01-01T00:00:05.000Z", "tool": "subagent", "name": "devpro-coder", "child_agent_id": "c-open"},
        {"at": "2026-01-01T00:00:06.000Z", "tool": "shell", "name": "ls", "agent_id": "a-ghost"},
    ]

    contexts, _ = contexts_of(records, hues_by_dispatch={"c-open": 1})

    assert {context["id"]: context["hue"] for context in contexts} == {"main": 0, "c-open": 1, "a-ghost": 2}


def test_the_terminal_tree_shows_each_hue_in_a_color_of_its_own() -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the terminal tree mapped the sixteen hues onto six
    terminal colors, so hues 1, 7 and 13 printed alike and a dispatch showed there in a color other
    than its hue's. Each hue takes a terminal color no other hue shares."""
    contexts = [{"id": f"c-{hue}", "hue": hue} for hue in range(1, DISPATCH_HUES + 1)]

    assert len(set(ansi_colors(contexts).values())) == DISPATCH_HUES


def test_every_script_spelling_of_the_prefix_is_the_services_one(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a page's script carrying the set's prefix as its
    own literal — a re-stringed `devpro-` in `view.html`'s `shownName`, or in the index's row strip,
    beside `pages.presentation.AGENT_PREFIX_LINE` — so a change to the install's one name leaves the page dropping a
    prefix the set's agents no longer carry, silently, the rendering's own text still saying it does.

    The lane is the engine's reading of both scripts: each reads a name with no prefix line standing
    and fails to load, then loads beside the `AGENT_PREFIX` line and drops the Agent call's
    namespace, `devpro-` or `devpro:`, while keeping a Bash call's name whole. The page's own spelling
    is the install's one name — the line's plugin equals `components.NAME` and `call_label` drops both
    its namespaces. A missing `bun` fails rather than skips, as the pages' other engine checks do."""
    import shutil

    if shutil.which("bun") is None:
        pytest.fail("bun is not on PATH: the prefix's scripts cannot be read without it")
    index = index_html("project")
    view = (_PACKAGE_ROOT / "devpro" / "profiler" / "view.html").read_text(encoding="utf-8")
    assert AGENT_PREFIX_MARK in view

    # The pages' own spelling is the install's one name, and the label drops exactly its namespaces.
    assert AGENT_PLUGIN == NAME
    assert [call_label("Agent", f"{NAME}{separator}coder") for separator in "-:"] == ["coder (agent)"] * 2

    # `shown` is the index's child-row names, over the row's dispatcher; `label` is a session page's
    # call label, over the two helpers it reads.
    shown = re.search(r"^    const shown = .*$", index, re.M).group(0)
    reads = {
        "index": "const AGENT_TOOL = 'Agent';\nconst names = [];\n"
        + "".join(
            f"{{ const dispatched = {{ name: '{name}', tool: 'Agent' }};\n{shown}\nnames.push(shown); }}\n"
            for name in ("devpro-coder", "devpro:coder")
        )
        + "console.log(names.join(' / '));",
        "view": "\n".join(
            re.search(pattern, view, re.M).group(0)
            for pattern in (
                r"^const shownName = .*$",
                r"^const KIND_WORDS = .*$",
                r"^const kindWord = .*$",
                r"^const label = .*$",
            )
        )
        + "\nconsole.log([label('Agent', 'devpro-coder'), label('Agent', 'devpro:coder'), label('Bash', 'devpro-tool')]"
        + ".join(' / '));",
    }
    bound = AGENT_PREFIX_LINE + "\n"
    for page, read in reads.items():
        (tmp_path / f"{page}-unbound.js").write_text(read, encoding="utf-8")
        (tmp_path / f"{page}-bound.js").write_text(bound + read, encoding="utf-8")

    # Each page's unbound module is the engine's `ReferenceError`; its bound one reads the name.
    for page in reads:
        unbound = subprocess.run(["bun", str(tmp_path / f"{page}-unbound.js")], capture_output=True, text=True)
        assert "ReferenceError" in unbound.stderr, unbound.stderr
    run = subprocess.run(
        ["bun", "-e", "".join(f"await import({str(tmp_path / (page + '-bound.js'))!r});\n" for page in reads)],
        capture_output=True,
        text=True,
    )

    assert run.returncode == 0, run.stderr
    assert run.stdout.split("\n")[:2] == ["coder / coder", "coder (agent) / coder (agent) / devpro-tool (Bash)"]


_ROW_STUB = """
const node = (tag) => ({ tag, children: [], textContent: '', title: '',
  append(...nodes) { this.children.push(...nodes); },
  setAttribute(name, value) { this[name] = value; } });
globalThis.document = {
  createElement: node,
  getElementById: () => node('div'),
  querySelector: () => null,
  querySelectorAll: () => [],
};
globalThis.location = { search: '', pathname: '/' };
globalThis.history = { replaceState() {} };
globalThis.fetch = () => new Promise(() => {});
"""

# A stamped session drawn from inside the script's own IIFE, its cells' texts printed.
_ROW_DRAW = """
  const stamped = { id: 'x', harness: 'claude', models: [], records: 1, agents: 2, first: 0, last: 0,
    span: 0, plan: 'p'.repeat(60), directives: 'abcdef0123456789' };
  console.log(JSON.stringify(row({ session: stamped }).children.map((cell) => cell.textContent)));
"""


def test_the_index_scripts_helpers_are_its_own(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is `stampCell` calling `clip(value, chars)` while the
    `INDEX` script defines it nowhere — the session page's script defines the helper, and the scripts'
    IIFEs share nothing but the deco's one global — so a stamped row throws `ReferenceError: clip is
    not defined` before the table draws, and the page reads as a feed of no sessions.

    The index's script runs whole beside the deco's, a bare node stub standing for the page the row
    build touches; a session stamped with a plan past its budget and a full digest draws the helper's
    cuts, in the row's own cells. A missing bun fails rather than skips, as the file's other engine
    readings do."""
    import shutil

    if shutil.which("bun") is None:
        pytest.fail("bun is not on PATH: the index's script cannot be drawn without it")
    [body] = _inline_script_bodies(INDEX)
    closed = body.rindex("})();")
    script = body[:closed] + _ROW_DRAW + body[closed:]
    deco = (_PACKAGE_ROOT / "devpro" / "profiler" / "deco.js").read_text(encoding="utf-8")
    (tmp_path / "row.js").write_text(_ROW_STUB + deco + script, encoding="utf-8")
    run = subprocess.run(["bun", str(tmp_path / "row.js")], capture_output=True, text=True, stdin=subprocess.DEVNULL)

    assert run.returncode == 0, run.stderr
    cells = json.loads(run.stdout.strip())
    assert cells[-2] == "p" * 39 + "…"
    assert cells[-1] == "abcdef01234…"


def test_the_decoration_states_durations_in_the_one_notation(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the two notations the index and the call tree each
    carried — `1129 s` in one column and `3h 2m` in the other, and `2 ms` where a call took none —
    so one duration read two ways on two pages.

    The deco's one formatter reads a duration in milliseconds, no space between number and unit:
    `0s` at zero, `217ms` below the second, `4.2s` with one decimal below ten seconds, `48s` below
    the minute, `18m 49s` below the hour (`18m` when the seconds are zero) and `1h 2m` from the hour
    (`1h` when the minutes are zero). The file runs whole against a stub document holding no nav, so
    the deco's own body returns at its first element and the notation is what the page scope carries.
    A missing bun fails rather than skips, as the file's other engine readings do."""
    import shutil

    if shutil.which("bun") is None:
        pytest.fail("bun is not on PATH: the deco's notation cannot be read without it")
    deco = (_PACKAGE_ROOT / "devpro" / "profiler" / "deco.js").read_text(encoding="utf-8")
    script = tmp_path / "dur.js"
    script.write_text(
        "globalThis.document = { getElementById: () => null, querySelector: () => null };\n"
        + deco
        + "\nconsole.log([0, 217, 4200, 48000, 1129000, 1080000, 3720000, 3600000].map(devproFormat.dur).join(' '));\n",
        encoding="utf-8",
    )

    run = subprocess.run(["bun", str(script)], capture_output=True, text=True, stdin=subprocess.DEVNULL)

    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == "0s 217ms 4.2s 48s 18m 49s 18m 1h 2m 1h"


def test_a_script_naming_no_name_renders_no_word(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is `shownName` returning the name it was handed for a
    call recorded with none, so the grouped-skills label — the one site that reads the name as a
    word of its own, its fallback guarded on the string — renders `undefined` in the line a reader
    reads: `3 skills: undefined, …`.

    A call with no name renders `''`, the empty word a caller's own fallback fills, in the same
    engine reading as the prefix lane."""
    import shutil

    if shutil.which("bun") is None:
        pytest.fail("bun is not on PATH: the prefix's scripts cannot be read without it")
    view = (_PACKAGE_ROOT / "devpro" / "profiler" / "view.html").read_text(encoding="utf-8")
    [nameless] = re.findall(r"^const shownName = .*$", view, re.M)
    calls = "const D = { calls: [{ tool: 'Skill', name: null }, { tool: 'Skill', name: 'devpro-docdicer' }] };\n"
    names = "const names = D.calls.map((c) => shownName(c.tool, c.name) || 'skill');\n"
    (tmp_path / "nameless.js").write_text(
        f"{AGENT_PREFIX_LINE}\n{nameless}\n{calls}{names}console.log(names.join(','));\n", encoding="utf-8"
    )

    run = subprocess.run(["bun", str(tmp_path / "nameless.js")], capture_output=True, text=True)

    assert run.returncode == 0, run.stderr
    assert run.stdout.strip() == "skill,devpro-docdicer"
