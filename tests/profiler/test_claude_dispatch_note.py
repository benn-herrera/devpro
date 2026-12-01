"""The claude capture over the launch `PostToolUse` a live background `Agent` dispatch delivered: the
payload `claude-launch-fixture.json` holds, its `tool_input` and `tool_response` as the host sent them."""

import json
import re
import subprocess
from pathlib import Path

import pytest

from .conftest import _HERE, _PACKAGE_ROOT, _run

_FIXTURE = json.loads((_HERE / "claude-launch-fixture.json").read_text(encoding="utf-8"))
_CHILD = _FIXTURE["tool_response"]["agentId"]
_PLAN = "# Plan\n\n## Status\n\n| Package | State | Dispatch |\n|---|---|---|\n| P7 | in progress | |\n"


def _project(tmp_path: Path) -> Path:
    """A git project whose status document holds the P7 row with an empty Dispatch cell."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    (project / "ACTIVE_PLAN.md").write_text(_PLAN, encoding="utf-8")
    (project / "ACTIVE_PLAN_STATUS.md").write_text(_PLAN, encoding="utf-8")
    return project


def _launch(prompt: str) -> str:
    """The observed launch payload with its brief replaced by prompt."""
    return json.dumps({**_FIXTURE, "tool_input": {**_FIXTURE["tool_input"], "prompt": prompt}})


def _records(project: Path) -> list[dict]:
    trace = project / ".devpro-temp" / ".profiler-claude" / f"{_FIXTURE['session_id']}.jsonl"
    return [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]


def test_the_claude_capture_reads_the_child_and_the_brief_off_the_observed_launch(
    tmp_path: Path, _wrapper: Path
) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the capture's claude path reading the launch shape the
    host delivers wrongly — the child's id not taken from `tool_response.agentId`, the launch not seen
    as background, or the brief's header line not recovered from `tool_input.prompt` — so a note write
    built on the record would join no dispatch, or the wrong one.

    Each expected value is read off the fixture, the observed payload, so the test fails where the
    capture's reading and the host's shape part, never where the fixture's values change."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=json.dumps(_FIXTURE))

    assert done.returncode == 0, done.stderr
    trace = project / ".devpro-temp" / ".profiler-claude" / f"{_FIXTURE['session_id']}.jsonl"
    [record] = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]
    brief = _FIXTURE["tool_input"]["prompt"]
    header = next(line for line in brief.splitlines() if line.strip())
    assert record["tool_use_id"] == _FIXTURE["tool_use_id"]
    assert record["child_agent_id"] == _FIXTURE["tool_response"]["agentId"]
    assert record["child_agent_type"] == _FIXTURE["tool_input"]["subagent_type"]
    assert record["background"] is True
    assert record["args"].endswith(header)


@pytest.mark.parametrize(
    "lead", [pytest.param("", id="first-line"), pytest.param("\n  \n\t\n", id="after-blank-lines")]
)
def test_the_launch_writes_the_dispatch_note_into_the_packages_row(tmp_path: Path, _wrapper: Path, lead: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defects: a capture that writes the note before the record
    stands — the verb then finds no dispatch by the child's id and refuses, so the cell stays empty —
    and one that reads the header line only off the brief's first line, missing it behind blank
    lines, as the header line's form allows."""
    project = _project(tmp_path)

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_launch(lead + _FIXTURE["tool_input"]["prompt"]))

    assert done.returncode == 0, done.stderr
    assert done.stderr == ""
    assert f"| P7 | in progress | {_CHILD} |\n" in (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8")
    [record] = _records(project)
    assert record["plan_target"] == "P7"


def test_a_verb_refusal_is_named_on_stderr_and_the_record_stands(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a verb failure dropped silently — the note absent and
    nothing saying why — or raised out of the capture, losing the record or failing the hook."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", "devpro-dispatch: P99")

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_launch(brief))

    assert done.returncode == 0
    assert "no such package: P99" in done.stderr
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN
    [record] = _records(project)
    assert record["child_agent_id"] == _CHILD


def test_a_target_of_any_unspaced_text_reaches_the_verb(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the capture judging a header line's target by its own
    narrower shape than a package ID's — a letter to open with — so `1` is dropped silently, never
    reaching the verb, whose refusal is the one judgment of a target no row holds."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", "devpro-dispatch: 1")

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_launch(brief))

    assert done.returncode == 0
    assert "no such package: 1" in done.stderr
    [record] = _records(project)
    assert record["plan_target"] == "1"


@pytest.mark.parametrize("header", ["devpro-dispatch P7", "devpro-dispatch: P7 now"])
def test_a_header_line_that_does_not_parse_is_named_on_stderr(tmp_path: Path, _wrapper: Path, header: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a brief whose first non-blank line opens with
    `devpro-dispatch` but is no header line leaves its dispatch unjoined with nothing saying why."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", header)

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_launch(brief))

    assert done.returncode == 0
    assert header in done.stderr
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN
    [record] = _records(project)
    assert "plan_target" not in record


def test_the_note_is_written_as_the_child_starts(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the note is written only at the `Agent` call's
    `PostToolUse`, which a foreground call reaches once its child has returned, so the dispatch's dot
    is never live while it runs.

    The `Agent` call's `PreToolUse`, its brief naming P7, then the child's `SubagentStart`, its
    metadata file naming that call's `toolUseId`: P7's Dispatch cell carries the child's id with no
    `Agent` payload captured."""
    project = _project(tmp_path)
    session = _FIXTURE["session_id"]
    transcript = tmp_path / "transcripts" / f"{session}.jsonl"
    subagents = transcript.parent / session / "subagents"
    subagents.mkdir(parents=True)
    (subagents / "agent-a1.meta.json").write_text(
        json.dumps({"agentType": "general-purpose", "toolUseId": "toolu_start", "requestShape": "foreground"}),
        encoding="utf-8",
    )
    common = {"session_id": session, "transcript_path": str(transcript), "cwd": str(project)}
    pre_tool_use = {
        **common,
        "hook_event_name": "PreToolUse",
        "tool_name": "Agent",
        "tool_input": {**_FIXTURE["tool_input"], "run_in_background": False},
        "tool_use_id": "toolu_start",
    }
    start = {**common, "hook_event_name": "SubagentStart", "agent_id": "a1", "agent_type": "general-purpose"}

    for payload in (pre_tool_use, start):
        done = _run(_wrapper, "capture", "claude", cwd=project, stdin=json.dumps(payload))
        assert (done.returncode, done.stderr) == (0, "")

    assert "| P7 | in progress | a1 |\n" in (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8")


def test_a_resume_s_header_line_targets_its_record_and_writes_its_note(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a resume's record carries no target and writes no
    note, so a dispatch resumed under a package never joins its row.

    The child launched under `design`, then a `SendMessage` resuming it whose message opens with
    `devpro-dispatch: P7`: the `SendMessage` record carries P7 and P7's row carries the child."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", "devpro-dispatch: design")
    resume = {
        "session_id": _FIXTURE["session_id"],
        "cwd": str(project),
        "hook_event_name": "PostToolUse",
        "tool_name": "SendMessage",
        "tool_input": {"to": _CHILD, "summary": "follow-up", "message": "devpro-dispatch: P7\nWork the package."},
        "tool_use_id": "toolu_send",
    }

    for stdin in (_launch(brief), json.dumps(resume)):
        done = _run(_wrapper, "capture", "claude", cwd=project, stdin=stdin)
        assert (done.returncode, done.stderr) == (0, "")

    [_, sent] = _records(project)
    assert (sent["resumes"], sent["plan_target"]) == (_CHILD, "P7")
    assert f"| P7 | in progress | {_CHILD} |\n" in (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8")


def test_a_resumed_start_carries_no_target(tmp_path: Path, _wrapper: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a resumed start re-copies the launch's target — its
    metadata file still names the launching call — restoring the target a resume replaced.

    The `Agent` call's `PreToolUse` naming P7, the child's `SubagentStart`, then a second
    `SubagentStart` for the same child: the second record carries no target and names nothing on
    stderr."""
    project = _project(tmp_path)
    session = _FIXTURE["session_id"]
    transcript = tmp_path / "transcripts" / f"{session}.jsonl"
    subagents = transcript.parent / session / "subagents"
    subagents.mkdir(parents=True)
    (subagents / "agent-a1.meta.json").write_text(json.dumps({"toolUseId": "toolu_start"}), encoding="utf-8")
    common = {"session_id": session, "transcript_path": str(transcript), "cwd": str(project)}
    pre_tool_use = {
        **common,
        "hook_event_name": "PreToolUse",
        "tool_name": "Agent",
        "tool_input": _FIXTURE["tool_input"],
        "tool_use_id": "toolu_start",
    }
    start = {**common, "hook_event_name": "SubagentStart", "agent_id": "a1", "agent_type": "general-purpose"}

    for payload in (pre_tool_use, start, start):
        done = _run(_wrapper, "capture", "claude", cwd=project, stdin=json.dumps(payload))
        assert (done.returncode, done.stderr) == (0, "")

    [_, first, resumed] = _records(project)
    assert first["plan_target"] == "P7"
    assert "plan_target" not in resumed


@pytest.mark.parametrize("target", ["design", "plan"])
def test_a_whole_document_target_is_recorded_and_runs_no_verb(tmp_path: Path, _wrapper: Path, target: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a `design` or `plan` target left off the record — the
    board's column-header dots read it from there alone — or handed to the verb, which has no row for
    it and refuses."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", f"devpro-dispatch: {target}")

    done = _run(_wrapper, "capture", "claude", cwd=project, stdin=_launch(brief))

    assert (done.returncode, done.stderr) == (0, "")
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN
    [record] = _records(project)
    assert record["plan_target"] == target


def test_the_header_line_is_one_text_capture_and_profiler_ts_carry() -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the claude capture and the opencode capture each
    carry the header line's pattern, so an edit to one alone leaves the two harnesses joining
    different briefs, or naming different malformed lines. Each side's literals — the pattern and the
    word a malformed line opens with — are read from its own source and held to agree."""
    capture = (_PACKAGE_ROOT / "devpro" / "profiler" / "capture.py").read_text(encoding="utf-8")
    profiler_ts = (_PACKAGE_ROOT / "devpro" / "harnesses" / "resources" / "opencode" / "profiler.ts").read_text(
        encoding="utf-8"
    )
    python = re.search(r'^DISPATCH_HEADER = re\.compile\(r"(.*)"\)$', capture, re.MULTILINE)
    typescript = re.search(r"^const DISPATCH_HEADER = /(.*)/$", profiler_ts, re.MULTILINE)
    python_word = re.search(r'^HEADER_WORD = "(.*)"$', capture, re.MULTILINE)
    typescript_word = re.search(r'^const HEADER_WORD = "(.*)"$', profiler_ts, re.MULTILINE)
    assert python is not None, 'capture.py carries no `DISPATCH_HEADER = re.compile(r"…")` literal'
    assert typescript is not None, "profiler.ts carries no `const DISPATCH_HEADER = /…/` literal"
    assert python_word is not None, 'capture.py carries no `HEADER_WORD = "…"` literal'
    assert typescript_word is not None, 'profiler.ts carries no `const HEADER_WORD = "…"` literal'

    assert python.group(1) == typescript.group(1)
    assert python_word.group(1) == typescript_word.group(1)
