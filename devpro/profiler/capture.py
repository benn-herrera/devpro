"""The capture: one hook payload in, one record appended to the harness's store.

The claude hook runs this through the installation's wrapper (`<wrapper> profiler capture claude`); the
opencode plugin writes the same records itself. Neither a failed capture nor a missing toolchain may
block the call that fired it, so `cli`'s capture path reads a bounded payload, silences the child's
stdout and exits 0 on every path.
"""

import json
import logging
import os
import re
from datetime import datetime, timezone
from pathlib import Path

from devpro.doccheck.ticketedit import Edit, EditError, apply_edit

from .directives import read_stamp, write_manifest
from .values import (
    ARGS_LIMIT,
    CAPTURED_EVENTS,
    DEFAULT_AGENT,
    HANDBACK,
    LAUNCHED,
    LINE_LIMIT,
    NAME_LIMIT,
    PARENT_TOOLS,
    RESULT_LIMIT,
    SCHEMA_VERSION,
    SECRET_KEY,
    TOOL_EVENTS,
    TRACE_DIR,
    WHOLE_DOCUMENTS,
    Json,
    _iso,
    _json,
    branch_of,
    clip,
    first_line,
    mask,
    one_line,
    project_dir,
)


def tool_of(name: str) -> str:
    """The tool's kind: every MCP tool records as `mcp`, the server and tool in its name."""
    return "mcp" if name.startswith("mcp__") else name


def name_of(payload: Json) -> str | None:
    """What the call is called in a tree line: a skill's name, a subagent's kind, a command's head."""
    tool_input = payload.get("tool_input") or {}
    tool_name = payload.get("tool_name") or ""
    if tool_name == "Skill":
        return tool_input.get("skill")
    if tool_name == "Agent":
        return tool_input.get("subagent_type") or DEFAULT_AGENT
    if tool_name == "Bash":
        return re.sub(r'^cd\s+("[^"]*"|\'[^\']*\'|\S+)\s*&&\s*', "", first_line(tool_input.get("command") or ""))
    return tool_name.split("__")[-1] if tool_name.startswith("mcp__") else None


def args_of(payload: Json) -> object:
    """What the call was given: a skill's arguments, a subagent's brief, a command, or the input's JSON."""
    tool_input = payload.get("tool_input") or {}
    tool_name = payload.get("tool_name")
    if tool_name == "Skill":
        return tool_input.get("args")
    if tool_name == "Agent":
        return ": ".join(filter(None, (tool_input.get("description"), first_line(tool_input.get("prompt") or ""))))
    if tool_name == "Bash":
        return tool_input.get("command")
    if tool_name == HANDBACK:
        return None
    safe = {key: "[redacted]" if SECRET_KEY.search(key) else value for key, value in tool_input.items()}
    return _json(safe) if safe else None


def response_text(response: object) -> str:
    """A tool response's text, whatever shape the tool returned."""
    if response is None:
        return ""
    if isinstance(response, str):
        return response
    if not isinstance(response, dict):
        return ""
    body: Json = response
    result = body.get("result")
    if isinstance(result, str):
        return result
    content = body.get("content")
    if isinstance(content, list):
        text = (part.get("text") if isinstance(part, dict) else None for part in content)
        return "\n".join(part if isinstance(part, str) else "" for part in text)
    return "\n".join(value for value in (body.get("stdout"), body.get("stderr")) if isinstance(value, str))


# Claude Code may open a subagent's reply with the tools it used:
#   <tools-used-before-summary>Bash</tools-used-before-summary>\nS  => S
_logger = logging.getLogger(__name__)

TOOLS_USED = re.compile(r"^\s*<tools-used-before-summary>.*?</tools-used-before-summary>", re.DOTALL)


def is_background(response: object) -> bool:
    """Whether the call was launched to run on: Claude Code's reply to a background Agent or Skill:
    {"status":"async_launched","agentId":"a1"} or {"status":"forked","background":true,...}."""
    if not isinstance(response, dict):
        return False
    return response.get("status") == LAUNCHED or response.get("background") is True


def result_of(payload: Json) -> str | None:
    """What the call returned, absent where it is still running or returned nothing.

    A background subagent reports to its caller with a SubagentHandback call, whose message is the
    result; the stop that follows has an empty last_assistant_message."""
    response = payload.get("tool_response")
    if payload.get("tool_name") == HANDBACK:
        return first_line((payload.get("tool_input") or {}).get("message") or "") or None
    if payload.get("tool_name") == "Skill" and not (isinstance(response, dict) and response.get("agentId")):
        return None
    if is_background(response):
        return None
    text = first_line(TOOLS_USED.sub("", response_text(response))) or first_line(payload.get("error") or "")
    return text or None


def _args_text(args: object) -> str:
    """`args` one-lined and clipped for a record: a string as it stands, anything else as JSON."""
    text = args if isinstance(args, str) else _json(args)
    return clip(mask(one_line(text)), ARGS_LIMIT)


# The header line a dispatched brief opens with, `devpro-dispatch: <target>` on its first non-blank
# line; the opencode capture's `profiler.ts` carries the same pattern.
DISPATCH_HEADER = re.compile(r"^devpro-dispatch:\s*(\S+)$")
# The word a first line opens with where it was meant as a header line, matched or not; `profiler.ts`
# carries the same word.
HEADER_WORD = "devpro-dispatch"
# A dispatch's description opening, `[<target>] `: the bracketed target, a token as a header line's,
# then a space. `[P2] fix the parser` holds `P2`.
DESCRIPTION_TARGET = re.compile(r"\[([^\]\s]+)\] ")


def brief_of(payload: Json) -> str:
    """An `Agent` call's brief, its `tool_input.prompt`; empty where the payload carries none."""
    tool_input = payload.get("tool_input")
    prompt = tool_input.get("prompt") if isinstance(tool_input, dict) else None
    return prompt if isinstance(prompt, str) else ""


def header_line_target(line: str) -> str | None:
    """The target a brief's first line names as a header line, None where it is no header line."""
    found = DISPATCH_HEADER.match(line)
    return found.group(1) if found else None


def header_target(payload: Json) -> str | None:
    """The plan target an `Agent` call's brief names on its header line, None where it names none. A
    first line opening with `HEADER_WORD` that is no header line is named on stderr."""
    line = first_line(brief_of(payload))
    target = header_line_target(line)
    if target is None and line.startswith(HEADER_WORD):
        _logger.warning("no header line, so no note for the call %s: %s", payload.get("tool_use_id"), line)
    return target


def write_dispatch_note(root: Path, *, package: str, agent_id: str) -> None:
    """Add agent_id to the Dispatch cell of package's row in the project at root, through
    `edit-plan-ticket`'s own edit; a failure is named on stderr and raises nothing, the note left
    absent."""
    try:
        apply_edit(root, package, Edit(agent_id=agent_id))
        return
    except EditError as error:
        reason = str(error)
    except Exception as error:  # the capture must never fail the call that fired it
        reason = repr(error)
    _logger.error("cannot write the note for %s %s: %s", package, agent_id, reason)


def _child_agent_type(payload: Json, response: Json, child_id: str | None) -> str | None:
    """The kind of subagent a parent call started: the response's, or an `Agent` call's own input."""
    if not child_id:
        return None
    kind = response.get("agentType")
    if isinstance(kind, str):
        return kind
    tool_input = payload.get("tool_input") or {}
    subagent_type = tool_input.get("subagent_type") if isinstance(tool_input, dict) else None
    return subagent_type if payload.get("tool_name") == "Agent" and isinstance(subagent_type, str) else None


def build_record(payload: Json, harness: str) -> Json:
    """One tool call's record, in schema order; absent values are left out."""
    response = payload.get("tool_response") or {}
    if not isinstance(response, dict):
        response = {}
    is_parent = payload.get("tool_name") in PARENT_TOOLS
    name = name_of(payload)
    args = args_of(payload)
    result = result_of(payload)
    child_id = response.get("agentId") if is_parent else None
    # A background subagent is still at work: its end and result come with its SubagentStop.
    background = is_background(response)
    record = {
        "v": SCHEMA_VERSION,
        "harness": harness,
        "at": _iso(datetime.now(timezone.utc)),
        "session": payload.get("session_id"),
        "agent_id": payload.get("agent_id"),
        "agent_type": payload.get("agent_type"),
        "tool_use_id": payload.get("tool_use_id"),
        "tool": tool_of(payload.get("tool_name") or ""),
        "name": clip(mask(str(name)), NAME_LIMIT) if name else name,
        "duration_ms": payload.get("duration_ms"),
        "ok": payload.get("hook_event_name") != "PostToolUseFailure",
        "child_agent_id": child_id,
        "child_agent_type": _child_agent_type(payload, response, child_id),
        "background": background or None,
        "branch": branch_of(payload.get("cwd") or os.getcwd()),
        "args": _args_text(args) if args else None,
        "result": clip(mask(result), RESULT_LIMIT) if result else None,
    }
    return {key: value for key, value in record.items() if value is not None}


def serialize(record: Json) -> str:
    """The record's JSON line, `result` and then `args` giving way until the line fits.

    The line is what `_json` makes it — ASCII alone — so its length is the byte count `serialize` bounds
    and the bytes the file holds, one count."""
    line = _json(record)
    fitted = dict(record)
    for key in ("result", "args"):
        while len(line.encode("utf-8")) > LINE_LIMIT and fitted.get(key):
            shorter = len(fitted[key]) // 2
            if shorter < 1:
                del fitted[key]
            else:
                fitted[key] = clip(fitted[key], shorter)
            line = _json(fitted)
    return line


def build_event_record(payload: Json, harness: str) -> Json:
    """A compaction, session start, turn end or subagent start or stop's record: a marker, not a
    call, so it carries no `tool`. A `SubagentStart` record names the child it opens in
    `child_agent_id`."""
    event = payload.get("hook_event_name")
    record = {
        "v": SCHEMA_VERSION,
        "harness": harness,
        "at": _iso(datetime.now(timezone.utc)),
        "session": payload.get("session_id"),
        "agent_id": payload.get("agent_id"),
        "event": payload.get("hook_event_name"),
        "trigger": payload.get("trigger"),
        "source": payload.get("source"),
    }
    model = payload.get("model")
    if event == "SessionStart" and isinstance(model, str) and model:
        record["model"] = clip(mask(model), NAME_LIMIT)
    if event == "SubagentStart":
        record.update(
            {
                "agent_type": payload.get("agent_type") or None,
                "child_agent_id": payload.get("agent_id"),
            }
        )
    if event == "SubagentStop":
        result = first_line(TOOLS_USED.sub("", str(payload.get("last_assistant_message") or "")))
        record.update(
            {
                "agent_type": payload.get("agent_type") or None,
                "result": clip(mask(result), RESULT_LIMIT) if result else None,
            }
        )
    return {key: value for key, value in record.items() if value is not None}


def session_file(directory: Path | str, session: object) -> Path:
    """The trace file for one session under `directory`, its id made path-safe.

    The store the profiler's readers read: the claude capture's, the harness `capture` runs."""
    safe = re.sub(r"[^\w.-]", "_", str(session))
    return Path(directory) / TRACE_DIR / f"{safe}.jsonl"


def session_stamp(directory: Path) -> Json:
    """A session-start record's stamp for the project at `directory`, its digest's manifest written:
    both `plan` and `directives`, each `None` where the project gives none, so the record carrying them
    governs the session's stamp. A failure is named on stderr and gives both `None`."""
    try:
        stamp, digests = read_stamp(directory)
        write_manifest(directory, digests)
    except Exception as error:  # the capture must never fail the call that fired it
        _logger.error("cannot stamp the session at %s: %r", directory, error)
        return {"plan": None, "directives": None}
    plan = stamp.get("plan")
    # `plan` is free text — the active plan's title — so it takes the mask; `directives` is a sha256 of
    # the per-file digests, matched by no credential pattern and corrupted by one, so it takes none.
    return {"plan": clip(mask(plan), NAME_LIMIT) if plan else None, "directives": stamp.get("directives")}


def capture(harness: str, text: str) -> Path | None:
    """Append one record for `text`, the hook payload, and return the file it landed in."""
    payload = json.loads(text)
    event = payload.get("hook_event_name")
    is_tool = event in TOOL_EVENTS
    if event not in CAPTURED_EVENTS or not payload.get("session_id"):
        return None
    if is_tool and not payload.get("tool_name"):
        return None
    directory = project_dir(payload.get("cwd") or os.getcwd())
    store = directory / TRACE_DIR
    store.mkdir(parents=True, exist_ok=True)
    file = session_file(directory, payload["session_id"])
    record = build_record(payload, harness) if is_tool else build_event_record(payload, harness)
    if event == "SessionStart":
        record.update(session_stamp(directory))
    # One small append per record keeps concurrent hooks from interleaving.
    with file.open("a", encoding="utf-8", errors="replace") as handle:
        handle.write(serialize(record) + "\n")
    child = launched_child(payload)
    target = header_target(payload) if child else None
    if child and target and target not in WHOLE_DOCUMENTS:
        write_dispatch_note(directory, package=target, agent_id=child)
    return file


def launched_child(payload: Json) -> str | None:
    """The child an `Agent` call's `PostToolUse` launched in the background, its response's `agentId`;
    None for any other payload, a call that waited on its child included. The note is written at the
    launch alone, once per dispatch."""
    if payload.get("tool_name") != "Agent" or payload.get("hook_event_name") != "PostToolUse":
        return None
    response = payload.get("tool_response")
    if not isinstance(response, dict) or response.get("status") != LAUNCHED:
        return None
    child = response.get("agentId")
    return child if isinstance(child, str) and child else None
