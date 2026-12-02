"""text/tree render• call rows• dispatch joins• durations"""

import json
from pathlib import Path

import pytest

from devpro.profiler.pages.presentation import clock, stamp
from devpro.profiler.pages.session import tree
from devpro.profiler.read import call_label
from devpro.profiler.values import _epoch_ms
from tests.conftest import page_data

from .conftest import (
    _dispatch_store,
    _fetch,
    _idle_store,
    _serve,
    _write_store,
)


def _tree(project: Path, *args: str) -> str:
    """What `devpro profiler tree args` prints run in `project`, called in-process: these tests pin
    the read and the render, and the wrapper's run of the verb is the capture suite's."""
    return tree(list(args), project)


def test_a_dispatch_row_reads_the_childs_own_end_and_run(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a dispatch row reads the firing cost as the child's
    span, or names a model the child never ran, or names an agent the child did not run.

    A parent's dispatch record and its child's store, whose empty-background idle comes 50 s after the
    dispatch: the page's call row takes the child's span, the agent its request named and the child's
    own model, in place of the acknowledgment's 500 ms, its input-derived kind and the parent's model.
    The dispatch record the store holds is unchanged — every fill is the read's."""
    project = tmp_path / "project"
    project.mkdir()
    _dispatch_store(project, "ses_parent", "2026-01-01T00:00:00.000Z", "ses_child")
    _idle_store(project, "ses_child", [("2026-01-01T00:00:50.000Z", 0)])
    dispatch = project / ".devpro-temp" / ".profiler-opencode" / "ses_parent.jsonl"
    before = dispatch.read_text(encoding="utf-8")

    page = _tree(project, "ses_parent", "--format", "html")

    [call] = page_data(page)["calls"]
    assert (call["dur"], call["model"]) == (50_000, "reaper/Qwen3.8-Flash-Next")
    assert dispatch.read_text(encoding="utf-8") == before


def test_an_intermediate_idle_fills_nothing(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: an intermediate idle truncates the child's span.

    A child that idles with a shell still running and idles again 20 s later with none: the join reads
    the latest empty-background idle, so the row's span is the 40 s to that last idle and not the first
    idle's 20 s or the background-laden idle's 30 s. A background-laden idle standing as the child's
    last record ends the child — the killed child's rule: the span reads to that idle, the store's last
    word on the run, and not the placeholder the acknowledgment carried."""
    project = tmp_path / "project"
    project.mkdir()
    _dispatch_store(project, "ses_parent", "2026-01-01T00:00:00.000Z", "ses_child")
    _dispatch_store(project, "ses_other", "2026-01-01T00:00:00.000Z", "ses_busy")
    _idle_store(
        project,
        "ses_child",
        [("2026-01-01T00:00:20.000Z", 0), ("2026-01-01T00:00:30.000Z", 1), ("2026-01-01T00:00:40.000Z", 0)],
    )
    _idle_store(project, "ses_busy", [("2026-01-01T00:00:30.000Z", 1)])

    for session, span in (("ses_parent", 40_000), ("ses_other", 30_000)):
        [call] = page_data(_tree(project, session, "--format", "html"))["calls"]
        assert (session, call["dur"]) == (session, span)


def _claude_session(project: Path, *records: dict) -> None:
    """Session `s-claude`'s claude store holding `records`, each a claude record of that session at
    second `at` past the hour."""
    store = project / ".devpro-temp" / ".profiler-claude"
    store.mkdir(parents=True, exist_ok=True)
    (store / "s-claude.jsonl").write_text(
        "".join(
            json.dumps(
                {
                    "v": 5,
                    "harness": "claude",
                    "session": "s-claude",
                    **record,
                    "at": f"2026-01-01T00:00:{record['at']:02d}.000Z",
                }
            )
            + "\n"
            for record in records
        ),
        encoding="utf-8",
    )


_BACKGROUND_LAUNCH = {
    "at": 1,
    "tool_use_id": "toolu_launch",
    "tool": "Agent",
    "name": "devpro:architect",
    "duration_ms": 7,
    "ok": True,
    "child_agent_id": "a1",
    "child_agent_type": "devpro:architect",
    "background": True,
    "result": '{"status":"async_launched","agentId":"a1"}',
}


def test_a_claude_background_launch_with_no_stop_ends_at_its_childs_last_call(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: an unstopped dispatch's row keeps the launch cost as
    its duration.

    A background launch of `a1` at second 1, 7 ms long, no `SubagentStop`, and a call `a1` recorded at
    second 5: the launch's row ends at that call, its span from the launch's start, 4.007 s."""
    project = tmp_path / "project"
    project.mkdir()
    _claude_session(
        project,
        _BACKGROUND_LAUNCH,
        {"at": 5, "agent_id": "a1", "tool_use_id": "toolu_read", "tool": "Read", "ok": True, "duration_ms": 100},
    )

    page = _tree(project, "s-claude", "--format", "html")

    [call] = [call for call in page_data(page)["calls"] if call["child"] == "a1"]
    assert call["dur"] == 4_007


def test_a_claude_child_with_a_start_and_no_calls_ends_at_its_launch(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a child with no calls ends at its own `SubagentStart`.

    A background launch of `a1` at second 1, 7 ms long, no `SubagentStop`, and `a1`'s `SubagentStart`
    at second 3, which carries `a1` in `agent_id` and no `tool`: the launch's row keeps its own end."""
    project = tmp_path / "project"
    project.mkdir()
    _claude_session(
        project,
        _BACKGROUND_LAUNCH,
        {
            "at": 3,
            "agent_id": "a1",
            "event": "SubagentStart",
            "agent_type": "devpro:architect",
            "child_agent_id": "a1",
        },
    )

    page = _tree(project, "s-claude", "--format", "html")

    [call] = [call for call in page_data(page)["calls"] if call["child"] == "a1"]
    assert call["dur"] == _BACKGROUND_LAUNCH["duration_ms"]


def test_an_opencode_dispatch_with_no_idle_ends_at_its_childs_last_call(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: an unstopped dispatch's row keeps the launch cost as
    its duration.

    An acknowledgment of `ses_child` at second 0 whose child's store holds calls at seconds 30 and 31
    and no idle: the row ends at the last call, 31 s, not the acknowledgment's 500 ms."""
    project = tmp_path / "project"
    project.mkdir()
    _dispatch_store(project, "ses_parent", "2026-01-01T00:00:00.000Z", "ses_child")
    _write_store(project, ".profiler-opencode", "ses_child", "2026-01-01T00:00:30.000Z", harness="opencode", records=2)

    [call] = page_data(_tree(project, "ses_parent", "--format", "html"))["calls"]
    assert call["dur"] == 31_000


def test_a_claude_child_agent_id_groups_no_session(tmp_path: Path) -> None:
    """A claude store whose record's `child_agent_id` equals another session's id: the feed draws that
    session as a stranger, top-level, its entry carrying no `dispatcher`, and the claude page's call
    renders its name with no child-page link. Claude's `child_agent_id` is an agent id, and claude
    records its subagents' calls in the parent's file — grouping on it draws a page no session stands
    behind."""
    project = tmp_path / "project"
    project.mkdir()
    (project / ".git").mkdir()
    (project / ".devpro-temp").mkdir()
    _write_store(
        project,
        ".profiler-claude",
        "s-claude",
        "2026-01-01T00:00:00.000Z",
        harness="claude",
        records=1,
        extra={"tool": "Agent", "name": "devpro-coder", "child_agent_id": "s-named"},
    )
    _write_store(project, ".profiler-claude", "s-named", "2026-01-01T00:00:05.000Z", harness="claude")

    with _serve(cwd=project) as url:
        feed = json.loads(_fetch(f"{url}api/traces"))
        page = _fetch(f"{url}page/s-claude")

    assert [entry["id"] for entry in feed] == ["s-claude", "s-named"]
    assert not any("dispatcher" in entry for entry in feed)
    assert page_data(page)["calls"][0]["child"] == "s-named"
    assert page_data(page)["calls"][0]["childPage"] is None


@pytest.mark.parametrize(
    "name, shown",
    [
        pytest.param("devpro-coder", "coder (agent)", id="set-prefix"),
        pytest.param("devpro:coder", "coder (agent)", id="plugin-namespace"),
        pytest.param("reviewer", "reviewer (agent)", id="plain"),
        pytest.param("devpro-", "agent", id="prefix-alone"),
    ],
)
def test_a_rendered_call_label_drops_the_set_prefix(name: str, shown: str) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is a tree line rendering the record's name as stored,
    `devpro-coder (agent)` or claude's `devpro:coder (agent)`, repeating the plugin's namespace on
    every dispatch a reader already knows is the devpro set's.

    The label drops `devpro-` or `devpro:` at the render of an Agent call and keeps every other name as
    recorded; a name that is the prefix alone renders as no name, which is the call's kind."""
    assert call_label("Agent", name) == shown


def test_a_call_that_is_not_an_agent_keeps_its_recorded_name() -> None:
    """`clauses.TEST_PRECONDITION`: the defect is an unconditional drop, a Bash command recorded as
    `devpro-check-plan` rendering as `check-plan (Bash)` — the page misstating the command that ran,
    whose name merely begins the way the set's agent names do.

    The drop is the Agent tool's: every other tool's name is rendered as recorded."""
    assert call_label("Bash", "devpro-tool") == "devpro-tool (Bash)"
    assert call_label("Skill", "devpro-docdicer") == "devpro-docdicer (skill)"


def test_the_text_tree_draws_a_moment_in_the_machines_zone(kolkata: None) -> None:
    """`clauses.TEST_PRECONDITION`: the defect is the text tree's time column and session stamps
    reading UTC — a reader four and a half hours ahead sees a call at midnight as `18:30:00` of the
    day before.

    The zone is pinned with `TZ` and read through `time.tzset`, the machine's zone being whatever the
    runner carries; Asia/Kolkata's half-hour offset also fails a formatter that drops the minutes."""
    midnight = _epoch_ms("2026-01-01T00:00:00.000Z")
    assert midnight is not None
    assert clock(midnight) == "05:30:00"
    assert stamp(midnight) == "2026-01-01 05:30:00"
