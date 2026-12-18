"""The layout, roadmap, plan-form and design-form reader: a document's categories and tickets in the
ticket layout, a development plan's title, release and work packages as its status document, or its
own status table, and its headings record them, a design's categories, deltas, tickets and entries,
every breach of each form met on the way, and where a project keeps its roadmap, plan and design
files.

A plan or design is a monolith, or a diced tree given by its `entry-point.md`; a tree's files are
read as one document, the entry point first. Headings and tables inside fenced code are not part of
the form.
"""

import os
import re
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from enum import Enum
from typing import cast

from ..dicing.anchors import heading_anchor_list
from ..dicing.dicedoc import placed_level
from ..dicing.heads import ENTRY_POINT, HEADS
from ..dicing.linkcheck import markdown_files
from ..dicing.linkrewrite import URL_SCHEME, never_rebased
from ..dicing.linkscan import link_targets, plain_text
from ..dicing.reassemble import own_end, top_is_rebased
from ..dicing.textfile import fence_flags, is_blank, read_text, split_lines

ACTIVE_DESIGN = "ACTIVE_DESIGN.md"
ACTIVE_PLAN = "ACTIVE_PLAN.md"
ACTIVE_PLAN_STATUS = "ACTIVE_PLAN_STATUS.md"  # at the project root, beside the active plan
_STATUS_SUFFIX = "_STATUS.md"  # a plan's name with this appended names its status document
PARKED_DESIGNS = "ROADMAP_DESIGNS"
PROJECT_DOCS = "PROJECT_DOCS"
SERVED_TREES = (PROJECT_DOCS, PARKED_DESIGNS)  # each of their `.md` files served, walked recursively
_TOPIC_SUFFIXES = ("_DESIGN", "_PLAN", "_PLAN_REVIEW")  # a parked name `<topic><suffix>` makes a topic
ROADMAP = "ROADMAP.md"

STATE_WORDS = ("drafted", "dispatchable", "in progress", "landed")
RATING_WORDS = ("mechanical", "expert")
HARDENING = "Release hardening"
_RELEASE = "Release:"
_REVIEW = "Post-plan review"
_BURNDOWN = "Post-plan burndown"
CODE_DELTA = "Code delta"
DELTA_HEADINGS = ("SPEC delta", "ARCHITECTURE delta", CODE_DELTA)  # in the order a design holds them
_DELTA_LIST = ", ".join(f"`## {d}`" for d in DELTA_HEADINGS)
AS_IT_STANDS = "**As it stands:**"  # a pair's from label, alone on its line outside fenced code
BECOMES = "**Becomes:**"  # a pair's becomes label, alone on its line outside fenced code
# A Code delta entry's part labels, in the order it holds them, each opening a line outside fenced code.
PART_LABELS = ("**CODE:**", "**TEST:**")
# The kinds of a Part; plain strings, as the board's payload carries them.
CATEGORY = "category"
TICKET = "ticket"
DELTA = "delta"  # a design's delta: a category headed by one of DELTA_HEADINGS
ENTRY = "entry"  # a ticket of a delta

HEADING = re.compile(r"(#{1,6}) ")  # group 1 is the `#` run
_OLD_FORM_ITEM = re.compile(r"(?:[-*+]|[0-9]+[.)]) \*\*")
_STATE = re.compile("(" + "|".join(STATE_WORDS) + r")(?!\w)")
_RATING = re.compile("(" + "|".join(RATING_WORDS) + r")(?!\w)")
_RATING_FORM = (
    "`mechanical` where the package's own text enumerates every edit and needs no design choice and no"
    " debugging, else `expert`, which is also the rating wherever its text does not settle it; lowercase and"
    " without markup, and nothing after the word: the row's note goes in its `Notes` cell"
)
# What may sit between an ID and its title.
_SEPARATOR = re.compile(r"[\s:.,;|/)\]\-–—]*")
# An ID ends where no word character, nor a `.` or `-` joined to one, follows it.
_ID_END = r"(?!\w|[.-]\w)"
_DELIMITER_ROW = re.compile(r"\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*")
_CELL_BORDER = re.compile(r"(?<!\\)\|")
_DISPATCH_IDS = re.compile(r"[\s,;]+")  # what separates a Dispatch cell's identifiers


class BreachKind(Enum):
    ID_REPEATED = "id-repeated"
    ID_SPACE = "id-space"
    STATE_WORD = "state-word"
    STATE_TEXT = "state-text"
    RELEASE_MISPLACED = "release-misplaced"
    RELEASE_EMPTY = "release-empty"
    RATING_MISSING = "rating-missing"
    RATING_WORD = "rating-word"
    RATING_TEXT = "rating-text"
    HEADING_MISSING = "heading-missing"
    REVIEW_UNPAIRED = "review-unpaired"
    BURNDOWN_UNPAIRED = "burndown-unpaired"
    DELTA_MISSPELLED = "delta-misspelled"
    NOT_A_DELTA = "not-a-delta"
    DELTA_REPEATED = "delta-repeated"
    DELTA_ORDER = "delta-order"
    NO_DELTA = "no-delta"
    DELTA_CONTENT = "delta-content"
    MULTI_LINK = "multi-link"
    PARTS_PREFACE = "parts-preface"
    PARTS_ORDER = "parts-order"
    ENTRY_RUNS_ON = "entry-runs-on"
    PAIR_INCOMPLETE = "pair-incomplete"
    TARGET_UNREADABLE = "target-unreadable"
    FROM_NOT_FOUND = "from-not-found"
    PAIR_DRIFTED = "pair-drifted"
    PAIR_CONFLICTING = "pair-conflicting"
    TICKET_OUTSIDE = "ticket-outside"
    OLD_FORM_ITEM = "old-form-item"
    TICKET_EMPTY = "ticket-empty"
    NO_CATEGORY = "no-category"


# The breaches of the ticket layout, which read_layout reports.
LAYOUT_BREACHES = frozenset({BreachKind.TICKET_OUTSIDE, BreachKind.OLD_FORM_ITEM, BreachKind.TICKET_EMPTY})


@dataclass
class Breach:
    kind: BreachKind
    path: str
    line: int  # 1-based, in path
    found: str  # the text as the plan or design holds it
    accepted: str  # the form the rule accepts there
    # A stderr line printed after this breach's, where the rule that fires states one; None where it states none.
    interference: str | None = None


@dataclass
class WorkPackage:
    id: str
    title: str  # from the heading opening with the ID; "" where none does
    state: str | None  # one of STATE_WORDS; None where the State cell opens with no word, a breach
    note: str  # the Notes cell's text; "" where the table has no Notes column
    lifetime: str | None  # None where the status table has no Lifetime column
    rating: str | None  # one of RATING_WORDS; None where unrated
    dispatch: str  # the Dispatch cell's text; "" where the table has no Dispatch column
    path: str  # the file holding the package's status row
    line: int
    heading: "Heading | None"  # the heading its title is read from; None where untitled


@dataclass
class Plan:
    title: str  # the H1 heading's text; "" where there is none
    release: str | None  # None where the plan names no release
    hardening: bool
    packages: list[WorkPackage] = field(default_factory=list)
    breaches: list[Breach] = field(default_factory=list)


@dataclass
class Pair:
    path: str  # the file holding the pair's As it stands label
    line: int  # 1-based, the As it stands label's line
    target: str  # the target's path
    source: str  # the from passage: the lines between its fences, joined by newline
    becomes: str  # the becomes passage


@dataclass
class Part:
    kind: str  # CATEGORY (to its first ticket) or TICKET; a delta's category and tickets are DELTA and ENTRY
    heading: str  # the heading's text as written, links unreduced
    title: str  # a ticket's: its heading's plain text; else the heading
    anchor: str  # as its Heading's
    path: str
    first: int  # 0-based, the heading's line
    # 0-based, the last non-blank line before the next heading of level 3 or less, or before a head file's
    # Contents cut where read_layout cuts
    last: int
    # A category's first line of text above its first ticket, in its file or a later one, as (path, 1-based
    # line): non-blank, outside fenced code and no layout breach; None for a ticket or a category without one.
    first_text: tuple[str, int] | None
    # A ticket's: its text continues into a later file, a non-blank line there coming before any heading
    # of level 3 or less.
    runs_on: bool = False
    # An entry's target file, resolved relative to its own file; None for a category, a ticket, or an
    # entry whose heading gives no target.
    target: str | None = None
    # An entry's pairs, in line order; empty for a category, a ticket or an entry with no target.
    pairs: list[Pair] = field(default_factory=list)


@dataclass
class Layout:
    parts: list[Part] = field(default_factory=list)  # in document order
    breaches: list[Breach] = field(default_factory=list)


@dataclass
class Design:
    parts: list[Part] = field(default_factory=list)  # in document order
    breaches: list[Breach] = field(default_factory=list)  # the layout's among them
    files: list[str] = field(default_factory=list)  # in document order, as design_files gives them


@dataclass
class Heading:
    path: str
    line: int  # 1-based, in path
    level: int
    text: str  # after the `#` run, surrounding spaces removed
    anchor: str  # its GitHub anchor in its file, repeats suffixed


@dataclass
class ParkedWork:
    name: str  # its parked name: the topic's, else its one parked file's or tree's
    files: list[str]  # its parked files and its parked trees' entry points, sorted


@dataclass
class PlanFile:
    path: str
    text: str  # the file's text as read, from which lines are split
    lines: list[str]
    fenced: list[bool]  # per line: inside fenced code
    # How many levels below its written level each heading of the file sits in the document it is read
    # into: a diced section's re-based ladder put back at its place in the tree; 0 where read as written.
    level_shift: int = 0


def read_file(path: str) -> PlanFile:
    """The one file at path, as read. Raises OSError where it cannot be read."""
    text = read_text(path)
    lines = split_lines(text)
    return PlanFile(path, text, lines, fence_flags(lines))


def plan_files(path: str) -> list[PlanFile]:
    """The files of the document at path, read, in document_paths order. Raises OSError where one
    cannot be read."""
    return [read_file(p) for p in document_paths(path)]


def document_paths(path: str) -> list[str]:
    """The paths of the files of the document at path, in reading order, none of them read: a
    monolith alone, or a diced tree's entry point and then every other `.md` beneath its directory."""
    if os.path.basename(path) != ENTRY_POINT:
        return [path]
    leaves = [p for p in markdown_files([os.path.dirname(path) or "."]) if not os.path.samefile(p, path)]
    return [path, *leaves]


def design_files(path: str) -> list[PlanFile]:
    """The files of the design at path, in document order: a monolith alone; for a diced design's
    entry point, the entry point, then each file linked from a head file's Contents block, depth
    first in link order, each where a link first reaches it; then the files beneath the entry
    point's directory that no such link reaches, in plan_files order. A link to anything but a
    `.md` file beneath that directory is ignored. Raises OSError where one cannot be read. This
    differs from undice's walk of the entry point's Contents block on purpose: a design's parts are
    found in every head's block and in files no link reaches, each file read once."""
    if os.path.basename(path) != ENTRY_POINT:
        return [read_file(path)]
    top = os.path.realpath(os.path.dirname(path) or ".")
    files: list[PlanFile] = []
    seen: set[str] = set()

    def add(p: str) -> PlanFile | None:
        key = os.path.realpath(p)
        if key in seen:
            return None
        seen.add(key)
        files.append(read_file(p))
        return files[-1]

    def beneath(p: str) -> bool:
        return p.endswith(".md") and os.path.realpath(p).startswith(top + os.sep)

    def follow(p: str) -> None:
        f = add(p)
        if f is None or os.path.basename(p) not in HEADS:
            return
        for line in f.lines[own_end(f.path, f.lines) :]:
            for target in link_targets(line):
                if not never_rebased(target):
                    linked = os.path.normpath(os.path.join(os.path.dirname(p), target.split("#", 1)[0]))
                    if beneath(linked):
                        follow(linked)

    follow(path)
    for p in markdown_files([os.path.dirname(path) or "."]):
        add(p)
    return files


def file_headings(f: PlanFile) -> list[Heading]:
    """The headings of f outside fenced code, in order, each with its anchor."""
    # Every HEADING match is an ATX heading, so each finds its anchor, its repeats counted over them all.
    anchors = dict(heading_anchor_list(f.lines))
    found = []
    for no, (line, fenced) in enumerate(zip(f.lines, f.fenced), 1):
        m = HEADING.match(line)
        if m and not fenced:
            level = len(m.group(1)) + f.level_shift
            found.append(Heading(f.path, no, level, line[m.end() :].strip(), anchors[no].name))
    return found


def _ladders_restored(files: list[PlanFile]) -> list[PlanFile]:
    """files as design_files gives them, each section file the dicer wrote in the re-based form, its
    top heading at level 1, shifted to the level its place below the entry point fixes, as undice
    restores it; a monolith, the entry point and a file whose top reads any other level as written."""
    if os.path.basename(files[0].path) != ENTRY_POINT:
        return files
    top = os.path.dirname(files[0].path)
    restored = [files[0]]
    for f in files[1:]:
        level = placed_level(os.path.relpath(f.path, top).replace(os.sep, "/")) if top_is_rebased(f.lines) else None
        restored.append(replace(f, level_shift=level - 1) if level is not None else f)
    return restored


def cell_spans(line: str) -> list[tuple[int, int]]:
    """The (start, end) of each cell's raw text in line, a table row, in column order: the text
    between two borders, an unescaped `|`, surrounding spaces included. A leading or trailing border
    is optional."""
    start, end = len(line) - len(line.lstrip()), len(line.rstrip())
    if line.startswith("|", start, end):
        start += 1
    if line.endswith("|", start, end) and not line.endswith("\\|", start, end):
        end -= 1
    borders = [m.start() + start for m in _CELL_BORDER.finditer(line[start:end])]
    return list(zip([start, *(b + 1 for b in borders)], [*borders, end]))


def _cells(line: str) -> list[str]:
    return [line[start:end].strip() for start, end in cell_spans(line)]


def _tables(f: PlanFile, first: int, last: int) -> list[tuple[int, list[str], list[tuple[int, list[str]]]]]:
    """(header's 1-based line, header cells, [(1-based line, cells)]) of each table in lines
    first..last, 0-based inclusive."""
    tables = []
    i = first
    while i < last:
        header, delimiter = f.lines[i], f.lines[i + 1]
        if f.fenced[i] or f.fenced[i + 1] or "|" not in header or not _DELIMITER_ROW.fullmatch(delimiter):
            i += 1
            continue
        rows = []
        header_line = i + 1
        i += 2
        while i <= last and not f.fenced[i] and "|" in f.lines[i]:
            rows.append((i + 1, _cells(f.lines[i])))
            i += 1
        tables.append((header_line, _cells(header), rows))
    return tables


@dataclass
class StatusTable:
    path: str
    line: int  # the header's, 1-based
    text: str  # the header line as written
    header: list[str]  # lowercased
    # (1-based line, cells), a row shorter than the header padded with empty cells to its width
    rows: list[tuple[int, list[str]]]


def header_columns(header: list[str]) -> dict[str, int]:
    """Each name in a status table's header, lowercased as StatusTable holds it, and the column it
    names: the first where the name repeats."""
    columns: dict[str, int] = {}
    for k, name in enumerate(header):
        columns.setdefault(name, k)
    return columns


def status_table(files: list[PlanFile]) -> StatusTable | None:
    """The status document's table under a `## Status` heading in files, whose headers include Package
    and State; None where there is none. files is the status document alone where it exists, else the
    plan, whose own first such table it takes."""
    for f in files:
        own = file_headings(f)
        for k, h in enumerate(own):
            if h.level != 2 or h.text != "Status":
                continue
            end = next((g.line - 1 for g in own[k + 1 :] if g.level <= 2), len(f.lines))
            for line, header, rows in _tables(f, h.line, end - 1):
                header = [cell.lower() for cell in header]
                if "package" in header and "state" in header:
                    padded = [(no, cells + [""] * (len(header) - len(cells))) for no, cells in rows]
                    return StatusTable(f.path, line, f.lines[line - 1], header, padded)
    return None


def h1_line(lines: list[str], fenced: list[bool]) -> int | None:
    """The 1-based line of the first `# ` heading outside fenced code; None where there is none."""
    return next((no for no, (line, f) in enumerate(zip(lines, fenced), 1) if not f and line.startswith("# ")), None)


def _release(f: PlanFile, h1: tuple[str, int] | None, breaches: list[Breach]) -> str | None:
    """The release f names in the plan's release slot, the first non-blank line after the plan's H1
    heading, h1 being that heading's (path, line) or None where the plan has none; reports misplaced
    and empty `Release:` lines. Only the file that opens the plan holds the plan's H1, so in any
    other file every `Release:` line is misplaced, whatever H1 it holds."""
    slot = None
    if h1 is not None and h1[0] == f.path:
        slot = next((n for n in range(h1[1] + 1, len(f.lines) + 1) if f.lines[n - 1].strip()), None)
    if h1 is None:
        misplaced = f"a `{_RELEASE}` line is read only directly after the plan's H1 heading, and this plan has none"
    else:
        misplaced = (
            f"`{_RELEASE} <version>` only as the first non-blank line after the plan's H1 heading, at"
            f" {h1[0]}:{h1[1]}: move this line there, or delete it where that place already holds the plan's"
            f" `{_RELEASE}` line"
        )
    release = None
    for no, (line, fenced) in enumerate(zip(f.lines, f.fenced), 1):
        if fenced or not line.startswith(_RELEASE):
            continue
        if no != slot:
            breaches.append(Breach(BreachKind.RELEASE_MISPLACED, f.path, no, line, misplaced))
            continue
        release = line[len(_RELEASE) :].strip()
        if not release:
            accepted = (
                f"`{_RELEASE} <version>`; or no `{_RELEASE}` line, which names no release, as this empty one does"
            )
            breaches.append(Breach(BreachKind.RELEASE_EMPTY, f.path, no, line, accepted))
    return release


def _title(package_id: str, headings: list[Heading]) -> tuple[str, Heading | None]:
    """The title of the first heading opening with the ID, and that heading; "" and None where none
    does."""
    opening = re.compile(re.escape(package_id) + _ID_END)
    for h in headings:
        m = opening.match(h.text)
        if m:
            return _after_separator(h.text[m.end() :]), h
    return "", None


def _title_opens_with(title: str, prefix: str) -> bool:
    """Whether title begins with prefix followed by its end or a character that is not a letter or digit."""
    return title.startswith(prefix) and not title[len(prefix) : len(prefix) + 1].isalnum()


def _unpaired_post_plan(packages: list[WorkPackage]) -> list[Breach]:
    """A breach at the row of each post-plan review package where the plan has no post-plan burndown
    package, and of each burndown package where it has no review package."""
    breaches = []
    for own, other, kind in (
        (_REVIEW, _BURNDOWN, BreachKind.REVIEW_UNPAIRED),
        (_BURNDOWN, _REVIEW, BreachKind.BURNDOWN_UNPAIRED),
    ):
        if any(_title_opens_with(p.title, other) for p in packages):
            continue
        accepted = (
            f"a package of its own: a status-table row with an ID no other row uses, and a heading"
            f" opening with that ID then `{other}`, case as shown: under `## {other}` where that is"
            f" present, as `### <ID> {other}`; or, only where the plan is to hold no {other.lower()},"
            f" no {own.lower()} package either"
        )
        breaches += [
            Breach(kind, p.path, p.line, f"{p.id} {p.title}", accepted)
            for p in packages
            if _title_opens_with(p.title, own)
        ]
    return breaches


def _after_separator(text: str) -> str:
    return text[cast(re.Match[str], _SEPARATOR.match(text)).end() :]


def _opening_word(words: re.Pattern[str], cell: str) -> tuple[str | None, str]:
    """The word of words that cell opens with and the text after it, a breach where any; (None, cell)
    where it opens with none."""
    m = words.match(cell)
    if not m:
        return None, cell
    return m.group(1), cell[m.end() :]


def _cell_word(
    cell: str,
    words: re.Pattern[str],
    *,
    column: str,
    no_word: str,
    word_kind: BreachKind,
    text_kind: BreachKind,
    at: tuple[str, int],
    breaches: list[Breach],
) -> str | None:
    """The word of words a status row's cell in column opens with; None where it opens with none.
    Reports word_kind, no_word accepted, where it opens with none, and text_kind where text follows
    the word; at is the row's (path, 1-based line)."""
    word, after = _opening_word(words, cell)
    if word is None:
        breaches.append(Breach(word_kind, *at, cell, no_word))
    elif after:
        accepted = f"the {column} cell `{word}` alone, the text after it moved to the row's `Notes` cell"
        breaches.append(Breach(text_kind, *at, cell, accepted))
    return word


def dispatch_ids(cell: str) -> list[str]:
    """The identifiers a Dispatch cell carries, in order: the cell split on whitespace, commas and
    semicolons."""
    return [token for token in _DISPATCH_IDS.split(cell) if token]


def read_plan(path: str, *, status_document: str | None = None) -> Plan:
    """The plan at path, a monolith or a diced tree's entry point, read as the plan form directs.

    Where status_document names a file, the status table is read from it and the plan is read for
    its headings and its release line; where it is None, the plan is read whole, its own status
    table included. Raises OSError where a file of the plan, or the status document, cannot be read.
    The breaches are in reading order: by file in the plan's reading order, then by line, those on
    one line in the order found."""
    files = plan_files(path)
    opening = files[0]
    h1 = h1_line(opening.lines, opening.fenced)
    h1_at: tuple[str, int] | None = None
    title = ""
    if h1 is not None:
        title, h1_at = opening.lines[h1 - 1][2:].strip(), (opening.path, h1)
    breaches: list[Breach] = []
    release = _release(opening, h1_at, breaches)
    for f in files[1:]:
        _release(f, h1_at, breaches)
    headings = [h for f in files for h in file_headings(f)]
    status = [read_file(status_document)] if status_document is not None else []
    table = status_table(status or files)
    packages = _packages(table, headings, breaches) if table is not None else []
    breaches += _unpaired_post_plan(packages)
    plan_order = {f.path: k for k, f in enumerate(files)}
    # The status document's rows are a breach's line where they are not the plan's own; the plan's
    # breaches keep their reading order ahead of them, so no key compares two rows' lines across files.
    order = {f.path: k for k, f in enumerate([*files, *status])}
    breaches.sort(key=lambda b: (order[b.path], b.line if b.path in plan_order else 0))
    return Plan(title, release, title.startswith(HARDENING), packages, breaches)


def _packages(table: StatusTable, headings: list[Heading], breaches: list[Breach]) -> list[WorkPackage]:
    """The work packages of the status table's rows, reporting the table's breaches."""
    table_path, header = table.path, table.header
    columns = header_columns(header)
    if "rating" not in columns:
        accepted = f"a `Rating` column in the status table's header; in each row, {_RATING_FORM}"
        breaches.append(Breach(BreachKind.RATING_MISSING, table_path, table.line, table.text, accepted))
    package_col, state_col = columns["package"], columns["state"]
    lifetime_col = columns.get("lifetime")
    rating_col = columns.get("rating")
    dispatch_col = columns.get("dispatch")
    notes_col = columns.get("notes")
    first_rows: dict[str, int] = {}
    packages = []
    for no, cells in table.rows:
        package_id = cells[package_col]
        if not package_id:
            continue
        if package_id in first_rows:
            accepted = (
                "each Package ID on one row only; where the two rows are one package, delete one row; where they"
                " are two, give this row a new ID and change this package's heading and each mention of it to match"
            )
            found = f"{package_id} (first row: line {first_rows[package_id]})"
            breaches.append(Breach(BreachKind.ID_REPEATED, table_path, no, found, accepted))
        first_rows.setdefault(package_id, no)
        if " " in package_id:
            accepted = (
                f"a Package ID with no spaces, such as `{package_id.replace(' ', '')}`, where no other row uses it;"
                " change the package's heading and each mention of the ID in the plan to match"
            )
            breaches.append(Breach(BreachKind.ID_SPACE, table_path, no, package_id, accepted))
        word = _cell_word(
            cells[state_col],
            _STATE,
            column="State",
            no_word=(
                "a State cell holding the word its text means: `drafted` (not yet ready to hand to an agent as"
                " it stands), `dispatchable` (ready to hand to an agent), `in progress` (dispatched, not yet"
                " landed) or `landed` (accepted and committed), lowercase and without markup, any other text"
                " moved to the row's `Notes` cell"
            ),
            word_kind=BreachKind.STATE_WORD,
            text_kind=BreachKind.STATE_TEXT,
            at=(table_path, no),
            breaches=breaches,
        )
        lifetime = cells[lifetime_col] if lifetime_col is not None else None
        rating = None
        if rating_col is not None:
            rating = _cell_word(
                cells[rating_col],
                _RATING,
                column="Rating",
                no_word=f"a Rating cell holding {_RATING_FORM}",
                word_kind=BreachKind.RATING_WORD,
                text_kind=BreachKind.RATING_TEXT,
                at=(table_path, no),
                breaches=breaches,
            )
        title, heading = _title(package_id, headings)
        if heading is None:
            accepted = (
                "a heading, at any level, opening with the package's ID, then its title: `### <ID> <title>`. A"
                " heading naming the package without opening with the ID takes the ID moved to its front; a"
                " heading that only mentions the ID, or none at all, gives the package a heading opening with"
                " the ID. The two cases are not told apart here, so this report covers both"
            )
            breaches.append(Breach(BreachKind.HEADING_MISSING, table_path, no, package_id, accepted))
        packages.append(
            WorkPackage(
                package_id,
                title,
                word,
                cells[notes_col] if notes_col is not None else "",
                lifetime,
                rating,
                cells[dispatch_col] if dispatch_col is not None else "",
                table_path,
                no,
                heading,
            )
        )
    return packages


def _part(kind: str, h: Heading, following: list[Heading], f: PlanFile, end: int) -> Part:
    """The part of kind headed by h in f, following being the headings of f after h, end the
    0-based exclusive end of f's own lines."""
    first = h.line - 1
    stop = next((g.line - 1 for g in following if g.level <= 3), end)
    last = next(i for i in range(stop - 1, first - 1, -1) if not is_blank(f.lines[i]))
    title = plain_text(h.text) if kind == TICKET else h.text
    return Part(kind, h.text, title, h.anchor, f.path, first, last, None)


def read_layout(files: list[PlanFile], *, cut: bool = False) -> Layout:
    """The parts and breaches of files, already read, in the ticket layout, read as one document in
    the order given: a category in one file holds the tickets of the files after it, up to the next
    heading of level 1 or 2. Each file is read whole; with cut, a head file is read only to its
    Contents cut. A ticket carried into a later file runs on where a non-blank line there comes
    before any heading of level 3 or less. Nothing is read from disk. Parts and breaches are in
    document order."""
    layout = Layout()
    in_category = False
    ticket: Part | None = None  # the ticket whose text the reading is in
    awaiting: Part | None = None  # the category whose first_text is still to be found
    for f in files:
        end = own_end(f.path, f.lines) if cut else len(f.lines)
        headings = [h for h in file_headings(f) if h.line <= end]
        at = {h.line: k for k, h in enumerate(headings)}
        for no in range(1, end + 1):
            line, found = f.lines[no - 1], at.get(no)
            if found is None or headings[found].level > 3:  # text: no heading, or one of level 4 or more
                if ticket is not None and ticket.path != f.path and not is_blank(line):
                    ticket.runs_on = True
                if ticket is None and not f.fenced[no - 1] and _OLD_FORM_ITEM.match(line):
                    accepted = (
                        "a ticket as a `### <title>` heading below a `## <category>` heading, its text below the"
                        " heading; a list item only inside a ticket's text"
                    )
                    layout.breaches.append(Breach(BreachKind.OLD_FORM_ITEM, f.path, no, line, accepted))
                elif awaiting is not None and not (f.fenced[no - 1] or is_blank(line)):
                    awaiting.first_text, awaiting = (f.path, no), None
                continue
            h, following = headings[found], headings[found + 1 :]
            if h.level <= 2:
                in_category, ticket, awaiting = h.level == 2, None, None
                if in_category:
                    awaiting = _part(CATEGORY, h, following, f, end)
                    layout.parts.append(awaiting)
            elif not in_category:
                accepted = "`### <title>` only below a `## <category>` heading: move it under a category"
                layout.breaches.append(Breach(BreachKind.TICKET_OUTSIDE, f.path, no, line, accepted))
            else:
                awaiting = None
                ticket = _part(TICKET, h, following, f, end)
                if not ticket.title.strip():
                    accepted = "`### <title>`, its text not empty once links are reduced to their text"
                    layout.breaches.append(Breach(BreachKind.TICKET_EMPTY, f.path, no, line, accepted))
                layout.parts.append(ticket)
    return layout


def _opening_line(f: PlanFile) -> tuple[int, str]:
    """The 1-based line of f's first level-1 heading, else 1, and its text; "" where f is empty."""
    no = h1_line(f.lines, f.fenced) or 1
    return no, f.lines[no - 1] if f.lines else ""


def read_roadmap(path: str) -> Layout:
    """The roadmap at path, one file whatever its name, as roadmap_from_file reads it. Raises
    OSError where it cannot be read."""
    return roadmap_from_file(read_file(path))


def roadmap_from_file(f: PlanFile) -> Layout:
    """The roadmap f, already read, in the ticket layout, with a NO_CATEGORY breach where it holds no
    category. Breaches are in line order."""
    layout = read_layout([f])
    if not any(p.kind == CATEGORY for p in layout.parts):
        no, found = _opening_line(f)
        accepted = "at least one `## <category>` heading, its tickets below it as `### <title>` headings"
        layout.breaches.append(Breach(BreachKind.NO_CATEGORY, f.path, no, found, accepted))
        layout.breaches.sort(key=lambda b: b.line)
    return layout


def _section_breach(part: Part, line: str) -> Breach:
    """The breach of a level-2 heading that is not a delta heading: misspelled where it equals one
    without regard to case and with each whitespace run read as one space."""
    folded = " ".join(part.heading.split()).casefold()
    meant = next((d for d in DELTA_HEADINGS if d.casefold() == folded), None)
    if meant is not None:
        return Breach(BreachKind.DELTA_MISSPELLED, part.path, part.first + 1, line, f"`## {meant}`, spelled exactly so")
    accepted = f"no level-2 heading but {_DELTA_LIST}: make this a heading of another level, or plain text"
    return Breach(BreachKind.NOT_A_DELTA, part.path, part.first + 1, line, accepted)


def _delta_breach(part: Part, line: str, deltas: dict[str, Part]) -> Breach | None:
    """The breach of the delta headed by part, deltas being the deltas met before it, each first
    occurrence in document order; None where it is in place."""
    earlier = deltas.get(part.heading)
    if earlier is not None:
        accepted = (
            f"each delta heading once: move this delta's entries under `## {part.heading}` at"
            f" {earlier.path}:{earlier.first + 1}, and delete this heading"
        )
        return Breach(BreachKind.DELTA_REPEATED, part.path, part.first + 1, line, accepted)
    order = DELTA_HEADINGS.index
    later = next((d for d in deltas.values() if order(d.heading) > order(part.heading)), None)
    if later is None:
        return None
    accepted = (
        f"the deltas in the order {_DELTA_LIST}: move this delta, heading and entries, above `## {later.heading}`"
        f" at {later.path}:{later.first + 1}"
    )
    return Breach(BreachKind.DELTA_ORDER, part.path, part.first + 1, line, accepted)


def _fenced_passage(lines: list[str], fenced: list[bool], opener: int) -> tuple[str, int]:
    """The passage between the fences of the block opening at lines[opener], fenced the file's
    per-line fence flags, and the index after its closer: the first line after the opener whose flag
    is false follows the closer. A block whose fence never closes runs to the end of lines."""
    after = next((i for i in range(opener + 1, len(lines)) if not fenced[i]), len(lines))
    return "\n".join(lines[opener + 1 : after - 1]), after


def _next_nonblank(lines: list[str], start: int, end: int) -> int:
    """The index of the first non-blank line in lines[start:end]; end where there is none."""
    i = start
    while i < end and is_blank(lines[i]):
        i += 1
    return i


def _entry_target(target: str, path: str) -> str | None:
    """The file target, an entry heading's one link, names, resolved relative to path's directory;
    None where the link is a URL, empty or fragment-only."""
    if not target or target.startswith("#") or URL_SCHEME.match(target):
        return None
    return os.path.normpath(os.path.join(os.path.dirname(path), target.split("#", 1)[0]))


def _entry_pairs(part: Part, lines: list[str], fenced: list[bool], target: str) -> tuple[list[Pair], list[Breach]]:
    """The pairs in part's body and the breach of each pair label that opens no pair. part is an
    entry whose target is target; its body is the lines after its heading to part.last."""
    pairs: list[Pair] = []
    breaches: list[Breach] = []
    accepted = (
        "a pair label followed by its fenced block: `**As it stands:**` and its block, then `**Becomes:**`"
        " and its block"
    )
    end = part.last + 1
    i = part.first + 1
    while i < end:
        line = lines[i]
        if not fenced[i] and line.strip() == AS_IT_STANDS:
            from_label = i
            opener = _next_nonblank(lines, i + 1, end)
            if opener >= end or not fenced[opener]:
                breaches.append(Breach(BreachKind.PAIR_INCOMPLETE, part.path, i + 1, line, accepted))
                i += 1
                continue
            source, after = _fenced_passage(lines, fenced, opener)
            becomes_label = _next_nonblank(lines, after, end)
            if becomes_label >= end or fenced[becomes_label] or lines[becomes_label].strip() != BECOMES:
                breaches.append(Breach(BreachKind.PAIR_INCOMPLETE, part.path, i + 1, line, accepted))
                i = after
                continue
            becomes_opener = _next_nonblank(lines, becomes_label + 1, end)
            if becomes_opener >= end or not fenced[becomes_opener]:
                breaches.append(
                    Breach(BreachKind.PAIR_INCOMPLETE, part.path, becomes_label + 1, lines[becomes_label], accepted)
                )
                # the becomes label is consumed: the scan's own orphan-label branch would report it again
                i = becomes_label + 1
                continue
            becomes, after = _fenced_passage(lines, fenced, becomes_opener)
            pairs.append(Pair(part.path, from_label + 1, target, source, becomes))
            i = after
            continue
        if not fenced[i] and line.strip() == BECOMES:
            breaches.append(Breach(BreachKind.PAIR_INCOMPLETE, part.path, i + 1, line, accepted))
        i += 1
    return pairs, breaches


def _entry_part_breaches(part: Part, lines: list[str], fenced: list[bool]) -> list[Breach]:
    """The breaches of the parts rule in part, a Code delta entry: a non-blank line between its heading
    and its first part label, and part labels that are not PART_LABELS, in order."""
    labels: list[tuple[int, str]] = []  # (0-based line, label), in line order
    for i in range(part.first + 1, part.last + 1):
        opening = lines[i].lstrip(" ")
        label = next((candidate for candidate in PART_LABELS if opening.startswith(candidate)), None)
        if label is not None and not fenced[i]:
            labels.append((i, label))
    breaches: list[Breach] = []
    if labels:
        preface = next((i for i in range(part.first + 1, labels[0][0]) if not is_blank(lines[i])), None)
        if preface is not None:
            accepted = (
                "nothing between a Code delta entry's heading and its first part label: move this line into a part"
            )
            breaches.append(Breach(BreachKind.PARTS_PREFACE, part.path, preface + 1, lines[preface], accepted))
    if tuple(label for _, label in labels) != PART_LABELS:
        accepted = (
            f"one {PART_LABELS[0]} part label, then one {PART_LABELS[1]} part label, each opening a line outside"
            " fenced code"
        )
        breaches.append(Breach(BreachKind.PARTS_ORDER, part.path, part.first + 1, lines[part.first], accepted))
    return breaches


def read_design(path: str) -> Design:
    """The design at path, a monolith or a diced tree's entry point, read as the design form
    directs. Raises OSError where a file of the design cannot be read. Parts and breaches are in
    document order (design_files), by line within a file."""
    return design_from_files(design_files(path))


def design_from_files(files: list[PlanFile]) -> Design:
    """The design of files, already read, as design_files gives them (never empty), read as
    read_design reads one: read_layout's parts and breaches, a delta's category made a DELTA part and
    its tickets ENTRY parts, and the breaches of the delta rules. A diced design's head files are read
    to their Contents cut, and its section files at the levels undice restores. Nothing is read from
    disk."""
    layout = read_layout(_ladders_restored(files), cut=os.path.basename(files[0].path) == ENTRY_POINT)
    design = Design(breaches=list(layout.breaches), files=[f.path for f in files])
    lines = {f.path: f.lines for f in files}
    fenced = {f.path: f.fenced for f in files}
    deltas: dict[str, Part] = {}
    in_delta = False  # the last CATEGORY part met is a delta
    in_code_delta = False  # ... and it is a Code delta
    for part in layout.parts:
        if part.kind == CATEGORY:
            line = lines[part.path][part.first]
            in_delta = part.heading in DELTA_HEADINGS
            in_code_delta = part.heading == CODE_DELTA
            if not in_delta:
                design.breaches.append(_section_breach(part, line))
            else:
                breach = _delta_breach(part, line, deltas)
                design.breaches += [breach] if breach is not None else []
                deltas.setdefault(part.heading, part)
                part = replace(part, kind=DELTA)
                if part.first_text is not None:
                    path, no = part.first_text
                    accepted = (
                        "only `### <leaf or section>` entries inside a delta: put this line under an entry's heading,"
                        " or move it out of the delta"
                    )
                    design.breaches.append(Breach(BreachKind.DELTA_CONTENT, path, no, lines[path][no - 1], accepted))
        elif in_delta:
            part = replace(part, kind=ENTRY)
            heading_line = lines[part.path][part.first]
            links = link_targets(part.heading)
            if len(links) > 1 and part.title.strip():
                accepted = "an entry heading carrying one link at most, so its target is the file that link names"
                design.breaches.append(Breach(BreachKind.MULTI_LINK, part.path, part.first + 1, heading_line, accepted))
            else:
                target = _entry_target(links[0], part.path) if len(links) == 1 else None
                part = replace(part, target=target)
                if target is not None and not part.runs_on:
                    pairs, pair_breaches = _entry_pairs(part, lines[part.path], fenced[part.path], target)
                    part = replace(part, pairs=pairs)
                    design.breaches += pair_breaches
            if part.runs_on:
                accepted = "each entry whole in its own file: dice a design with `--split-level 3`"
                design.breaches.append(
                    Breach(BreachKind.ENTRY_RUNS_ON, part.path, part.first + 1, heading_line, accepted)
                )
            elif in_code_delta:
                design.breaches += _entry_part_breaches(part, lines[part.path], fenced[part.path])
        design.parts.append(part)
    if not deltas:
        opening = files[0]
        no, found = _opening_line(opening)
        accepted = f"at least one delta of {_DELTA_LIST}, in that order, each holding `### <leaf or section>` entries"
        design.breaches.append(Breach(BreachKind.NO_DELTA, opening.path, no, found, accepted))
    design.breaches.sort(key=document_order(design.files))
    return design


def document_order(files: list[str]) -> Callable[[Breach], tuple[int, int]]:
    """The sort key putting breaches in document order: by file in files' order, then by line."""
    order = {path: k for k, path in enumerate(files)}
    return lambda breach: (order[breach.path], breach.line)


def find_project_root(start: str) -> str | None:
    """The nearest of start and its ancestors holding an entry named `.git`; None where none does."""
    directory = os.path.abspath(start)
    while True:
        if os.path.lexists(os.path.join(directory, ".git")):
            return directory
        parent = os.path.dirname(directory)
        if parent == directory:
            return None
        directory = parent


def document_locations(root: str, monolith: str) -> tuple[str, str]:
    """The two paths the document named monolith can exist at under root: its monolith's path, then
    its diced tree's entry-point path, neither read."""
    return (
        os.path.join(root, monolith),
        os.path.join(root, os.path.splitext(monolith)[0], ENTRY_POINT),
    )


def active_document(root: str, monolith: str) -> str | None:
    """The file to read for the project document named monolith (ACTIVE_PLAN, ACTIVE_DESIGN): the
    monolith where it exists, else its diced tree's entry point, else None."""
    path, entry = document_locations(root, monolith)
    if os.path.isfile(path):
        return path
    return entry if os.path.isfile(entry) else None


def roadmap_file(root: str) -> str | None:
    """`ROADMAP.md` under root where it is a file; else None."""
    path = os.path.join(root, ROADMAP)
    return path if os.path.isfile(path) else None


def plan_status(plan: str) -> str | None:
    """The status document of the plan at plan, a monolith or a diced tree's entry point: the plan's
    name with `_STATUS.md` appended, beside the monolith or the tree's directory, where an entry of
    that name is there; else None. An entry no file can be read at, a dangling symbolic link among
    them, is the status document too, and fails when it is read as any file of the plan does."""
    if os.path.basename(plan) == ENTRY_POINT:
        named = os.path.normpath(os.path.dirname(plan) or os.curdir)
        if os.path.basename(named) in (os.curdir, os.pardir):  # the tree's name is only in its absolute path
            named = os.path.abspath(named)
    else:
        named = os.path.splitext(plan)[0]
    path = named + _STATUS_SUFFIX
    return path if os.path.lexists(path) else None


def active_plan_status(root: str) -> str | None:
    """The status document the active plan under root is read by, as plan_status names it:
    `ACTIVE_PLAN_STATUS.md` under the root for either form of the plan; None where there is no
    active plan for it to belong to, or no such entry."""
    plan = active_document(root, ACTIVE_PLAN)
    return plan_status(plan) if plan is not None else None


def parked_work(root: str) -> list[ParkedWork]:
    """The pieces of parked work under root, sorted by name, then files. Each parked file, a `.md`
    file in the parked-designs directory other than `README.md`, and each parked tree, a
    subdirectory there holding an entry point, has a parked name: the file's name without `.md`, the
    tree's directory name. A name ending in one of _TOPIC_SUFFIXES makes what comes before it a
    topic; a name that is a topic or opens with `<topic>_` joins the longest such topic, and the
    files of one topic are one piece. Every other parked file or tree is a piece of its own."""
    directory = os.path.join(root, PARKED_DESIGNS)
    if not os.path.isdir(directory):
        return []
    named: list[tuple[str, str]] = []  # (parked name, file)
    for name in sorted(os.listdir(directory)):
        path = os.path.join(directory, name)
        if os.path.isdir(path):
            entry = os.path.join(path, ENTRY_POINT)
            if os.path.isfile(entry):
                named.append((name, entry))
        elif name.endswith(".md") and name != "README.md" and os.path.isfile(path):
            named.append((name[: -len(".md")], path))
    topics = {n[: -len(s)] for n, _ in named for s in _TOPIC_SUFFIXES if n.endswith(s) and n != s}
    work: list[ParkedWork] = []
    grouped: dict[str, list[str]] = {}
    for name, path in named:
        joins = [t for t in topics if name == t or name.startswith(t + "_")]
        if joins:
            grouped.setdefault(max(joins, key=len), []).append(path)
        else:
            work.append(ParkedWork(name, [path]))
    work += [ParkedWork(topic, sorted(files)) for topic, files in grouped.items()]
    return sorted(work, key=lambda w: (w.name, w.files))
