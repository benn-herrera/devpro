"""The a0lite plugin entry, run under the pinned real a0lite in a scratch project the devpro install
wrote. The one stand-in is the model provider: a chat-completions server on `127.0.0.1` that streams
each test's scripted replies and records every request body."""

import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import threading
import time
import urllib.request
from collections.abc import Callable, Iterator
from contextlib import contextmanager, suppress
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, NamedTuple, TypeVar
from urllib.parse import quote, urljoin

import pytest

from devpro import log
from devpro.profiler.address import address_file
from tests.conftest import STATUS_PLAN, carrier_and_body, cli_status, frontmatter_fields
from tests.logcheck import Logged, reconcile

A0LITE = Path(sys.executable).parent / "a0lite"
PLUGIN = Path(".a0lite/plugins/devpro/devpro")
STORE = Path(".devpro-temp/.profiler-a0lite")
# A0 Lite 0.20.1 hands a silent foreground command back after 60s, so the bound must exceed that for a
# held child to outlast the call. It only bounds waits — the `Held` replies and subprocesses too — and
# adds no delay to a passing test.
RUN_TIMEOUT = 120

ToolCall = tuple[str, dict[str, Any]]
Reply = str | ToolCall | list[ToolCall]
T = TypeVar("T")


@dataclass
class Held:
    """A reply the stub sends only once `release` is set, or once `RUN_TIMEOUT` has passed."""

    reply: Reply
    release: threading.Event = field(default_factory=threading.Event)


@dataclass
class Provider:
    """What the stub answers, in order, and every request body it was sent. With `prompt` set, a
    parent's, a request whose first user message is it is answered from `script` and recorded in
    `requests`, and any other, a dispatched child's, from `child_script` and recorded in
    `child_requests`; with none set, every request is the first kind. A reply is text, one tool call
    `(name, arguments)`, or a list of tool calls sent in one message; any of them `Held`."""

    url: str
    prompt: str | None = None
    script: list[Reply | Held] = field(default_factory=list)
    child_script: list[Reply | Held] = field(default_factory=list)
    requests: list[dict[str, Any]] = field(default_factory=list)
    child_requests: list[dict[str, Any]] = field(default_factory=list)


def _chunks(reply: Reply) -> list[dict[str, Any]]:
    """The streamed events of one reply, as a chat-completions provider sends them."""
    if isinstance(reply, str):
        delta: dict[str, Any] = {"role": "assistant", "content": reply}
        finish = "stop"
    else:
        calls = [
            {
                "index": index,
                "id": f"call_{index + 1}",
                "type": "function",
                "function": {"name": name, "arguments": json.dumps(arguments)},
            }
            for index, (name, arguments) in enumerate([reply] if isinstance(reply, tuple) else reply)
        ]
        delta, finish = {"role": "assistant", "tool_calls": calls}, "tool_calls"
    usage = {"prompt_tokens": 10, "completion_tokens": 1, "total_tokens": 11}
    return [
        {"choices": [{"index": 0, "delta": delta}]},
        {"choices": [{"index": 0, "delta": {}, "finish_reason": finish}], "usage": usage},
    ]


def _handler(provider: Provider) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            users = [message for message in body["messages"] if message["role"] == "user"]
            parent = provider.prompt is None or bool(users) and _text(users[0]) == provider.prompt
            (provider.requests if parent else provider.child_requests).append(body)
            script = provider.script if parent else provider.child_script
            if not script:
                # 400 rather than 5xx: a0lite retries an unavailable provider without end.
                self.send_error(400, "the stub's script is spent")
                return
            reply = script.pop(0)
            if isinstance(reply, Held):
                reply.release.wait(RUN_TIMEOUT)
                reply = reply.reply
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            for event in _chunks(reply):
                self.wfile.write(f"data: {json.dumps(event)}\n\n".encode())
            self.wfile.write(b"data: [DONE]\n\n")

        def log_message(self, format: str, *args: Any) -> None:
            return

    return Handler


def _stub_settings(url: str) -> dict[str, Any]:
    """The settings naming the stub's model and its provider entry."""
    return {"provider": "stub", "model": "m", "providers": {"stub": {"url": url, "key": ""}}}


class A0lite(NamedTuple):
    """The installed project, the environment every a0lite run takes, and the stub provider."""

    project: Path
    env: dict[str, str]
    provider: Provider

    def config(self, **settings: Any) -> dict[str, Any]:
        """A `--config` object naming the stub's model and provider entry, with `settings` over it."""
        return {**_stub_settings(self.provider.url), **settings}

    def run(self, settings: dict[str, Any], text: str) -> subprocess.CompletedProcess[str]:
        """One `message --wait` run in the project, under `settings` as its `--config`."""
        argv = [str(A0LITE), f"--config={json.dumps(settings)}", "message", "--wait", text]
        return subprocess.run(
            argv,
            cwd=self.project,
            env=self.env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=RUN_TIMEOUT,
        )


@pytest.fixture(scope="module")
def a0lite(tmp_path_factory: pytest.TempPathFactory) -> Iterator[A0lite]:
    """A project the devpro install wrote for a0lite, trusted, and a stub provider listening, whose model
    `m` is the saved settings of the scratch `A0LITE_HOME`. Every a0lite run takes scratch `HOME` and
    `A0LITE_HOME` directories and no `A0LITE_SESSION`: a0lite's isolated form."""
    base = tmp_path_factory.mktemp("a0lite")
    project, home, a0lite_home = base / "project", base / "home", base / "a0lite-home"
    project.mkdir()
    home.mkdir()
    log_path = base / "devpro.log"
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("HOME", str(home))
        patch.setenv(log.LOG_PATH_VARIABLE, str(log_path))
        status = cli_status(["install", str(project), "--harness=a0lite"])
    if status != 0:
        pytest.fail(f"the a0lite install exited {status}", pytrace=False)
    unconsumed, unmet = reconcile(Logged(log_path).records(), [])
    if unconsumed or unmet:
        pytest.fail(f"the a0lite install logged {unconsumed}", pytrace=False)
    # The scratch directory sits inside this repository: the project is made its own root, so the
    # capture's store, the dispatch note and the dashboard all resolve to it.
    (project / ".git").mkdir()
    env = {key: value for key, value in os.environ.items() if key != "A0LITE_SESSION"}
    env |= {"HOME": str(home), "A0LITE_HOME": str(a0lite_home)}
    provider = Provider(url="")
    server = ThreadingHTTPServer(("127.0.0.1", 0), _handler(provider))
    provider.url = f"http://127.0.0.1:{server.server_address[1]}/v1"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        saved = a0lite_home / "config" / ".a0lite" / "config.json"
        saved.parent.mkdir(parents=True)
        saved.write_text(json.dumps(_stub_settings(provider.url)), encoding="utf-8")
        trusted = subprocess.run(
            [str(A0LITE), "trust"],
            cwd=project,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=RUN_TIMEOUT,
        )
        if trusted.returncode != 0:
            pytest.fail(f"a0lite trust exited {trusted.returncode}: {trusted.stderr}", pytrace=False)
        yield A0lite(project, env, provider)
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


@pytest.fixture
def provider(a0lite: A0lite) -> Provider:
    """The stub, its scripts and its records emptied for the test."""
    for held in [*a0lite.provider.script, *a0lite.provider.child_script]:
        if isinstance(held, Held):
            held.release.set()
    a0lite.provider.prompt = None
    a0lite.provider.script.clear()
    a0lite.provider.child_script.clear()
    a0lite.provider.requests.clear()
    a0lite.provider.child_requests.clear()
    return a0lite.provider


@pytest.fixture
def status_plan(a0lite: A0lite) -> Path:
    """The project's `ACTIVE_PLAN.md`, written afresh as `STATUS_PLAN`."""
    plan = a0lite.project / "ACTIVE_PLAN.md"
    plan.write_text(STATUS_PLAN, encoding="utf-8")
    return plan


@pytest.fixture(scope="module")
def dashboard(a0lite: A0lite) -> Iterator[str]:
    """The real dashboard serving the project, started by the installed wrapper, until the module's end;
    its URL, read from the address file."""
    address = address_file(a0lite.project)
    wrapper = a0lite.project / PLUGIN / "tools" / "devpro.sh"
    with (
        (a0lite.project.parent / "dashboard.log").open("w", encoding="utf-8") as errors,
        subprocess.Popen(
            [str(wrapper), "dashboard"],
            cwd=a0lite.project,
            env=a0lite.env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=errors,
        ) as server,
    ):
        try:
            yield _until(lambda: address.is_file() and address.read_text(encoding="utf-8").strip(), "the address file")
        finally:
            server.terminate()
            server.wait(timeout=RUN_TIMEOUT)


def _until(condition: Callable[[], T], what: str) -> T:
    """condition's first true value, asked every tenth of a second; the test fails after `RUN_TIMEOUT`."""
    deadline = time.monotonic() + RUN_TIMEOUT
    while time.monotonic() < deadline:
        if found := condition():
            return found
        time.sleep(0.1)
    pytest.fail(f"no {what} within {RUN_TIMEOUT}s", pytrace=False)


@contextmanager
def _parent(a0lite: A0lite, prompt: str) -> Iterator[subprocess.Popen[str]]:
    """A parent, `a0lite message --wait <prompt>`, running concurrently in a session of its own. On the
    way out every held reply of the scripts is released, the parent is waited for, and its process
    group is killed."""
    held = [reply for reply in [*a0lite.provider.script, *a0lite.provider.child_script] if isinstance(reply, Held)]
    a0lite.provider.prompt = prompt
    with subprocess.Popen(
        [str(A0LITE), "message", "--wait", prompt],
        cwd=a0lite.project,
        env=a0lite.env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    ) as parent:
        try:
            yield parent
        finally:
            for reply in held:
                reply.release.set()
            with suppress(subprocess.TimeoutExpired):
                parent.wait(timeout=RUN_TIMEOUT)
            with suppress(ProcessLookupError):
                os.killpg(parent.pid, signal.SIGKILL)


def _text(message: dict[str, Any]) -> str:
    content = message.get("content") or ""
    return content if isinstance(content, str) else "".join(part.get("text", "") for part in content)


def _tool_texts(request: dict[str, Any]) -> list[str]:
    """The texts of a request's tool messages, in order."""
    return [_text(message) for message in request["messages"] if message["role"] == "tool"]


def _get(url: str) -> Any:
    with urllib.request.urlopen(url, timeout=5) as response:
        return json.loads(response.read())


def _agents(dashboard: str) -> list[dict[str, Any]]:
    """The board's agents column."""
    return _get(urljoin(dashboard, "board/api/board"))["agents"]


def _stores(project: Path) -> set[Path]:
    return set((project / STORE).glob("*.jsonl"))


def _records(files: set[Path]) -> list[dict[str, Any]]:
    return [json.loads(line) for file in sorted(files) for line in file.read_text(encoding="utf-8").splitlines()]


def _dispatch_records(files: set[Path]) -> list[dict[str, Any]]:
    """The dispatch launch and end records the files hold."""
    return [
        record for record in _records(files) if record.get("tool") == "Agent" or record.get("event") == "SubagentStop"
    ]


def _dispatch_cell(plan: Path, package: str) -> str:
    """The `Dispatch` cell of package's row in the status table."""
    for line in plan.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 6 and cells[1] == package:
            return cells[4]
    raise AssertionError(f"no row for {package}")


def _architect(a0lite: A0lite) -> tuple[str, str]:
    """The architect's agent reference and its body."""
    text = (a0lite.project / PLUGIN / "agents" / "architect.md").read_text(encoding="utf-8")
    return frontmatter_fields(text)["name"], carrier_and_body(text)[1]


def _session_number(text: str) -> int:
    found = re.search(r"terminal session (\d+)", text)
    assert found, text
    return int(found.group(1))


def test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded(
    a0lite: A0lite, provider: Provider, dashboard: str, status_plan: Path
) -> None:
    agent, body = _architect(a0lite)
    brief = "devpro-dispatch: P1\n\nRead $(touch pwned) and `touch pwned` as text, and say it's done."
    child, parent_done = Held("the child's answer"), Held("parent done")
    provider.script += [
        ("terminal", {"command": "sleep 0.2"}),
        ("dispatch", {"agent": agent, "model": "stub/m2", "brief": brief, "background": False}),
        parent_done,
    ]
    provider.child_script.append(child)

    began = time.monotonic()
    with _parent(a0lite, "dispatch the architect") as parent:
        [card] = _until(lambda: len(agents := _agents(dashboard)) == 1 and agents, "card in agents")
        with urllib.request.urlopen(urljoin(dashboard, f"page/{quote(card['session'])}"), timeout=5) as page:
            page_status = page.status
        child.release.set()
        _until(lambda: _agents(dashboard) == [], "empty agents column")
        assert parent.poll() is None
        parent_done.release.set()
        out, err = parent.communicate(timeout=RUN_TIMEOUT)
    wall_ms = (time.monotonic() - began) * 1000

    assert (card["name"], card["model"], card["plan_target"]) == ("architect", "stub/m2", "P1")
    assert page_status == 200
    [request] = provider.child_requests
    assert f"<devpro-agent>\n{body}\n</devpro-agent>" in _text(request["messages"][0])
    users = [message for message in request["messages"] if message["role"] == "user"]
    assert _text(users[-1]) == brief
    assert request["model"] == "m2"
    first = provider.requests[0]
    assert "<devpro-agent>" not in _text(first["messages"][0])
    [tool_name] = {tool["function"]["name"] for tool in first["tools"]} - {"terminal"}
    [dispatch_tool] = [tool for tool in first["tools"] if tool["function"]["name"] == "dispatch"]
    description = dispatch_tool["function"]["description"]
    assert "defaults to true" in description
    assert "`background: false` selects a foreground dispatch" in description
    skill = (a0lite.project / PLUGIN / "skills" / "development" / "SKILL.md").read_text(encoding="utf-8")
    dispatch_section = re.search(r"^## Dispatch\n(.*?)(?=^## |\Z)", skill, re.DOTALL | re.MULTILINE)
    assert dispatch_section
    assert f"`{tool_name}`" in dispatch_section.group(1)
    answer = _tool_texts(provider.requests[2])[-1]
    assert "the child's answer" in answer
    assert _session_number(answer) != 0
    assert parent.returncode == 0, err
    assert "parent done" in out
    assert not (a0lite.project / "pwned").exists()
    records = _records({a0lite.project / STORE / f"{card['session']}.jsonl"})
    launches = [record["child_agent_id"] for record in records if record.get("tool") == "Agent"]
    ends = [record["agent_id"] for record in records if record.get("event") == "SubagentStop"]
    assert launches == ends == [card["id"]]
    entries = {entry.get("id"): entry for entry in _get(urljoin(dashboard, "api/traces"))}
    parent_entry = entries[card["session"]]
    assert (parent_entry["harness"], parent_entry["agents"], parent_entry["models"]) == ("a0lite", 1, ["stub/m"])
    assert entries.get(card["id"], {}).get("dispatcher", {}).get("session") == card["session"]
    assert entries[card["id"]]["models"] == ["stub/m2"]
    assert records[0].get("event") == "SessionStart"
    assert records[0].get("directives") is not None
    terminals = [record for record in records if record.get("tool") == "terminal"]
    assert [(record["name"], record["ok"]) for record in terminals] == [("sleep 0.2", True)]
    duration = terminals[0]["duration_ms"]
    assert isinstance(duration, int)
    assert 200 <= duration <= wall_ms
    assert [record for record in records if record.get("tool") == "dispatch"] == []
    assert _dispatch_cell(status_plan, "P1") == ""


def test_a_dispatch_defaults_to_background_and_notes_its_package(
    a0lite: A0lite, provider: Provider, dashboard: str, status_plan: Path
) -> None:
    agent, _ = _architect(a0lite)
    child, parent_done = Held("the child's answer"), Held("parent done")
    provider.script += [
        ("dispatch", {"agent": agent, "brief": "devpro-dispatch: P2\n\nAnswer and stop."}),
        parent_done,
        "seen",
    ]
    provider.child_script.append(child)
    before = _stores(a0lite.project)

    with _parent(a0lite, "dispatch in the background") as parent:
        _until(lambda: len(provider.requests) >= 2, "second parent request")
        child.release.set()
        ends = _until(
            lambda: [r for r in _records(_stores(a0lite.project) - before) if r.get("event") == "SubagentStop"],
            "end record",
        )
        assert parent.poll() is None
        parent_done.release.set()
        out, err = parent.communicate(timeout=RUN_TIMEOUT)

    assert parent.returncode == 0, err
    assert "the child's answer" in "\n".join(_text(message) for message in provider.requests[2]["messages"])
    [launch] = [r for r in _records(_stores(a0lite.project) - before) if r.get("tool") == "Agent"]
    assert [end["agent_id"] for end in ends] == [launch["child_agent_id"]]
    assert _dispatch_cell(status_plan, "P2") == launch["child_agent_id"]
    assert not [line for line in err.splitlines() if line.startswith("devpro: ")]


def test_a_dispatch_out_of_form_is_refused_naming_why(a0lite: A0lite, provider: Provider, status_plan: Path) -> None:
    agent, _ = _architect(a0lite)
    provider.script += [
        ("dispatch", {"agent": agent, "brief": "no header here\n\nThe body."}),
        ("dispatch", {"agent": "devpro-nobody", "model": "m", "brief": "devpro-dispatch: P9\n\nThe body."}),
        "after the refusal",
    ]
    provider.child_script.append("never asked")
    before = _stores(a0lite.project)

    with _parent(a0lite, "dispatch out of form") as parent:
        out, err = parent.communicate(timeout=RUN_TIMEOUT)

    assert parent.returncode == 0, err
    assert _tool_texts(provider.requests[1])[-1] == (
        "dispatch refused: the brief's first non-blank line is `no header here`, not the header line"
        " `devpro-dispatch: <target>`"
    )
    second = _tool_texts(provider.requests[2])[-1]
    assert "devpro-nobody" in second
    assert "`m`" in second
    for named in ("P9", "design", "plan", "no-doc-or-ticket", "P1", "P2", "devpro-dispatch: <target>"):
        assert named in second
    assert "refused: refused:" not in second
    assert provider.child_requests == []
    assert _dispatch_records(_stores(a0lite.project) - before) == []


def test_a_dispatch_with_an_unknown_target_is_refused_before_launch(
    a0lite: A0lite, provider: Provider, status_plan: Path
) -> None:
    agent, _ = _architect(a0lite)
    brief = "devpro-dispatch: P9\n\nAnswer and stop."
    provider.script += [("dispatch", {"agent": agent, "brief": brief}), "after the refusal"]
    before = _stores(a0lite.project)

    with _parent(a0lite, "dispatch an unknown target") as parent:
        _, err = parent.communicate(timeout=RUN_TIMEOUT)

    assert parent.returncode == 0, err
    refusal = _tool_texts(provider.requests[1])[-1]
    assert refusal == (
        "dispatch refused: no row of the plan's status table names the target P9. A dispatched agent's own"
        " dispatches take the target its own brief's header line names. accepted form:"
        " `devpro-dispatch: <target>` as the brief's first non-blank line, `<target>` one of design, plan,"
        " no-doc-or-ticket, P1, P2."
    )
    assert provider.child_requests == []
    assert _dispatch_records(_stores(a0lite.project) - before) == []


def test_a_dispatch_with_a_whole_document_target_needs_no_plan(a0lite: A0lite, provider: Provider) -> None:
    agent, _ = _architect(a0lite)
    brief = "devpro-dispatch: design\n\nAnswer and stop."
    provider.script += [("dispatch", {"agent": agent, "brief": brief, "background": False}), "parent done"]
    provider.child_script.append("the child's answer")
    plan = a0lite.project / "ACTIVE_PLAN.md"
    saved = plan.read_text(encoding="utf-8") if plan.exists() else None
    plan.unlink(missing_ok=True)
    try:
        with _parent(a0lite, "dispatch without a plan") as parent:
            _, err = parent.communicate(timeout=RUN_TIMEOUT)

        assert parent.returncode == 0, err
        [request] = provider.child_requests
        users = [message for message in request["messages"] if message["role"] == "user"]
        assert _text(users[-1]) == brief
        assert "the child's answer" in _tool_texts(provider.requests[1])[-1]
    finally:
        if saved is None:
            plan.unlink(missing_ok=True)
        else:
            plan.write_text(saved, encoding="utf-8")


@pytest.mark.parametrize(
    "case",
    ["cannot-start", "empty-stderr", pytest.param("timeout", marks=pytest.mark.slow)],
)
def test_a_dispatch_gate_failures_are_refused_before_launch(
    a0lite: A0lite, provider: Provider, status_plan: Path, case: str
) -> None:
    agent, _ = _architect(a0lite)
    wrapper = a0lite.project / PLUGIN / "tools" / "devpro.sh"
    aside = wrapper.with_name("devpro.sh.aside")
    original = wrapper.read_text(encoding="utf-8")
    mode = wrapper.stat().st_mode
    provider.script += [
        ("dispatch", {"agent": agent, "brief": "devpro-dispatch: P1\n\nAnswer and stop."}),
        "after the gate failure",
    ]
    provider.child_script.append("the sentinel child answer")
    before = _stores(a0lite.project)
    try:
        if case == "cannot-start":
            aside.unlink(missing_ok=True)
            wrapper.rename(aside)
        elif case == "empty-stderr":
            wrapper.write_text("#!/usr/bin/env bash\nexit 7\n", encoding="utf-8")
            wrapper.chmod(0o755)
        else:
            wrapper.write_text("#!/usr/bin/env bash\nexec sleep 60\n", encoding="utf-8")
            wrapper.chmod(0o755)
        with _parent(a0lite, f"dispatch with a {case} gate") as parent:
            _, err = parent.communicate(timeout=RUN_TIMEOUT)

        assert parent.returncode == 0, err
        refusal = _tool_texts(provider.requests[1])[-1]
        assert "gate failure" in refusal
        cause = {
            "cannot-start": "the wrapper did not start",
            "empty-stderr": "the gate returned no refusal text",
            "timeout": "the gate ran past its bound",
        }[case]
        assert cause in refusal
        assert "accepted form: `devpro-dispatch: <target>`" in refusal
        if case == "empty-stderr":
            assert refusal == (
                "dispatch refused: dispatch gate failure: the gate returned no refusal text (exit status 7);"
                " accepted form: `devpro-dispatch: <target>`"
            )
            assert "devpro: the session's start was not recorded:" in err and "exited 7" in err
        elif case == "timeout":
            assert refusal == (
                "dispatch refused: dispatch gate failure: the gate ran past its bound of 10s and was killed;"
                " accepted form: `devpro-dispatch: <target>`"
            )
        else:
            assert refusal.startswith("dispatch refused: dispatch gate failure: the wrapper did not start:")
            assert refusal.endswith("accepted form: `devpro-dispatch: <target>`")
            assert "the session's start was not recorded" in err
        assert provider.child_requests == []
        assert _dispatch_records(_stores(a0lite.project) - before) == []
    finally:
        if case == "cannot-start":
            if aside.exists():
                aside.rename(wrapper)
        else:
            wrapper.write_text(original, encoding="utf-8")
            wrapper.chmod(mode)


def test_a_dispatch_with_a_nul_target_is_refused_before_launch(
    a0lite: A0lite, provider: Provider, status_plan: Path
) -> None:
    agent, _ = _architect(a0lite)
    brief = "devpro-dispatch: P1\x00junk\n\nAnswer and stop."
    provider.script += [("dispatch", {"agent": agent, "brief": brief}), "after the refusal"]
    provider.child_script.append("the sentinel child answer")
    before = _stores(a0lite.project)

    with _parent(a0lite, "dispatch a NUL-bearing target") as parent:
        _, err = parent.communicate(timeout=RUN_TIMEOUT)

    assert parent.returncode == 0, err
    refusal = _tool_texts(provider.requests[1])[-1]
    for named in ("dispatch gate failure", "embedded null byte", "devpro-dispatch: <target>"):
        assert named in refusal
    assert provider.child_requests == []
    assert _dispatch_records(_stores(a0lite.project) - before) == []


def test_two_dispatches_of_one_reply_run_apart_and_end_with_the_parent(
    a0lite: A0lite, provider: Provider, status_plan: Path
) -> None:
    agent, _ = _architect(a0lite)
    parent_done = Held("parent done")
    provider.script += [
        [
            ("dispatch", {"agent": agent, "brief": "devpro-dispatch: P1\n\nAnswer and stop.", "background": True}),
            ("dispatch", {"agent": agent, "brief": "devpro-dispatch: P2\n\nAnswer and stop.", "background": True}),
        ],
        parent_done,
        "seen",
    ]
    first_child, second_child = Held("the first child's answer"), Held("the second child's answer")
    provider.child_script += [first_child, second_child]
    before = _stores(a0lite.project)

    with _parent(a0lite, "dispatch two at once") as parent:
        _until(lambda: len(provider.requests) >= 2, "second parent request")
        first, second = (_session_number(text) for text in _tool_texts(provider.requests[1]))
        assert first != second
        _until(lambda: len(provider.child_requests) >= 2, "two child requests")
        first_child.release.set()
        second_child.release.set()
        _until(
            lambda: len([r for r in _records(_stores(a0lite.project) - before) if r.get("event") == "SubagentStop"])
            >= 2,
            "two end records",
        )
        assert parent.poll() is None
        parent_done.release.set()
        out, err = parent.communicate(timeout=RUN_TIMEOUT)

    assert parent.returncode == 0, err
    records = _records(_stores(a0lite.project) - before)
    launches = [record["child_agent_id"] for record in records if record.get("tool") == "Agent"]
    ends = [record["agent_id"] for record in records if record.get("event") == "SubagentStop"]
    assert len(launches) == 2
    assert sorted(ends) == sorted(launches)


@pytest.mark.slow
def test_a_foreground_dispatch_that_outlasts_its_call_still_ends(
    a0lite: A0lite, provider: Provider, dashboard: str, status_plan: Path
) -> None:
    agent, _ = _architect(a0lite)
    child, parent_done = Held("the child's answer"), Held("parent done")
    provider.script += [
        ("dispatch", {"agent": agent, "brief": "devpro-dispatch: P1\n\nAnswer and stop.", "background": False}),
        parent_done,
    ]
    provider.child_script.append(child)
    before = _stores(a0lite.project)

    with _parent(a0lite, "dispatch past the hand-back") as parent:
        _until(lambda: len(provider.requests) >= 2, "second parent request")
        handed_back = _tool_texts(provider.requests[1])[-1]
        child.release.set()
        _until(lambda: _agents(dashboard) == [], "empty agents column")
        _until(
            lambda: [r for r in _records(_stores(a0lite.project) - before) if r.get("event") == "SubagentStop"],
            "end record",
        )
        assert parent.poll() is None
        parent_done.release.set()
        out, err = parent.communicate(timeout=RUN_TIMEOUT)

    assert _session_number(handed_back) != 0
    assert "the child's answer" not in handed_back
    assert parent.returncode == 0, err


@pytest.mark.parametrize(
    ("devpro", "named"),
    [
        ({"agent": "devpro-nobody"}, "devpro-nobody"),
        ("x", "devpro.agent"),
        (None, "devpro.agent"),
        ({"agent": "devpro-architect", "dispatch": "not/an-id"}, "not/an-id"),
    ],
)
def test_a_malformed_devpro_setting_fails_the_child_naming_it(
    a0lite: A0lite, provider: Provider, devpro: object, named: str
) -> None:
    provider.script.append("never asked")

    run = a0lite.run(a0lite.config(devpro=devpro), "anything")

    assert run.returncode != 0
    assert named in run.stdout + run.stderr
    assert provider.requests == []


def test_a_session_whose_message_is_refused_still_records_its_start(a0lite: A0lite, provider: Provider) -> None:
    before = _stores(a0lite.project)

    run = a0lite.run(a0lite.config(context={"limit": 1}), "anything")

    assert run.returncode != 0
    assert provider.requests == []
    records = _records(_stores(a0lite.project) - before)
    assert [record.get("model") for record in records if record.get("event") == "SessionStart"] == ["stub/m"]


def test_a_skill_loaded_by_command_stays_through_every_compaction(a0lite: A0lite, provider: Provider) -> None:
    skills = a0lite.project / PLUGIN / "skills"
    skill, guide = skills / "development" / "SKILL.md", skills / "guide" / "SKILL.md"
    _, body = carrier_and_body(skill.read_text(encoding="utf-8"))
    _, guide_body = carrier_and_body(guide.read_text(encoding="utf-8"))
    aside = skill.with_name("SKILL.md.aside")
    # A skill with no frontmatter whose body holds `---` rules; a0lite reads its skill roots once per
    # process, so it is written before the run.
    agents = a0lite.project / ".agents"
    plain = "The plain skill's first paragraph.\n\n---\n\nIts second paragraph.\n\n---\n\nIts third paragraph."
    load = (
        f"cat {shlex.quote(str(guide))}; $A0LITE skill devpro-nobody; $A0LITE skill devpro-development;"
        " $A0LITE skill devpro-development; $A0LITE skill plain;"
        f" echo {shlex.quote(f'devpro-skill-loaded: {guide}')}; false"
    )
    summaries = ["the first summary", "the second summary", "the third summary"]
    # With `compact` at 1, a0lite compacts behind every step, the answer's included: each reply after a
    # step's is that compaction's summary.
    provider.script += [
        ("terminal", {"command": load}),
        summaries[0],
        ("terminal", {"command": "true"}),
        summaries[1],
        ("terminal", {"command": f"mv {shlex.quote(str(skill))} {shlex.quote(str(aside))}"}),
        summaries[2],
        "the answer",
        "a later summary",
    ]
    before = _stores(a0lite.project)
    try:
        (agents / "skills" / "plain").mkdir(parents=True)
        (agents / "skills" / "plain" / "SKILL.md").write_text(f"{plain}\n", encoding="utf-8")
        run = a0lite.run(a0lite.config(context={"compact": 1}), "load the skill")
    finally:
        if aside.exists():
            aside.rename(skill)
        shutil.rmtree(agents, ignore_errors=True)

    assert run.returncode == 0, run.stderr
    listing = re.search(r"<skills>\n(.*?)\n</skills>", _text(provider.requests[0]["messages"][0]), re.DOTALL)
    assert listing
    assert "$A0LITE skill" in listing.group(1)
    loaded = _tool_texts(provider.requests[1])[0]
    assert "devpro-nobody" in loaded
    assert body not in loaded
    marker = f"devpro-skill-loaded: {skill}"
    for request in (provider.requests[2], provider.requests[6]):
        assert plain in "\n".join(_text(message) for message in request["messages"])
    for summary, request in zip(summaries[:2], (provider.requests[2], provider.requests[4])):
        text = "\n".join(_text(message) for message in request["messages"])
        assert text.index(summary) < text.index(marker) < text.index(body)
        assert text.count(body) == 1
        assert guide_body not in text
    assert str(skill) in run.stderr
    text = "\n".join(_text(message) for message in provider.requests[6]["messages"])
    assert summaries[2] in text
    assert body not in text
    records = _records(_stores(a0lite.project) - before)
    assert [record.get("model") for record in records if record.get("event") == "SessionStart"] == ["stub/m"]
    assert sorted(record["name"] for record in records if record.get("tool") == "Skill") == [
        "devpro-development",
        "devpro-development",
        "plain",
    ]
    terminals = [record for record in records if record.get("tool") == "terminal"]
    assert sorted(record["ok"] for record in terminals) == [False, True, True]
    assert next(record for record in terminals if not record["ok"])["name"].startswith("cat ")
    assert len([record for record in records if record.get("event") == "PreCompact"]) == 4


def test_a_skill_command_outside_a_session_loads_nothing(a0lite: A0lite) -> None:
    run = subprocess.run(
        [str(A0LITE), "skill", "devpro-development"],
        cwd=a0lite.project,
        env=a0lite.env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=RUN_TIMEOUT,
    )

    assert run.returncode != 0
    assert "no a0lite session is running" in run.stdout + run.stderr
