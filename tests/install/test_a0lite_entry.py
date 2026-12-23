"""The a0lite plugin entry, run under the pinned real a0lite in a scratch project the devpro install
wrote. The one stand-in is the model provider: a chat-completions server on `127.0.0.1` that streams
each test's scripted replies and records every request body."""

import json
import os
import shlex
import subprocess
import sys
import threading
from collections.abc import Iterator
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, NamedTuple

import pytest

from devpro import log
from tests.conftest import cli_status
from tests.logcheck import Logged, reconcile

A0LITE = Path(sys.executable).parent / "a0lite"
PLUGIN = Path(".a0lite/plugins/devpro/devpro")
RUN_TIMEOUT = 60


@dataclass
class Provider:
    """What the stub answers, in order, and every request body it was sent. A reply is either text or
    one tool call, `(name, arguments)`."""

    url: str
    script: list[str | tuple[str, dict[str, str]]] = field(default_factory=list)
    requests: list[dict[str, Any]] = field(default_factory=list)


def _chunks(reply: str | tuple[str, dict[str, str]]) -> list[dict[str, Any]]:
    """The streamed events of one reply, as a chat-completions provider sends them."""
    if isinstance(reply, str):
        delta: dict[str, Any] = {"role": "assistant", "content": reply}
        finish = "stop"
    else:
        name, arguments = reply
        call = {
            "index": 0,
            "id": "call_1",
            "type": "function",
            "function": {"name": name, "arguments": json.dumps(arguments)},
        }
        delta, finish = {"role": "assistant", "tool_calls": [call]}, "tool_calls"
    usage = {"prompt_tokens": 10, "completion_tokens": 1, "total_tokens": 11}
    return [
        {"choices": [{"index": 0, "delta": delta}]},
        {"choices": [{"index": 0, "delta": {}, "finish_reason": finish}], "usage": usage},
    ]


def _handler(provider: Provider) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            provider.requests.append(body)
            if not provider.script:
                # 400 rather than 5xx: a0lite retries an unavailable provider without end.
                self.send_error(400, "the stub's script is spent")
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            for event in _chunks(provider.script.pop(0)):
                self.wfile.write(f"data: {json.dumps(event)}\n\n".encode())
            self.wfile.write(b"data: [DONE]\n\n")

        def log_message(self, format: str, *args: Any) -> None:
            return

    return Handler


class A0lite(NamedTuple):
    """The installed project, the environment every a0lite run takes, and the stub provider."""

    project: Path
    env: dict[str, str]
    provider: Provider

    def config(self, **settings: Any) -> dict[str, Any]:
        """A `--config` object naming the stub's model and provider entry, with `settings` over it."""
        return {
            "provider": "stub",
            "model": "m",
            "providers": {"stub": {"url": self.provider.url, "key": ""}},
            **settings,
        }

    def run(
        self, settings: dict[str, Any], text: str, *, env: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess[str]:
        """One `message --wait` run in the project, under `settings` as its `--config`."""
        argv = [str(A0LITE), f"--config={json.dumps(settings)}", "message", "--wait", text]
        return subprocess.run(
            argv,
            cwd=self.project,
            env=env or self.env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=RUN_TIMEOUT,
        )


@pytest.fixture(scope="module")
def a0lite(tmp_path_factory: pytest.TempPathFactory) -> Iterator[A0lite]:
    """A project the devpro install wrote for a0lite, trusted, and a stub provider listening. Every a0lite
    run takes scratch `HOME` and `A0LITE_HOME` directories and no `A0LITE_SESSION`: a0lite's isolated
    form."""
    base = tmp_path_factory.mktemp("a0lite")
    project, home = base / "project", base / "home"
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
    env = {key: value for key, value in os.environ.items() if key != "A0LITE_SESSION"}
    env |= {"HOME": str(home), "A0LITE_HOME": str(base / "a0lite-home")}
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
    provider = Provider(url="")
    server = ThreadingHTTPServer(("127.0.0.1", 0), _handler(provider))
    provider.url = f"http://127.0.0.1:{server.server_address[1]}/v1"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield A0lite(project, env, provider)
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


@pytest.fixture
def provider(a0lite: A0lite) -> Provider:
    """The stub, its script and its record emptied for the test."""
    a0lite.provider.script.clear()
    a0lite.provider.requests.clear()
    return a0lite.provider


def _without_frontmatter(path: Path) -> str:
    """The file's text after its frontmatter, every line through the second `---` line."""
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    fences = [index for index, line in enumerate(lines) if line.rstrip("\n") == "---"]
    return "".join(lines[fences[1] + 1 :])


def _text(message: dict[str, Any]) -> str:
    content = message.get("content") or ""
    return content if isinstance(content, str) else "".join(part.get("text", "") for part in content)


def test_a_dispatched_child_runs_with_its_agent_section(a0lite: A0lite, provider: Provider) -> None:
    brief = a0lite.project / ".devpro-temp" / "brief.md"
    brief.write_text('devpro-dispatch: a probe\n\nAnswer "it\'s done" and stop.\nA second line.', encoding="utf-8")
    # The dispatch rule's object, `{"devpro":{"agent":…},"provider":…,"model":…}`, plus the stub's entry.
    settings = json.dumps({"devpro": {"agent": "devpro-architect"}, **a0lite.config()}, separators=(",", ":"))
    command = f"$A0LITE --session= --config='{settings}' message --wait \"$(cat {shlex.quote(str(brief))})\""
    env = a0lite.env | {"A0LITE": str(A0LITE), "A0LITE_SESSION": "nosessionholdsthis"}
    provider.script.append("the scripted answer")

    dispatched = subprocess.run(
        ["bash", "-c", command],
        cwd=a0lite.project,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=RUN_TIMEOUT,
    )

    assert dispatched.returncode == 0, dispatched.stderr
    assert "the scripted answer" in dispatched.stdout
    [request] = provider.requests
    assert request["model"] == "m"
    users = [message for message in request["messages"] if message["role"] == "user"]
    assert brief.read_text(encoding="utf-8") in _text(users[-1])
    body = _without_frontmatter(a0lite.project / PLUGIN / "agents" / "architect.md")
    assert f"<devpro-agent>\n{body}\n</devpro-agent>" in _text(request["messages"][0])

    provider.requests.clear()
    provider.script.append("a plain answer")
    plain = a0lite.run(a0lite.config(), "a plain session")

    assert plain.returncode == 0, plain.stderr
    [request] = provider.requests
    assert request["messages"][0]["role"] == "system"
    assert "<devpro-agent>" not in _text(request["messages"][0])


def test_an_unknown_agent_fails_the_child_naming_it(a0lite: A0lite, provider: Provider) -> None:
    provider.script.append("never asked")

    run = a0lite.run(a0lite.config(devpro={"agent": "devpro-nobody"}), "anything")

    assert run.returncode != 0
    assert "devpro-nobody" in run.stdout + run.stderr
    assert provider.requests == []


@pytest.mark.parametrize("case", ["cat", "echo", "cat-moved-aside"])
def test_compaction_restates_the_development_skill_it_held(a0lite: A0lite, provider: Provider, case: str) -> None:
    skill = a0lite.project / PLUGIN / "skills" / "development" / "SKILL.md"
    body = _without_frontmatter(skill)
    command = "echo hi" if case == "echo" else f"cat {shlex.quote(str(skill))}"
    # With `compact` at 1, a0lite compacts behind the answer too: the fourth reply is that summary.
    provider.script += [("terminal", {"command": command}), "the summary of it all", "the answer", "a later summary"]
    aside = skill.with_name("SKILL.md.aside")
    if case == "cat-moved-aside":
        skill.rename(aside)
    try:
        run = a0lite.run(a0lite.config(context={"compact": 1}), "run the command")
    finally:
        if case == "cat-moved-aside":
            aside.rename(skill)

    assert run.returncode == 0, run.stderr
    last = "\n".join(_text(message) for message in provider.requests[2]["messages"])
    assert "the summary of it all" in last
    if case == "cat":
        assert last.index(body) > last.index("the summary of it all")
    else:
        assert body not in last
    if case == "cat-moved-aside":
        assert str(skill) in run.stderr
