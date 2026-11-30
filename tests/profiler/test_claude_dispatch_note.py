"""The claude capture over the launch `PostToolUse` a live background `Agent` dispatch delivered: the
payload `claude-launch-fixture.json` holds, its `tool_input` and `tool_response` as the host sent them."""

import json
import subprocess
from pathlib import Path

from .conftest import _HERE, _run

_FIXTURE = json.loads((_HERE / "claude-launch-fixture.json").read_text(encoding="utf-8"))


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
