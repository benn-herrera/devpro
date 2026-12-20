"""`devpro edit-plan-ticket`: the cells and rows it edits, its refusals, and its lock."""

import fcntl
import os
import threading
from collections.abc import Callable
from pathlib import Path

import pytest

from tests.logcheck import Logged

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# Messages copied from the SPEC leaf edit-plan-ticket.
EDITED = "plan-ticket edited: {package} "
NO_STATUS_TABLE = "no status table: {file}"
NO_SUCH_PACKAGE = "no such package: {package}"
PACKAGE_EXISTS = "package exists: {package}"
PACKAGE_SPACE = "package ID holds a space: {package}"
NOT_A_STATE = "not a state: {word}"
NOT_A_RATING = "not a rating: {word}"
NO_COLUMN = "the status table has no {column} column: the row holds no such cell"

HEADER = "| STATE | Package | notes | Rating | Dispatch | Lifetime |"
RULE = "|---|---|---|---|---|---|"
ROWS = {
    "P1": "| drafted | P1 | first note | mechanical | a0 | persistent |",
    "P2": "| dispatchable | P2 | second note | expert | a1 | shipped |",
    "P3": "| landed | P3 |  | mechanical |  | persistent |",
}
LAST_PACKAGE = "P3"


def _status_section(header: str = HEADER, rule: str = RULE, rows: list[str] | None = None) -> str:
    """A `## Status` section holding the status table, with prose before and after it."""
    table_rows = list(ROWS.values()) if rows is None else rows
    lines = [
        "## Status",
        "",
        "Prose before the table.",
        "",
        header,
        rule,
        *table_rows,
        "",
        "Prose after the table.",
        "",
    ]
    return "\n".join(lines)


PLAN = "# Plan\n\nIntro prose.\n\n" + _status_section()
DICED_ENTRY_POINT = "# Plan\n\nIntro prose.\n\nContents:\n\n- [Status](status.md)\n"

# Each layout: the files it writes, and which of them holds the status table the verb edits.
LAYOUTS = {
    "plan": ({"ACTIVE_PLAN.md": PLAN}, "ACTIVE_PLAN.md"),
    "status-document": ({"ACTIVE_PLAN.md": PLAN, "ACTIVE_PLAN_STATUS.md": PLAN}, "ACTIVE_PLAN_STATUS.md"),
    "diced": (
        {"ACTIVE_PLAN/entry-point.md": DICED_ENTRY_POINT, "ACTIVE_PLAN/status.md": _status_section()},
        "ACTIVE_PLAN/status.md",
    ),
}


def _project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, files: dict[str, str]) -> None:
    """tmp_path made the project root, holding files, and the current directory."""
    (tmp_path / ".git").mkdir()
    for name, text in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    monkeypatch.chdir(tmp_path)


def _files(root: Path) -> dict[Path, bytes]:
    return {path: path.read_bytes() for path in root.rglob("*") if path.is_file()}


def _cells(line: bytes) -> list[str]:
    """A table row's cells, split on `|` and stripped."""
    return [cell.strip() for cell in line.decode("utf-8").rstrip("\n").split("|")[1:-1]]


@pytest.mark.parametrize(
    ("layout", "package", "options", "expected_cells"),
    [
        pytest.param(
            "plan",
            "P1",
            ["--set-state=In-Progress"],
            ["in progress", "P1", "first note", "mechanical", "a0", "persistent"],
            id="set-state",
        ),
        pytest.param(
            "plan",
            "P1",
            ["--rating=EXPERT"],
            ["drafted", "P1", "first note", "expert", "a0", "persistent"],
            id="rating",
        ),
        pytest.param(
            "plan", "P1", ["--note="], ["drafted", "P1", "", "mechanical", "a0", "persistent"], id="note-emptied"
        ),
        pytest.param(
            "plan",
            "P2",
            ["--add-agent-id=a1"],
            ["dispatchable", "P2", "second note", "expert", "a1", "shipped"],
            id="agent-id-already-carried",
        ),
        pytest.param(
            "plan",
            "P1",
            ["--add-agent-id=a1"],
            ["drafted", "P1", "first note", "mechanical", "a0 a1", "persistent"],
            id="agent-id-appended",
        ),
        pytest.param(
            "plan",
            "P1",
            ["--lifetime=prototype"],
            ["drafted", "P1", "first note", "mechanical", "a0", "prototype"],
            id="lifetime",
        ),
        pytest.param(
            "plan",
            "P2",
            ["--set-state=landed", "--note=done"],
            ["landed", "P2", "done", "expert", "a1", "shipped"],
            id="state-and-note",
        ),
        pytest.param(
            "plan",
            "P4",
            ["--add-row", "--set-state=drafted", "--rating=mechanical"],
            ["drafted", "P4", "", "mechanical", "", ""],
            id="add-row",
        ),
        pytest.param("plan", "P2", ["--delete-row"], None, id="delete-row"),
        pytest.param(
            "status-document",
            "P1",
            ["--note="],
            ["drafted", "P1", "", "mechanical", "a0", "persistent"],
            id="status-document",
        ),
        pytest.param(
            "diced", "P1", ["--note="], ["drafted", "P1", "", "mechanical", "a0", "persistent"], id="diced-plan"
        ),
    ],
)
def test_edit_changes_only_the_named_cells(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    layout: str,
    package: str,
    options: list[str],
    expected_cells: list[str] | None,
) -> None:
    files, table_name = LAYOUTS[layout]
    _project(tmp_path, monkeypatch, files)
    table_file = tmp_path / table_name
    others_before = _files(tmp_path)
    before = others_before.pop(table_file).splitlines(keepends=True)

    status, out, err = run_verb(["edit-plan-ticket", *options, package])

    assert (status, err) == (0, "")
    [out_line] = out.splitlines()
    assert out_line.startswith(EDITED.format(package=package))
    others_after = _files(tmp_path)
    after = others_after.pop(table_file).splitlines(keepends=True)
    assert others_after == others_before  # no other file touched, no lockfile left
    if expected_cells is None:
        row = before.index(f"{ROWS[package]}\n".encode())
        assert after == before[:row] + before[row + 1 :]
        return
    if "--add-row" in options:
        row = before.index(f"{ROWS[LAST_PACKAGE]}\n".encode()) + 1
        assert after[:row] + after[row + 1 :] == before
    else:
        row = before.index(f"{ROWS[package]}\n".encode())
        assert len(after) == len(before)
        assert after[:row] + after[row + 1 :] == before[:row] + before[row + 1 :]
    assert _cells(after[row]) == expected_cells


NO_LIFETIME_PLAN = "# Plan\n\n" + _status_section(
    header="| STATE | Package | notes | Rating | Dispatch |",
    rule="|---|---|---|---|---|",
    rows=["| drafted | P1 | first note | mechanical | a0 |"],
)


@pytest.mark.parametrize(
    ("plan", "argv", "expected_status", "expected_message"),
    [
        pytest.param(
            "# Plan\n\nNo status table here.\n",
            ["--note=x", "P1"],
            1,
            NO_STATUS_TABLE,
            id="no-status-table",
        ),
        pytest.param(PLAN, ["--note=x", "P9"], 1, NO_SUCH_PACKAGE.format(package="P9"), id="unknown-package"),
        pytest.param(
            PLAN,
            ["--add-row", "--set-state=drafted", "--rating=mechanical", "P1"],
            1,
            PACKAGE_EXISTS.format(package="P1"),
            id="add-existing-package",
        ),
        pytest.param(
            PLAN,
            ["--add-row", "--set-state=drafted", "--rating=mechanical", "P 9"],
            1,
            PACKAGE_SPACE.format(package="P 9"),
            id="add-package-with-a-space",
        ),
        pytest.param(PLAN, ["--set-state=done", "P1"], 1, NOT_A_STATE.format(word="done"), id="not-a-state"),
        pytest.param(PLAN, ["--rating=easy", "P1"], 1, NOT_A_RATING.format(word="easy"), id="not-a-rating"),
        pytest.param(
            NO_LIFETIME_PLAN,
            ["--lifetime=x", "P1"],
            1,
            NO_COLUMN.format(column="Lifetime"),
            id="no-lifetime-column",
        ),
        pytest.param(
            PLAN,
            ["--set-state=landed", "--rating=easy", "P1"],
            1,
            NOT_A_RATING.format(word="easy"),
            id="state-with-a-bad-rating",
        ),
        pytest.param(PLAN, ["P1"], 2, None, id="no-option"),
        pytest.param(PLAN, ["--add-row", "--set-state=drafted", "P4"], 2, None, id="add-row-without-rating"),
        pytest.param(PLAN, ["--delete-row", "--note=x", "P1"], 2, None, id="delete-row-with-note"),
    ],
)
def test_edit_refusals_change_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    plan: str,
    argv: list[str],
    expected_status: int,
    expected_message: str | None,
) -> None:
    _project(tmp_path, monkeypatch, {"ACTIVE_PLAN.md": plan})
    plan_file = tmp_path / "ACTIVE_PLAN.md"
    before = plan_file.read_bytes()

    status, out, err = run_verb(["edit-plan-ticket", *argv])

    assert (status, out) == (expected_status, "")
    assert plan_file.read_bytes() == before
    if expected_message is not None:
        assert expected_message.format(file=plan_file.resolve()) in err.splitlines()
        logged.expect("error", expected_message.format(file=plan_file.resolve()))


def test_overlapping_edits_serialize(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    _project(tmp_path, monkeypatch, {"ACTIVE_PLAN.md": PLAN})
    plan_file = tmp_path / "ACTIVE_PLAN.md"
    lock = tmp_path / "ACTIVE_PLAN.md.lock"
    before = plan_file.read_bytes()
    results: list[tuple[int, str, str]] = []
    # Only this thread runs the verb while it lives, so the output the helper reads is this run's alone.
    thread = threading.Thread(target=lambda: results.append(run_verb(["edit-plan-ticket", "--add-agent-id=a1", "P1"])))

    descriptor = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        thread.start()
        thread.join(timeout=0.2)
        assert thread.is_alive()
        assert plan_file.read_bytes() == before
    finally:
        fcntl.flock(descriptor, fcntl.LOCK_UN)
        os.close(descriptor)
    thread.join(timeout=10)

    assert not thread.is_alive()
    [(status, _, _)] = results
    assert status == 0
    [row] = [line for line in plan_file.read_bytes().splitlines(keepends=True) if b"| P1 |" in line]
    assert _cells(row)[_cells(HEADER.encode()).index("Dispatch")] == "a0 a1"
    assert not lock.exists()
