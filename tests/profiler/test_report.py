"""The claude bridge, `profiler report claude --pid <pid>`, as the hook runs it: one payload on stdin,
the snapshot it posts to the address the project's `.devpro-temp/.dashboard.url` names.

The receiving end is a stand-in recording each body posted to it, so a test reads the snapshot as
posted; the board's own reading of one is the dashboard suite's."""

import argparse
import io
import json
import os
import subprocess
import sys
import threading
from collections.abc import Iterator
from datetime import datetime, timedelta, timezone, tzinfo
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import TextIO

import pytest

import devpro
from devpro.profiler import cli
from devpro.profiler.address import address_file

_PACKAGE_ROOT = Path(devpro.__file__).resolve().parents[1]
_TIMEOUT = 10


class _Recorder(ThreadingHTTPServer):
    """A stand-in for the dashboard: every JSON body posted to it, by path, answered `{}`."""

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Recording)
        self.posted: list[tuple[str, dict]] = []


class _Recording(BaseHTTPRequestHandler):
    server: _Recorder  # type: ignore[assignment]  # stdlib's `BaseServer`; this handler serves only the recorder

    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self.server.posted.append((self.path, json.loads(body)))
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"{}")

    def log_message(self, format: str, *args: object) -> None:
        """Nothing is written per request."""


@pytest.fixture
def project(tmp_path: Path) -> Iterator[tuple[Path, _Recorder]]:
    """A project whose address file names a serving recorder, and the recorder."""
    root = tmp_path / "project"
    (root / ".git").mkdir(parents=True)
    recorder = _Recorder()
    thread = threading.Thread(target=recorder.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
    thread.start()
    address_file(root).parent.mkdir(parents=True)
    address_file(root).write_text(f"http://127.0.0.1:{recorder.server_address[1]}/\n", encoding="utf-8")
    try:
        yield root, recorder
    finally:
        recorder.shutdown()
        thread.join(_TIMEOUT)
        recorder.server_close()


def _report(root: Path, payload: dict, *, pid: str) -> subprocess.CompletedProcess[str]:
    """The bridge run from root on payload, as the hook runs it with `--pid pid`."""
    return subprocess.run(
        [sys.executable, "-m", "devpro", "profiler", "report", "claude", "--pid", pid],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        cwd=root,
        env={**os.environ, "PYTHONPATH": str(_PACKAGE_ROOT), "CLAUDE_PROJECT_DIR": str(root)},
        timeout=_TIMEOUT,
        check=False,
    )


def _payload(root: Path, event: str, tasks: list[dict], **fields: str) -> dict:
    return {"session_id": "s-main", "cwd": str(root), "hook_event_name": event, "background_tasks": tasks, **fields}


def _subagent(agent_id: str) -> dict:
    return {"id": agent_id, "type": "subagent", "status": "running", "description": "[P1] work", "agent_type": "x"}


def test_the_stopping_agent_is_left_out(project: tuple[Path, _Recorder]) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: an agent that stopped stands in its own session's
    report.

    A `SubagentStop` payload whose `background_tasks` lists the stopping agent's own `agent_id`
    beside another running agent: the snapshot posted names the other alone."""
    root, recorder = project
    payload = _payload(root, "SubagentStop", [_subagent("a-stopping"), _subagent("a-running")], agent_id="a-stopping")

    done = _report(root, payload, pid=str(os.getpid()))

    assert done.returncode == 0, done.stderr
    [(path, posted)] = recorder.posted
    assert path == "/api/snapshot"
    assert [agent["id"] for agent in posted["agents"]] == ["a-running"]


def test_background_shells_are_left_out(project: tuple[Path, _Recorder]) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a background shell shows as a dispatch.

    A `Stop` payload whose `background_tasks` holds a `shell` entry beside a `subagent` one: the
    snapshot posted names the subagent alone."""
    root, recorder = project
    shell = {"id": "b-shell", "type": "shell", "status": "running", "description": "[P1] sleep 60"}

    done = _report(root, _payload(root, "Stop", [shell, _subagent("a-running")]), pid=str(os.getpid()))

    assert done.returncode == 0, done.stderr
    [(_, posted)] = recorder.posted
    assert [agent["id"] for agent in posted["agents"]] == ["a-running"]


def test_a_payload_with_no_running_list_posts_nothing(project: tuple[Path, _Recorder]) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a payload with no running list posts an empty set
    over the held one.

    A `Stop` payload with no `background_tasks` key: nothing is posted and the bridge exits 0."""
    root, recorder = project
    payload = _payload(root, "Stop", [])
    del payload["background_tasks"]

    done = _report(root, payload, pid=str(os.getpid()))

    assert done.returncode == 0, done.stderr
    assert recorder.posted == []


def test_a_non_loopback_address_receives_nothing(project: tuple[Path, _Recorder]) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a planted address receives the session's
    descriptions.

    An address file naming a non-loopback URL: nothing is posted to it, stderr names the refusal,
    and the bridge exits 0. The URL names a host that is not loopback on the recorder's port, so a
    post made despite the refusal would reach nothing the test can read; the stderr line is the
    refusal's evidence."""
    root, recorder = project
    planted = f"http://example.invalid:{recorder.server_address[1]}/"
    address_file(root).write_text(planted + "\n", encoding="utf-8")

    done = _report(root, _payload(root, "Stop", [_subagent("a-running")]), pid=str(os.getpid()))

    assert done.returncode == 0, done.stderr
    assert "not a dashboard's loopback URL" in done.stderr
    assert recorder.posted == []


@pytest.mark.parametrize("pid", ["", "not-a-pid", "-4", "0"])
def test_a_bad_pid_reports_nothing(project: tuple[Path, _Recorder], pid: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a snapshot carrying no live process to sweep it by
    stands until the dashboard restarts.

    A `--pid` that is not a pid: nothing is posted, stderr names the reason, nothing reaches stdout,
    and the bridge exits 0."""
    root, recorder = project

    done = _report(root, _payload(root, "Stop", [_subagent("a-running")]), pid=pid)

    assert (done.returncode, done.stdout) == (0, "")
    assert "--pid" in done.stderr
    assert recorder.posted == []


def test_the_stamp_is_taken_before_the_payload_is_read(monkeypatch: pytest.MonkeyPatch) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the stamp is taken after the import and the payload
    read, so a slow read reorders two turn ends' reports.

    `cli.run`'s `report` branch with a fake clock the stubbed payload read advances: the `taken_at`
    handed to `report` is the moment before the read returned."""
    clock = [datetime(2026, 1, 1, tzinfo=timezone.utc)]

    class _Clock(datetime):
        @classmethod
        def now(cls, tz: tzinfo | None = None) -> "_Clock":
            return cls.fromtimestamp(clock[0].timestamp(), tz)

    def slow_read() -> str:
        clock[0] += timedelta(seconds=5)
        return "{}"

    handed: list[str] = []

    def recorder(argv: list[str], text: str, *, stderr: TextIO, taken_at: str) -> None:
        handed.append(taken_at)

    monkeypatch.setattr("datetime.datetime", _Clock)
    monkeypatch.setattr("devpro.profiler.cli.read_stdin", slow_read)
    monkeypatch.setattr("devpro.profiler.cli.silent_stdout", lambda: None)
    monkeypatch.setattr("devpro.profiler.report.report", recorder)
    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(io.BytesIO()))

    status = cli.run(argparse.Namespace(arguments=["report", "claude", "--pid", "1"]))

    assert status == 0
    assert handed == ["2026-01-01T00:00:00+00:00"]
