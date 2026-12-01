"""The profiler view as the dashboard serves it: the static index at `/profiler/`, the traces feed
at `/api/traces` that draws its rows, and a session's page at `/page/<id>`."""

import json
import os
import re
import shutil
import subprocess
from importlib.resources import files
from pathlib import Path

import pytest

from devpro.profiler.pages.index import traces_feed
from devpro.profiler.pages.presentation import (
    BAND_LEGEND,
    DECO_MARK,
    DISPATCHED_MARK,
    LAYER_MARK,
    LEGEND,
    PROJECT_MARK,
    PROJECT_TITLE_MARK,
    RETURN_MARK,
    SHARED_CSS,
)
from devpro.profiler.read import dispatches, read_sessions
from tests.conftest import page_data

from .conftest import LAYER_LINK, project, record, store, tool_call


def test_the_profiler_view_serves_its_list_and_its_pages(tmp_path: Path, serve) -> None:
    """`/profiler/` is the static index — its page file carrying the rows' table and no row of its
    own — and `/api/traces` lists both stores' sessions, each once, the rows' one source:
    `/page/<id>` renders that session's own records. A view that answers its routes with an empty
    page, or another session's, has kept the routes and lost the view."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")], directory=".profiler-claude")
    store(root, "s-two", [tool_call("s-two", "2026-01-01T00:00:05.000Z", "cat")], directory=".profiler-opencode")
    served = serve(root)

    index = served.get("profiler/")[2].decode("utf-8")
    feed = json.loads(served.get("api/traces")[2])
    status, content_type, page = served.get("page/s-one")

    assert [entry["id"] for entry in feed] == ["s-one", "s-two"]
    # The page file is static: the rows' empty table, and no session row in the text — the script's
    # own link prefix standing, a session's link being what the script writes.
    assert '<tbody id="rows"></tbody>' in index and 'href="/page/' not in index
    assert (status, content_type) == (200, "text/html")
    data = page_data(page.decode("utf-8"))
    assert (data["session"], [call["name"] for call in data["calls"]]) == ("s-one", ["ls"])


def _feed_schema(directory: Path) -> tuple[set[str], set[str]]:
    """What `pages.index.traces_feed` emits: the keys a session's entry carries and those a dispatched
    session's adds, read off the rows it answers — the one home of the schema a client reads."""
    entries = [entry for entry in traces_feed(directory) if "id" in entry]
    dispatched = next(entry for entry in entries if "dispatcher" in entry)
    return set(entries[0]), set(dispatched)


def test_the_traces_feed_answers_one_entry_per_session(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a static index with no rows and a `/api/traces`
    answering an empty list — which passes every test the rework began from, since each read the
    index's rows out of a page the server assembled, and this feed did not exist to be empty.

    `/api/traces` answers one entry per recorded session, each carrying exactly the keys the
    schema names — the harness the records carry, the id, the record count, the first and last
    moments as epoch milliseconds and the span in seconds — and `dispatcher`, whose two halves are
    the session that dispatched the child and the call that did, on a child's entry alone.
    A feed answering an empty list, one entry per store instead of per session, or an entry whose
    moments are strings is the index drawing nothing, or drawing what the script cannot read. The
    schemas pinned are `pages.index.traces_feed`'s own answers: the served feed is its entries, the
    server adding no key and dropping none."""
    root = project(tmp_path / "proj", {})
    store(root, "s-claude", [tool_call("s-claude", "2026-01-01T00:00:09.000Z", "ls")], directory=".profiler-claude")
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-child"}
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-child",
        [tool_call("s-child", "2026-01-01T00:00:07.000Z", "cat") | {"harness": "opencode"}],
        directory=".profiler-opencode",
    )
    status, content_type, body = serve(root).get("api/traces")
    entries = json.loads(body)
    client, dispatched = _feed_schema(root)

    assert (status, content_type) == (200, "application/json")
    assert entries == [
        {
            "harness": "opencode",
            "id": "s-parent",
            "models": [],
            "records": 1,
            "agents": 1,
            "first": 1767225605000,
            "last": 1767225605000,
            "span": 0,
            "plan": None,
            "directives": None,
            "unreviewed": False,
        },
        {
            "harness": "opencode",
            "id": "s-child",
            "models": [],
            "records": 1,
            "agents": 0,
            "first": 1767225607000,
            "last": 1767225607000,
            "span": 0,
            "plan": None,
            "directives": None,
            "unreviewed": False,
            "dispatcher": {"session": "s-parent", "name": "devpro-coder", "tool": "Agent"},
        },
        {
            "harness": "claude",
            "id": "s-claude",
            "models": [],
            "records": 1,
            "agents": 0,
            "first": 1767225609000,
            "last": 1767225609000,
            "span": 0,
            "plan": None,
            "directives": None,
            "unreviewed": False,
        },
    ]
    assert [set(entry) for entry in entries] == [client, dispatched, client]


def test_the_feed_and_the_page_carry_each_sessions_stamp(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a read that carries the stamp of whichever session or
    record it happened to see — a later-`at` record's, or a neighbouring session's — where every
    session's entry and its page carry the stamp its own records wrote once.

    A session's stamp is its earliest-`at` stamped record's, copied onto every record after it, so
    `s-new`'s records stand newest first and each field of the answer names the earliest one's: the
    plan `at-start plan`, the digest of `b`s. Each other record here is wrong in exactly one field —
    the later record in `plan`, `s-old` in `directives` — and every session's entry and page agree,
    the stamp read off the one render that reads everything else."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-old",
        [tool_call("s-old", "2026-01-01T00:00:03.000Z", "ls") | {"plan": "stale plan", "directives": "c" * 64}],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-new",
        [
            tool_call("s-new", "2026-01-01T00:00:05.000Z", "ls") | {"plan": "at-start plan", "directives": "b" * 64},
            tool_call("s-new", "2026-01-01T00:00:09.000Z", "ls") | {"plan": "moved plan", "directives": "b" * 64},
        ],
        directory=".profiler-opencode",
    )
    served = serve(root)

    feed = {entry["id"]: entry for entry in json.loads(served.get("api/traces")[2])}
    pages = [page_data(served.get(f"page/{session}")[2].decode("utf-8")) for session in ("s-old", "s-new")]

    assert {session: (feed[session]["plan"], feed[session]["directives"]) for session in feed} == {
        "s-old": ("stale plan", "c" * 64),
        "s-new": ("at-start plan", "b" * 64),
    }
    assert [(data["session"], data["plan"], data["directives"]) for data in pages] == [
        ("s-old", "stale plan", "c" * 64),
        ("s-new", "at-start plan", "b" * 64),
    ]


def test_a_store_the_feed_cannot_read_fails_the_feed(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a store the exact names find and cannot list answered
    as a feed entry of its own, with the other store's sessions beside it and an HTTP 200 — a feed
    that draws rows from a read it could not finish.

    A store an exact name finds and cannot read raises out of the feed's assembly to the handler's
    failure answer: the request gets a `500` whose error body names the cause — never the 200 a feed
    of entries answers over the other store's sessions, never a connection closed without an answer,
    and no entry standing in the store's place."""
    root = project(tmp_path / "proj", {})
    store(root, "s-claude", [tool_call("s-claude", "2026-01-01T00:00:00.000Z", "ls")], directory=".profiler-claude")
    locked = store(
        root, "s-broken", [tool_call("s-broken", "2026-01-01T00:00:00.000Z", "ls")], directory=".profiler-opencode"
    )
    locked.parent.chmod(0)
    try:
        if not _listing_denied(locked.parent):
            pytest.skip("chmod denies this user no read")
        status, content_type, body = serve(root).get("api/traces")
    finally:
        locked.parent.chmod(0o755)

    assert (status, content_type) == (500, "application/json")
    assert "/" + str(locked.parent.relative_to(root)) in json.loads(body)["error"]


def _listing_denied(path: Path) -> bool:
    try:
        os.listdir(path)
    except PermissionError:
        return True
    return False


def test_a_store_a_session_page_cannot_read_fails_the_page(tmp_path: Path, serve) -> None:
    """A session's page reads the stores like the feed does, so a store an exact name finds and cannot
    read fails it the same way: a `500` whose error body names the cause, never a page rendered over
    the other store's sessions and never a connection closed without an answer."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-claude",
        [tool_call("s-claude", "2026-01-01T00:00:00.000Z", "ls")],
        directory=".profiler-claude",
    )
    locked = store(
        root, "s-broken", [tool_call("s-broken", "2026-01-01T00:00:00.000Z", "ls")], directory=".profiler-opencode"
    )
    locked.parent.chmod(0)
    try:
        if not _listing_denied(locked.parent):
            pytest.skip("chmod denies this user no read")
        status, content_type, body = serve(root).get("page/s-claude")
    finally:
        locked.parent.chmod(0o755)

    assert (status, content_type) == (500, "application/json")
    assert "/" + str(locked.parent.relative_to(root)) in json.loads(body)["error"]


@pytest.mark.parametrize(
    "path, title",
    [
        pytest.param("profiler/", "proj: devpro profiler sessions", id="index"),
        pytest.param("page/s-one", "proj: devpro profiler session", id="session-page"),
    ],
)
def test_the_served_pages_open_their_nav_and_their_title_on_the_project(
    tmp_path: Path, serve, path: str, title: str
) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a served page whose nav opens with the `devpro`
    brand or whose title names no project, so the operator with several dashboard windows open cannot
    tell whose records each shows.

    Both views of one served project — the index and a session's page — open the nav on the project's
    name, in the span the layer styles, and carry `<project>: devpro profiler <page-name>` as the
    page's title, the board's title naming the same directory."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    page = serve(root).get(path)[2].decode("utf-8")

    assert re.search(r'<nav class="site-nav scanlines"><span class="project-name">proj</span>', page)
    assert re.search(rf"<title>{re.escape(title)}</title>", page)


def test_the_profiler_view_carries_its_nav_and_no_legend(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the index carrying the legend, which the view keeps
    for a session's page alone. `/profiler/` carries the frame band without it, and the nav with
    `profiler` the active view and `kanban` linking `/board/`: an index that shows the how-to-read
    spends the band on a page no diagram draws, and a nav naming no active view leaves the reader
    unable to tell which view is shown."""
    client = serve(project(tmp_path / "proj", {}))
    index = client.get("profiler/")[2].decode("utf-8")

    assert LEGEND not in index
    assert 'class="frame-band' in index
    assert re.search(r'<span class="project-name">proj</span><span class="views">', index)
    assert re.search(r'<a class="view active" href="/profiler/" aria-current="page">profiler</a>', index)
    assert re.search(r'<a class="view" href="/board/">kanban</a>', index)


@pytest.mark.parametrize(
    "path, scripts",
    [
        pytest.param("profiler/", 1, id="index"),
        pytest.param("page/s-one", 1, id="session-page"),
    ],
)
def test_every_profiler_view_page_renders_the_way_the_file_flow_renders_it(
    tmp_path: Path, serve, path: str, scripts: int
) -> None:
    """A served page is the page the file flow writes, with the dashboard's own deco around it:
    the shared layer linked once to the board panel's own file — the CSP refuses an inline
    stylesheet, and one source serves both carriers — the nav once with the server block, the nav's
    script linked once — beside the page's own inline script, the render's on a session's page and
    the rows' on the index — and no mark the splice did not fill. A served page whose layer is
    inlined (the render's carrier, not the serve's), or which carries an unfilled mark or a second
    nav, is the page the dashboard serves standing apart from the one the render writes, and the CSP
    would strip its styling on delivery."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    page = serve(root).get(path)[2].decode("utf-8")

    assert page.count(LAYER_LINK) == 1
    assert SHARED_CSS not in page
    assert page.count('class="site-nav') == 1 and page.count('id="connection"') == 1 and page.count('id="stop"') == 1
    assert page.count("<script>") == scripts
    assert page.count('<script src="/profiler/deco.js">') == 1 and page.count("api/state") == 0
    assert page.count('class="project-name"') == 1
    assert not [
        mark
        for mark in (LAYER_MARK, DECO_MARK, BAND_LEGEND, DISPATCHED_MARK, RETURN_MARK, PROJECT_MARK, PROJECT_TITLE_MARK)
        if mark in page
    ]


def _band(page: str) -> str:
    """A session page's frame band: from the band's opening div to its close.

    The close is the band's own closing tag on its own line, never the legend's first `</div>`: the
    legend carries its symbols' div, and a band cut there holds no dispatch line and no return
    control, so every check over the band would read an empty string and assert nothing it names."""
    start = page.find('<div class="frame-band')
    return page[start : page.find("</div>\n", start) + len("</div>")] if start >= 0 else ""


def test_a_session_page_is_served_without_reading_the_stores_a_second_time(tmp_path: Path, serve, monkeypatch) -> None:
    """One `/page/<id>` request walks the stores twice — the page's own read, and the dispatcher
    lookup's — and groups the sessions without one group per render: the server's `dispatches` over
    the sessions that read holds, the lookup's own over the same tree, and the lookup's walk up the
    dispatcher chain, which groups the sessions at each ancestor it steps to rather than re-reading a
    store per step. The render's depth-2 chain reads the server's one map and groups nothing: a
    render that grouped again, or a chain that re-read a store per step, pays a read or a group for
    every ancestor a session has, and a page paying that per render has lost the cost the first read
    already paid."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-one"}
        ],
        directory=".profiler-opencode",
    )
    served = serve(root)
    real_read, real_grouping = read_sessions, dispatches
    reads: list[str] = []
    groupings: list[int] = []

    def counted_read(directory: object) -> list[dict]:
        reads.append(str(directory))
        return real_read(directory)

    def counted_grouping(sessions: list[dict]) -> dict[str, tuple[str, str]]:
        groupings.append(len(sessions))
        return real_grouping(sessions)

    monkeypatch.setattr("devpro.profiler.pages.session.read_sessions", counted_read)
    monkeypatch.setattr("devpro.dashboard.server.read_sessions", counted_read)
    monkeypatch.setattr("devpro.dashboard.server.dispatches", counted_grouping)
    monkeypatch.setattr("devpro.profiler.read.dispatches", counted_grouping)
    page = served.get("page/s-one")[2].decode("utf-8")

    assert reads == [str(root), str(root)]
    assert groupings == [2, 1, 1]
    assert re.search(r'<strong>Dispatched by</strong> <a href="/page/s-parent">s-parent</a> — coder', page)


def test_the_static_index_answers_without_reading_the_stores(tmp_path: Path, serve, monkeypatch) -> None:
    """One `/profiler/` request reads no store: the index is static — its rows are the feed's, drawn
    client-side — and every fill it carries reads a module constant, so it has no use for a session.
    A read left in a fill's neighbour walks every store the project holds for a result nothing draws,
    per page load, and that the cost lands on the index rather than the feed is the defect."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    served = serve(root)
    real_read = read_sessions
    reads: list[str] = []

    def counted_read(directory: object) -> list[dict]:
        reads.append(str(directory))
        return real_read(directory)

    monkeypatch.setattr("devpro.profiler.read.read_sessions", counted_read)
    monkeypatch.setattr("devpro.profiler.pages.index.read_sessions", counted_read)
    monkeypatch.setattr("devpro.dashboard.server.read_sessions", counted_read)
    served.get("profiler/")

    assert reads == []


def test_a_session_page_carries_the_bands_legend_and_the_way_back(tmp_path: Path, serve) -> None:
    """`/page/<id>` carries the band with the legend once and `Return to list` linking `/profiler/`,
    and its body carries no second legend: drill-down with no way back strands the reader on the
    session, and a doubled legend shows one home where the target states two carriers.

    A session an opencode record dispatched heads its band with `Dispatched by`, the dispatcher
    linked to its page and the dispatching call's name, and one nothing dispatched carries neither:
    a child page that names no dispatcher loses the way back to the session that started it."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-one"}
        ],
        directory=".profiler-opencode",
    )
    served = serve(root)
    page = served.get("page/s-one")[2].decode("utf-8")
    undispatched = served.get("page/s-parent")[2].decode("utf-8")

    assert page.count("How to read this") == 1
    assert re.search(r'<a class="return" href="/profiler/">Return to list</a>', page)
    assert 'class="frame-band' in page
    assert re.search(r'<a class="view active" href="/profiler/" aria-current="page">profiler</a>', page)
    assert re.search(r'<strong>Dispatched by</strong> <a href="/page/s-parent">s-parent</a> — coder', page)
    assert _band(page).index("Dispatched by") < _band(page).index("Return to list")
    assert _band(page).endswith("Return to list</a></div>")
    assert "Dispatched by" not in undispatched
    assert re.search(r'<a class="return" href="/profiler/">Return to list</a>', undispatched)


def test_a_child_page_names_its_root_for_the_call_that_dispatched_it(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a child page whose root is labelled `main` in hue 0
    — before the change, `page/s-one`'s `contexts[0]` is `main`, hue 0.

    A dispatched session's page names its own root context, its id still `main`, for the dispatching
    call's agent with the set's prefix dropped, and colors it in the hue that call opened its context
    in on the dispatcher's page: `s-one` was dispatched by `devpro-coder`, whose context on
    `s-parent`'s page is fresh and takes hue 1, so `s-one`'s root is `coder` in hue 2 — 1 skipped, the
    root's own. A page nothing dispatched keeps `main` in hue 0. A root reading `main` on a child's
    page is the page naming the conversation rather than the agent it is the work of."""
    root = project(tmp_path / "proj", {})
    for session in ("s-one", "s-other"):
        store(
            root,
            session,
            [tool_call(session, "2026-01-01T00:00:05.000Z", "ls") | {"harness": "opencode"}],
            directory=".profiler-opencode",
        )
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-architect", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-other"},
            record("2026-01-01T00:00:01.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-one"},
        ],
        directory=".profiler-opencode",
    )
    served = serve(root)

    child_root = page_data(served.get("page/s-one")[2].decode("utf-8"))["contexts"][0]
    dispatcher_root = page_data(served.get("page/s-parent")[2].decode("utf-8"))["contexts"][0]

    assert (child_root["id"], child_root["label"], child_root["hue"]) == ("main", "coder", 2)
    assert (dispatcher_root["id"], dispatcher_root["label"], dispatcher_root["hue"]) == ("main", "main", 0)


def test_a_child_pages_fresh_context_skips_the_roots_hue(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a dispatched page whose remaining fresh context
    wears its root's hue, or the hue a dispatch context on the page wears — two conversations drawn in
    one color the bar cannot tell apart.

    `s-child` is the store's first dispatch, so its page's root wears hue 1, and `s-grand`, the
    second, wears hue 2 there. The ghost, a context no dispatch opened, starts the sequence at 1,
    skips the root's 1 and `s-grand`'s 2, and opens in hue 3; before the change it skipped the root's
    alone and took `s-grand`'s 2."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:01.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-child"},
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-child",
        [
            record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-tech-writer", session="s-child")
            | {"harness": "opencode", "child_agent_id": "s-grand"},
            tool_call("s-child", "2026-01-01T00:00:06.000Z", "ls") | {"harness": "opencode", "agent_id": "a-ghost"},
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-grand",
        [tool_call("s-grand", "2026-01-01T00:00:07.000Z", "ls") | {"harness": "opencode"}],
        directory=".profiler-opencode",
    )
    page = serve(root).get("page/s-child")[2].decode("utf-8")
    contexts = page_data(page)["contexts"]

    assert [(context["id"], context["hue"]) for context in contexts] == [("main", 1), ("s-grand", 2), ("a-ghost", 3)]


def test_a_grandchilds_root_wears_the_hue_its_dispatchers_page_draws_it_in(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a grandchild's root hue computed off a dispatcher
    whose own page is drawn with root hue 0 — before the change, `page/s-grand` opens its root in hue
    1, the hue its own first fresh context takes on `page/s-child`, where the dispatcher's page draws
    that context in hue 2.

    The hue a dispatching call's context wears is a fact of the dispatcher's page, read up the chain:
    `s-child`'s own page takes its root hue from `s-parent`'s, and `s-parent` is a page nothing
    dispatched, its root in hue 0. The contexts `s-child` opens take hues from 1 up, skipping its own
    root's: `s-grand`'s context is hue 1 there, where the root itself is hue 2, and `s-grand`'s page
    must open its root in that same hue — a grandchild's root hue read off a dispatcher page drawn at
    hue 0 disagrees with the page that actually draws it."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-architect", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-other"},
            record("2026-01-01T00:00:01.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-child"},
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-child",
        [
            record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-tech-writer", session="s-child")
            | {"harness": "opencode", "child_agent_id": "s-grand"},
            tool_call("s-child", "2026-01-01T00:00:06.000Z", "ls") | {"harness": "opencode"},
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-grand",
        [tool_call("s-grand", "2026-01-01T00:00:07.000Z", "ls") | {"harness": "opencode"}],
        directory=".profiler-opencode",
    )
    served = serve(root)

    child_contexts = page_data(served.get("page/s-child")[2].decode("utf-8"))["contexts"]
    grand_root = page_data(served.get("page/s-grand")[2].decode("utf-8"))["contexts"][0]
    drawn = next(context["hue"] for context in child_contexts if context["id"] == "s-grand")

    assert (child_contexts[0]["id"], child_contexts[0]["hue"]) == ("main", 2)
    assert (grand_root["id"], grand_root["label"]) == ("main", "tech-writer")
    assert grand_root["hue"] == drawn


def test_a_session_page_draws_the_agents_its_child_dispatched(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a dispatched session's page whose payload carries no
    depth-2 chain — before the change, `page/s-parent`'s data has no `children` key at all, so the
    page stops at its child's own context and never names the agents the child dispatched.

    The session page is the depth view: beneath each dispatch the page draws the agents the child
    dispatched of its own, read from the child's own store — `s-child`'s records dispatch
    `devpro-architect` into `s-grand` and run a Bash call, so `s-parent`'s page carries `s-child`
    with that one agent, named after the call and linked to `s-grand`'s page. One level deeper and no
    deeper: `s-grand` dispatches nothing, so its entry under `s-child`'s page carries no agents, the
    depth-2 draw not following the chain a third level."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-child"}
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-child",
        [
            record("2026-01-01T00:00:01.000Z", tool="Agent", name="devpro-architect", session="s-child")
            | {"harness": "opencode", "child_agent_id": "s-grand"},
            tool_call("s-child", "2026-01-01T00:00:03.000Z", "ls") | {"harness": "opencode"},
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-grand",
        [tool_call("s-grand", "2026-01-01T00:00:04.000Z", "ls") | {"harness": "opencode"}],
        directory=".profiler-opencode",
    )
    served = serve(root)

    parent = page_data(served.get("page/s-parent")[2].decode("utf-8"))
    child = page_data(served.get("page/s-child")[2].decode("utf-8"))

    assert parent["children"] == [
        {
            "id": "s-child",
            "name": "devpro-coder",
            "tool": "Agent",
            "agents": [{"name": "devpro-architect", "tool": "Agent", "childPage": "/page/s-grand"}],
        }
    ]
    assert [(row["id"], row["agents"]) for row in child["children"]] == [("s-grand", [])]
    # The fan-out mark is the dispatcher row's, never a child entry's: no key states it on the entry
    # the chain draws.
    assert "unreviewed" not in parent["children"][0]


def test_the_depth_draw_reads_the_sessions_the_read_returned(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the depth-2 draw rebuilt each child's store path from
    its session id and parsed that store per render, a guessing read beyond the one `read_sessions`
    made — a child whose store the guess missed drew with no agents, whatever the read carried.

    The draw's child records come from the read's own sessions: a child the read holds whose store is
    gone from disk still draws its agents from what the read carried, where a draw that re-read the
    store off the child's id would draw none, and the agents are its own and no deeper."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-child"},
        ],
        directory=".profiler-opencode",
    )
    child = store(
        root,
        "s-child",
        [
            record("2026-01-01T00:00:01.000Z", tool="Agent", name="devpro-architect", session="s-child")
            | {"harness": "opencode", "child_agent_id": "s-grand"},
        ],
        directory=".profiler-opencode",
    )
    store(
        root,
        "s-grand",
        [tool_call("s-grand", "2026-01-01T00:00:04.000Z", "ls") | {"harness": "opencode"}],
        directory=".profiler-opencode",
    )
    served = serve(root)
    child_record = page_data(served.get("page/s-child")[2].decode("utf-8"))

    child.unlink()
    parent = page_data(served.get("page/s-parent")[2].decode("utf-8"))

    # The dispatcher's page drew s-child's agents after s-child's store was gone: the read's records,
    # not a re-read of the store. The fan-out mark is the row's own, never a child entry's.
    assert parent["children"] == [
        {
            "id": "s-child",
            "name": "devpro-coder",
            "tool": "Agent",
            "agents": [],
        }
    ]
    # One level and no deeper: s-child's page carries s-grand, and s-grand dispatches nothing.
    assert child_record["children"] == [
        {
            "id": "s-grand",
            "name": "devpro-architect",
            "tool": "Agent",
            "agents": [],
        }
    ]


def test_a_fanout_with_no_review_before_its_first_dispatch_is_marked(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a dashboard that reads a nested fan-out as the
    process working whatever its trace holds — before the change, `s-fan` dispatches agents with no
    review of them recorded, and neither its page nor its dispatcher's row says so.

    The detector reads the opencode dispatch chains: a dispatched session whose records dispatch
    further agents is a fan-out, and the fan-out whose own records, before its own first dispatch,
    name no dispatch of `devpro-prompt-engineer` is the unreviewed one. `s-fan` dispatches
    `devpro-architect` first and only then `devpro-prompt-engineer`, so its review came after its
    first dispatch and it is marked: its own page's payload carries the verdict its chain row draws
    the mark from, and `s-root`'s feed entry carries `unreviewed: true` with the agents count still
    the count. `s-reviewed` dispatches the review seat first, so it is a fan-out no mark names."""
    root = project(tmp_path / "proj", {})
    store(
        root,
        "s-root",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-coder", session="s-root")
            | {"harness": "opencode", "child_agent_id": "s-fan"},
            record("2026-01-01T00:00:20.000Z", tool="Agent", name="devpro-prompt-engineer", session="s-root")
            | {"harness": "opencode", "child_agent_id": "s-reviewed"},
        ],
        directory=".profiler-opencode",
    )
    # A fan-out that dispatched before any review: unreviewed.
    store(
        root,
        "s-fan",
        [
            record("2026-01-01T00:00:01.000Z", tool="Agent", name="devpro-architect", session="s-fan")
            | {"harness": "opencode", "child_agent_id": "s-leaf"},
            record("2026-01-01T00:00:05.000Z", tool="Agent", name="devpro-prompt-engineer", session="s-fan")
            | {"harness": "opencode", "child_agent_id": "s-leaf-2"},
        ],
        directory=".profiler-opencode",
    )
    # A fan-out whose first dispatch is the review seat: reviewed — the review arrives before the
    # work fans out.
    store(
        root,
        "s-reviewed",
        [
            record("2026-01-01T00:00:21.000Z", tool="Agent", name="devpro-prompt-engineer", session="s-reviewed")
            | {"harness": "opencode", "child_agent_id": "s-leaf-3"},
            record("2026-01-01T00:00:25.000Z", tool="Agent", name="devpro-coder", session="s-reviewed")
            | {"harness": "opencode", "child_agent_id": "s-leaf-4"},
        ],
        directory=".profiler-opencode",
    )
    for leaf, at in (("s-leaf", "01"), ("s-leaf-2", "06"), ("s-leaf-3", "22"), ("s-leaf-4", "26")):
        store(
            root,
            leaf,
            [tool_call(leaf, f"2026-01-01T00:00:{at}.000Z", "ls") | {"harness": "opencode"}],
            directory=".profiler-opencode",
        )
    served = serve(root)
    feed = {entry["id"]: entry for entry in json.loads(served.get("api/traces")[2]) if "id" in entry}
    fan_page = served.get("page/s-fan")[2].decode("utf-8")
    reviewed_page = served.get("page/s-reviewed")[2].decode("utf-8")

    fan = page_data(fan_page)
    reviewed = page_data(reviewed_page)

    # The mark stands beside the dispatch that opened the fan-out, and nowhere on the flat row: the
    # fan-out's own payload carries the verdict the chain row below its dispatch reads, its
    # dispatcher's entry carries the mark the index row draws, and the child's own entry carries none.
    assert fan["unreviewed"] is True
    assert reviewed["unreviewed"] is False
    assert feed["s-root"]["agents"] == 2 and feed["s-root"]["unreviewed"] is True
    # The mark is the dispatcher's row's: the feed carries its child's verdict on the dispatcher's
    # entry, never on the child's own.
    assert "unreviewed" in feed["s-fan"] and feed["s-fan"]["unreviewed"] is False


def test_the_review_seat_is_read_by_its_bare_name(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the fan-out detector comparing a dispatch record's
    `name` against the prefixed spelling while the page renders the name bare — a host reporting the
    bare name leaves the review dispatch unrecognized, and a reviewed fan-out draws the unreviewed
    mark, silently.

    The comparison reads the bare name: `s-bare` dispatches `prompt-engineer`, no prefix on the
    record, before it dispatches `coder`, and nothing marks it — not its own page, not its
    dispatcher's chain row, not the feed. A record naming the seat with the prefix reads the same
    (`s-prefixed`), and a fan-out with no review before its first dispatch is still marked
    (`s-unreviewed`), its dispatcher's chain row carrying the mark after its agents' names."""

    def dispatch(session: str, at: str, name: str, child: str) -> dict:
        return record(at, tool="Agent", name=name, session=session) | {
            "harness": "opencode",
            "child_agent_id": child,
        }

    root = project(tmp_path / "proj", {})
    for root_session, at, child in (
        ("s-root", "00", "s-bare"),
        ("s-root-two", "10", "s-prefixed"),
        ("s-root-three", "30", "s-unreviewed"),
    ):
        store(
            root,
            root_session,
            [dispatch(root_session, f"2026-01-01T00:00:{at}.000Z", "devpro-coder", child)],
            directory=".profiler-opencode",
        )
    for session, first, second in (
        ("s-bare", "prompt-engineer", "coder"),
        ("s-prefixed", "devpro-prompt-engineer", "devpro-coder"),
        ("s-unreviewed", "architect", "prompt-engineer"),
    ):
        store(
            root,
            session,
            [
                dispatch(session, "2026-01-01T00:00:01.000Z", first, "s-leaf-a"),
                dispatch(session, "2026-01-01T00:00:05.000Z", second, "s-leaf-b"),
            ],
            directory=".profiler-opencode",
        )
    for leaf in ("s-leaf-a", "s-leaf-b"):
        store(
            root,
            leaf,
            [tool_call(leaf, "2026-01-01T00:00:02.000Z", "ls") | {"harness": "opencode"}],
            directory=".profiler-opencode",
        )
    served = serve(root)
    feed = {entry["id"]: entry for entry in json.loads(served.get("api/traces")[2]) if "id" in entry}

    # The bare record is the review: the verdict does not flip on the spelling the host reports.
    assert page_data(served.get("page/s-bare")[2].decode("utf-8"))["unreviewed"] is False
    assert page_data(served.get("page/s-prefixed")[2].decode("utf-8"))["unreviewed"] is False
    assert not feed["s-root"]["unreviewed"] and not feed["s-root-two"]["unreviewed"]
    # The one fan-out with no review before its first dispatch is the one marked — its dispatcher's
    # payload carries the verdict its chain row reads, and no reviewed fan-out's carries it.
    assert page_data(served.get("page/s-unreviewed")[2].decode("utf-8"))["unreviewed"] is True
    assert feed["s-root-three"]["unreviewed"] is True


def test_a_rendered_agent_name_drops_the_set_prefix(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a page rendering the record's name as stored —
    `devpro-coder` — in the band that heads a dispatched session, and in the index's child row,
    repeating on every row a provenance the reader reading a devpro session already knows.

    The stored name keeps its prefix — the record and the feed are as recorded — and the page drops
    it at the render: the served band names `coder` and the feed carries the name as stored. The
    index's child-row drop is the engine's reading of the index script's strip, the prefix lane in
    `tests/profiler/test_page_data.py`."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Agent", name="devpro-coder", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-one"}
        ],
        directory=".profiler-opencode",
    )
    served = serve(root)
    page = served.get("page/s-one")[2].decode("utf-8")
    feed = json.loads(served.get("api/traces")[2])

    assert "devpro-coder" not in page
    assert re.search(r'<strong>Dispatched by</strong> <a href="/page/s-parent">s-parent</a> — coder<', page)
    assert {"session": "s-parent", "name": "devpro-coder", "tool": "Agent"} in [
        entry.get("dispatcher") for entry in feed
    ]


def test_a_served_dispatch_line_keeps_a_name_that_is_not_an_agents(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the band's drop running on every dispatched session,
    so a session a Bash call recorded as its child — the recorded head `devpro-check-plan` — heads
    its page `check-plan`, the page misstating the call the store holds.

    The drop is the Agent tool's: the served band renders a Bash dispatcher's name as recorded."""
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    store(
        root,
        "s-parent",
        [
            record("2026-01-01T00:00:00.000Z", tool="Bash", name="devpro-check-plan", session="s-parent")
            | {"harness": "opencode", "child_agent_id": "s-one"}
        ],
        directory=".profiler-opencode",
    )
    served = serve(root)

    page = served.get("page/s-one")[2].decode("utf-8")

    assert re.search(r'<strong>Dispatched by</strong> <a href="/page/s-parent">s-parent</a> — devpro-check-plan<', page)


def test_the_decoration_and_the_pages_script_share_one_scope(tmp_path: Path, serve) -> None:
    """The decoration's script and a session page's own script are both classic scripts in the page's
    one global scope: a name both declare kills the page's script at parse — the page serves, styles,
    and draws nothing, the session content blank while the nav's own script still runs. The two
    compile together, which is the hold a render-side check cannot give: each script compiles alone.

    The one name the deco publishes is the notation the page calls, `globalThis.devproFormat`: the
    page's script reads it from this scope, so the deco's body must run before it — a global assigned
    inside a script that returned early, or one the page script re-declared as a `const`, is a page
    whose tree and header draw nothing.

    A skip without bun is the fixture's own: the compile needs an engine, and the engines a test
    environment carries are the ones the profiler's own fixtures already require."""
    if shutil.which("bun") is None:
        pytest.skip("bun is not installed")
    root = project(tmp_path / "proj", {})
    store(root, "s-one", [tool_call("s-one", "2026-01-01T00:00:00.000Z", "ls")])
    served = serve(root)
    page = served.get("page/s-one")[2].decode("utf-8")
    blocks = re.findall(r"<script>(.*?)</script>", page, re.S)
    deco = (files("devpro.profiler") / "deco.js").read_text(encoding="utf-8")
    assert '<script src="/profiler/deco.js"></script>' in page

    script = tmp_path / "scope.js"
    script.write_text(deco + "\n" + "\n".join(blocks), encoding="utf-8")
    compile_with = subprocess.run(
        ["bun", "-e", f"new Function(require('fs').readFileSync({str(script)!r}, 'utf8'))"],
        capture_output=True,
        text=True,
    )

    assert compile_with.returncode == 0, compile_with.stderr
