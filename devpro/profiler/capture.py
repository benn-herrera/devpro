"""The capture: one hook payload in, one record appended to the harness's store.

The claude hook runs this through the installation's wrapper (`<wrapper> profiler capture claude`); the
opencode plugin writes the same records itself. Neither a failed capture nor a missing toolchain may
block the call that fired it, so `cli`'s capture path reads a bounded payload, silences the child's
stdout and exits 0 on every path.
"""

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict, cast

from devpro.doccheck.ticketedit import Edit, EditError, apply_edit

from .directives import read_stamp, write_manifest
from .read import SUBAGENT_START, WHOLE_DOCUMENTS, plan_target, read_trace
from .values import (
    ARGS_LIMIT,
    CAPTURED_EVENTS,
    DEFAULT_AGENT,
    DISPATCH_START_EVENT,
    HANDBACK,
    LAUNCHED,
    LINE_LIMIT,
    MAIN,
    NAME_LIMIT,
    PARENT_TOOLS,
    RESULT_LIMIT,
    SCHEMA_VERSION,
    SECRET_KEY,
    STAMP_READ_RECORDS,
    TOOL_EVENTS,
    TRACE_DIR,
    TRANSCRIPT_TAIL_BYTES,
    Json,
    _is_number,
    _iso,
    _json,
    _number,
    _without_jsonl,
    branch_of,
    clip,
    earliest_stamp,
    first_line,
    mask,
    one_line,
    project_dir,
    read_json,
    read_text,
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


def usage_by_tool_use(message: Json) -> dict[str, int | float]:
    """tool_use id -> context tokens, for one assistant message."""
    found: dict[str, int | float] = {}
    usage = message.get("usage")
    if not usage or not isinstance(message.get("content"), list):
        return found
    total = (
        _number(usage.get("input_tokens"))
        + _number(usage.get("cache_read_input_tokens"))
        + _number(usage.get("cache_creation_input_tokens"))
    )
    for part in message["content"]:
        if isinstance(part, dict) and part.get("type") == "tool_use" and part.get("id"):
            found[part["id"]] = total
    return found


def subagent_transcript(main: Path | str, agent_id: str) -> Path:
    """A subagent's transcript, beside its session's: `<session>/subagents/agent-<id>.jsonl`."""
    return _without_jsonl(main) / "subagents" / f"agent-{agent_id}.jsonl"


def subagent_metadata(main: Path | str, agent_id: str) -> Path:
    """A subagent's metadata file, beside its transcript: `<session>/subagents/agent-<id>.meta.json`,
    which Claude Code writes before the child's transcript and which names the dispatching call's
    `toolUseId`."""
    return subagent_transcript(main, agent_id).with_name(f"agent-{agent_id}.meta.json")


def tool_use_facts(payload: Json) -> Json:
    """What the assistant message holding this call's tool_use states: its `context_tokens` — how full
    the calling context was when the model asked for the call — and its `model`, each present only
    where that line states it.

    The line is read from the tail of Claude Code's transcript, the subagent's where the call ran in
    one, and parsed once: both facts come off the same message. The transcript format is Claude Code's
    own and undocumented, so any miss leaves the keys out."""
    try:
        if not payload.get("transcript_path") or not payload.get("tool_use_id"):
            return {}
        file = (
            subagent_transcript(payload["transcript_path"], payload["agent_id"])
            if payload.get("agent_id")
            else Path(payload["transcript_path"])
        )
        size = file.stat().st_size
        length = min(size, TRANSCRIPT_TAIL_BYTES)
        with file.open("rb") as handle:
            handle.seek(size - length)
            text = handle.read(length).decode("utf-8", "replace")
    except (OSError, ValueError, TypeError):
        return {}
    for line in reversed(text.split("\n")):
        if payload["tool_use_id"] not in line:
            continue
        message = _assistant_message(line)
        if message is None:
            continue
        found = usage_by_tool_use(message).get(payload["tool_use_id"])
        if found is not None:
            return {"context_tokens": found, **_model_of(message)}
    return {}


def _assistant_message(line: str) -> Json | None:
    """The `message` an assistant transcript line carries, or `None` where the line parses to none."""
    try:
        entry = json.loads(line)
    except ValueError:
        return None
    message = entry.get("message") if isinstance(entry, dict) else None
    return message if isinstance(message, dict) else None


def _model_of(message: Json) -> Json:
    """The model an assistant message names, masked and clipped as a record's name is, or no key where
    the message names none."""
    model = message.get("model")
    return {"model": clip(mask(model), NAME_LIMIT)} if isinstance(model, str) and model else {}


def transcript_files(records: list[Json]) -> list[Json]:
    """Every transcript a trace names: main's, recorded on SessionStart, and each subagent's beside it."""
    files = []
    named: list[str] = []
    for record in records:
        name = record.get("transcript")
        if name and name not in named:
            named.append(name)
    for main in named:
        files.append({"ctx": MAIN, "file": Path(main)})
        directory = _without_jsonl(main) / "subagents"
        try:
            names = sorted(path.name for path in directory.iterdir())
        except OSError:
            names = []
        for name in names:
            agent = re.match(r"^agent-(.+)\.jsonl$", name)
            if agent:
                files.append({"ctx": agent.group(1), "file": directory / name})
    return files


def fill_context_tokens(records: list[Json]) -> list[Json]:
    """Calls recorded without `context_tokens` get them from the transcripts at render time, if those
    files still exist: an async hook can run before Claude Code flushes the transcript."""
    missing = [
        record
        for record in records
        if record.get("tool") and record.get("tool_use_id") and record.get("context_tokens") is None
    ]
    if not missing:
        return records
    found: dict[str, int | float] = {}
    for entry in transcript_files(records):
        text = read_text(entry["file"])
        if text is None:
            continue
        for line in text.split("\n"):
            if '"tool_use"' not in line:
                continue
            message = _assistant_message(line)
            if message is not None:
                found.update(usage_by_tool_use(message))
    return [
        (
            {**record, "context_tokens": found[record["tool_use_id"]]}
            if record.get("tool") and record.get("context_tokens") is None and record.get("tool_use_id") in found
            else record
        )
        for record in records
    ]


def spent_tokens(text: str) -> Json | None:
    """What a context spent, summed over its model calls.

    Each call sends the whole history again: what the prompt cache already held is `cached`, the rest
    (plain input and cache writes) is `new`, and the reply is `out`. They cost different amounts, so
    they stay apart. One response can span several transcript lines with the same message id."""
    seen: set[str] = set()
    spend: Json = {"new": 0, "cached": 0, "out": 0, "calls": 0}
    for line in text.split("\n"):
        if '"usage"' not in line:
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if not isinstance(entry, dict) or entry.get("type") != "assistant":
            continue
        message = entry.get("message")
        if not isinstance(message, dict) or not message.get("usage"):
            continue
        if message.get("id"):
            if message["id"] in seen:
                continue
            seen.add(message["id"])
        usage = message["usage"]
        spend["new"] += _number(usage.get("input_tokens")) + _number(usage.get("cache_creation_input_tokens"))
        spend["cached"] += _number(usage.get("cache_read_input_tokens"))
        spend["out"] += _number(usage.get("output_tokens"))
        spend["calls"] += 1
    return spend if spend["calls"] else None


def spent_by_child(payload: Json, child_id: str | None) -> Json | None:
    """What a subagent had spent when its parent's call came back, from the subagent's transcript."""
    if not payload.get("transcript_path") or not child_id:
        return None
    text = read_text(subagent_transcript(payload["transcript_path"], child_id))
    return None if text is None else spent_tokens(text)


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
# The tool input field each dispatching tool carries its text in: an `Agent` call's brief, a
# `SendMessage` follow-up's message.
DISPATCH_TEXT_FIELDS = {"Agent": "prompt", "SendMessage": "message"}


def header_target(payload: Json) -> str | None:
    """The plan target an `Agent` call's brief or a `SendMessage` call's message names on its header
    line, None where it names none. A first line opening with `HEADER_WORD` that is no header line is
    named on stderr."""
    field = DISPATCH_TEXT_FIELDS.get(payload.get("tool_name") or "")
    if field is None:
        return None
    text = (payload.get("tool_input") or {}).get(field)
    line = first_line(text if isinstance(text, str) else "")
    found = DISPATCH_HEADER.match(line)
    if found is None and line.startswith(HEADER_WORD):
        print(f"no header line, so no note for the call {payload.get('tool_use_id')}: {line}", file=sys.stderr)
    return plan_target(found.group(1)) if found else None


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
    print(f"cannot write the note for {package} {agent_id}: {reason}", file=sys.stderr)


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


def _resumed_child(payload: Json) -> str | None:
    """The child a `SendMessage` call resumes: its `to`, at the call's `PostToolUse` alone — a failed
    call resumes nothing."""
    if payload.get("tool_name") != "SendMessage" or payload.get("hook_event_name") != "PostToolUse":
        return None
    tool_input = payload.get("tool_input")
    to = tool_input.get("to") if isinstance(tool_input, dict) else None
    return to if isinstance(to, str) and to else None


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
    resumed = _resumed_child(payload)
    # A background subagent is still at work: its end, result and spend come with its SubagentStop.
    background = is_background(response)
    spent = None if background else spent_by_child(payload, child_id)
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
        "resumes": resumed,
        "background": background or None,
        "plan_target": header_target(payload) if child_id or resumed else None,
        "child_spend": spent,
        "tokens": response.get("totalTokens") if _is_number(response.get("totalTokens")) else None,
        **tool_use_facts(payload),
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


def build_dispatch_start_record(payload: Json, harness: str) -> Json:
    """An `Agent` call's `PreToolUse` record: the call's `tool_use_id` and the target its brief's
    header line names, written before the child starts so the child's `SubagentStart` can read the
    target. It opens nothing: it carries no `tool`, no `agent_id` and no `child_agent_id`."""
    record = {
        "v": SCHEMA_VERSION,
        "harness": harness,
        "at": _iso(datetime.now(timezone.utc)),
        "session": payload.get("session_id"),
        "event": payload.get("hook_event_name"),
        "tool_use_id": payload.get("tool_use_id"),
        "plan_target": header_target(payload),
    }
    return {key: value for key, value in record.items() if value is not None}


def started_target(payload: Json, store: Path) -> str | None:
    """The plan target of the child a `SubagentStart` payload names: the child's metadata file names
    the dispatching call's `toolUseId`, and `store`'s `PreToolUse` record carrying that id holds the
    target. A missing or unreadable metadata file, one with no `toolUseId`, or no such record is named
    on stderr, and the child carries no target; the child's transcript is not read.

    A resumed start — a child whose `SubagentStart` `store` already holds — carries no target and
    names nothing: its metadata file still names the launching call, whose target a resume may have
    replaced."""
    child = str(payload.get("agent_id"))
    if any(
        record.get("event") == SUBAGENT_START and record.get("child_agent_id") == child for record in read_trace(store)
    ):
        return None
    transcript = payload.get("transcript_path")
    metadata = read_json(subagent_metadata(transcript, child)) if isinstance(transcript, str) else None
    if not isinstance(metadata, dict):
        miss = "no readable metadata file"
    elif not isinstance(metadata.get("toolUseId"), str):
        miss = "no toolUseId in its metadata file"
    else:
        call = metadata["toolUseId"]
        opening = next(
            (
                record
                for record in read_trace(store)
                if record.get("event") == DISPATCH_START_EVENT and record.get("tool_use_id") == call
            ),
            None,
        )
        if opening is not None:
            return plan_target(opening.get("plan_target"))
        miss = f"no PreToolUse record for {call}"
    print(f"cannot read the dispatch target for {child}: {miss}", file=sys.stderr)
    return None


def build_event_record(payload: Json, harness: str, *, store: Path) -> Json:
    """A compaction, session start, turn end or subagent start or stop's record: a marker, not a
    call, so it carries no `tool`.

    A `Stop` record carries `background_agents`, the ids of the `subagent` entries of the payload's
    `background_tasks` — the session's in-flight tasks — and no field where the payload carries no
    such list. A `SubagentStart` record names the child it opens in `child_agent_id` and its target,
    read through `started_target` from `store`, the session's store."""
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
        "context_tokens": payload.get("context_tokens") if _is_number(payload.get("context_tokens")) else None,
        "transcript": payload.get("transcript_path") if event == "SessionStart" else None,
    }
    tasks = payload.get("background_tasks")
    if event == "Stop" and isinstance(tasks, list):
        record["background_agents"] = [
            task["id"]
            for task in tasks
            if isinstance(task, dict) and task.get("type") == "subagent" and isinstance(task.get("id"), str)
        ]
    if event == "SubagentStart":
        record.update(
            {
                "agent_type": payload.get("agent_type") or None,
                "child_agent_id": payload.get("agent_id"),
                "plan_target": started_target(payload, store),
            }
        )
    if event == "SubagentStop":
        text = read_text(payload.get("agent_transcript_path"))
        spent = spent_tokens(text) if text is not None else None
        result = first_line(TOOLS_USED.sub("", str(payload.get("last_assistant_message") or "")))
        record.update(
            {
                "agent_type": payload.get("agent_type") or None,
                "spend": spent,
                "result": clip(mask(result), RESULT_LIMIT) if result else None,
            }
        )
    return {key: value for key, value in record.items() if value is not None}


def session_file(directory: Path | str, session: object) -> Path:
    """The trace file for one session under `directory`, its id made path-safe.

    The store the profiler's readers read: the claude capture's, the harness `capture` runs."""
    safe = re.sub(r"[^\w.-]", "_", str(session))
    return Path(directory) / TRACE_DIR / f"{safe}.jsonl"


class CaptureStamp(TypedDict, total=False):
    """A record's operational-context stamp: `plan` the plan it started under, `directives` the digest
    of the directives in force, each left out where the project gave the capture nothing for it."""

    plan: str
    directives: str


def stored_stamp(file: Path) -> CaptureStamp | None:
    """The stamp the session's store already holds, read off its earliest-`at` record that carries one;
    `None` where the store holds no stamped record.

    The stamp is the whole of that record's two fields, `plan` and `directives` — a field it lacks is
    absent from the copy, never filled in later — so the session's stamp is its first record's and
    every later record copies it. A store holding records and no stamp is one written before the stamp,
    and its records are read as unstamped, never freshly stamped beside them; a store whose first
    `STAMP_READ_RECORDS` records hold no stamp carrying an `at` is read that way too, so the window
    decides the answer and never fresh-stamps beside a store it could not read whole. The selection
    is `values.earliest_stamp`'s, the one the page and the feed read a session's stamp by."""
    text = read_text(file) or ""
    window: list[Json] = []
    for read, line in enumerate(text.split("\n")):
        if read >= STAMP_READ_RECORDS:
            break
        try:
            record = json.loads(line) if line else None
        except ValueError:
            continue
        if isinstance(record, dict) and ({"plan", "directives"} & set(record)):
            window.append(record)
    found = earliest_stamp(window)
    return cast(CaptureStamp, found) if found else None


def session_stamp(file: Path, directory: Path) -> CaptureStamp:
    """The stamp a record being written to `file` carries: the store's own where it holds a stamped
    record, nothing where it holds records and no stamp — a store written before the stamp — and the
    project's state at `directory` where it holds none yet: the session's first record.

    The stamp's manifest is written on every path, from the per-file digests recomputed from the files as
    they stand, so a digest copied off a store whose manifest is gone gains one; that manifest may
    postdate the digest it is keyed by (The operational-context stamp). The copy leaves the store's
    fields as the store stated them: the digest fresh today never displaces one taken at the session's
    start. Taken once per session, so a plan that moves or a directive edited mid-session changes no
    later record."""
    held = stored_stamp(file) if file.exists() else None
    fresh, digests = read_stamp(directory)
    write_manifest(directory, digests)
    if file.exists():
        return held or {}
    state: CaptureStamp = {}
    if isinstance(fresh.get("plan"), str):
        state["plan"] = fresh["plan"]
    if isinstance(fresh.get("directives"), str):
        state["directives"] = fresh["directives"]
    return state


def capture(harness: str, text: str) -> Path | None:
    """Append one record for `text`, the hook payload, and return the file it landed in."""
    payload = json.loads(text)
    event = payload.get("hook_event_name")
    is_tool = event in TOOL_EVENTS
    if event not in CAPTURED_EVENTS or not payload.get("session_id"):
        return None
    if is_tool and not payload.get("tool_name"):
        return None
    if event == DISPATCH_START_EVENT and payload.get("tool_name") != "Agent":
        return None
    directory = project_dir(payload.get("cwd") or os.getcwd())
    store = directory / TRACE_DIR
    store.mkdir(parents=True, exist_ok=True)
    file = session_file(directory, payload["session_id"])
    stamp = session_stamp(file, directory)
    if is_tool:
        record = build_record(payload, harness)
    elif event == DISPATCH_START_EVENT:
        record = build_dispatch_start_record(payload, harness)
    else:
        record = build_event_record(payload, harness, store=file)
    # One small append per record keeps concurrent hooks from interleaving.
    with file.open("a", encoding="utf-8", errors="replace") as handle:
        handle.write(serialize({**record, **stamp}) + "\n")
    # The verb refuses a child no store records, so the note follows the record's append; a record
    # naming no child — the `PreToolUse` one — writes none.
    target = record.get("plan_target")
    child = record.get("child_agent_id") or record.get("resumes")
    if target and target not in WHOLE_DOCUMENTS and child:
        write_dispatch_note(directory, package=target, agent_id=child)
    return file
