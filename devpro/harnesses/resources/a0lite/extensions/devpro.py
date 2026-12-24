# !INSTALLED! from devpro/harnesses/resources/a0lite/extensions/devpro.py — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
"""a0lite's entry of the devpro plugin, the folder holding this file's `extensions/`, whose name is the
plugin's.

A process whose config holds `devpro.agent`, `<plugin>-<name>`, runs as that agent: the body of
`agents/**/<name>.md` is the `<devpro-agent>` section of its system prompt. A compaction of a
conversation that read the plugin's `skills/development/SKILL.md` restates that skill below the
summary. The `dispatch` tool starts an agent as a child a0lite in a terminal session of its own,
records the dispatch's launch and end through the plugin's `tools/devpro.sh`, and reports the
session's running dispatches to the dashboard the project's address file names. A hook on
`extensions.chat.end`, which runs at exit and before `/reload`, records the end of every dispatch
whose end no run has begun to record."""

import asyncio
import json
import os
import secrets
import shlex
import subprocess
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from typing import Any

from core import config, ui
from core.extensions import Call, after
from extensions import agent, chat, terminal
from extensions.tools import Result, tool

from ..tools.devpro.profiler import address, values

PLUGIN = Path(__file__).parent.parent
AGENTS = PLUGIN / "agents"
DEVELOPMENT_SKILL = PLUGIN / "skills" / "development" / "SKILL.md"
WRAPPER = PLUGIN / "tools" / "devpro.sh"
RESTATED = "The `development` skill was in force before this compaction and is restated below."
HARNESS = "a0lite"
DESCRIPTION = (
    "Start a devpro agent as a child a0lite process. `agent`: the agent's reference, the `name` in its"
    " agent file, such as `devpro-architect`. `brief`: the whole brief, its first non-blank line the"
    " header line `devpro-dispatch: <target>`. `model` (optional): `<provider>/<model id>`, given only"
    " where the user named a model for this dispatch; otherwise leave it out, and the child runs on the"
    " model a0lite's saved settings name. `background` (optional): true to go on without waiting; the"
    " child's answer then arrives as a message when it ends. The result opens with the terminal"
    " session the child runs in; a child still running is waited on, read or ended through the"
    " terminal tool with that session. A brief, agent or model out of form is refused, naming what is"
    " wrong."
)
PARAMETERS = {
    "type": "object",
    "properties": {
        "agent": {"type": "string"},
        "brief": {"type": "string"},
        "model": {"type": "string"},
        "background": {"type": "boolean"},
    },
    "required": ["agent", "brief"],
}
END_POLL_S = 0.5  # how often a dispatch that outlasted its call is checked, as `extensions.background.wake` checks
CAPTURE_TIMEOUT_S = 10  # the bound on one run of the capture; a run past it is killed
ACCEPTED_FORM = f"accepted form: `{values.HEADER_WORD}: <target>`"

# The bridge's running set: the dispatches this session started whose child still runs, by dispatch id,
# each as the agent state reports it.
running: dict[str, dict[str, str]] = {}
# The dispatches whose end no run has begun to record, by dispatch id, each its session's id and its
# agent's reference: a0lite drops `A0LITE_SESSION` from the environment before `extensions.chat.end` runs.
pending: dict[str, tuple[str, str]] = {}


def _without_frontmatter(path: Path) -> str:
    """The file's text after its frontmatter, every line through the second `---` line."""
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    fences = [index for index, line in enumerate(lines) if line.rstrip("\n") == "---"]
    return "".join(lines[fences[1] + 1 :])


@after("extensions.agent.sections")
def add_agent_section(call: Call) -> None:
    """The named agent's body as the `devpro-agent` section. A name the plugin holds no single agent
    file for raises: a0lite catches nothing a hook raises, so the process fails before its model is
    asked anything."""
    settings = config.load().get("devpro", {})
    if not isinstance(settings, dict):
        raise LookupError(f"devpro.agent: the `devpro` setting is {settings!r}, not an object")
    value = settings.get("agent")
    if value is None:
        return
    found = _agent_file(value)
    if found is None:
        raise LookupError(f"devpro.agent {_no_agent_file(value)}")
    call.result["devpro-agent"] = _without_frontmatter(found)


def _agent_file(reference: object) -> Path | None:
    """The one agent file below `agents/` that reference, `<plugin>-<name>`, names; None where it names
    none or several."""
    prefix = f"{PLUGIN.name}-"
    if not isinstance(reference, str) or not reference.startswith(prefix):
        return None
    found = [path for path in AGENTS.rglob("*.md") if path.stem == reference.removeprefix(prefix)]
    return found[0] if len(found) == 1 else None


def _no_agent_file(reference: object) -> str:
    return f"'{reference}' names no single agent file below {AGENTS}: it is {PLUGIN.name}-<name>"


@after("extensions.compact.summary")
def restate_development_skill(call: Call) -> None:
    """The `development` skill's text below the summary, where a message of the conversation being
    compacted names its file. The system prompt is not read: its skill listing names every skill's
    file, read or not."""
    if call.exception:
        return
    reference = DEVELOPMENT_SKILL.relative_to(PLUGIN).as_posix()
    try:
        conversation = [message for message in agent.messages if message.get("role") != "system"]
        if any(reference in json.dumps(message, default=str) for message in conversation):
            call.result += f"\n\n{RESTATED}\n\n{_without_frontmatter(DEVELOPMENT_SKILL)}"
    # Any failure is named and passed over: an exception from this hook fails the compaction.
    except Exception as error:
        ui.write(f"devpro: the development skill was not restated after the compaction: {error}", error=True)


@tool("dispatch", DESCRIPTION, PARAMETERS)
async def dispatch(agent: str, brief: str, model: str = "", background: bool | str = False) -> Result:
    """Judge the call whole, refusing it with every failure named; otherwise run the agent's child in a
    fresh terminal session, its launch recorded and reported first, and its end once it ends."""
    line = values.first_line(brief)
    target = values.header_line_target(line)
    failures: list[str] = []
    if target is None:
        failures.append(
            f"the brief's first non-blank line is `{line}`, not the header line `{values.HEADER_WORD}: <target>`"
        )
    if _agent_file(agent) is None:
        failures.append(f"the agent {_no_agent_file(agent)}")
    provider, _, model_id = model.partition("/")
    if model and not (provider and model_id):
        failures.append(f"the model `{model}` is not `<provider>/<model id>`")
    if target is not None:
        gate_failure = await asyncio.to_thread(_gate, target)
        if gate_failure is not None:
            failures.append(gate_failure.removeprefix("refused: "))
    if failures:
        return Result("dispatch refused: " + "; ".join(failures), ok=False)
    assert target is not None  # a missing target is one of the failures
    background = str(background).lower() == "true"
    session = os.environ["A0LITE_SESSION"]
    dispatch_id = secrets.token_hex(8)
    launch = ["--session", session, "--id", dispatch_id, "--agent", agent, "--target", target]
    card = {"id": dispatch_id, "name": agent.removeprefix(f"{PLUGIN.name}-"), "target": target}
    settings: dict[str, Any] = {"devpro": {"agent": agent}}
    if model:
        settings |= {"provider": provider, "model": model_id}
    command = f"$A0LITE --session= --config={shlex.quote(json.dumps(settings))} message --wait {shlex.quote(brief)}"
    ending = None
    pending[dispatch_id] = (session, agent)
    try:
        await asyncio.to_thread(_capture, "start", *launch, *(["--background"] if background else []))
        running[dispatch_id] = card | ({"model": model} if model else {})
        _report(session)
        number = max((0, *terminal.shells)) + 1
        ending = partial(_end, shell_number=number, session=session, dispatch_id=dispatch_id, agent=agent)
        result = await terminal.terminal(command=command, session=number, background=background)
    except BaseException:
        # An interrupt, or a launch that failed: the end is still recorded, once. Cut off in the launch
        # capture, the dispatch stays pending for the hook on `extensions.chat.end`.
        if ending is not None:
            chat.start(ending())
        raise
    if _ended(terminal.shells.get(number)):
        await ending()
    else:
        chat.start(ending())
    text, ok = (result.text, result.ok) if isinstance(result, Result) else (result, True)
    return Result(f"[terminal session {number}]\n{text}", ok)


@after("extensions.tools.title")
def dispatch_title(call: Call) -> None:
    """A dispatch's step is its agent and its header line, never the brief."""
    name, arguments = call.args
    if name == "dispatch":
        call.result = f"{arguments.get('agent', '')} {values.first_line(str(arguments.get('brief', '')))}"


def _ended(shell: terminal.Shell | None) -> bool:
    """Whether the shell's command has ended, by the states `extensions.background.ended` reads, or the
    shell is gone, as `/terminals kill` leaves it; its output stays in the shell, for the terminal tool
    and the background message."""
    if shell is None:
        return True
    return not shell.busy or shell.exited() is not None


async def _end(*, shell_number: int, session: str, dispatch_id: str, agent: str) -> None:
    """Once the child's shell has ended, or where none was opened, record the dispatch's end and report
    the running set without it."""
    shell = terminal.shells.get(shell_number)
    while not _ended(shell):
        await asyncio.sleep(END_POLL_S)
    pending.pop(dispatch_id, None)
    await asyncio.to_thread(_capture, "end", "--session", session, "--id", dispatch_id, "--agent", agent)
    running.pop(dispatch_id, None)
    _report(session)


@after("extensions.chat.end")
def record_pending_ends(call: Call) -> None:
    """Record the end of every dispatch whose end no run has begun to record, since `extensions.chat.end`
    cancelled the tasks that would have, then, where there was any, report the running set empty once.
    No event loop runs here, so the wrapper runs and the report is posted directly; nothing raises."""
    if not pending:
        return
    while pending:
        dispatch_id, (session, agent) = pending.popitem()
        _capture("end", "--session", session, "--id", dispatch_id, "--agent", agent)
    running.clear()
    _post(_agent_state(session))


def _agent_state(session: str) -> dict[str, Any]:
    """The running set as this session's agent state, stamped now."""
    return {
        "project": str(values.project_dir(os.getcwd())),
        "source": {"harness": HARNESS, "session": session, "pid": os.getpid()},
        "taken_at": datetime.now(timezone.utc).isoformat(),
        "agents": list(running.values()),
    }


def _report(session: str) -> None:
    """Post the running set as this session's agent state, in a worker thread of a task the caller does
    not await."""
    chat.start(asyncio.to_thread(_post, _agent_state(session)))


def _post(body: dict[str, Any]) -> None:
    try:
        address.post_agent_state(body["project"], body)
    except FileNotFoundError:
        return  # no dashboard serving is the common case, and the session's screen is the user's
    except OSError as error:
        ui.write(f"devpro: the session's dispatches were not reported: {error}", error=True)


def _gate(target: str) -> str | None:
    """The refusal of the installed target gate for `target`, None where it passes. A nonzero run
    contributes its stderr refusal; empty stderr, a wrapper that did not start, or a run past
    `CAPTURE_TIMEOUT_S` is a named gate failure, never a pass."""
    try:
        run = subprocess.run(
            [str(WRAPPER), "profiler", "gate", HARNESS, "--target", target],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            encoding="utf-8",
            errors="replace",
            timeout=CAPTURE_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        return f"dispatch gate failure: the gate ran past its bound of {CAPTURE_TIMEOUT_S}s and was killed; {ACCEPTED_FORM}"
    except OSError as error:
        return f"dispatch gate failure: the wrapper did not start: {error}; {ACCEPTED_FORM}"
    except (ValueError, UnicodeError) as error:
        return f"dispatch gate failure: the target cannot be passed to the gate: {error}; {ACCEPTED_FORM}"
    if run.returncode == 0:
        return None
    refusal = run.stderr.strip()
    if not refusal:
        return (
            f"dispatch gate failure: the gate returned no refusal text (exit status {run.returncode}); {ACCEPTED_FORM}"
        )
    return refusal


def _capture(*arguments: str) -> None:
    """One run of the a0lite capture, `<plugin>/tools/devpro.sh profiler dispatch a0lite <arguments>`,
    killed past `CAPTURE_TIMEOUT_S`. Its stdout is discarded and its stderr named; a run that fails,
    cannot start or runs past the bound fails nothing else."""
    try:
        run = subprocess.run(
            [str(WRAPPER), "profiler", "dispatch", HARNESS, *arguments],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            encoding="utf-8",
            errors="replace",
            timeout=CAPTURE_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        ui.write(
            f"devpro: the dispatch was not recorded: {WRAPPER} ran past {CAPTURE_TIMEOUT_S}s and was killed",
            error=True,
        )
        return
    except OSError as error:
        ui.write(f"devpro: the dispatch was not recorded: {WRAPPER} did not start: {error}", error=True)
        return
    for line in run.stderr.splitlines():
        ui.write(f"devpro: {line}", error=True)
