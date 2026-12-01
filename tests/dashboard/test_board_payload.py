"""The board panel as the dashboard serves it: the board's page and the files it names at `/board/`,
the board payload over the board model, the moves at the paths the page calls, the stop, and the
served documents."""

import http.client
import io
import json
import re
import shutil
import subprocess
import threading
from dataclasses import asdict
from pathlib import Path

import pytest

from devpro.dashboard.server import DashboardServer
from devpro.kanban.board import read_board

from .conftest import ASSETS, PLAN, TIMEOUT, Client, project, record, store


@pytest.mark.parametrize(
    "path, name",
    [
        pytest.param("board/", "index.html", id="page"),
        pytest.param("board/board.css", "board.css", id="stylesheet"),
        pytest.param("board/board.js", "board.js", id="script"),
    ],
)
def test_the_board_page_and_the_files_it_names_resolve_under_the_board_path(
    tmp_path: Path, serve, path: str, name: str
) -> None:
    """`/board/` serves the board's `index.html`, whose two files it names relative to itself, and
    each is served at `/board/<name>`: the board is where its page can load, which is the URL the
    dashboard's link line opens."""
    root = project(tmp_path / "proj", {"ROADMAP.md": "## Next\n\n### Two\n\nMore.\n"})
    client = serve(root)

    status, _, body = client.get(path)
    refused = client.get("board/nothing.js")[0]

    assert status == 200
    assert body == (ASSETS / name).read_text(encoding="utf-8").encode("utf-8")
    assert refused == 404


def test_the_board_payload_is_the_model(tmp_path: Path, serve) -> None:
    """`/api/board` answers the board `read_board` reads, with the plan columns, the project's name
    and devpro's version: a panel serving a second model of the files is a second board.

    `clauses.TEST_PRECONDITION`: the defect is a payload drawn from a board of the panel's own making —
    a second `read_board` counting the version, or a fixed column set over a board whose mode the
    status table settles. The fixture's one row opens its State cell with no state word, so no row is
    `in progress` or `landed`: the board is in planning mode and draws the two columns a package is
    dispatched from."""
    root = project(
        tmp_path / "proj",
        {"ACTIVE_PLAN.md": PLAN, "ROADMAP.md": "## Next\n\n### Two\n\nMore.\n", "ACTIVE_DESIGN.md": "# Design\n"},
    )

    payload = json.loads(serve(root).get("api/board")[2])

    board = asdict(read_board(str(root)))
    board.pop("plan")  # the plan rides the model, not the wire
    assert payload["board"] == json.loads(json.dumps(board))
    assert payload["plan_columns"] == ["drafted", "dispatchable"]
    assert payload["mode"] == "planning"
    assert payload["agents"] == []
    assert payload["project"] == "proj"


@pytest.mark.parametrize(
    "state, mode, columns",
    [
        pytest.param(
            "in progress",
            "execution",
            ["design", "drafted", "dispatchable", "in progress", "landed", "agents"],
            id="execution",
        ),
        pytest.param("", "planning", ["roadmap", "design", "drafted", "dispatchable", "agents"], id="planning"),
    ],
)
def test_the_boards_columns_are_the_contracts_in_both_modes_with_a_design_present(
    tmp_path: Path, serve, state: str, mode: str, columns: list[str]
) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a board script that draws fixed columns the columns
    delta contradicts — the roadmap kept in execution, the design dropped in planning, where the
    design's cards are still appended to it — or a payload whose plan columns are not its mode's.
    The plan's one state cell settles the mode and the active design stands beside it, so the draw
    with a design and no dispatched row is the one asked. The script's fixed columns are read from
    the names its `keys` statement lists, and held to the contract's on either side of the payload's
    plan columns: a column drawn with no list beneath it, and a column the contract asks for and
    nothing draws, are the one failure."""
    plan = (
        "# Plan\n\nRelease: 9.9.9\n\n## Status\n\n| Package | Rating | State |\n|---|---|---|\n"
        f"| P1 | expert | {state} |\n"
    )
    root = project(
        tmp_path / "proj",
        {"ACTIVE_PLAN.md": plan, "ROADMAP.md": "## Next\n\n### Two\n\nMore.\n", "ACTIVE_DESIGN.md": "# Design\n"},
    )

    payload = json.loads(serve(root).get("api/board")[2])

    assert payload["mode"] == mode
    assert _drawn_columns(payload) == columns


def test_every_list_the_script_appends_cards_to_is_a_column_it_draws() -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a card appended to a column's list the draw has no
    list for — `lists.get(DESIGN).append` where planning dropped the design — which throws mid-draw
    and leaves the whole board undrawn.

    Each `lists.get(NAME)` the script appends to is read from the source, and the names the `keys`
    statement builds the columns from are the ones a column is drawn under: a name drawn in neither
    mode's keys is a list that is always absent."""
    script = (ASSETS / "board.js").read_text(encoding="utf-8")
    keys = re.search(r"const keys = (.+);\n", script).group(1)

    appended = set(re.findall(r"lists\.get\((\w+)\)[^;]*\.append", script))

    assert appended
    assert appended <= set(re.findall(r"\b(ROADMAP|DESIGN|AGENTS)\b", keys))


def _drawn_columns(payload: dict) -> list[str]:
    """The columns the board script draws for payload: the fixed ones its `keys` statement names,
    resolved against its own constants and the payload's mode, the payload's plan columns between
    them, and the agents column last."""
    script = (ASSETS / "board.js").read_text(encoding="utf-8")
    keys = re.search(r"const keys = (.+);\n", script).group(1)
    names = {"ROADMAP": "roadmap", "DESIGN": "design", "AGENTS": "agents"}
    before, after = keys.split("...plan_columns")
    fixed = [
        names[name]
        for name in re.findall(r"\b(ROADMAP|DESIGN)\b", before)
        if payload["mode"] == "planning" or name != "ROADMAP"
    ]
    return fixed + payload["plan_columns"] + [names[name] for name in re.findall(r"\b(AGENTS)\b", after)]


def test_a_running_dispatch_colors_its_packages_dots(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a payload whose `agents` stands empty in execution
    mode, or whose package cards carry no `dispatch_colors` — the agents column drawn with nothing in
    it, and every dispatch unjoined, however the plan's Dispatch cells name them — and a board that
    reads the identifiers from the State cell's note instead of the Dispatch cell.

    An opencode dispatch the stores record no end for is running: the plan's `in progress` row puts the
    board in execution mode, `agents` carries it with the palette's first hue and its child's page, and
    the row whose Dispatch cell carries its child session id wears that hue, beside the dispatch's
    agent name — a card dot told apart by more than its color. The row carrying no id, the one
    carrying the id inside a longer word, and the one whose State cell notes the id wear none, and so
    does P2, whose cell names the id though the dispatch's target is P1."""
    plan = (
        "# Plan\n\nRelease: 9.9.9\n\n## Status\n\n| Package | Rating | State | Dispatch |\n|---|---|---|---|\n"
        "| P1 | expert | in progress | ses_child |\n"
        "| P2 | expert | in progress | under ses_child |\n"
        "| P3 | expert | in progress | reuse-x-ses_child |\n"
        "| P4 | expert | in progress: ses_child | |\n"
    )
    root = project(tmp_path / "proj", {"ACTIVE_PLAN.md": plan})
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "ses_child", "background": True, "plan_target": "P1"}
        ],
        directory=".profiler-opencode",
    )

    payload = json.loads(serve(root).get("api/board")[2])

    assert payload["mode"] == "execution"
    assert [(a["id"], a["hue"], a["name"], a["session"], a["page"]) for a in payload["agents"]] == [
        ("ses_child", 1, "coder", "s-parent", "ses_child")
    ]
    dot = {"hue": 1, "name": "coder"}
    assert [pkg["dispatch_colors"] for pkg in payload["board"]["packages"]] == [[dot], [], [], []]


def test_a_claude_dispatch_s_card_and_dot_read_its_agent_bare(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the board showing a claude dispatch's agent as
    recorded, `devpro:coder`, on its card and its package dot's title — the plugin's namespace that
    an opencode dispatch's `devpro-` already loses.

    A running claude dispatch whose child the plan's row names: the card and the dot read `coder`."""
    plan = "# Plan\n\nRelease: 9.9.9\n\n## Status\n\n| Package | Rating | State | Dispatch |\n|---|---|---|---|\n"
    root = project(tmp_path / "proj", {"ACTIVE_PLAN.md": plan + "| P1 | expert | in progress | a1 |\n"})
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro:coder", session="s-parent")
            | {
                "harness": "claude",
                "agent_type": "devpro:coder",
                "child_agent_id": "a1",
                "background": True,
                "plan_target": "P1",
            }
        ],
    )

    payload = json.loads(serve(root).get("api/board")[2])

    assert [(a["id"], a["name"]) for a in payload["agents"]] == [("a1", "coder")]
    assert [pkg["dispatch_colors"] for pkg in payload["board"]["packages"]] == [[{"hue": 1, "name": "coder"}]]


def test_the_payload_carries_each_dispatch_s_plan_target(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a payload from which the board cannot derive a column
    header dot — a dispatch whose record names `design` or `plan` served with no `plan_target`, or one
    naming a package, an empty string, or no target at all served with one.

    The target is the record's, read at derivation: a `design`-naming brief's rule joins no row, and the
    Design column's header dot reads this field while it runs."""
    root = project(tmp_path / "proj", {"ACTIVE_DESIGN.md": "# Design\n\nText.\n"})
    for session, child, target in (
        ("s-design", "ses_a", "design"),
        ("s-package", "ses_b", "P4"),
        ("s-blank", "ses_c", ""),
        ("s-absent", "ses_d", None),
    ):
        named = {"plan_target": target} if target is not None else {}
        store(
            root,
            session,
            [
                record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-coder", session=session)
                | {"harness": "opencode", "child_agent_id": child, "background": True}
                | named
            ],
            directory=".profiler-opencode",
        )

    payload = json.loads(serve(root).get("api/board")[2])

    assert {a["id"]: a["plan_target"] for a in payload["agents"]} == {
        "ses_a": "design",
        "ses_b": "P4",
        "ses_c": None,
        "ses_d": None,
    }


def test_a_resume_with_no_header_line_leaves_the_launch_s_target(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a follow-up whose brief carries no header line — its
    acknowledgment naming the same child with no target — clearing the dispatch's target, taking the
    launch's `design` off the dispatch, and the Design column's header dot with it."""
    root = project(tmp_path / "proj", {"ACTIVE_DESIGN.md": "# Design\n\nText.\n"})
    store(
        root,
        "s-parent",
        [
            record(at, tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "ses_a", "background": True, "plan_target": target}
            for at, target in (("2026-01-01T00:00:05.000Z", "design"), ("2026-01-01T00:00:09.000Z", None))
        ],
        directory=".profiler-opencode",
    )

    payload = json.loads(serve(root).get("api/board")[2])

    assert {a["id"]: a["plan_target"] for a in payload["agents"]} == {"ses_a": "design"}


# A follow-up resuming `a1`, under each harness: a claude `SendMessage` record naming it in `resumes`,
# an opencode acknowledgment naming it in `child_agent_id`.
RESUMES = pytest.mark.parametrize(
    ("harness", "follow_up", "directory"),
    [
        pytest.param("claude", {"tool": "SendMessage", "resumes": "a1"}, ".profiler-claude", id="claude"),
        pytest.param(
            "opencode",
            {"tool": "Agent", "child_agent_id": "a1", "background": True},
            ".profiler-opencode",
            id="opencode",
        ),
    ],
)


def _resumed(root: Path, *, harness: str, follow_up: dict, directory: str, launched: str, resumed: str) -> None:
    """A store holding a launch of `a1` under launched, then a later follow-up resuming it under resumed."""
    launch = record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-coder", session="s-parent") | {
        "harness": harness,
        "child_agent_id": "a1",
        "background": True,
        "plan_target": launched,
    }
    resume = record("2026-01-01T00:00:09.000Z", name="devpro-coder", session="s-parent") | {
        "harness": harness,
        "plan_target": resumed,
        **follow_up,
    }
    store(root, "s-parent", [launch, resume], directory=directory)


@RESUMES
def test_a_resume_with_a_header_line_moves_the_dispatch_to_its_target(
    tmp_path: Path, serve, harness: str, follow_up: dict, directory: str
) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the board keeping a dispatch's first target, so a
    follow-up whose message opens with a header line leaves the dispatch where the launch put it.

    A launch of `a1` under `design`, then a later follow-up resuming it under `plan`: the payload's
    target for `a1` is `plan`."""
    root = project(tmp_path / "proj", {"ACTIVE_DESIGN.md": "# Design\n\nText.\n"})
    _resumed(root, harness=harness, follow_up=follow_up, directory=directory, launched="design", resumed="plan")

    payload = json.loads(serve(root).get("api/board")[2])

    assert {a["id"]: a["plan_target"] for a in payload["agents"]} == {"a1": "plan"}


@RESUMES
@pytest.mark.parametrize(("resumed", "dots"), [("P2", [[], [{"hue": 1, "name": "coder"}]]), ("design", [[], []])])
def test_a_resumed_dispatch_s_dot_leaves_the_card_it_was_launched_under(
    tmp_path: Path, serve, harness: str, follow_up: dict, directory: str, resumed: str, dots: list
) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the join reading the Dispatch cell alone, so a
    dispatch resumed to another target keeps its dot on the card it left — both packages' cards
    carry it, or a card carries the dot of a dispatch whose target is a whole document.

    P1's and P2's Dispatch cells both carry `a1`, launched under P1: resumed to P2, only P2's card
    carries its dot; resumed to `design`, no card does."""
    plan = (
        "# Plan\n\nRelease: 9.9.9\n\n## Status\n\n| Package | Rating | State | Dispatch |\n|---|---|---|---|\n"
        "| P1 | expert | in progress | a1 |\n"
        "| P2 | expert | in progress | a1 |\n"
    )
    root = project(tmp_path / "proj", {"ACTIVE_PLAN.md": plan, "ACTIVE_DESIGN.md": "# Design\n\nText.\n"})
    _resumed(root, harness=harness, follow_up=follow_up, directory=directory, launched="P1", resumed=resumed)

    payload = json.loads(serve(root).get("api/board")[2])

    assert [pkg["dispatch_colors"] for pkg in payload["board"]["packages"]] == dots


@pytest.mark.parametrize(("launch_file", "resume_file", "target"), [("s-a", "s-b", "plan"), ("s-b", "s-a", "design")])
def test_records_sharing_an_at_take_the_target_of_the_file_named_later(
    tmp_path: Path, serve, launch_file: str, resume_file: str, target: str
) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a tie between two of a dispatch's records at one
    `at` settled by the read's order rather than the store files' names.

    A claude launch of `a1` under `design` in one store file and a `SendMessage` resuming it under
    `plan` in another, at an equal `at`, the launch in either file: the target is the one the file
    whose name sorts later records."""
    root = project(tmp_path / "proj", {"ACTIVE_DESIGN.md": "# Design\n\nText.\n"})
    at = "2026-01-01T00:00:05.000Z"
    launch = record(at, tool="Agent", name="devpro-coder", session=launch_file) | {
        "child_agent_id": "a1",
        "background": True,
        "plan_target": "design",
    }
    resume = record(at, tool="SendMessage", name="devpro-coder", session=resume_file) | {
        "resumes": "a1",
        "plan_target": "plan",
    }
    store(root, launch_file, [launch])
    store(root, resume_file, [resume])

    payload = json.loads(serve(root).get("api/board")[2])

    assert {a["id"]: a["plan_target"] for a in payload["agents"]} == {"a1": target}


def test_a_record_whose_at_does_not_parse_names_no_target(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a record whose `at` does not parse naming the
    dispatch's target — sorted as the earliest record, yet still read for one.

    A claude launch of `a1` naming no target, then a `SendMessage` resuming it under `plan` whose `at`
    does not parse: `a1` has no target."""
    root = project(tmp_path / "proj", {"ACTIVE_DESIGN.md": "# Design\n\nText.\n"})
    launch = record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-coder", session="s-parent") | {
        "child_agent_id": "a1",
        "background": True,
    }
    resume = record("not a time", tool="SendMessage", name="devpro-coder", session="s-parent") | {
        "resumes": "a1",
        "plan_target": "plan",
    }
    store(root, "s-parent", [launch, resume])

    payload = json.loads(serve(root).get("api/board")[2])

    assert {a["id"]: a["plan_target"] for a in payload["agents"]} == {"a1": None}


def test_a_whole_document_dispatch_colors_no_card_s_dot(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a card carrying a whole-document dispatch's dot —
    the derivation reading the entries' `plan_target` into `dispatch_colors` where the Dispatch
    cells name nothing.

    A dispatch whose brief's header line names `design` or `plan` joins no row: its dot sits in the
    column header while it runs, and the package cards carry none."""
    plan = (
        "# Plan\n\nRelease: 9.9.9\n\n## Status\n\n| Package | Rating | State | Dispatch |\n|---|---|---|---|\n"
        "| P1 | expert | in progress | |\n"
    )
    root = project(tmp_path / "proj", {"ACTIVE_PLAN.md": plan})
    for session, child, target, at in (
        ("s-design", "ses_a", "design", "2026-01-01T00:00:05.000Z"),
        ("s-plan", "ses_b", "plan", "2026-01-01T00:00:09.000Z"),
    ):
        store(
            root,
            session,
            [
                record(at, tool="Agent", name="devpro-coder", session=session)
                | {"harness": "opencode", "child_agent_id": child, "background": True, "plan_target": target}
            ],
            directory=".profiler-opencode",
        )

    payload = json.loads(serve(root).get("api/board")[2])

    assert [pkg["dispatch_colors"] for pkg in payload["board"]["packages"]] == [[]]


def test_a_card_moves_to_the_design_and_back_at_the_paths_the_page_calls(tmp_path: Path, serve) -> None:
    """The board's script posts `/api/to-design` and `/api/to-roadmap`: each answers the board with
    the files it wrote, and the second returns the card to `ROADMAP.md`. A move at any other path
    leaves both files as they were."""
    roadmap = "## Next\n\n### Two\n\nMore.\n"
    design = "# Design\n\nText.\n"
    root = project(tmp_path / "proj", {"ROADMAP.md": roadmap, "ACTIVE_DESIGN.md": design})
    client = serve(root)
    [card] = [c for c in json.loads(client.get("api/board")[2])["board"]["roadmap"] if c["kind"] == "ticket"]

    status, payload = client.post("api/to-design", {"card": card})

    assert (status, payload["written"]) == (200, ["ACTIVE_DESIGN.md", "ROADMAP.md"])
    [moved] = [c for c in payload["board"]["design"] if c["kind"] == "ticket"]
    assert moved["title"] == "Two"
    status, payload = client.post("api/to-roadmap", {"card": moved, "target": None})
    assert (status, payload["written"]) == (200, ["ROADMAP.md", "ACTIVE_DESIGN.md"])
    assert (root / "ROADMAP.md").read_text(encoding="utf-8") == roadmap

    refused = serve(root).post("api/move", {"card": card})
    assert refused[0] == 404
    assert (root / "ROADMAP.md").read_text(encoding="utf-8") == roadmap


@pytest.mark.parametrize(
    "method, content_type, body",
    [
        pytest.param("POST", "application/json", b"{}", id="the-pages-own-json-body"),
        pytest.param("GET", None, None, id="a-get-with-no-body"),
        pytest.param("POST", None, None, id="a-post-with-no-body"),
        pytest.param("POST", "text/plain", b"stop", id="a-post-that-is-not-json"),
    ],
)
def test_the_stops_path_answers_and_ends_the_serving(
    tmp_path: Path, method: str, content_type: str | None, body: bytes | None
) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a stop sent by any other sender — a bare GET, a
    script posting no body, no JSON header — meeting 415 or 400 while the server keeps serving, the
    operator believing they stopped it.

    The stop answers `{}` and ends the serving whatever the method, the body or its content type; the
    page's own `POST` carrying `{}` as JSON is one sender among them."""
    server = DashboardServer(str(project(tmp_path / "proj", {"ROADMAP.md": "## Next\n"})), stderr=io.StringIO())
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.05})
    thread.start()
    client = Client(server.url)
    connection = http.client.HTTPConnection(client.host, client.port, timeout=TIMEOUT)
    headers = {"Content-Type": content_type} if content_type else {}
    try:
        connection.request(method, "/api/stop", body=body, headers=headers)
        response = connection.getresponse()
        answered = response.status, json.loads(response.read())
        thread.join(TIMEOUT)
        assert answered == (200, {})
        assert not thread.is_alive()
    finally:
        connection.close()
        server.server_close()


@pytest.mark.parametrize(
    "path, name",
    [
        pytest.param("ROADMAP.md", "ROADMAP.md", id="root-document"),
        pytest.param("PROJECT_DOCS/SPEC/arch.md", "PROJECT_DOCS/SPEC/arch.md", id="project-docs-leaf"),
        pytest.param("ROADMAP_DESIGNS/a%20b.md", "ROADMAP_DESIGNS/a b.md", id="parked-file-named-with-a-space"),
    ],
)
def test_a_served_document_is_served_as_markdown(tmp_path: Path, serve, path: str, name: str) -> None:
    """A `.md` file at the root, a leaf under `PROJECT_DOCS/` and a parked design's file percent-encode
    to its path are served read-only as markdown at the path from the project root: a dashboard that
    serves them as another type, or from another path, is a document a reader cannot open."""
    files_ = {
        "ROADMAP.md": "## Next\n",
        "PROJECT_DOCS/SPEC/arch.md": "# A leaf\n",
        "ROADMAP_DESIGNS/a b.md": "## Parked\n",
    }

    status, content_type, body = serve(project(tmp_path / "proj", files_)).get(path)

    assert (status, content_type, body) == (200, "text/markdown", files_[name].encode("utf-8"))


@pytest.mark.parametrize(
    "path",
    [
        pytest.param("notes.txt", id="not-markdown"),
        pytest.param("docs/notes.md", id="markdown-in-a-directory-no-pattern-names"),
        pytest.param("../proj/ROADMAP.md", id="escaping-the-root"),
        pytest.param("%2e%2e/proj/ROADMAP.md", id="escaping-the-root-percent-encoded"),
    ],
)
def test_no_other_file_is_served(tmp_path: Path, serve, path: str) -> None:
    """A file outside the served set is a 404, an escape from the root included: a dashboard serving
    any path it is asked for publishes the repository it runs in."""
    client = serve(
        project(tmp_path / "proj", {"ROADMAP.md": "## Next\n", "notes.txt": "text\n", "docs/notes.md": "# x\n"})
    )

    assert client.raw("GET", path, host=f"{client.host}:{client.port}")[0] == 404


def test_the_board_page_holds_its_deco_once_and_the_nav_supplies_it(tmp_path: Path, serve) -> None:
    """`/board/` carries the nav's server block — the indicator and the stop — once, and names two
    scripts, the files the board path serves beside it: the nav's, whose text the board's own file
    holds, and its board's. A board page writing its own copy of the block is the second deco the
    one nav replaced; one naming a file the board path does not serve is a page whose stop never
    loads."""
    page = serve(project(tmp_path / "proj", {})).get("board/")[2].decode("utf-8")

    assert page.count('id="connection"') == 1 and page.count('id="stop"') == 1
    assert page.count('class="project-name"') == 1
    assert re.findall(r'<script src="([^"]+)"', page) == ["/profiler/deco.js", "board.js"]


@pytest.mark.slow
def test_a_board_with_a_design_and_no_dispatched_row_draws(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a board page that throws while drawing a project in
    planning mode with a design present — `lists.get(DESIGN)` undefined where the design's cards are
    appended — leaving the whole board undrawn, which no payload test reaches.

    The project's plan holds no `in progress` and no `landed` row, and an active design with a ticket
    in it stands beside it: the normal pre-execution state. The page is loaded from the dashboard as
    served, and which columns it draws is `#board`'s own records after the draw; before the change the
    design's card was appended to a column planning never drew, the draw threw, and `#alert` read
    `board not drawn`."""
    if shutil.which("bun") is None or shutil.which("firefox") is None:
        pytest.skip("the page draw needs bun and firefox")
    root = project(
        tmp_path / "proj",
        {
            "ACTIVE_PLAN.md": PLAN,
            "ROADMAP.md": "## Next\n\n### Two\n\nMore.\n",
            "ACTIVE_DESIGN.md": "# Design\n\n## Drafts\n\n### A ticket\n\nText.\n",
        },
    )
    driver = tmp_path / "draw.ts"
    driver.write_text(DRAW_DRIVER, encoding="utf-8")

    drawn = subprocess.run(
        ["bun", str(driver), serve(root).url],
        capture_output=True,
        text=True,
        timeout=120,
        stdin=subprocess.DEVNULL,
    )

    assert drawn.returncode == 0, drawn.stderr
    assert json.loads(drawn.stdout) == ["roadmap", "design", "drafted", "dispatchable", "agents"]


# The page draw's driver: the board as the dashboard serves it, in headless firefox, waiting until the
# board has drawn its columns or the page has named why it did not. The columns it prints are
# `#board`'s own.
DRAW_DRIVER = """\
const base = process.argv[2];
const { default: puppeteer } = await import("puppeteer-core");
const browser = await puppeteer.launch({
  browser: "firefox",
  executablePath: Bun.which("firefox"),
  headless: true,
  protocol: "webDriverBiDi",
  protocolTimeout: 60000,
});
try {
  const page = await browser.newPage();
  await page.goto(`${base}board/`, { waitUntil: "load", timeout: 60000 });
  await page.waitForFunction(
    () => document.querySelectorAll("#board .column").length > 0 || document.getElementById("alert").textContent.length > 0,
    { timeout: 60000 },
  );
  const seen = await page.evaluate(() => ({
    columns: [...document.querySelectorAll("#board .column")].map((s) => s.dataset.column),
    alert: document.getElementById("alert").textContent,
  }));
  if (!seen.columns.length) {
    process.stderr.write(seen.alert + "\\n");
    process.exitCode = 1;
  } else {
    process.stdout.write(JSON.stringify(seen.columns) + "\\n");
  }
} finally {
  await browser.close();
}
"""
