"""dupe_sweep — what the python pass reads: the owned python trees.

The owned trees are `devpro/` and `devtools/` — `devtools/tests/` among them; the repository's `tests/` is unswept because a fixture is data and a test function is called by pytest.
"""

import ast
import logging

from .corpus import corpus

log = logging.getLogger(__name__)

CODE_PREFIXES = ("devpro", "devtools")


def code_corpus(*, rev: str | None) -> dict[str, str]:
    return corpus(rev=rev, prefixes=list(CODE_PREFIXES), suffix=".py")


def parse_module(path: str, text: str) -> ast.Module | None:
    try:
        return ast.parse(text, filename=path)
    except SyntaxError as exc:
        log.warning("%s does not parse (%s) — skipped", path, exc)
        return None
