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

from .conftest import ASSETS, PLAN, TIMEOUT, Client, project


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
