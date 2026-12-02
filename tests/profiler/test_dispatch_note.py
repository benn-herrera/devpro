"""The whole-document targets under opencode: the header targets `profiler.ts` writes no note for, held
to the board's own. What `profiler.ts` records as a dispatch's target is
`tests/profiler/opencode-capture.test.ts`'s."""

import json
import re
from pathlib import Path

from devpro.profiler.values import WHOLE_DOCUMENTS

_PACKAGE_ROOT = Path(__file__).resolve().parents[2]
_RESOURCES = _PACKAGE_ROOT / "devpro" / "harnesses" / "resources" / "opencode"


def test_the_whole_document_targets_are_one_text_profiler_ts_and_values_carry() -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `profiler.ts` decides which header targets run no
    verb by its own list of whole-document words, and `devpro/profiler/values.py`'s `WHOLE_DOCUMENTS`
    decides the same for the claude capture's note write and the claude dispatch gate; a word added
    to one alone leaves the harnesses disagreeing on a target, a note written under one harness and
    never under the other.

    The one text: `WHOLE_DOCUMENTS` and the resource's `const WHOLE_DOCUMENTS = […]` literal, each read
    from its own source and held to agree, so an edit to one alone breaks the test."""
    source = (_RESOURCES / "profiler.ts").read_text(encoding="utf-8")
    literal = re.search(r"^const WHOLE_DOCUMENTS = (\[.*\])$", source, re.MULTILINE)
    assert literal is not None, "profiler.ts carries no `const WHOLE_DOCUMENTS = […]` literal"

    assert json.loads(literal.group(1)) == list(WHOLE_DOCUMENTS)
