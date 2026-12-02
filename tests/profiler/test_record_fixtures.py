"""The Python reader over the record fixture set, `tests/fixtures/profiler-records/`: the stores the
shipped `profiler.ts` writes, which `tests/profiler/opencode-capture.test.ts` holds it to, read here
through `devpro/profiler/read.py`."""

import shutil
from pathlib import Path

from devpro.profiler.read import child_episodes, joined_session, read_sessions
from devpro.profiler.values import SCHEMA_VERSION
from tests.fixtures import fixture_file


def _root(tmp_path: Path, fixture_set: str) -> Path:
    """A project root whose opencode store holds the fixture set `fixture_set`'s files."""
    shutil.copytree(fixture_file("profiler-records") / fixture_set, tmp_path / ".devpro-temp" / ".profiler-opencode")
    return tmp_path


def test_the_reader_reads_the_fields_the_capture_writes(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a field the TS capture writes under one name and the Python
    reader reads under another — an idle's `background`, `agent_type` or `model` — which both sides'
    own tests pass, each over its own picture of the record.

    Read through `read.py`, the capture's stores give the child's idles stamped with the agent and
    model its request named, and a dispatch row joined to its child's end: `ses_output`'s resumed run
    closed by its own empty-background idle. Every record carries the reader's schema version."""
    root = _root(tmp_path, "capture")
    sessions = read_sessions(root)

    assert {record["v"] for session in sessions for record in session["records"]} == {SCHEMA_VERSION}
    episode = child_episodes(sessions)[("opencode", "ses_child")]
    assert (episode["agent_type"], episode["model"]) == ("devpro-go-coder", "reaper/Qwen3.8-Flash-Next")
    dispatcher = next(session for session in sessions if session["id"] == "ses_capture")
    rows = joined_session(dispatcher, sessions)["records"]
    [row] = [record for record in rows if record.get("child_agent_id") == "ses_output"]
    # The row's span is the child's: from the acknowledgment to the resumed run's idle.
    assert row["duration_ms"] == 23_000
