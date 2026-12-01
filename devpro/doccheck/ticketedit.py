"""The `edit-plan-ticket` verb: the active plan's status table edited — one row's cells, or a row
added or deleted — in one locked read-modify-write of the file that holds the table.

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
    RATING_WORDS,
    STATE_WORDS,
    StatusTable,
    active_document,
    active_plan_status,
    cell_spans,
    dispatch_ids,
    document_locations,
    file_headings,
    find_project_root,
    header_columns,
    plan_files,
    read_file,
    status_table,
)

SET_STATE_WORDS = (*STATE_WORDS, "in-progress")
"""The state words `--set-state` accepts: the form's own, and `in progress` written with a hyphen, so
the spelling holds no space."""

PACKAGE = "package"
STATE = "state"
RATING = "rating"
LIFETIME = "lifetime"
NOTES = "notes"
DISPATCH = "dispatch"
ROW = "row"  # an added or deleted row's change, as the run reports it
ABSENT = "none"  # the row's side of that change where there is no row

_T = TypeVar("_T")


@dataclass(kw_only=True)
class Edit:
    """What an invocation asks of one row, as its options give it; each None, or False, where its
    option is not given."""

    state: str | None = None  # one of STATE_WORDS
    rating: str | None = None  # one of RATING_WORDS
    lifetime: str | None = None
    note: str | None = None
    agent_id: str | None = None
    add_row: bool = False
    delete_row: bool = False


@dataclass
class Applied:
    """One cell's change, as the run reports it: the cell's column, its text before and after."""

    cell: str
    before: str
    after: str

    def __str__(self) -> str:
        return f"{self.cell}: {self.before} -> {self.after}"


class EditError(Exception):
    """An edit `apply_edit` cannot make; its message is the reason the run reports."""


class _Refused(EditError):
    """A refusal the run reports on stderr with exit status 1, naming its message."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class _Unreadable(EditError):
    """A file the run cannot read, with exit status 2, naming its path."""

    def __init__(self, path: str) -> None:
        super().__init__(f"cannot read: {path}")
        self.path = path


class _Unwritable(Exception):
    """The status table's file the run cannot write, with exit status 2, naming its path."""

    def __init__(self, path: str) -> None:
        super().__init__(path)
        self.path = path


def run(args: argparse.Namespace, *, parser: argparse.ArgumentParser) -> int:
    """Edit the status table as the invocation asks and return its exit status: 0 on the edit, an
    edit that changed nothing included; 1 on a refusal; 2 on a usage error, no project root, or a
    file that cannot be read or written. parser reports the usage error, exiting 2. The state and
    rating words are matched without regard to case; an identifier no dispatch the activity
    capture's stores record is refused."""
    cell_options = (args.set_state, args.rating, args.lifetime, args.note, args.add_agent_id)
    if args.delete_row and (args.add_row or any(option is not None for option in cell_options)):
        parser.error("--delete-row takes no other option")
    if args.add_row and (args.set_state is None or args.rating is None):
        parser.error("--add-row takes both --set-state and --rating")
    if not (args.add_row or args.delete_row or any(option is not None for option in cell_options)):
        parser.error(
            "one of --set-state, --rating, --lifetime, --note, --add-agent-id, --add-row or --delete-row is required"
        )
    try:
        state = _word(args.set_state, SET_STATE_WORDS, refusal="not a state")
        rating = _word(args.rating, RATING_WORDS, refusal="not a rating")
        if args.add_row and " " in args.package:
            raise _Refused(f"package ID holds a space: {args.package}")
        root = find_project_root(os.getcwd())
        if root is None:
            print(f"no project root: run devpro {EDIT_PLAN_TICKET} inside a project", file=sys.stderr)
            return 2
        if args.add_agent_id is not None:
            _refuse_unknown_dispatch(Path(root), args.add_agent_id)
        edit = Edit(
            state=state.replace("-", " ") if state is not None else None,
            rating=rating,
            lifetime=args.lifetime,
            note=args.note,
            agent_id=args.add_agent_id,
            add_row=args.add_row,
            delete_row=args.delete_row,
        )
        applied, _ = apply_edit(Path(root), args.package, edit)
    except _Refused as refusal:
        print(refusal.message, file=sys.stderr)
        return 1
    except _Unreadable as unreadable:
        print(f"cannot read: {unreadable.path}", file=sys.stderr)
        return 2
    except _Unwritable as unwritable:
        print(f"cannot write: {unwritable.path}", file=sys.stderr)
        return 2
    print(f"plan-ticket edited: {args.package} {', '.join(str(change) for change in applied)}")
    return 0


def _word(given: str | None, words: tuple[str, ...], *, refusal: str) -> str | None:
    """The word of words given names without regard to case; None where given is None. Raises
    _Refused, `<refusal>: <given>`, where it names none."""
    if given is None:
        return None
    word = next((word for word in words if word.casefold() == given.casefold()), None)
    if word is None:
        raise _Refused(f"{refusal}: {given}")
    return word


def apply_edit(root: Path, package: str, edit: Edit) -> tuple[list[Applied], str]:
    """The edit applied to the status table of the project at root, its row of package edited, added
    or deleted: each change, and the file written, "" where nothing changed and so nothing was
    written. An added or deleted row is reported as a `row` change, an added row's filled cells after
    it. The identifier is appended as given: the caller vouches that it names a dispatch.

    Raises EditError where the active plan has no status table, package names no row (or, adding,
    already names one), or an option names a cell the status table has no column for, or where a file
    read cannot be; _Unwritable where the status table's file cannot be written."""
    held = _table_file(root)
    try:
        with _locked(held):
            source = _read(lambda: read_file(held), held)
            table = status_table([source], file_headings(source))
            if table is None:
                raise _Refused(f"no status table: {held}")
            lines, applied = _edited_lines(source.lines, table, package, edit)
            if lines is None:
                return applied, ""
            replace_lines(held, lines)
    except OSError as error:
        raise _Unwritable(held) from error
    return applied, held


def _table_file(root: Path) -> str:
    """The file holding the active plan's status table: the status document where there is one, else
    the plan's file holding its table. Raises _Refused where there is no such table, naming the file
    it was looked for in; _Unreadable where a file of the plan cannot be read."""
    status_document = active_plan_status(str(root))
    if status_document is not None:
        return status_document
    plan_path = active_document(str(root), ACTIVE_PLAN)
    if plan_path is None:
        raise _Refused(f"no status table: {document_locations(str(root), ACTIVE_PLAN)[0]}")
    files = _read(lambda: plan_files(plan_path), plan_path)
    table = status_table(files, [h for f in files for h in file_headings(f)])
    if table is None:
        raise _Refused(f"no status table: {plan_path}")
    return table.path


def _edited_lines(
    lines: list[str], table: StatusTable, package: str, edit: Edit
) -> tuple[list[str] | None, list[Applied]]:
    """lines, the file holding table, with edit applied to package's row, and each cell changed;
    None for the lines where nothing changed."""
    columns = header_columns(table.header)
    package_col = columns[PACKAGE]
    no = next(
        (no for no, cells in table.rows if package_col < len(cells) and cells[package_col] == package),
        None,
    )
    if edit.add_row:
        if no is not None:
            raise _Refused(f"package exists: {package}")
        cells = [""] * len(table.header)
        cells[package_col] = package
        changed, _, applied = _changed(columns, cells, edit)
        after = table.rows[-1][0] if table.rows else table.line + 1  # the 1-based line the row follows
        row = "| " + " | ".join(changed) + " |"
        return [*lines[:after], row, *lines[after:]], [Applied(ROW, ABSENT, package), *applied]
    if no is None:
        raise _Refused(f"no such package: {package}")
    if edit.delete_row:
        return [*lines[: no - 1], *lines[no:]], [Applied(ROW, package, ABSENT)]
    cells = dict(table.rows)[no]
    padded = [*cells, *([""] * (len(table.header) - len(cells)))]
    changed, edited, applied = _changed(columns, padded, edit)
    if not applied:
        return None, applied
    return [*lines[: no - 1], _row_line(lines[no - 1], changed, edited), *lines[no:]], applied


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
    named = {STATE: edit.state, RATING: edit.rating, LIFETIME: edit.lifetime, NOTES: edit.note, DISPATCH: edit.agent_id}
    for name, given in named.items():
        if given is not None and name not in columns:
            raise _Refused(f"the status table has no {name.capitalize()} column: the row holds no such cell")
    changed = list(cells)
    edited: list[int] = []
    applied: list[Applied] = []
    for name, given in named.items():
        if given is None:
            continue
        k = columns[name]
        after = _dispatch(changed[k], given) if name == DISPATCH else given
        if after != changed[k]:
            applied.append(Applied(name, changed[k], after))
            changed[k] = after
            edited.append(k)
    return changed, edited, applied


def _dispatch(cell: str, agent_id: str) -> str:
    """The Dispatch cell with agent_id appended after the cell's identifiers, single spaces between
    them; the cell as it stands where it already carries the identifier."""
    ids = dispatch_ids(cell)
    if agent_id in ids:
        return cell
    return " ".join([*ids, agent_id])


def _row_line(line: str, cells: list[str], edited: list[int]) -> str:
    """line, the status table's row line, with each cell in edited replaced by cells' and every other
    character kept as it stands. A cell edited is re-set with one space each side, as the table's other
    rows write theirs. A row holding fewer cells than the header has the cells it lacks added empty
    after its last, so an edited one among them has a place."""
    spans = cell_spans(line)
    if len(spans) < len(cells):
        body = line.rstrip()
        closed = body.endswith("|") and not body.endswith("\\|")
        line = body + ("" if closed else " |") + "  |" * (len(cells) - len(spans)) + line[len(body) :]
        spans = cell_spans(line)
    for k in sorted(edited, reverse=True):  # rightmost first, so each earlier span still holds
        start, end = spans[k]
        line = f"{line[:start]} {cells[k]} {line[end:]}"
    return line
