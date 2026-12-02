"""The dashboard server's own surface: the board-first root, the state endpoint, the routes it answers
itself, the host guard and the headers every answer carries, and the `dashboard` verb."""

import json
import socket
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

from devpro import __version__
from devpro.dashboard.server import (
    BOARD_PATH,
    CONTENT_SECURITY_POLICY,
    DECO_SCRIPT,
    dashboard_root,
)
from devpro.profiler.address import loopback
from devpro.profiler.pages.presentation import SHARED_CSS

from .conftest import ASSETS, LAYER_LINK, TIMEOUT, Client, project, store, tool_call


def test_the_root_redirects_to_the_board_the_landing_surface(tmp_path: Path, serve) -> None:
    """The root answers `302` to the board's absolute URL — the same `http://127.0.0.1:<port>/board/`
    the verb prints — and following it shows the board: a root that serves the profiler view instead
    inverts the decided board-first landing, and one answering a bare `/board/` leaves the printed
    URL and the accepted one a redirect apart."""
    root = project(tmp_path / "proj", {"ROADMAP.md": "## Next\n\n### Two\n\nMore.\n"})
    client = serve(root)

    status, headers = client.raw("GET", "", host=f"{client.host}:{client.port}")

    assert (status, headers["Location"]) == (302, f"http://127.0.0.1:{client.port}{BOARD_PATH}")
    assert client.get("")[2] == (ASSETS / "index.html").read_text(encoding="utf-8").encode("utf-8")


def test_the_state_endpoint_answers_live_while_the_server_serves(tmp_path: Path, serve) -> None:
    """`/api/state` answers the server's state — `live`, and the version the dashboard runs, the
    hover text the indicator carries — while it serves, so the deco's poll shows the phosphor and
    names the devpro serving it. An endpoint answering without the version is an indicator whose
    hover text is empty: the operator cannot tell what is serving."""
    client = serve(project(tmp_path / "proj", {}))

    status, content_type, body = client.get("api/state")

    assert (status, content_type, json.loads(body)) == (
        200,
        "application/json",
        {"state": "live", "version": __version__},
    )


@pytest.mark.parametrize(
    "method, path, body, answered",
    [
        pytest.param("GET", "api/board", b"", 200, id="payload"),
        pytest.param("GET", "api/state", b"", 200, id="state"),
        pytest.param("GET", "board/", b"", 200, id="board-page"),
        pytest.param("GET", "board/board.js", b"", 200, id="board-script"),
        pytest.param("GET", "", b"", 302, id="root"),
        pytest.param("POST", "api/to-design", b"[]", 400, id="move"),
        pytest.param("POST", "api/stop", b"[]", 200, id="stop"),
    ],
)
@pytest.mark.parametrize(
    "host, accepted",
    [
        pytest.param("127.0.0.1:{port}", True, id="address"),
        pytest.param("localhost:{port}", True, id="localhost"),
        pytest.param("127.0.0.1:{other}", False, id="address-other-port"),
        pytest.param("attacker.example", False, id="other-host"),
    ],
)
def test_only_a_request_naming_the_dashboards_own_host_and_port_is_answered(
    tmp_path: Path, serve, method: str, path: str, body: bytes, answered: int, host: str, accepted: bool
) -> None:
    """Every route of both panels answers a request naming the dashboard's host and port, and 403 one
    naming another host or another port: a panel reached under the name of a page served elsewhere
    is the rebinding the guard refuses."""
    client = serve(project(tmp_path / "proj", {"ROADMAP.md": "## Next\n"}))

    status, _ = client.raw(method, path, body=body, host=host.format(port=client.port, other=client.port + 1))

    assert status == (answered if accepted else 403)


def test_every_page_answer_forbids_sniffing_and_restricts_its_sources(tmp_path: Path, serve) -> None:
    """Every answer a page could be loaded from — the dashboard's pages, the board panel's, the
    served documents and a 404 — carries `nosniff`, and each page answer the same
    Content-Security-Policy; the JSON payload carries `nosniff` alone. The board-first root answers
    `302` and carries both headers too: a browser follows it into a page. A panel that drops the
    policy from its pages, or a redirect that lands on a page without one, loses the guard the panels
    carried."""
    client = serve(project(tmp_path / "proj", {"ROADMAP.md": "## Next\n"}))
    host = f"{client.host}:{client.port}"

    for path in ("board/", "board/board.js", "profiler/", "ROADMAP.md"):
        status, headers = client.raw("GET", path, host=host)
        assert status in (200, 404), path
        assert headers["Content-Security-Policy"] == CONTENT_SECURITY_POLICY, path
        assert headers["X-Content-Type-Options"] == "nosniff", path
    for path in ("nothing.md", "nothing.js"):
        status, headers = client.raw("GET", path, host=host)
        assert status == 404, path
        assert headers["Content-Security-Policy"] == CONTENT_SECURITY_POLICY, path
        assert headers["X-Content-Type-Options"] == "nosniff", path
    status, headers = client.raw("GET", "", host=host)
    assert (status, headers["Location"]) == (302, f"http://127.0.0.1:{client.port}{BOARD_PATH}")
    assert headers["Content-Security-Policy"] == CONTENT_SECURITY_POLICY
    assert headers["X-Content-Type-Options"] == "nosniff"
    _, headers = client.raw("GET", "api/board", host=host)
    assert headers["X-Content-Type-Options"] == "nosniff"
    assert "Content-Security-Policy" not in headers


def test_the_pages_csp_admits_the_pages_own_blocks(tmp_path: Path, serve) -> None:
    """The pages' Content-Security-Policy admits the templates' own inline style and script blocks —
    the pages are first-party and the render escapes every record field at source, so 'unsafe-inline'
    admits what the file flow writes while 'self' keeps everything else same-origin. A policy that
    strips a page's own blocks is the defect that left every profiler page default-styled and its
    drawing script unrun while the bytes were correct."""
    assert "style-src 'self' 'unsafe-inline'" in CONTENT_SECURITY_POLICY
    assert "script-src 'self' 'unsafe-inline'" in CONTENT_SECURITY_POLICY
    assert "frame-ancestors 'none'" in CONTENT_SECURITY_POLICY


def test_the_decoration_script_is_served_as_the_file_its_pages_name(tmp_path: Path, serve) -> None:
    """`/profiler/deco.js` answers the shipped script's bytes as JavaScript: the profiler pages name
    that file for the nav's behavior — the poll that keeps the indicator true and the stop that ends
    the server — and the CSP refuses the script inline. A page naming a file the dashboard serves
    nowhere is a nav whose stop never loads and whose indicator is idle forever."""
    served = serve(project(tmp_path / "proj", {})).get("profiler/deco.js")
    assert served[0] == 200
    assert served[2].decode("utf-8") == DECO_SCRIPT
    assert served[1] == "text/javascript"


def test_the_served_pages_link_a_shared_layer_whose_bytes_are_the_one_homes(tmp_path: Path, serve) -> None:
    """The layer the profiler pages link is the board panel's own file: the bytes `/board/board.css`
    serves are the bytes `SHARED_CSS` holds. A layer that drifts from the one home is a second
    stylesheet under another name — the page the link builds and the page the render writes diverge
    on delivery, the defect no fetch of either page alone can see."""
    served = serve(project(tmp_path / "proj", {}))
    css = served.get("board/board.css")[2].decode("utf-8")
    assert css == SHARED_CSS
    page = served.get("profiler/")[2].decode("utf-8")
    assert LAYER_LINK in page
    assert SHARED_CSS not in page


def test_dashboard_root_is_the_git_root_of_the_directory_it_runs_in(tmp_path: Path, monkeypatch) -> None:
    """`dashboard_root` takes the directory the command runs in up to the git root, as the profiler's
    `serve` took its project: a dashboard started in a project's subdirectory serves that project,
    and one following `CLAUDE_PROJECT_DIR` would serve the project the outermost claude session
    launched in instead."""
    root = project(tmp_path / "proj", {"ROADMAP.md": "## Next\n"})
    subdirectory = root / "PROJECT_DOCS"
    subdirectory.mkdir()
    elsewhere = project(tmp_path / "elsewhere", {})
    monkeypatch.chdir(subdirectory)
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(elsewhere))

    assert dashboard_root() == str(root)


@dataclass
class Served:
    """What one run of the dashboard command printed."""

    url: str
    status: int
    rest: list[str]
    stderr: str


def _serve_the_command(cwd: Path, *arguments: str) -> Served:
    """`python -m devpro dashboard` with arguments, in cwd: its first line, its root fetched without
    following the answer, then stopped."""
    child = subprocess.Popen(
        [sys.executable, "-m", "devpro", "dashboard", "--port", "0", *arguments],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=cwd,
    )
    assert child.stdout is not None and child.stderr is not None
    try:
        url = child.stdout.readline().strip()
        client = Client(url)
        status = client.raw("GET", "", host=f"{client.host}:{client.port}")[0]
        client.post("api/stop", {})
        rest, err = child.communicate(timeout=TIMEOUT)
    finally:
        if child.poll() is None:
            child.kill()
            child.wait()
    return Served(url=url, status=status, rest=rest.splitlines(), stderr=err)


def test_the_command_prints_the_loopback_url_once_and_serves_the_project_it_runs_in(tmp_path: Path) -> None:
    """`devpro dashboard` in a project's subdirectory prints one `127.0.0.1` URL and nothing else, and
    serve that project at it — the root answering its redirect to the board — ending on the board's
    stop: a verb that serves another root, binds elsewhere, or reports on its stream after the URL,
    is not the loopback server the record states."""
    root = project(tmp_path / "proj", {"ROADMAP.md": "## Next\n\n### Two\n\nMore.\n"})
    subdirectory = root / "PROJECT_DOCS"
    subdirectory.mkdir()

    served = _serve_the_command(subdirectory)

    assert loopback(served.url)
    assert served.status == 302
    assert (served.rest, served.stderr) == ([], "")


def test_the_command_serves_the_project_it_names_from_a_directory_outside_it(tmp_path: Path) -> None:
    """`devpro dashboard` naming project A from inside project B serves A's stores and board, not
    B's: a server launched by another process from any working directory must reach the project it
    is told to serve. Launched inside A, a server that ignores the positional would still serve A."""
    a = project(tmp_path / "a", {"ROADMAP.md": "## Next\n"})
    b = project(tmp_path / "b", {"ROADMAP.md": "## Next\n"})
    store(a, "in-a", [tool_call("in-a", "2026-01-01T00:00:00.000Z", "ls")])
    store(b, "in-b", [tool_call("in-b", "2026-01-01T00:00:00.000Z", "ls")])
    child = subprocess.Popen(
        [sys.executable, "-m", "devpro", "dashboard", str(a), "--port", "0"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=b,
    )
    assert child.stdout is not None and child.stderr is not None
    try:
        client = Client(child.stdout.readline().strip())
        feed = json.loads(client.get("api/traces")[2])

        payload = json.loads(client.get("api/board")[2])
        client.post("api/stop", {})
        child.communicate(timeout=TIMEOUT)
    finally:
        if child.poll() is None:
            child.kill()
            child.wait()

    assert [entry["id"] for entry in feed] == ["in-a"]
    assert payload["project"] == "a"


@pytest.mark.parametrize(
    "arguments",
    [
        pytest.param(["--port", "70000"], id="port-above-the-range"),
        pytest.param(["--port", "-1"], id="negative-port"),
        pytest.param(["--port", "eight"], id="not-a-number"),
        pytest.param(["--bogus"], id="unknown-option"),
    ],
)
def test_an_option_the_verb_cannot_take_is_refused_as_the_other_verbs_refuse_one(
    tmp_path: Path, arguments: list[str]
) -> None:
    """A port outside 0-65535, one that is not a number, and an unknown option are refused by the
    parser with exit status 2 and nothing on stdout, binding no port: the dashboard's command line
    is read as the other verbs' are, before anything serves. A port outside the range is refused by
    naming the range, not by the parser's `choices` message, which would list all 65,536 values."""
    done = subprocess.run(
        [sys.executable, "-m", "devpro", "dashboard", *arguments],
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        cwd=tmp_path,
    )

    assert (done.returncode, done.stdout) == (2, "")
    assert "error:" in done.stderr
    assert len(done.stderr) < 500


@pytest.mark.parametrize(
    "arguments, message",
    [
        pytest.param(
            ["/nonexistent-dir-xyz", "--port", "0"], "no such directory: /nonexistent-dir-xyz", id="not-a-directory"
        ),
        pytest.param(["a-file.txt", "--port", "0"], "no such directory: a-file.txt", id="a-file-not-a-directory"),
    ],
)
def test_a_project_directory_that_is_not_a_directory_is_refused(
    tmp_path: Path, arguments: list[str], message: str
) -> None:
    """A named `<project-dir>` that is not a directory, an existing file among them, is refused as the
    usage error the board verb gave, exit status 2 and nothing on stdout: a dashboard that walks up
    from a name that is no directory serves whatever project the directory sits in instead, so a
    mistyped project directory does not serve the wrong one's files."""
    (tmp_path / "a-file.txt").write_text("x\n", encoding="utf-8")
    done = subprocess.run(
        [sys.executable, "-m", "devpro", "dashboard", *arguments],
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        cwd=tmp_path,
    )

    assert (done.returncode, done.stdout) == (2, "")
    assert message in done.stderr


def test_a_port_already_bound_is_refused_before_the_url(tmp_path: Path) -> None:
    """A port another process holds refuses the verb as `error: cannot listen: <reason>` with exit
    status 2 and nothing on stdout: the dashboard's construction is traced back to the user, so a
    second dashboard on a taken `--port` says so instead of raising out of the command."""
    root = project(tmp_path / "proj", {"ROADMAP.md": "## Next\n"})
    with socket.socket() as taken:
        taken.bind(("127.0.0.1", 0))
        taken.listen()
        done = subprocess.run(
            [sys.executable, "-m", "devpro", "dashboard", str(root), "--port", str(taken.getsockname()[1])],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            cwd=tmp_path,
        )

    assert (done.returncode, done.stdout) == (2, "")
    assert done.stderr.startswith("error: cannot listen: ")


def _unreadable(path: Path) -> bool:
    """Whether path, its permissions just removed, now refuses this user a read."""
    try:
        path.read_text(encoding="utf-8")
    except PermissionError:
        return True
    return False


def test_a_board_file_that_cannot_be_read_is_refused_before_the_url(tmp_path: Path) -> None:
    """A file the board reads that cannot be read refuses the verb as `error: cannot read: <file>`
    with exit status 2 and nothing on stdout, and binds no port: the board is read on construction,
    so the refusal lands before the URL and before any request is answered."""
    root = project(tmp_path / "proj", {"ROADMAP.md": "## Next\n\n### Two\n\nMore.\n"})
    roadmap = root / "ROADMAP.md"
    roadmap.chmod(0)
    try:
        if not _unreadable(roadmap):
            pytest.skip("chmod denies this user no read")
        done = subprocess.run(
            [sys.executable, "-m", "devpro", "dashboard", str(root), "--port", "0"],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            cwd=tmp_path,
        )
    finally:
        roadmap.chmod(0o644)

    assert (done.returncode, done.stdout) == (2, "")
    assert done.stderr == f"error: cannot read: {roadmap}\n"
