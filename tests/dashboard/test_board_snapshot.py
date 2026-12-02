"""The agents column as the board panel holds it: the sessions' snapshots posted to `/api/snapshot`,
the column and the package dots read from them, the hold's refusals and its sweep, and the takeover
that keeps the dashboard's address one the bridges can find."""

import io
import json
import os
import subprocess
import sys
import threading
from pathlib import Path

import pytest

import devpro
from devpro.dashboard.server import DashboardServer
from devpro.kanban import server as server_module
from devpro.profiler.address import address_file

from .conftest import TIMEOUT, Client, project, snapshot

_PACKAGE_ROOT = Path(devpro.__file__).resolve().parents[1]
_PLAN = (
    "# Plan\n\nRelease: 9.9.9\n\n## Status\n\n| Package | Rating | State |\n|---|---|---|\n"
    "| P1 | expert | in progress |\n| P2 | expert | dispatchable |\n"
)


@pytest.fixture(autouse=True)
def _short_poll(monkeypatch: pytest.MonkeyPatch) -> None:
    """The panel's poll interval, shortened: the sweep runs on the poll, and no test here has the
    interval as its subject."""
    monkeypatch.setattr(server_module, "POLL_SECONDS", 0.02)


def _board(client: Client, since: int | None = None) -> dict:
    status, _, body = client.get("api/board" if since is None else f"api/board?since={since}")
    assert status == 200
    return json.loads(body)


def test_a_claude_payload_reaches_the_column(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: no harness report reaches the agents column.

    A claude `SubagentStop` payload in the shape claude 2.1.330 sends — the stopping agent itself
    listed beside the dispatch it launched, a background shell beside both — run through
    `profiler report claude --pid <a live pid>` from the project, against a served dashboard: the
    column carries one card, the launched dispatch's id, its agent without the namespace and the
    bracketed target, and the target package's card carries its dot."""
    root = project(tmp_path / "proj", {"ACTIVE_PLAN.md": _PLAN})
    client = serve(root)
    payload = {
        "session_id": "s-main",
        "cwd": str(root),
        "hook_event_name": "SubagentStop",
        "agent_id": "a061a9c9216a0fecb",
        "background_tasks": [
            {
                "id": "a061a9c9216a0fecb",
                "type": "subagent",
                "status": "running",
                "description": "[P1] Nested background dispatch probe",
                "agent_type": "general-purpose",
            },
            {
                "id": "a46d122e02af7887b",
                "type": "subagent",
                "status": "running",
                "description": "[P1] fix the parser",
                "agent_type": "devpro:python-coder",
            },
            {"id": "b1", "type": "shell", "status": "running", "description": "[P1] sleep 60"},
        ],
    }
    version = _board(client)["version"]

    done = subprocess.run(
        [sys.executable, "-m", "devpro", "profiler", "report", "claude", "--pid", str(os.getpid())],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        cwd=root,
        env={**os.environ, "PYTHONPATH": str(_PACKAGE_ROOT), "CLAUDE_PROJECT_DIR": str(root)},
        timeout=TIMEOUT,
        check=False,
    )
    board = _board(client, since=version)

    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")
    assert [(a["id"], a["name"], a["plan_target"], a["session"], a["hue"]) for a in board["agents"]] == [
        ("a46d122e02af7887b", "python-coder", "P1", "s-main", 1)
    ]
    assert [pkg["dispatch_colors"] for pkg in board["board"]["packages"]] == [[{"hue": 1, "name": "python-coder"}], []]


def test_a_stale_report_does_not_restore_an_old_set(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: async hook reports arriving out of order restore a
    stale running set.

    A session's snapshot taken at :09 is held; one of the same session taken at :05 arrives after
    it, is answered, and is dropped: the column still shows the :09 set."""
    root = project(tmp_path / "proj", {})
    client = serve(root)

    newer = client.post("api/snapshot", snapshot(root, [{"id": "a-new"}], taken_at="2026-01-01T00:00:09+00:00"))
    older = client.post("api/snapshot", snapshot(root, [{"id": "a-old"}], taken_at="2026-01-01T00:00:05+00:00"))

    assert (newer[0], older[0]) == (200, 200)
    assert [a["id"] for a in _board(client)["agents"]] == ["a-new"]


def test_a_card_carries_its_session_once(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the card carries the session id twice, under `page`
    as well, and the board links that copy unencoded."""
    root = project(tmp_path / "proj", {})
    client = serve(root)

    client.post("api/snapshot", snapshot(root, [{"id": "a1"}], taken_at="2026-01-01T00:00:05+00:00"))

    assert ["page" in a for a in _board(client)["agents"]] == [False]


def test_an_unchanged_snapshot_reposted_leaves_the_version(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: every turn end wakes every open page.

    A session's snapshot is held; the same agents, taken later, are posted again: the payload's
    `version` is the one the first snapshot left."""
    root = project(tmp_path / "proj", {})
    client = serve(root)
    client.post("api/snapshot", snapshot(root, [{"id": "a-one"}], taken_at="2026-01-01T00:00:05+00:00"))
    version = _board(client)["version"]

    status, _ = client.post("api/snapshot", snapshot(root, [{"id": "a-one"}], taken_at="2026-01-01T00:00:09+00:00"))

    assert status == 200
    assert _board(client)["version"] == version


def test_a_dead_session_drops_out(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a dead session's dispatches stand forever.

    A snapshot whose `source.pid` names a process that has exited and been reaped is held, and the
    next pass of the panel's poll drops it: the column is empty."""
    root = project(tmp_path / "proj", {})
    client = serve(root)
    ended = subprocess.Popen([sys.executable, "-c", ""])
    ended.wait(TIMEOUT)

    status, _ = client.post("api/snapshot", snapshot(root, [{"id": "a-orphan"}], pid=ended.pid))
    held = _board(client)
    swept = held if not held["agents"] else _board(client, since=held["version"])

    assert status == 200
    assert swept["agents"] == []


def test_a_foreign_project_is_refused(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: another project's sessions fill this board.

    A snapshot whose `project` is another directory is answered `409`, and the column keeps the
    snapshot already held, and only it."""
    root = project(tmp_path / "proj", {})
    other = project(tmp_path / "other", {})
    client = serve(root)
    client.post("api/snapshot", snapshot(root, [{"id": "a-here"}], session="s-here"))

    status, answer = client.post("api/snapshot", snapshot(other, [{"id": "a-there"}], session="s-there"))

    assert status == 409 and "error" in answer
    assert [a["id"] for a in _board(client)["agents"]] == ["a-here"]


def _without(body: dict, key: str) -> dict:
    return {k: v for k, v in body.items() if k != key}


@pytest.mark.parametrize(
    "malform, field",
    [
        pytest.param(lambda body: _without(body, "project"), "project", id="no-project"),
        pytest.param(lambda body: {**body, "source": "claude"}, "source", id="source-not-an-object"),
        pytest.param(
            lambda body: {**body, "source": {**body["source"], "pid": 0}}, "source.pid", id="pid-not-positive"
        ),
        pytest.param(lambda body: {**body, "taken_at": "2026-01-01T00:00:05"}, "taken_at", id="taken-at-no-offset"),
        pytest.param(lambda body: {**body, "agents": ["a-one"]}, "agents", id="agent-not-an-object"),
    ],
)
def test_a_malformed_snapshot_is_refused(tmp_path: Path, serve, malform, field: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed snapshot reaches the hold.

    A snapshot missing its `project`, or with a non-object `source`, a non-positive `source.pid`, a
    `taken_at` carrying no offset, or a non-object `agents` entry is answered `400` naming the
    field, and the column holds nothing of it."""
    root = project(tmp_path / "proj", {})
    client = serve(root)

    status, answer = client.post("api/snapshot", malform(snapshot(root, [{"id": "a-one"}])))

    assert status == 400 and field in answer["error"]
    assert _board(client)["agents"] == []


def test_the_takeover(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: two dashboards each take reports half the time, or a
    stale address receives them.

    A first dashboard serves the project and writes its URL to `.devpro-temp/.dashboard.url`. A
    second one started on the same project asks it to stop, binds the port it held once that comes
    free, and writes the file anew, naming itself; the first has stopped serving. On the second's
    exit the file is removed."""
    root = project(tmp_path / "proj", {})
    first = DashboardServer(root, stderr=io.StringIO())
    first.start()

    def serve_until_stopped() -> None:
        first.serve_forever(poll_interval=0.05)
        first.server_close()

    first_thread = threading.Thread(target=serve_until_stopped, daemon=True)
    first_thread.start()
    published = address_file(root).read_text(encoding="utf-8").strip()

    second = DashboardServer(root, stderr=io.StringIO())
    try:
        first_thread.join(TIMEOUT)
        second.start()
        named = address_file(root).read_text(encoding="utf-8").strip()
    finally:
        second.server_close()

    assert published == first.url
    assert not first_thread.is_alive()
    assert second.port == first.port
    assert named == second.url
    assert not address_file(root).exists()
