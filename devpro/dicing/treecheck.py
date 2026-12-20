"""The tree check: in a diced tree, every document is linked from its parent, and every document is
reachable by links from the root's entry point.

A tree has two structural patterns ([heads](heads.py)). Its root is a volume, opening at
`entry-point.md`; a direct child of the root holding an `entry-point.md` is a volume of its own; and
every other directory holding an `index.md` is a broken-out section. A top-level directory whose head
is `index.md` is neither: it is a section where the tree's own form says a volume stands, and it is
reported as one. A document's parent is its directory's head; a head's parent is its parent
directory's head; the root's own head has none.
"""

import logging
import os
from collections import deque

from .heads import ENTRY_POINT, HEADS, INDEX, heads_of
from .linkcheck import markdown_files, prose_links
from .linkrewrite import URL_SCHEME
from .textfile import read_lines

_logger = logging.getLogger(__name__)


def _head(directory: str) -> str | None:
    for name in HEADS:
        path = os.path.join(directory, name)
        if os.path.isfile(path):
            return path
    return None


def _misplaced_head(root: str) -> set[str]:
    """The top-level directories of a volume tree that open at `index.md` instead of `entry-point.md`:
    a tree whose root's head links an `entry-point.md` below it is the omnibus form, and every
    top-level directory under it is a volume's. A tree whose root links none is one document's, and
    its top-level directories are sections. Neither is misplacement; both are valid trees."""
    volumes = heads_of(os.path.join(root, ENTRY_POINT))
    if not volumes:
        return set()
    misplaced = set()
    for name in os.listdir(root):
        directory = os.path.join(root, name)
        if not os.path.isdir(directory) or name in volumes:
            continue
        if os.path.isfile(os.path.join(directory, INDEX)) and not os.path.isfile(os.path.join(directory, ENTRY_POINT)):
            misplaced.add(os.path.realpath(directory))
    return misplaced


def _links_to(path: str) -> set[str]:
    """The real paths of the files a document's relative links name, fragments dropped."""
    found = set()
    for _, target in prose_links(read_lines(path)):
        ref = target.partition("#")[0]
        if ref == "" or ref.startswith("/") or URL_SCHEME.match(ref):
            continue
        found.add(os.path.realpath(os.path.join(os.path.dirname(path), ref)))
    return found


def _reachable(links: dict[str, set[str]], *, entry: str, entry_real: str, real: dict[str, str]) -> set[str]:
    """The real paths reachable by links from entry, entry_real among them: a breadth-first walk over
    links, each real path that names a document in real followed once."""
    seen = {entry_real}
    queue = deque([entry])
    while queue:
        for dest in links[queue.popleft()]:
            if dest in real and dest not in seen:
                seen.add(dest)
                queue.append(real[dest])
    return seen


def check_tree(root: str) -> tuple[int, int]:
    """(documents checked, problems) for one tree, each problem reported."""
    entry = os.path.join(root, ENTRY_POINT)
    if not os.path.isfile(entry):
        _logger.warning("%s: no %s", root, ENTRY_POINT)
        return 0, 1
    root = root.rstrip(os.sep) or os.sep
    entry = os.path.join(root, ENTRY_POINT)
    files = markdown_files([root])
    real_path = {f: os.path.realpath(f) for f in files}
    real = {path: f for f, path in real_path.items()}
    links = {f: _links_to(f) for f in files}
    misplaced = _misplaced_head(root)
    problems = 0
    root_real = os.path.realpath(root)
    for f in files:
        directory = os.path.dirname(f)
        if real_path[f] == real_path[entry]:
            continue
        own_head = _head(directory)
        is_head = own_head is not None and real_path[own_head] == real_path[f]
        if is_head and os.path.realpath(directory) in misplaced:
            _logger.warning(
                "%s: a volume directory of this tree opens at %s, not %s: a volume's sections sit below it",
                f,
                ENTRY_POINT,
                INDEX,
            )
            problems += 1
        parent = _head(os.path.dirname(directory)) if is_head else own_head
        if parent is None or not os.path.realpath(os.path.dirname(parent)).startswith(root_real):
            _logger.warning("%s: no parent document (an %s or %s beside it or above it)", f, INDEX, ENTRY_POINT)
            problems += 1
            continue
        if real_path[f] not in links[parent]:
            _logger.warning("%s: not linked from its parent %s", f, parent)
            problems += 1
    reachable = _reachable(links, entry=entry, entry_real=real_path[entry], real=real)
    for f in files:
        if real_path[f] not in reachable:
            _logger.warning("%s: not reachable from %s", f, entry)
            problems += 1
    return len(files), problems


def check_trees(roots: list[str]) -> bool:
    checked = problems = 0
    for root in roots:
        n, p = check_tree(root)
        checked += n
        problems += p
    _logger.info("documents checked: %s, problems: %s", checked, problems)
    return problems == 0
