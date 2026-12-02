"""The Python reader over the record fixture set, `tests/fixtures/profiler-records/`: the stores the
shipped `profiler.ts` writes, which `tests/profiler/opencode-capture.test.ts` holds it to, read here
through `devpro/profiler/read.py`."""

import shutil
from pathlib import Path

from devpro.profiler.read import child_episodes, joined_session, read_sessions, running_dispatches
from devpro.profiler.values import SCHEMA_VERSION
from tests.fixtures import fixture_file

# The running set `capture/`'s records derive: the dispatches no close ends, in no particular order.
# A dispatch's run ends by a close or by the child's last record being an idle: the capture writes no
# close, so `ses_ended`, its dispatcher's idle naming another child, and `ses_runner`, its own last
# record an idle, stand open; `ses_running`'s last record is its call, the parent's second idle into
# no child's store, and it stands open with `ses_unstarted`, acknowledged and never started.
CAPTURE_SET_RUNNING = [
    "ses_background",
    "ses_ended",
    "ses_grandchild",
    "ses_plan_a",
    "ses_plan_b",
    "ses_plan_c",
    "ses_plan_d",
    "ses_plan_e",
    "ses_runner",
    "ses_running",
    "ses_unstarted",
]


def _root(tmp_path: Path, fixture_set: str) -> Path:
    """A project root whose opencode store holds the fixture set `fixture_set`'s files."""
    shutil.copytree(fixture_file("profiler-records") / fixture_set, tmp_path / ".devpro-temp" / ".profiler-opencode")
    return tmp_path


def test_the_reader_reads_the_fields_the_capture_writes(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a field the TS capture writes under one name and the Python
    reader reads under another — `plan_target`, an idle's `background`, `agent_type` or `model`, the
    `resume` event — which both sides' own tests pass, each over its own picture of the record.

    Read through `read.py`, the capture's stores give the running set the board draws: the dispatches no
    close ends and whose child's last record is no idle, each with the target its brief's header line
    named and the session that dispatched it; `ses_output`'s resumed run closed by its own
    empty-background idle; the child's idles stamped with the agent and model its request named; and a
    dispatch row joined to its child's end. Every record carries the reader's schema version."""
    root = _root(tmp_path, "capture")
    sessions = read_sessions(root)

    assert {record["v"] for session in sessions for record in session["records"]} == {SCHEMA_VERSION}
    running = {dispatch.id: dispatch for dispatch in running_dispatches(root)}
    assert sorted(running) == CAPTURE_SET_RUNNING
    assert [running[child].plan_target for child in ("ses_plan_a", "ses_plan_b", "ses_plan_c", "ses_plan_d")] == [
        "P3",
        None,
        "design",
        "plan",
    ]
    assert (running["ses_grandchild"].session, running["ses_grandchild"].name) == ("ses_runner", "devpro-python-coder")
    episode = child_episodes(sessions)[("opencode", "ses_child")]
    assert (episode["agent_type"], episode["model"]) == ("devpro-go-coder", "reaper/Qwen3.8-Flash-Next")
    dispatcher = next(session for session in sessions if session["id"] == "ses_capture")
    rows = joined_session(dispatcher, sessions)["records"]
    [row] = [record for record in rows if record.get("child_agent_id") == "ses_output"]
    # The row's span is the child's: from the acknowledgment to the resumed run's idle.
    assert row["duration_ms"] == 23_000


def test_the_close_set_tests_each_close_against_its_dispatch_s_resumes(tmp_path: Path) -> None:
    """The close-set's rule as the reader computes it: the closes accumulate, each tested against the
    resumes of its dispatch, and no close against another.

    `a-child`'s store holds the discovery the resolver writes and then a resume the capture writes for
    the same child, later than the discovery: the reader (`read.py`'s `_ended`) tests the close against
    the run's resumes, so the resume reopens it and the dispatch runs again. The precedence reading this
    guards against — a `discovered` close ending the dispatch unconditionally, the synthetic close
    surviving a resume that follows it — would leave `a-child` ended.

    `b-child`'s store holds a discovery then a newer `ended`, and no resume: the closes accumulate and
    the dispatch ends. The precedence reading this guards against — the close-set reading the earliest
    close, a newer `ended` losing to an earlier discovery — would leave `b-child` running."""
    running = {dispatch.id for dispatch in running_dispatches(_root(tmp_path, "close-set"))}
    assert "a-child" in running
    assert "b-child" not in running
