"""The `edit-plan-ticket` verb: one row of the active plan's status table edited — its State cell or
its Dispatch cell — in one locked read-modify-write of the file that holds the table.

The table is read where a reader of plans reads it: the status document `ACTIVE_PLAN_STATUS.md`
under the project root where it exists, else the active plan itself, a diced plan's table in
whichever of its files holds it. The write replaces each edited cell's text on the row's own line,
every other character kept, and replaces the file whole, so a failure leaves the old file standing.
"""

import argparse
import fcntl
import os
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar

from ..dicing.textfile import replace_lines
from ..profiler.read import read_sessions
from .cli import EDIT_PLAN_TICKET
from .planform import (
    ACTIVE_PLAN,
    STATE_WORDS,
    active_document,
    active_plan_status,
    cell_spans,
    dispatch_ids,
    file_headings,
    find_project_root,
    header_columns,
    read_file,
    read_plan,
    split_state_cell,
    status_table,
)

SET_STATE_WORDS = (*STATE_WORDS, "in-progress")
"""The state words `--set-state` accepts, in the form the State cell opens with: the form's
`in progress` written with a hyphen, so the spelling holds no space."""

STATE = "state"
DISPATCH = "dispatch"

_T = TypeVar("_T")


@dataclass(kw_only=True)
class Edit:
    """What an invocation asks of one row, as its options give it; each None where its option is not
    given."""

    state: str | None = None  # one of SET_STATE_WORDS
    note: str | None = None
    agent_id: str | None = None


@dataclass
class Applied:
    """One cell's change, as the run reports it: the cell's column, its text before and after."""

    cell: str
    before: str
    after: str

    def __str__(self) -> str:
        return f"{self.cell}: {self.before} -> {self.after}"


class _Refused(Exception):
    """A refusal the run reports on stderr with exit status 1, naming its message."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class _Unreadable(Exception):
    """A file the run cannot read, with exit status 2, naming its path."""

    def __init__(self, path: str) -> None:
        super().__init__(path)
        self.path = path


def run(args: argparse.Namespace, *, parser: argparse.ArgumentParser) -> int:
    """Edit the row the invocation names and return its exit status: 0 on the edit, an edit that
    changed nothing included; 1 on a refusal; 2 on a usage error, no project root or an unreadable
    file. parser reports the usage error, exiting 2. The state word is matched without regard to
    case; an identifier no dispatch the activity capture's stores record is refused."""
    if args.set_state is None and args.note is None and args.add_agent_id is None:
        parser.error("one of --set-state, --note or --add-agent-id is required")
    try:
        state = None
        if args.set_state is not None:
            given = args.set_state.casefold()
            state = next((word for word in SET_STATE_WORDS if word.casefold() == given), None)
            if state is None:
                raise _Refused(f"not a state: {args.set_state}")
        root = find_project_root(os.getcwd())
        if root is None:
            print(f"no project root: run devpro {EDIT_PLAN_TICKET} inside a project", file=sys.stderr)
            return 2
        if args.add_agent_id is not None:
            _refuse_unknown_dispatch(Path(root), args.add_agent_id)
        edit = Edit(state=state, note=args.note, agent_id=args.add_agent_id)
        applied, _ = apply_edit(Path(root), args.package, edit)
    except _Refused as refusal:
        print(refusal.message, file=sys.stderr)
        return 1
    except _Unreadable as unreadable:
        print(f"cannot read: {unreadable.path}", file=sys.stderr)
        return 2
    print(f"plan-ticket edited: {args.package} {', '.join(str(change) for change in applied)}")
    return 0


def apply_edit(root: Path, package: str, edit: Edit) -> tuple[list[Applied], str]:
    """The edit applied to the row of package in the project at root: each cell it changed, and the
    file written, "" where no cell changed and so nothing was written. The identifier is appended as
    given: the caller vouches that it names a dispatch.

    Raises _Refused where package names no row, or an option names a cell the status table has no
    column for; _Unreadable where a file read cannot be."""
    plan_path = active_document(str(root), ACTIVE_PLAN)
    status_document = active_plan_status(str(root))
    if plan_path is None:
        raise _Refused(f"no such package: {package}")
    # The plan read only finds the file holding the row, which the lock is named by; the row is read
    # from that file under the lock.
    plan = _read(lambda: read_plan(plan_path, status_document=status_document), status_document or plan_path)
    located = next((row for row in plan.packages if row.id == package), None)
    if located is None:
        raise _Refused(f"no such package: {package}")
    held = located.path
    with _locked(held):
        source = _read(lambda: read_file(held), held)
        table = status_table([source], file_headings(source))
        if table is None:
            raise _Refused(f"no such package: {package}")
        columns = header_columns(table.header)
        package_col = columns["package"]
        row = next(
            ((no, cells) for no, cells in table.rows if package_col < len(cells) and cells[package_col] == package),
            None,
        )
        if row is None:
            raise _Refused(f"no such package: {package}")
        no, cells = row
        padded = [*cells, *([""] * (len(table.header) - len(cells)))]
        changed, edited, applied = _changed(columns, padded, edit)
        if not applied:
            return applied, ""
        lines = source.lines
        line = _row_line(lines[no - 1], changed, edited)
        try:
            replace_lines(held, [*lines[: no - 1], line, *lines[no:]])
        except OSError as error:
            raise _Unreadable(error.filename or held) from error
    return applied, held


def _read(read: Callable[[], _T], held: str) -> _T:
    """read's value, its OSError raised as the _Unreadable the run reports, naming held where the
    error names no file."""
    try:
        return read()
    except OSError as error:
        raise _Unreadable(error.filename or held) from error


@contextmanager
def _locked(path: str) -> Iterator[None]:
    """The exclusive lock on `path.lock`: the lockfile created for the write and removed as the verb
    exits, so overlapping invocations serialize. A run that waited on a lockfile the run before it
    removed holds a file no later run opens, so it opens the path again until the lock it holds is
    the lockfile's own; on exit it removes the lockfile only while that is still the file it locked."""
    lock = path + ".lock"
    while True:
        descriptor = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            fcntl.flock(descriptor, fcntl.LOCK_EX)
            if _is_file(descriptor, lock):
                break
        except BaseException:
            os.close(descriptor)
            raise
        os.close(descriptor)
    try:
        yield
    finally:
        try:
            if _is_file(descriptor, lock):
                os.remove(lock)
        finally:
            os.close(descriptor)


def _is_file(descriptor: int, path: str) -> bool:
    """Whether path names the file open at descriptor; False where path names nothing."""
    try:
        return os.path.samestat(os.fstat(descriptor), os.stat(path))
    except FileNotFoundError:
        return False


def _refuse_unknown_dispatch(root: Path, agent_id: str) -> None:
    """Refuse agent_id where no record of the activity capture's stores under root names a dispatch by
    it. A dispatch is an identifier the stores' records open as a child's dispatch or carry as a
    child's own: the child session's id under opencode, the child agent's under claude."""
    sessions = _read(lambda: read_sessions(root), str(root))
    if not any(agent_id in _dispatch_ids(session["records"]) for session in sessions):
        raise _Refused(f"no such dispatch: {agent_id}")


def _dispatch_ids(records: list[dict[str, object]]) -> set[str]:
    """The identifiers one session's records name dispatches by: each record's `child_agent_id`, the
    child the launch acknowledgment opens and each close's opening record carries."""
    return {child for record in records if isinstance(child := record.get("child_agent_id"), str) and child}


def _changed(columns: dict[str, int], cells: list[str], edit: Edit) -> tuple[list[str], list[int], list[Applied]]:
    """cells, one per column of the header columns names, with edit's changes; the column of each
    cell it changed; and each of those changes.

    _Refused where the edit names a cell the status table has no column for: the option would change
    nothing the row holds and report an edit it did not make. A cell an edit leaves as it stands is
    unchanged."""
    for name, named in (
        (STATE, edit.state is not None or edit.note is not None),
        (DISPATCH, edit.agent_id is not None),
    ):
        if named and name not in columns:
            raise _Refused(f"the status table has no {name.capitalize()} column: the row holds no such cell")
    changed = list(cells)
    edited: list[int] = []
    applied: list[Applied] = []
    for name, editor in ((STATE, _state), (DISPATCH, _dispatch)):
        if name not in columns:
            continue
        k = columns[name]
        after = editor(changed[k], edit)
        if after != changed[k]:
            applied.append(Applied(name, changed[k], after))
            changed[k] = after
            edited.append(k)
    return changed, edited, applied


def _state(cell: str, edit: Edit) -> str:
    """The State cell with edit's state word and note: the word replaced in the form's spelling, the
    text after it kept where no note is given, and the note, where given, replacing everything after
    the word."""
    word, note = split_state_cell(cell)
    if word is None:
        return cell
    if edit.note is not None:
        note = edit.note
    state = (edit.state or word).replace("-", " ")
    return f"{state} {note}" if note else state


def _dispatch(cell: str, edit: Edit) -> str:
    """The Dispatch cell with edit's identifier appended after the cell's identifiers, single spaces
    between them; the cell as it stands where it already carries the identifier."""
    ids = dispatch_ids(cell)
    if edit.agent_id is None or edit.agent_id in ids:
        return cell
    return " ".join([*ids, edit.agent_id])


def _row_line(line: str, cells: list[str], edited: list[int]) -> str:
    """line, the status table's row line, with each cell in edited replaced by cells' and every other
    character kept as it stands. A cell edited is re-set with one space each side, as the table's other
    rows write theirs."""
    spans = cell_spans(line)
    if max(edited) >= len(spans):
        raise _Refused("the status table's row is not the table's own")
    for k in sorted(edited, reverse=True):  # rightmost first, so each earlier span still holds
        start, end = spans[k]
        line = f"{line[:start]} {cells[k]} {line[end:]}"
    return line
