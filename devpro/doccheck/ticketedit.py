"""The `edit-plan-ticket` verb: one row of the active plan's status table edited — its State cell or
its Dispatch cell — in one locked read-modify-write of the file that holds the table.

The table is read where a reader of plans reads it: the status document `ACTIVE_PLAN_STATUS.md`
under the project root where it exists, else the active plan itself. The write rebuilds that file's
own line for the row from the row's cells, each cell's surrounding spaces kept, and replaces the
file whole, so a failure leaves the old file standing.
"""

import argparse
import fcntl
import os
import re
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from io import TextIOWrapper
from pathlib import Path
from typing import TypeVar, cast

from ..dicing.textfile import replace_lines
from ..profiler.read import read_sessions
from .planform import (
    _STATE,
    ACTIVE_PLAN,
    STATE_WORDS,
    _opening_word,
    _status_table,
    active_document,
    active_plan_status,
    file_headings,
    find_project_root,
    read_file,
    read_plan,
)

EDIT_PLAN_TICKET = "edit-plan-ticket"
"""The verb `devpro.doccheck.cli` offers and this module's `run` implements."""

SET_STATE_WORDS = (*STATE_WORDS, "in-progress")
"""The state words `--set-state` accepts, in the form the State cell opens with: the form's
`in progress` written with a hyphen, so the spelling holds no space."""

STATE = "state"
DISPATCH = "dispatch"

_PIPE = re.compile(r"(?<!\\)\|")
"""A cell's border: every pipe not escaped by a backslash."""

_T = TypeVar("_T")


@dataclass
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
    file. parser reports the usage error, exiting 2."""
    for stream in (cast(TextIOWrapper, sys.stdout), cast(TextIOWrapper, sys.stderr)):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")
    if args.set_state is None and args.note is None and args.add_agent_id is None:
        parser.error("one of --set-state, --note or --add-agent-id is required")
    try:
        edit = _edit(args)
        root = find_project_root(os.getcwd())
        if root is None:
            print(f"no project root: run devpro {EDIT_PLAN_TICKET} inside a project", file=sys.stderr)
            return 2
        applied, _ = apply_edit(Path(root), args.package, edit)
    except _Refused as refusal:
        print(refusal.message, file=sys.stderr)
        return 1
    except _Unreadable as unreadable:
        print(f"cannot read: {unreadable.path}", file=sys.stderr)
        return 2
    print(f"plan-ticket edited: {args.package} {', '.join(str(change) for change in applied)}")
    return 0


def _edit(args: argparse.Namespace) -> Edit:
    """The Edit args asks for, its state word matched without regard to case and refused where it is
    none of the four."""
    state = _word(args.set_state, SET_STATE_WORDS, "not a state: ")
    return Edit(state, args.note, args.add_agent_id)


def _word(given: str | None, words: tuple[str, ...], refusal: str) -> str | None:
    """The word in words that given names without regard to case; None where given is None and
    _Refused where it names none of them."""
    if given is None:
        return None
    word = next((word for word in words if word.casefold() == given.casefold()), None)
    if word is None:
        raise _Refused(f"{refusal}{given}")
    return word


def apply_edit(root: Path, package: str, edit: Edit) -> tuple[list[Applied], str]:
    """The edit applied to the row of package in the project at root: each cell it changed, and the
    file written, "" where no cell changed and so nothing was written.

    Raises _Refused where package names no row, an option names a cell the status table has no column
    for, or the identifier names no dispatch the activity capture's stores record; _Unreadable where
    a file read cannot be. A dispatch is an identifier the stores' records open as a child's dispatch
    or carry as a child's own: the child session's id under opencode, the child agent's under claude."""
    if edit.agent_id is not None:
        _refuse_unknown_dispatch(root, edit.agent_id)
    plan_path = active_document(str(root), ACTIVE_PLAN)
    status_document = active_plan_status(str(root))
    held = status_document or plan_path
    if held is None:
        raise _Refused(f"no such package: {package}")
    plan = _read(lambda: read_plan(plan_path or held, status_document=status_document), held)
    row = next((row for row in plan.packages if row.id == package), None)
    if row is None:
        raise _Refused(f"no such package: {package}")
    with _locked(held):
        source = _read(lambda: read_file(held), held)
        table = _status_table([source], file_headings(source))
        if table is None or table.path != held:
            raise _Refused(f"no such package: {package}")
        found = next((cells for no, cells in table.rows if no == row.line), None)
        if found is None or not found or found[0] != package:
            raise _Refused(f"no such package: {package}")
        changed, columns, applied = _changed(table.header, found, edit)
        if not applied:
            return applied, ""
        lines = source.lines
        line = _row_line(lines[row.line - 1], changed, columns)
        try:
            replace_lines(held, [*lines[: row.line - 1], line, *lines[row.line :]])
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
    exits, so overlapping invocations serialize. Where the lockfile is gone when the block ends — a
    later run's write removed it as it exits after this run's lock was taken — nothing is removed."""
    lock = path + ".lock"
    descriptor = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        try:
            os.remove(lock)
        except FileNotFoundError:
            pass
        finally:
            os.close(descriptor)


def _refuse_unknown_dispatch(root: Path, agent_id: str) -> None:
    """Refuse agent_id where no record of the activity capture's stores under root names a dispatch by
    it."""
    sessions = _read(lambda: read_sessions(root), str(root))
    if not any(agent_id in _dispatch_ids(session["records"]) for session in sessions):
        raise _Refused(f"no such dispatch: {agent_id}")


def _dispatch_ids(records: "list[dict[str, object]]") -> set[str]:
    """The identifiers one session's records name dispatches by: each record's `child_agent_id`, the
    child the launch acknowledgment opens and each close's opening record carries."""
    return {child for record in records if isinstance(child := record.get("child_agent_id"), str) and child}


def _changed(header: list[str], cells: list[str], edit: Edit) -> tuple[list[str], list[int], list[Applied]]:
    """cells with edit's changes, the column of each cell it changed, and each of those changes.

    _Refused where the edit names a cell the status table has no column for: the option would change
    nothing the row holds and report an edit it did not make. A cell an edit leaves as it stands is
    unchanged."""
    changed = [*cells, *([""] * (len(header) - len(cells)))]
    column = _column(header)
    for name, named in (
        (STATE, edit.state is not None or edit.note is not None),
        (DISPATCH, edit.agent_id is not None),
    ):
        if named and name not in column:
            raise _Refused(f"the status table has no {name.capitalize()} column: the row holds no such cell")
    columns: list[int] = []
    applied: list[Applied] = []
    for name, editor in ((STATE, _state), (DISPATCH, _dispatch)):
        if name not in column:
            continue
        k = column[name]
        after = editor(changed[k], edit)
        if after != changed[k]:
            applied.append(Applied(name, changed[k], after))
            changed[k] = after
            columns.append(k)
    return changed, columns, applied


def _column(header: list[str]) -> dict[str, int]:
    """Each of the two cells' column, by name matched without regard to case; a header repeating a
    name names no column for it, since neither of its cells is certainly the one."""
    names = [name.lower() for name in header]
    return {name: names.index(name) for name in (STATE, DISPATCH) if names.count(name) == 1}


def _state(cell: str, edit: Edit) -> str:
    """The State cell with edit's state word and note: the word replaced in the form's spelling, the
    text after it kept where no note is given, and the note, where given, replacing everything after
    the word."""
    word, note = _opening_word(_STATE, cell)
    if word is None:
        return cell
    if edit.note is not None:
        note = edit.note
    state = (edit.state or word).replace("-", " ")
    return f"{state} {note}" if note else state


def _dispatch(cell: str, edit: Edit) -> str:
    """The Dispatch cell with edit's identifier appended after the cell's identifiers, single spaces
    between them; the cell as it stands where it already carries the identifier."""
    ids = cell.split()
    if edit.agent_id is None or edit.agent_id in ids:
        return cell
    return " ".join([*ids, edit.agent_id])


def _row_line(line: str, cells: list[str], changed: list[int]) -> str:
    """line, the status table's row line, with each cell in changed replaced by cells' and every other
    character kept as it stands. A cell edited is re-set with one space each side, as the table's other
    rows write theirs; an untouched cell's raw text sits between its borders and is kept whole."""
    parts = _PIPE.split(line)
    if len(parts) < max(changed) + 2:
        raise _Refused("the status table's row is not the table's own")
    # the line opens and closes with a border, so a cell's raw text is parts[1 + k] for its column k
    for k in changed:
        parts[1 + k] = f" {cells[k]} "
    return "|".join(parts)
