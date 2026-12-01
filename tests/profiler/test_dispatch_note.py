"""The dispatch note's header line under opencode: what `profiler.ts` records as the dispatch's target,
and the whole-document targets it writes no note for, held to the board's own."""

import json
import re
from pathlib import Path

from devpro.profiler.read import WHOLE_DOCUMENTS
from tests.profiler.conftest import _run_ts

_HERE = Path(__file__).parent
_PACKAGE_ROOT = Path(__file__).resolve().parents[2]
_RESOURCES = _PACKAGE_ROOT / "devpro" / "harnesses" / "resources" / "opencode"


def test_a_dispatched_briefs_header_line_is_the_records_plan_target(tmp_path: Path) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the opencode capture never reads a dispatched brief's
    header line, so no record carries the target a dispatch attends, and the board's Plan columns have
    no record to derive a header dot from.

    The brief's header line is the first line holding a non-whitespace character, and the word it
    names is the record's `plan_target`, the prose under it read no further; a brief opening with no
    header line records no target, and one whose line is not the first non-blank line is no header
    line either. The whole-document targets are recorded as their word: `design` and `plan` join no
    row and run no verb, so the record is the only carrier the board's column-header dots can read
    (`the-opencode-capture.md`, the dispatch note write)."""
    project = tmp_path / "project"
    project.mkdir()
    out = json.loads(_run_ts(_HERE / "profiler_contract_runner.ts", directory=project).stdout)
    calls = [
        record for record in out["records"] if record.get("session") == "ses_plans" and record.get("event") is None
    ]

    assert [record["plan_target"] for record in calls] == ["P3", None, "design", "plan", None]
    # Every call's record carries the field, the empty rendering included: a reader never meets a key
    # missing from a record the capture wrote.
    assert all("plan_target" in record for record in out["records"] if record.get("event") is None)


def test_the_whole_document_targets_are_one_text_profiler_ts_and_read_carry() -> None:
    """`clauses.TEST_PRECONDITION`. The defect: `profiler.ts` decides which header targets run no
    verb by its own list of whole-document words, and `devpro/profiler/read.py`'s `WHOLE_DOCUMENTS`
    decides which ones the board reads from the record; a word added to one alone leaves a dispatch
    the board reads as a whole document refused by the verb, or a package's note never written.

    The one text: `WHOLE_DOCUMENTS` and the resource's `const WHOLE_DOCUMENTS = […]` literal, each read
    from its own source and held to agree, so an edit to one alone breaks the test."""
    source = (_RESOURCES / "profiler.ts").read_text(encoding="utf-8")
    literal = re.search(r"^const WHOLE_DOCUMENTS = (\[.*\])$", source, re.MULTILINE)
    assert literal is not None, "profiler.ts carries no `const WHOLE_DOCUMENTS = […]` literal"

    assert json.loads(literal.group(1)) == list(WHOLE_DOCUMENTS)
