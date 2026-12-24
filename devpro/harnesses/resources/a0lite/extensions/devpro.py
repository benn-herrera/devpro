# !INSTALLED! from devpro/harnesses/resources/a0lite/extensions/devpro.py — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
"""a0lite's entry of the devpro plugin, the folder holding this file's `extensions/`, whose name is the
plugin's.

A process whose config holds `devpro.agent`, `<plugin>-<name>`, runs as that agent: the body of
`agents/**/<name>.md` is the `<devpro-agent>` section of its system prompt; one whose config holds
`devpro.dispatch` opens its chat under that id, its dispatch's. The `skill` command hands the model a
skill a0lite lists, behind a marker line naming its file, and a compaction restates below the summary
every listed skill such a line names in the conversation. The `dispatch` tool starts an agent as a
child a0lite in a terminal session of its own, records the dispatch's launch and end through the
plugin's `tools/devpro.sh`, and reports the session's running dispatches to the dashboard the
project's address file names. A hook on `extensions.chat.end`, which runs at exit and before
`/reload`, records the end of every dispatch whose end no run has begun to record. The session's
start, each tool call but a dispatch, each skill the command loads and each compaction are recorded
through the same wrapper."""

import asyncio
import json
import os
import shlex
import subprocess
import time
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from typing import Any

import extensions.session
from core import commands, config, ui
from core.extensions import Call, after, before
from extensions import agent, chat, llm, skills, terminal
from extensions.tools import Result, tool

from ..tools.devpro.profiler import address, values

PLUGIN = Path(__file__).parent.parent
AGENTS = PLUGIN / "agents"
WRAPPER = PLUGIN / "tools" / "devpro.sh"
HARNESS = "a0lite"
LOADED = "devpro-skill-loaded: "
SKILL_COMMAND = (
    "Load a skill by running `$A0LITE skill <name>` from your shell, `<name>` the name this list gives it,"
    " rather than reading its file: a skill loaded so stays in force after a compaction."
)
RESTATED_SKILLS = "The skills below were loaded before this compaction and are restated."
DESCRIPTION = (
    "Start a devpro agent as a child a0lite process. `agent`: the agent's reference, the `name` in its"
    " agent file, such as `devpro-architect`. `brief`: the whole brief, its first non-blank line the"
    " header line `devpro-dispatch: <target>`. `model` (optional): `<provider>/<model id>`, given only"
    " where the user named a model for this dispatch; otherwise leave it out, and the child runs on the"
    " model a0lite's saved settings name. `background` (optional): defaults to true, to go on without"
    " waiting, the child's answer then arriving as a message when it ends; `background: false` selects"
    " a foreground dispatch. The result opens with the terminal session the child runs in; a child"
    " still running is waited on, read or ended through the terminal tool with that session. A brief,"
    " agent or model out of form is refused, naming what is wrong."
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
# Whether this process's session has begun serving: its start is recorded there, once, since
# `extensions.session.serve` runs again, returning early, where the session already serves.
started = False


def _without_frontmatter(path: Path) -> str:
    """The file's text after a leading frontmatter block, a first line `---` through the next `---`
    line, the block a0lite reads frontmatter from; a file not opening with one is returned whole."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    fences = [index for index, line in enumerate(lines) if line.rstrip("\r\n") == "---"]
    if len(fences) < 2 or fences[0] != 0:
        return text
    return "".join(lines[fences[1] + 1 :])


@after("extensions.agent.sections")
def add_agent_section(call: Call) -> None:
    """The named agent's body as the `devpro-agent` section. A name the plugin holds no single agent
    file for raises: a0lite catches nothing a hook raises, so the process fails before its model is
    asked anything."""
    value = _devpro_setting("agent")
    if value is None:
        return
    found = _agent_file(value)
    if found is None:
        raise LookupError(f"devpro.agent {_no_agent_file(value)}")
    call.result["devpro-agent"] = _without_frontmatter(found)


def _devpro_setting(key: str) -> object:
    """`devpro.<key>` of the process's merged settings, None where it is absent. A `devpro` setting that
    is not an object raises, naming it."""
    settings = config.load().get("devpro", {})
    if not isinstance(settings, dict):
        raise LookupError(f"devpro.agent, devpro.dispatch: the `devpro` setting is {settings!r}, not an object")
    return settings.get(key)


@before("extensions.chat.new")
def name_dispatched_chat(call: Call) -> None:
    """A dispatched child's first chat takes its dispatch's id, `devpro.dispatch`, so its session, its
    store and its page are its dispatch's. A value not of a chat id's form raises, naming it."""
    value = _devpro_setting("dispatch")
    if value is None:
        return
    if not isinstance(value, str) or not value.isalnum():
        raise ValueError(f"devpro.dispatch {value!r} is not a chat id, a nonempty string of letters and digits")
    if not call.args and not call.kwargs.get("id"):
        call.kwargs["id"] = value


@after("extensions.agent.sections")
def add_skill_command(call: Call) -> None:
    """The `skill` command's sentence, behind the skills a0lite lists; no listing, no sentence."""
    if "skills" in call.result:
        call.result["skills"] += f"\n\n{SKILL_COMMAND}"


@commands.command("skill", "Load a skill so it stays in force after a compaction: skill <name>")
def load_skill(args: str) -> None:
    """Hand the model the skill a0lite lists under the name, behind its marker line, and record the load.
    No name, a name no listed skill carries or more than one carries, or no session serving raises,
    naming it, before anything is attached or recorded."""
    name = args.strip()
    if not name:
        raise LookupError("/skill takes a skill name: /skill <name>")
    found = [skill for skill in skills.skills.values() if skill.title == name]
    if not found:
        raise LookupError(f"no skill named '{name}' is listed")
    if len(found) > 1:
        raise LookupError(f"{len(found)} listed skills are named '{name}'; none was loaded")
    if extensions.session.server is None:
        raise RuntimeError(
            "no a0lite session is running: run /skill inside a session, or $A0LITE skill <name> from its shell"
        )
    agent.attach({"type": "text", "text": _loaded(found[0].path)})
    _record_later(f"the load of {name}", "PostToolUse", tool_name="Skill", tool_input={"skill": name})
    ui.write(f"devpro: loaded skill {name}")


def _loaded(path: Path) -> str:
    """The skill file as the model is handed it: its marker line, a blank line, its text unfronted."""
    return f"{LOADED}{path}\n\n{_without_frontmatter(path)}"


@after("extensions.compact.summary")
def restate_loaded_skills(call: Call) -> None:
    """Below the summary, each listed skill a marker line names in a `user` message of the conversation
    being compacted, once each and behind its marker line again, read afresh. A skill whose file
    cannot be read or stripped is named and left out alone; any other failure is named and the summary
    left as it is, since an exception here fails the compaction."""
    if call.exception:
        return
    try:
        listed = {str(skill.path): skill.path for skill in skills.skills.values()}
        named: dict[str, Path] = {}
        for message in agent.messages:
            if message.get("role") != "user":
                continue
            for line in _content_text(message.get("content")).splitlines():
                path = line.removeprefix(LOADED) if line.startswith(LOADED) else None
                if path in listed:
                    named.setdefault(path, listed[path])
        restated = []
        for file in named.values():
            try:
                restated.append(_loaded(file))
            except Exception as error:
                ui.write(f"devpro: the skill {file} was not restated after the compaction: {error}", error=True)
        if restated:
            call.result += f"\n\n{RESTATED_SKILLS}\n\n" + "\n\n".join(restated)
    except Exception as error:
        ui.write(f"devpro: the loaded skills were not restated after the compaction: {error}", error=True)


def _content_text(content: object) -> str:
    """A message's text: its content, or its text parts' texts, one per line."""
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""
    return "\n".join(part["text"] for part in content if isinstance(part, dict) and isinstance(part.get("text"), str))


@after("extensions.session.serve")
async def record_session_start(call: Call) -> None:
    """The session's start, once per process, where the session begins serving, before its first input
    or turn, naming the model then set; awaited, so it stands first in the session's store."""
    global started
    if started:
        return
    started = True
    payload = _payload("SessionStart")
    try:
        provider, model = llm.current()
        payload["model"] = f"{provider.name}/{model}"
    except RuntimeError:
        pass  # no model is set: the start names none
    await asyncio.to_thread(_capture, "the session's start", "capture", payload=payload)


@before("extensions.tools.invoke")
def stamp_tool_start(call: Call) -> None:
    call._extras["devpro.began"] = time.monotonic()


@after("extensions.tools.invoke")
def record_tool_call(call: Call) -> None:
    """Each tool call but a `dispatch`, whose launch record stands for it. A failure to record it is
    named and leaves the call's result as it is."""
    called, arguments = call.args
    if called.name == "dispatch":
        return
    try:
        result = call.result
        failed = call.exception is not None or (isinstance(result, Result) and result.ok is False)
        fields: dict[str, Any] = {
            "tool_name": called.name,
            "tool_input": arguments,
            "tool_response": result.text if isinstance(result, Result) else result if isinstance(result, str) else "",
            "duration_ms": round((time.monotonic() - call._extras["devpro.began"]) * 1000),
        }
        if call.exception is not None:
            fields["error"] = str(call.exception) or type(call.exception).__name__
        _record_later(f"the `{called.name}` call", "PostToolUseFailure" if failed else "PostToolUse", **fields)
    except Exception as error:
        _not_recorded(f"the `{called.name}` call", str(error))


@before("extensions.compact.compact")
def record_compaction(call: Call) -> None:
    _record_later("the compaction", "PreCompact")


def _payload(event: str, **fields: Any) -> dict[str, Any]:
    """A hook payload in the claude capture's form, for this session."""
    return {"hook_event_name": event, "session_id": os.environ.get("A0LITE_SESSION", ""), "cwd": os.getcwd(), **fields}


def _record_later(what: str, event: str, **fields: Any) -> None:
    """Record the event in a worker thread of a task nothing awaits, so no tool waits on its record."""
    chat.start(asyncio.to_thread(_capture, what, "capture", payload=_payload(event, **fields)))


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


@tool("dispatch", DESCRIPTION, PARAMETERS)
async def dispatch(agent: str, brief: str, model: str = "", background: bool | str = True) -> Result:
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
    dispatch_id = chat.identifier()
    launch = ["--session", session, "--id", dispatch_id, "--agent", agent, "--target", target]
    card = {"id": dispatch_id, "name": agent.removeprefix(f"{PLUGIN.name}-"), "target": target}
    settings: dict[str, Any] = {"devpro": {"agent": agent, "dispatch": dispatch_id}}
    if model:
        settings |= {"provider": provider, "model": model_id}
    command = f"$A0LITE --session= --config={shlex.quote(json.dumps(settings))} message --wait {shlex.quote(brief)}"
    ending = None
    pending[dispatch_id] = (session, agent)
    try:
        await asyncio.to_thread(
            _capture, "the dispatch's launch", "dispatch", "start", *launch, *(["--background"] if background else [])
        )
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
    await asyncio.to_thread(
        _capture, "the dispatch's end", "dispatch", "end", "--session", session, "--id", dispatch_id, "--agent", agent
    )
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
        _capture("the dispatch's end", "dispatch", "end", "--session", session, "--id", dispatch_id, "--agent", agent)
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


def _capture(what: str, subcommand: str, *arguments: str, payload: dict[str, Any] | None = None) -> None:
    """One run of `<plugin>/tools/devpro.sh profiler <subcommand> a0lite <arguments>`, `payload` as JSON
    on its stdin, killed past `CAPTURE_TIMEOUT_S`. Its stdout is discarded. A run that exits nonzero,
    cannot start or runs past the bound names `what` as not recorded, a nonzero exit with its status and
    first stderr line, and fails nothing else; a run that exits 0 names its stderr's lines, since the
    capture logs its own failure there and still exits 0."""
    try:
        run = subprocess.run(
            [str(WRAPPER), "profiler", subcommand, HARNESS, *arguments],
            input="" if payload is None else json.dumps(payload),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            encoding="utf-8",
            errors="replace",
            timeout=CAPTURE_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        _not_recorded(what, f"{WRAPPER} ran past {CAPTURE_TIMEOUT_S}s and was killed")
        return
    except OSError as error:
        _not_recorded(what, f"{WRAPPER} did not start: {error}")
        return
    lines = run.stderr.splitlines()
    if run.returncode != 0:
        first = next((line for line in lines if line.strip()), None)
        _not_recorded(what, f"{WRAPPER} exited {run.returncode}" + (f": {first}" if first else ""))
        return
    for line in lines:
        ui.write(f"devpro: {line}", error=True)


def _not_recorded(what: str, why: str) -> None:
    ui.write(f"devpro: {what} was not recorded: {why}; the session is unaffected", error=True)
