"""The reassembly check: the leaves, read in order with their Contents blocks dropped and their
links brought back to the form link targets writes from the document, reproduce the monolith line
for line."""

import logging
import os

from .heads import HEADS, contents_cut
from .linkrewrite import Linker, Tree, parent_dir
from .outline import _HEADING, Outline, Section
from .split import _rebased
from .textfile import FenceTracker, fence_flags, read_lines

_logger = logging.getLogger(__name__)


def own_end(path: str, lines: list[str]) -> int:
    """Where the lines of the tree file at path end as its own: at a head file's Contents block,
    else at the file's end."""
    cut = contents_cut(lines) if os.path.basename(path) in HEADS else -1
    return cut if cut >= 0 else len(lines)


def top_is_rebased(leaf: list[str]) -> bool:
    """Whether a section's file opens at the re-based write form, its top heading at level 1. The
    pre-change form never does: no planned section is level 1 (`outline.plan_sections`). The entry
    point is not a section and its title is written as the monolith has it."""
    if not leaf:
        return False
    match = _HEADING.match(leaf[0])
    return match is not None and match.end() == 2


def shift_back(lines: list[str], level: int) -> list[str]:
    """A re-based file's lines with its heading ladder put back where its top sits at `level`: the
    writer moved the ladder up by 1 - level, so the top lands at `level` and every other unfenced
    heading gains level - 1; fenced lines as they stand."""
    fence = FenceTracker()
    return [
        (
            _rebased(line, delta=level - 1, top=level if no == 0 else None)
            if not fence.inside(line) and _HEADING.match(line)
            else line
        )
        for no, line in enumerate(lines)
    ]


def check_reassembly(
    sections: list[Section],
    lines: list[str],
    tree: Tree,
) -> bool:
    """Compare the tree's files with the monolith line for line, each section's path written under
    tree.out. Each line's written form is the one its file's own place in the tree gives it, so the
    comparison holds wherever the tree is read from."""
    linker = Linker(Outline(sections), tree, lines)
    fenced = fence_flags(lines)
    k = 0
    for s in sections:
        path = f"{tree.out}/{s.path}"
        try:
            leaf = read_lines(path)
        except OSError:
            _logger.error("reassemble: cannot read %s", path)
            return False
        if s.kind != "L":
            cut = contents_cut(leaf)
            if cut < 0:
                _logger.warning("reassemble: no Contents block in %s", path)
                return False
            leaf = leaf[:cut]
        leaf_dir = parent_dir(s.path)
        fence = FenceTracker()
        canonical = [line if fence.inside(line) else linker.canonical(line, leaf_dir) for line in leaf]
        # a leaf in the re-based form has its ladder shifted back for the compare; one in the
        # pre-change form is already at the monolith's levels and compares as it stands
        if s.id > 0 and top_is_rebased(leaf):
            canonical = shift_back(canonical, s.level)
        for got in canonical:
            want = ""
            if k < len(lines):
                next_line = lines[k + 1] if k + 1 < len(lines) else ""
                want = lines[k] if fenced[k] else linker.written(lines[k], leaf_dir, next_line)
            k += 1
            if got != want:
                _logger.warning("reassemble: first difference at monolith line %s (%s)", k, path)
                _logger.warning("  want: %s", want)
                _logger.warning("  got:  %s", got)
                return False
    if k != len(lines):
        _logger.warning("reassemble: leaves hold %s lines, monolith %s", k, len(lines))
        return False
    _logger.info("reassemble ok: %s lines", k)
    return True
