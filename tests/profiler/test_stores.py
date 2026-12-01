"""list_sessions• read_sessions• copy-as-no-store• the claude dispatch's closing record"""

import json
import shutil
from pathlib import Path

import pytest

from devpro.profiler import read
from devpro.profiler.read import joined_session, list_sessions, read_sessions, running_dispatches

from .conftest import _claude_store, _stop_at, _write_store


def test_the_readers_read_a_copy_of_a_store_as_no_store_at_all(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`: a copy of a store beside it reads twice — both of the profiler's
    readers, `list_sessions` and `read_sessions`, listing the one recorded session once per store the
    `.profiler-*` glob matched, which is the doubled rows the served index drew.

    A store and a copy of it under one project, then a directory of no store's name beside them: each
    reader reads the session once, names the copied directory unreadable to neither, and a directory
    nothing wrote is read by neither — a name is a store only where it is exactly the one a harness's
    capture writes."""
    project = tmp_path / "project"
    project.mkdir()
    store = _write_store(project, ".profiler-claude", "s-only", "2026-01-01T00:00:00.000Z", harness="claude")
    shutil.copytree(store, project / ".devpro-temp" / ".profiler-claude-copy")
    (project / ".devpro-temp" / ".profiler-claude-old").mkdir()
    (project / ".devpro-temp" / ".profiler-broken").mkdir()

    assert [session["id"] for session in list_sessions(project)] == ["s-only"]
    assert [session["id"] for session in read_sessions(project)] == ["s-only"]


def test_a_claude_dispatch_ends_at_its_stop(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect (R1): the closing matcher reads the `SubagentStop`'s
    parent session id, so a claude dispatch's id — the opening `Agent` call's `child_agent_id` — never
    matches the ended set, and every claude dispatch shows running forever.

    A claude `Agent` call opening a child keeps the dispatch running until that child's `SubagentStop`,
    whose own `agent_id` is the child's id the call named: the stop ends it, the derivation leaving no
    claude dispatch running. Without the fix the dispatch still runs past its stop."""
    project = tmp_path / "project"
    _claude_store(
        project,
        "s-parent",
        "2026-01-01T00:00:00.000Z",
        extra={"tool": "Agent", "name": "devpro-coder", "agent_type": "devpro-coder", "child_agent_id": "a1"},
    )
    assert [dispatch.id for dispatch in running_dispatches(project)] == ["a1"]

    _stop_at(project, "s-parent", "2026-01-01T00:00:02.000Z", "a1")
    assert running_dispatches(project) == []


def test_two_claude_dispatches_close_in_opening_order(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect (R1): a claude dispatch never closes, so two of one
    session and one agent type — the case the old session-and-type match conflated — keep running past
    both their stops rather than closing at their own.

    Two `Agent` calls of one agent type open `a-first` then `a-second`, their `SubagentStops` appended
    after: both run in opening order, the palette's first and second; `a-first`'s stop leaves
    `a-second` running in its opening place, and `a-second`'s stop leaves none. Without the fix neither
    closes and the set never shrinks."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-claude"
    store.mkdir(parents=True)
    openings = [
        ("2026-01-01T00:00:01.000Z", "a-first"),
        ("2026-01-01T00:00:02.000Z", "a-second"),
    ]
    (store / "s-parent.jsonl").write_text(
        "".join(
            json.dumps(
                {
                    "v": 5,
                    "harness": "claude",
                    "at": at,
                    "session": "s-parent",
                    "tool": "Agent",
                    "name": "devpro-coder",
                    "agent_type": "devpro-coder",
                    "child_agent_id": child,
                    "ok": True,
                }
            )
            + "\n"
            for at, child in openings
        ),
        encoding="utf-8",
    )
    running = running_dispatches(project)
    assert [(dispatch.id, dispatch.hue) for dispatch in running] == [("a-first", 1), ("a-second", 2)]

    _stop_at(project, "s-parent", "2026-01-01T00:00:03.000Z", "a-first")
    assert [dispatch.id for dispatch in running_dispatches(project)] == ["a-second"]

    _stop_at(project, "s-parent", "2026-01-01T00:00:04.000Z", "a-second")
    assert running_dispatches(project) == []


def _claude_records(project: Path, *records: dict) -> None:
    """Appends `records` to session `s-parent`'s claude store, each a claude record of that session at
    second `at` past the hour — the capture's shape, the fields the read takes."""
    store = project / ".devpro-temp" / ".profiler-claude"
    store.mkdir(parents=True, exist_ok=True)
    with (store / "s-parent.jsonl").open("a", encoding="utf-8") as trace:
        for record in records:
            at = f"2026-11-30T07:00:{record['at']:02d}.000Z"
            trace.write(json.dumps({"v": 5, "harness": "claude", "session": "s-parent", **record, "at": at}) + "\n")


def _launch(at: int, **fields: object) -> dict:
    """A background `Agent` launch of `a1`, as `a08049d02d207388a`'s launch record stands."""
    return {
        "at": at,
        "tool_use_id": f"toolu_launch_{at}",
        "tool": "Agent",
        "name": "devpro:architect",
        "duration_ms": 7,
        "ok": True,
        "child_agent_id": "a1",
        "child_agent_type": "devpro:architect",
        "background": True,
        **fields,
    }


def _subagent_stop(at: int) -> dict:
    return {"at": at, "agent_id": "a1", "event": "SubagentStop", "agent_type": "devpro:architect"}


def _subagent_start(at: int, **fields: object) -> dict:
    return {
        "at": at,
        "agent_id": "a1",
        "event": "SubagentStart",
        "agent_type": "devpro:architect",
        "child_agent_id": "a1",
        **fields,
    }


def _send_message(at: int) -> dict:
    return {"at": at, "tool_use_id": f"toolu_send_{at}", "tool": "SendMessage", "ok": True, "resumes": "a1"}


def _stop(at: int, **fields: object) -> dict:
    return {"at": at, "event": "Stop", **fields}


def _running(project: Path) -> list[tuple[str, str]]:
    return [(dispatch.id, dispatch.at) for dispatch in running_dispatches(project)]


_LAUNCHED = "2026-11-30T07:00:01.000Z"


@pytest.mark.parametrize(
    "resumes",
    [
        pytest.param((_subagent_start, _send_message), id="both-signals"),
        pytest.param((_subagent_start,), id="subagent-start-alone"),
        pytest.param((_send_message,), id="send-message-alone"),
    ],
)
def test_a_resumed_claude_dispatch_runs_again(tmp_path: Path, resumes: tuple) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: every `SubagentStop` ends its claude dispatch
    unconditionally, so a dispatch continued with `SendMessage` reads as ended after its first stop
    while it works again (`a08049d02d207388a`'s records).

    A launch of `a1` and its stop, then the resume — the child's `SubagentStart`, the `SendMessage`
    record naming it, or both: `a1` runs again, ranked at its launch. A later stop ends it; the
    session's `Stop` omitting it and then a second resume reopen it once more."""
    project = tmp_path / "project"
    _claude_records(
        project, _launch(1), _subagent_stop(2), *(resume(3 + index) for index, resume in enumerate(resumes))
    )
    assert _running(project) == [("a1", _LAUNCHED)]

    _claude_records(project, _subagent_stop(10))
    assert _running(project) == []

    _claude_records(
        project, _stop(11, background_agents=[]), *(resume(12 + index) for index, resume in enumerate(resumes))
    )
    assert _running(project) == [("a1", _LAUNCHED)]


def test_a_dead_claude_run_closes_at_its_sessions_stop(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a claude run an API error ends writes no
    `SubagentStop`, so it reads as running for good (`a108d4b282730e66a`'s records).

    A launch of `a1` with no stop, then the session's `Stop` whose `background_agents` is empty: `a1`
    is ended. A `Stop` naming `a1`, a `Stop` carrying no `background_agents`, and a `Stop` before the
    launch each close nothing."""
    project = tmp_path / "project"
    _claude_records(project, _stop(0, background_agents=[]), _launch(1), _stop(2, background_agents=["a1"]), _stop(3))
    assert _running(project) == [("a1", _LAUNCHED)]

    _claude_records(project, _stop(4, background_agents=[]))
    assert _running(project) == []


def test_a_claude_dispatch_opens_as_its_child_starts(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a claude dispatch opens only on its `Agent` record, which
    a foreground call writes once the child has returned, so the dispatch never shows while it runs.

    The child's `SubagentStart` record and a call of the child's, no `Agent` record: `a1` runs, with
    the start's target and type. Once the foreground `Agent` record stands it is the same one
    dispatch, opened at the start; its `SubagentStop` ends it."""
    project = tmp_path / "project"
    _claude_records(
        project,
        _subagent_start(1, agent_type="general-purpose", plan_target="plan"),
        {
            "at": 2,
            "agent_id": "a1",
            "agent_type": "general-purpose",
            "tool_use_id": "toolu_read",
            "tool": "Read",
            "ok": True,
        },
    )
    [dispatch] = running_dispatches(project)
    assert (dispatch.id, dispatch.plan_target, dispatch.name) == ("a1", "plan", "general-purpose")

    foreground = _launch(3, name="general-purpose", child_agent_type="general-purpose", plan_target="plan")
    del foreground["background"]
    _claude_records(project, foreground)
    assert _running(project) == [("a1", "2026-11-30T07:00:01.000Z")]

    _claude_records(project, _subagent_stop(4))
    assert _running(project) == []


def test_a_start_whose_lookup_missed_leaves_the_launchs_target(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the latest record naming a child sets its target even
    where it carries none, so a resume's `SubagentStart` whose lookup missed clears the target the
    launch named.

    A launch of `a1` naming `BD3`, its stop, then a `SubagentStart` for `a1` carrying no target: `a1`
    runs, its target `BD3`."""
    project = tmp_path / "project"
    _claude_records(project, _launch(1, plan_target="BD3"), _subagent_stop(2), _subagent_start(3))
    [dispatch] = running_dispatches(project)
    assert (dispatch.id, dispatch.plan_target) == ("a1", "BD3")


def test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect (the killed child, found live): a child that idled with
    background work listed and never woke — the idle its store's last record — kept its dispatch
    running forever, the episode contract reading a background-listed idle as no episode's end.

    An opencode dispatch's child idles with `background: 1` as its store's last record: the idle ends
    it — the agent loop finished and nothing followed to wake it. A record after the idle (the wake)
    leaves the dispatch running, the idle no longer last, until a falsy-background idle or a final
    idle closes it."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    opener = {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:00.000Z",
        "session": "s-parent",
        "tool": "subagent",
        "name": "devpro-coder",
        "child_agent_id": "c1",
        "ok": True,
    }
    (store / "s-parent.jsonl").write_text(json.dumps(opener) + "\n", encoding="utf-8")
    idle_with_work = {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:02.000Z",
        "session": "c1",
        "event": "experimental.idle",
        "background": 1,
    }
    (store / "c1.jsonl").write_text(
        json.dumps(
            {
                "v": 5,
                "harness": "opencode",
                "at": "2026-01-01T00:00:01.000Z",
                "session": "c1",
                "tool": "shell",
                "ok": True,
            }
        )
        + "\n"
        + json.dumps(idle_with_work)
        + "\n",
        encoding="utf-8",
    )
    assert running_dispatches(project) == []

    (store / "c1.jsonl").open("a", encoding="utf-8").write(
        json.dumps(
            {
                "v": 5,
                "harness": "opencode",
                "at": "2026-01-01T00:00:03.000Z",
                "session": "c1",
                "tool": "shell",
                "ok": True,
            }
        )
        + "\n"
    )
    assert [dispatch.id for dispatch in running_dispatches(project)] == ["c1"]


def test_a_child_acknowledged_twice_opens_one_dispatch(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the derivation opens one dispatch per acknowledgment
    record, so a child the capture acknowledged twice — a follow-up's second acknowledgment standing in
    a store written before the resume-record capture — derives two running cards for one dispatch,
    identical in name, session, model and hue, where the leaf states a dispatch is identified by its
    child's id.

    One opencode parent store holds two acknowledgment records of one child, `c1`, at two distinct
    `at`s, no resume record, no idle record; the child's store holds no closer. The one dispatch's card
    is the earliest acknowledgment's `at`, the collapse's opening. Without the fix the read returns two
    cards."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    opener = {
        "v": 5,
        "harness": "opencode",
        "session": "s-parent",
        "tool": "subagent",
        "name": "devpro-coder",
        "child_agent_id": "c1",
        "ok": True,
    }
    (store / "s-parent.jsonl").write_text(
        json.dumps({**opener, "at": "2026-01-01T00:00:02.000Z"})
        + "\n"
        + json.dumps({**opener, "at": "2026-01-01T00:00:00.000Z"})
        + "\n",
        encoding="utf-8",
    )
    (store / "c1.jsonl").write_text("", encoding="utf-8")

    assert [(dispatch.id, dispatch.at) for dispatch in running_dispatches(project)] == [
        ("c1", "2026-01-01T00:00:00.000Z")
    ]


def test_a_discovery_event_closes_a_dispatch_the_records_close_nothing(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect — the close-set's membership: a child whose records
    close nothing, the capture writing no `ended` record for it and no idle following, keeps its
    dispatch running forever, the board drawing a ghost, the read holding the zombie resolver's
    discovery event as no close-set member.

    This test pins that membership. An opencode dispatch whose child's store holds a call and the
    resolver's discovery event, an event and no tool beside the call's, its `session` the child's id
    and its `at` the comparison's moment: the close-set reads the discovery and the dispatch is ended.
    Read without the close, the call stands as the store's last record and the dispatch runs."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    (store / "s-parent.jsonl").write_text(json.dumps(_opener()) + "\n", encoding="utf-8")
    call = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:01.000Z", "session": "c1", "tool": "shell"}
    (store / "c1.jsonl").write_text(json.dumps(call) + "\n", encoding="utf-8")
    assert [dispatch.id for dispatch in running_dispatches(project)] == ["c1"]

    discovered = {
        "v": 5,
        "harness": "opencode",
        "session": "c1",
        "at": "2026-01-01T00:00:02.000Z",
        "event": "discovered",
    }
    (store / "c1.jsonl").open("a", encoding="utf-8").write(json.dumps(discovered) + "\n")

    assert running_dispatches(project) == []


def test_the_earliest_close_is_the_one_the_read_takes(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the read takes whichever close its close-set meets last,
    so a discovery the resolver wrote after the capture's `ended` record — the reconciliation's window
    running into the next resolver cycle — dates the dispatch's end later than the record that ended it.

    The child's store holds the capture's `ended` record and, three seconds later, a discovery event:
    both are closes, and the read's rule over close-set members takes the earliest. Neither is an
    episode, so the join reads the child's idles alone and the store holds none: the dispatch's span
    stays the acknowledgment's firing cost, 500 ms. A read that took the discovery — the later close —
    dates the end at its own moment and reads the span as the 5 s; a read that filled the episode map
    with the `ended` record reads it as the 2 s."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    (store / "s-parent.jsonl").write_text(json.dumps(_opener()) + "\n", encoding="utf-8")
    ended = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:02.000Z", "session": "c1", "event": "ended"}
    discovered = {
        "v": 5,
        "harness": "opencode",
        "session": "c1",
        "at": "2026-01-01T00:00:05.000Z",
        "event": "discovered",
    }
    (store / "c1.jsonl").write_text(json.dumps(ended) + "\n" + json.dumps(discovered) + "\n", encoding="utf-8")

    [session] = [session for session in read_sessions(project) if session["id"] == "s-parent"]
    [record] = joined_session(session, read_sessions(project))["records"]
    assert (running_dispatches(project), record["duration_ms"]) == ([], 500)


def _opener() -> dict:
    """One opencode dispatch record: the acknowledgment the capture's `execute.after` writes for an
    `Agent` call, its `child_agent_id` the child's session."""
    return {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:00.000Z",
        "session": "s-parent",
        "tool": "Agent",
        "name": "devpro-coder",
        "child_agent_id": "c1",
        "duration_ms": 500,
    }


def test_an_opencode_dispatch_ends_at_the_captures_ended_record(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the capture writes the `ended` record where the host's
    active map no longer lists a child whose store holds records, and the read kept the dispatch
    running — no close-set member read the record, so a child the host had ended showed as running.

    An opencode dispatch's child holds a call and the capture's `ended` record, an event and no tool,
    its `session` the child's id: the dispatch is ended, and a resume record after the close reopens it
    — the read's reopen reaching a close as it reaches an idle's."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    opener = {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:00.000Z",
        "session": "s-parent",
        "tool": "subagent",
        "name": "devpro-coder",
        "child_agent_id": "c1",
        "ok": True,
    }
    (store / "s-parent.jsonl").write_text(json.dumps(opener) + "\n", encoding="utf-8")
    call = {
        "v": 5,
        "harness": "opencode",
        "at": "2026-01-01T00:00:01.000Z",
        "session": "c1",
        "tool": "shell",
        "ok": True,
    }
    ended = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:02.000Z", "session": "c1", "event": "ended"}
    (store / "c1.jsonl").write_text(json.dumps(call) + "\n" + json.dumps(ended) + "\n", encoding="utf-8")
    assert running_dispatches(project) == []

    resume = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:03.000Z", "session": "c1", "event": "resume"}
    (store / "c1.jsonl").open("a", encoding="utf-8").write(json.dumps(resume) + "\n")
    assert [dispatch.id for dispatch in running_dispatches(project)] == ["c1"]


def test_a_resumed_child_reopens_its_dispatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a resumed child stays read as ended — the read holds
    the child's last idle final and never reopens the dispatch, so the board loses a running dispatch
    that is actually working.

    An opencode dispatch whose child idled and ended, its store's last record that idle; then the
    follow-up's return writes the child's next run's opening — the resume record, an event and no
    tool, its `session` the child's id, as the idle record is — into the child's store. The dispatch
    runs again, from the same opening: its `at` is the acknowledgment's, so the reopen re-ranks
    nothing. A resume is one the child's store holds wherever the record stands, so the dispatch
    reopens with no record after it — as no second dispatch record is written — and the resumed run's
    empty-background idle closes it once more.

    The reopen is the read's alone to make: blinded to it, the closing record before the last resume
    stands as the end, and the dispatch is not running."""
    project = tmp_path / "project"
    store = project / ".devpro-temp" / ".profiler-opencode"
    store.mkdir(parents=True)
    (store / "s-parent.jsonl").write_text(
        json.dumps(
            {
                "v": 5,
                "harness": "opencode",
                "at": "2026-01-01T00:00:00.000Z",
                "session": "s-parent",
                "tool": "subagent",
                "name": "devpro-coder",
                "child_agent_id": "c1",
                "ok": True,
            }
        )
        + "\n",
        encoding="utf-8",
    )
    first_end = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:02.000Z", "session": "c1", "background": 0}
    (store / "c1.jsonl").write_text(json.dumps({**first_end, "event": "experimental.idle"}) + "\n", encoding="utf-8")
    assert running_dispatches(project) == []

    resume = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:03.000Z", "session": "c1", "event": "resume"}
    (store / "c1.jsonl").open("a", encoding="utf-8").write(json.dumps(resume) + "\n")
    [reopened] = running_dispatches(project)
    assert (reopened.id, reopened.at) == ("c1", "2026-01-01T00:00:00.000Z")

    resumed_end = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:04.000Z", "session": "c1", "background": 0}
    (store / "c1.jsonl").open("a", encoding="utf-8").write(
        json.dumps({**resumed_end, "event": "experimental.idle"}) + "\n"
    )
    assert running_dispatches(project) == []

    # The resumed run is the one the reopen leaves open: blinded to the resume, the read ends it at the
    # first run's idle and nothing is running.
    later = {"v": 5, "harness": "opencode", "at": "2026-01-01T00:00:06.000Z", "session": "c1", "event": "resume"}
    (store / "c1.jsonl").open("a", encoding="utf-8").write(json.dumps(later) + "\n")
    assert [dispatch.id for dispatch in running_dispatches(project)] == ["c1"]
    with monkeypatch.context() as blind:
        blind.setattr(read, "_reopened", lambda *_args: None)
        assert running_dispatches(project) == []
