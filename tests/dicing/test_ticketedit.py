"""The `edit-plan-ticket` verb, driven through its `run`: the State cell's word and note, the
Dispatch cell's identifier and its idempotence, the status document read where it exists, and every
refusal the design's condition table names, each failing on the defect it closes.

Each case names the defect it fails on in its docstring. The verb's own defects: a refusal that
exits 0, a message on the wrong stream, an edit that writes a second file or a second cell.
"""

import fcntl
import json
import threading
from pathlib import Path

import pytest

from devpro.cli import build_parser
from devpro.doccheck import ticketedit

_TABLE = "| Package | State | Rating | Lifetime | Dispatch |\n|---|---|---|---|---|\n"
_ROWS = "| P1 | landed | expert | shipped | ses_a |\n| P2 | dispatchable | expert | shipped | |\n"
_PLAN = "# Plan\n\n## Status\n\n" + _TABLE + _ROWS


def _project(tmp_path: Path, *, plan: str = _PLAN, status: str | None = None, child: str | None = "ses_b") -> Path:
    """A project at tmp_path holding the plan, the status document where status names one, and an
    opencode store whose one record dispatches child where child names one."""
    root = tmp_path / "proj"
    (root / ".git").mkdir(parents=True)
    (root / "sub").mkdir()
    (root / "ACTIVE_PLAN.md").write_text(plan, encoding="utf-8")
    if status is not None:
        (root / "ACTIVE_PLAN_STATUS.md").write_text(status, encoding="utf-8")
    if child is not None:
        store = root / ".devpro-temp" / ".profiler-opencode"
        store.mkdir(parents=True)
        record = {
            "v": 5,
            "harness": "opencode",
            "at": "2026-01-01T00:00:00.000Z",
            "session": "ses_parent",
            "tool": "Agent",
            "child_agent_id": child,
        }
        (store / "ses_parent.jsonl").write_text(json.dumps(record) + "\n", encoding="utf-8")
    return root


def _run(root: Path, *args: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]):
    """The verb's exit status and its streams, run from the project's subdirectory."""
    monkeypatch.chdir(root / "sub")
    ns = build_parser().parse_args(["edit-plan-ticket", *args])
    status = ticketedit.run(ns, parser=build_parser())
    captured = capsys.readouterr()
    return status, captured.out, captured.err


def _status_document(root: Path) -> str:
    return (root / "ACTIVE_PLAN_STATUS.md").read_text(encoding="utf-8")


def _plan(root: Path) -> str:
    return (root / "ACTIVE_PLAN.md").read_text(encoding="utf-8")


def test_the_state_word_and_note_replace_the_state_cell(tmp_path, monkeypatch, capsys):
    """An edit in place: without the write, the State cell keeps its old word and note."""
    root = _project(tmp_path)
    status, out, err = _run(
        root, "P2", "--set-state=in-progress", "--note=dispatched", monkeypatch=monkeypatch, capsys=capsys
    )
    assert (status, err) == (0, "")
    assert out == "plan-ticket edited: P2 state: dispatchable -> in progress dispatched\n"
    assert "| P2 | in progress dispatched | expert | shipped | |\n" in _plan(root)
    assert "| P1 | landed | expert | shipped | ses_a |\n" in _plan(root)


def test_the_state_word_matches_without_regard_to_case(tmp_path, monkeypatch, capsys):
    """A state word matching without regard to case; the cell takes the form's spelling."""
    root = _project(tmp_path)
    status, _, err = _run(root, "P2", "--set-state=IN-PROGRESS", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, err) == (0, "")
    assert "| P2 | in progress | expert | shipped | |\n" in _plan(root)


def test_a_note_alone_keeps_the_state_word(tmp_path, monkeypatch, capsys):
    """A note alone: without the option's edit, the state word would be lost with the note."""
    root = _project(tmp_path)
    status, _, _ = _run(root, "P2", "--note=waiting", monkeypatch=monkeypatch, capsys=capsys)
    assert status == 0
    assert "| P2 | dispatchable waiting | expert | shipped | |\n" in _plan(root)


def test_the_dispatch_identifier_appends_and_the_second_leaves_the_cell_unchanged(tmp_path, monkeypatch, capsys):
    """The identifier appended once; the same identifier a second time leaves the cell as it stands —
    the idempotence the capture's resume invocation depends on."""
    root = _project(tmp_path)
    first, _, _ = _run(root, "P2", "--add-agent-id=ses_b", monkeypatch=monkeypatch, capsys=capsys)
    once = _plan(root)
    second, out, _ = _run(root, "P2", "--add-agent-id=ses_b", monkeypatch=monkeypatch, capsys=capsys)
    assert (first, second) == (0, 0)
    assert "| P2 | dispatchable | expert | shipped | ses_b |\n" in once
    assert _plan(root) == once
    assert out == "plan-ticket edited: P2 \n"


def test_the_identifier_appends_after_the_cells_identifiers(tmp_path, monkeypatch, capsys):
    """A second identifier appended after the cell's own, single spaces between them."""
    root = _project(tmp_path)
    status, _, _ = _run(root, "P1", "--add-agent-id=ses_b", monkeypatch=monkeypatch, capsys=capsys)
    assert status == 0
    assert "| P1 | landed | expert | shipped | ses_a ses_b |\n" in _plan(root)


def test_the_status_document_is_edited_where_it_exists(tmp_path, monkeypatch, capsys):
    """The status document holds the table and is the file written; without the reading, the plan's
    own copy would be edited and the reader's table left as it stood."""
    root = _project(tmp_path, status=_PLAN)
    status, _, _ = _run(root, "P2", "--set-state=landed", monkeypatch=monkeypatch, capsys=capsys)
    assert status == 0
    assert "| P2 | landed | expert | shipped | |\n" in _status_document(root)
    assert _plan(root) == _PLAN


def test_the_lockfile_is_removed_as_the_verb_exits(tmp_path, monkeypatch, capsys):
    """No lockfile outlives the run: a `.lock` left behind is the verb failing to clean up."""
    root = _project(tmp_path)
    _run(root, "P2", "--set-state=landed", monkeypatch=monkeypatch, capsys=capsys)
    assert list(root.glob("*.lock")) == []


@pytest.mark.parametrize(
    "args, message",
    [
        pytest.param(["P9", "--set-state=landed"], "no such package: P9\n", id="no-such-package"),
        pytest.param(["P2", "--set-state=done"], "not a state: done\n", id="not-a-state"),
        pytest.param(["P2", "--add-agent-id=ses_zzz"], "no such dispatch: ses_zzz\n", id="no-such-dispatch"),
    ],
)
def test_a_refusal_exits_1_naming_it_on_stderr(tmp_path, monkeypatch, capsys, args, message):
    """Each refusal row: without it the verb would edit on, or report on stdout, or exit 0; the file
    is left as it stood."""
    root = _project(tmp_path)
    status, out, err = _run(root, *args, monkeypatch=monkeypatch, capsys=capsys)
    assert (status, out, err) == (1, "", message)
    assert _plan(root) == _PLAN


def test_a_dispatch_is_a_child_the_stores_records_name_and_not_a_session(tmp_path, monkeypatch, capsys):
    """The refusal's boundary: a dispatch record's child is an identifier; the dispatching session's
    own id, which no record opens a dispatch by, is not."""
    root = _project(tmp_path)
    status, _, err = _run(root, "P2", "--add-agent-id=ses_parent", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, err) == (1, "no such dispatch: ses_parent\n")


def test_no_project_root_exits_2(tmp_path, monkeypatch, capsys):
    """No `.git` at or above the directory: the verb refuses rather than guess a root."""
    somewhere = tmp_path / "outside"
    somewhere.mkdir()
    monkeypatch.chdir(somewhere)
    ns = build_parser().parse_args(["edit-plan-ticket", "P2", "--set-state=landed"])
    status = ticketedit.run(ns, parser=build_parser())
    assert (status, capsys.readouterr().err) == (2, "no project root: run devpro edit-plan-ticket inside a project\n")


def test_an_unreadable_status_document_exits_2(tmp_path, monkeypatch, capsys):
    """A status document that cannot be read: the verb names it and exits 2 rather than edit the
    plan's copy of a table the reader does not read."""
    root = _project(tmp_path)
    (root / "ACTIVE_PLAN_STATUS.md").mkdir()
    status, out, err = _run(root, "P2", "--set-state=landed", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, out, err) == (2, "", f"cannot read: {root / 'ACTIVE_PLAN_STATUS.md'}\n")


@pytest.mark.parametrize(
    "args",
    [
        pytest.param(["P2"], id="no-option"),
        pytest.param(["P2", "--bogus"], id="unknown-option"),
    ],
)
def test_a_usage_error_exits_2(tmp_path, monkeypatch, capsys, args):
    """No option given, or an unknown one, is argparse's usage error and exit 2."""
    root = _project(tmp_path)
    monkeypatch.chdir(root / "sub")
    with pytest.raises(SystemExit) as exited:
        ticketedit.run(build_parser().parse_args(["edit-plan-ticket", *args]), parser=build_parser())
    assert exited.value.code == 2
    assert "usage:" in capsys.readouterr().err


def test_a_named_cell_the_table_lacks_a_column_for_is_refused(tmp_path, monkeypatch, capsys):
    """A table with no Dispatch column: `--add-agent-id` refuses rather than report an edit it did
    not make."""
    root = _project(
        tmp_path,
        plan="# Plan\n\n## Status\n\n| Package | State | Rating |\n|---|---|---|\n| P2 | dispatchable | expert |\n",
    )
    status, _, err = _run(root, "P2", "--add-agent-id=ses_b", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, err) == (1, "the status table has no Dispatch column: the row holds no such cell\n")


def test_a_table_whose_package_column_is_not_first_is_edited(tmp_path, monkeypatch, capsys):
    """The reader finds the Package column wherever the header puts it; without the header's own
    column, the verb refuses the row as no such package."""
    root = _project(
        tmp_path,
        plan="# Plan\n\n## Status\n\n| State | Package | Rating |\n|---|---|---|\n| dispatchable | P2 | expert |\n",
    )
    status, _, err = _run(root, "P2", "--set-state=landed", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, err) == (0, "")
    assert "| landed | P2 | expert |\n" in _plan(root)


def test_a_row_with_no_leading_pipe_keeps_its_other_cells(tmp_path, monkeypatch, capsys):
    """The reader reads a row with no leading `|`; without its own cell borders, the write counts one
    cell too many and overwrites the Rating cell."""
    root = _project(
        tmp_path,
        plan="# Plan\n\n## Status\n\n" + _TABLE + "P2 | dispatchable | expert | shipped | |\n",
    )
    status, _, err = _run(root, "P2", "--set-state=landed", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, err) == (0, "")
    assert "P2 | landed | expert | shipped | |\n" in _plan(root)


def test_a_diced_plans_table_in_a_leaf_is_edited_there(tmp_path, monkeypatch, capsys):
    """A diced plan with no status document holds its table in a leaf; without the write going to the
    file the reader read the row from, the verb refuses it as no such package."""
    root = _project(tmp_path)
    (root / "ACTIVE_PLAN.md").unlink()
    tree = root / "ACTIVE_PLAN"
    tree.mkdir()
    (tree / "entry-point.md").write_text("# Plan\n\nContents:\n\n- [Status](status.md)\n", encoding="utf-8")
    (tree / "status.md").write_text("## Status\n\n" + _TABLE + _ROWS, encoding="utf-8")
    status, _, err = _run(root, "P2", "--add-agent-id=ses_b", monkeypatch=monkeypatch, capsys=capsys)
    assert (status, err) == (0, "")
    assert "| P2 | dispatchable | expert | shipped | ses_b |\n" in (tree / "status.md").read_text(encoding="utf-8")


def test_a_run_starting_after_a_blocked_run_took_the_lock_waits_for_it(tmp_path, monkeypatch):
    """Three overlapping runs: the first holds the lock, the second blocks on it and takes it as the
    first exits. A third starting then must wait for the second; without the check that the lock
    held is still the lockfile's, the first run's removal leaves the second locking a file no third
    run opens, and the third takes a new lockfile at once."""
    path = str(tmp_path / "ACTIVE_PLAN.md")
    entering = threading.Event()
    flock = fcntl.flock

    def announced_flock(descriptor: int, operation: int) -> None:
        entering.set()
        flock(descriptor, operation)

    monkeypatch.setattr(fcntl, "flock", announced_flock)
    held = [threading.Event() for _ in range(3)]
    release = [threading.Event() for _ in range(3)]

    def holder(k: int) -> None:
        with ticketedit._locked(path):
            held[k].set()
            release[k].wait(10)

    threads = [threading.Thread(target=holder, args=(k,), daemon=True) for k in range(3)]
    try:
        threads[0].start()
        assert held[0].wait(10)
        entering.clear()
        threads[1].start()
        assert entering.wait(10)  # the second run has opened the first run's lockfile
        release[0].set()
        assert held[1].wait(10)
        threads[2].start()
        assert not held[2].wait(0.5)
        release[1].set()
        assert held[2].wait(10)
    finally:
        for event in release:
            event.set()
        for thread in threads:
            if thread.ident is not None:  # started
                thread.join(10)
