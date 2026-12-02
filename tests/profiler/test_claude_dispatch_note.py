"""The claude capture over the launch `PostToolUse` a live background `Agent` dispatch delivered: the
payload `claude-launch-fixture.json` holds, its `tool_input` and `tool_response` as the host sent them."""

import json
import re
import subprocess
from pathlib import Path

import pytest

from .conftest import _HERE, _PACKAGE_ROOT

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


def _launch(prompt: str) -> dict:
    """The observed launch payload with its brief replaced by prompt."""
    return {**_FIXTURE, "tool_input": {**_FIXTURE["tool_input"], "prompt": prompt}}


def _records(project: Path) -> list[dict]:
    trace = project / ".devpro-temp" / ".profiler-claude" / f"{_FIXTURE['session_id']}.jsonl"
    return [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines() if line]


def test_the_claude_capture_reads_the_child_and_the_brief_off_the_observed_launch(tmp_path: Path, captured) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the capture's claude path reading the launch shape the
    host delivers wrongly — the child's id not taken from `tool_response.agentId`, the launch not seen
    as background, or the brief's header line not recovered from `tool_input.prompt` — so a note write
    built on the record would join no dispatch, or the wrong one.

    Each expected value is read off the fixture, the observed payload, so the test fails where the
    capture's reading and the host's shape part, never where the fixture's values change."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)

    captured(project, _FIXTURE)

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
def test_the_launch_writes_the_dispatch_note_into_the_packages_row(tmp_path: Path, captured, lead: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defects: a capture that writes the note before the record
    stands — the verb then finds no dispatch by the child's id and refuses, so the cell stays empty —
    and one that reads the header line only off the brief's first line, missing it behind blank
    lines, as the header line's form allows."""
    project = _project(tmp_path)

    [stderr] = captured(project, _launch(lead + _FIXTURE["tool_input"]["prompt"]))

    assert stderr == ""
    assert f"| P7 | in progress | {_CHILD} |\n" in (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8")


def test_a_call_that_did_not_launch_in_the_background_writes_no_note(tmp_path: Path, captured) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a foreground call's return writes a second, late note.

    The launch payload with its response a foreground return — the child's id and its result, no
    `async_launched` status: the record stands, and P7's Dispatch cell stays empty."""
    project = _project(tmp_path)
    returned = {**_FIXTURE, "tool_response": {"status": "completed", "agentId": _CHILD, "content": []}}

    assert captured(project, returned) == [""]
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN
    [record] = _records(project)
    assert record["child_agent_id"] == _CHILD


def test_a_verb_refusal_is_named_on_stderr_and_the_record_stands(tmp_path: Path, captured) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a verb failure dropped silently — the note absent and
    nothing saying why — or raised out of the capture, losing the record or failing the hook."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", "devpro-dispatch: P99")

    [stderr] = captured(project, _launch(brief))

    assert "no such package: P99" in stderr
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN
    [record] = _records(project)
    assert record["child_agent_id"] == _CHILD


def test_a_target_of_any_unspaced_text_reaches_the_verb(tmp_path: Path, captured) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the capture judging a header line's target by its own
    narrower shape than a package ID's — a letter to open with — so `1` is dropped silently, never
    reaching the verb, whose refusal is the one judgment of a target no row holds."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", "devpro-dispatch: 1")

    [stderr] = captured(project, _launch(brief))

    assert "no such package: 1" in stderr


@pytest.mark.parametrize("header", ["devpro-dispatch P7", "devpro-dispatch: P7 now"])
def test_a_header_line_that_does_not_parse_is_named_on_stderr(tmp_path: Path, captured, header: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a brief whose first non-blank line opens with
    `devpro-dispatch` but is no header line leaves its dispatch unjoined with nothing saying why."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", header)

    [stderr] = captured(project, _launch(brief))

    assert header in stderr
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN


@pytest.mark.parametrize("target", ["design", "plan"])
def test_a_whole_document_target_runs_no_verb(tmp_path: Path, captured, target: str) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a `design` or `plan` target handed to the verb, which
    has no row for it and refuses."""
    project = _project(tmp_path)
    brief = _FIXTURE["tool_input"]["prompt"].replace("devpro-dispatch: P7", f"devpro-dispatch: {target}")

    assert captured(project, _launch(brief)) == [""]
    assert (project / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8") == _PLAN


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
