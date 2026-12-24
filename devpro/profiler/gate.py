"""The dispatch gates: Claude's `Agent` payload and a0lite's parsed target, a refusal or none out.

Claude's hook runs this through the installation's wrapper (`<wrapper> profiler gate claude`), in band, on
every `Agent` call at every depth: `cli` exits 2 with the refusal on stderr, which claude hands the
dispatching agent as text, and no child starts. a0lite's plugin entry runs
`profiler gate a0lite --target <target>` before it records or launches a dispatch. Both judge the
target through `_target_judgment`; Claude alone reads the brief's header line and description, while
the a0lite form takes the target already parsed and reads no payload. The rows come from
`doccheck.planform`'s reader of the plan under way.
"""

import json
import os
from dataclasses import dataclass
from pathlib import Path

from devpro.doccheck.planform import ACTIVE_PLAN, active_document, active_plan_status, document_locations, read_plan

from .capture import DESCRIPTION_TARGET, brief_of
from .values import (
    ARGS_LIMIT,
    HEADER_WORD,
    WHOLE_DOCUMENTS,
    Json,
    clip,
    first_line,
    header_line_target,
    project_dir,
)

# The opencode gate's `profiler.ts` carries the same sentence; the two refusals are one text through it.
NESTED_TARGET = "A dispatched agent's own dispatches take the target its own brief's header line names."


def _package_ids(root: Path) -> tuple[list[str] | None, str | None]:
    """The package IDs the status table of the plan under way at root holds, and why a package target
    has no row to name: no plan under way, or a file of it that cannot be read (IDs None)."""
    plan = active_document(str(root), ACTIVE_PLAN)
    if plan is None:
        monolith, entry = document_locations(str(root), ACTIVE_PLAN)
        return [], f"no plan is under way: neither {monolith} nor {entry} exists"
    try:
        packages = read_plan(plan, status_document=active_plan_status(str(root))).packages
    except OSError as error:
        return None, f"the plan's status table cannot be read: {error}"
    return [package.id for package in packages], None


@dataclass(frozen=True)
class _TargetJudgment:
    """What both gates need of one target: Claude's missing-target reason, the valid targets for the
    accepted form, and the package read behind them (`ids` None where the status table cannot be read)."""

    missing: str | None
    valid: str
    ids: list[str] | None
    unreadable: str | None


def _target_judgment(root: Path, target: str | None) -> _TargetJudgment:
    """Judge `target` against the whole-document literals and the active plan's package rows at `root`.
    A None target is Claude's missing header, which `dispatch_refusal` names, so it is no target failure
    here; the IDs are still read for the accepted form's valid targets."""
    ids, unreadable = _package_ids(root)
    valid = ", ".join([*WHOLE_DOCUMENTS, *(ids or [])])
    if target is None or target in WHOLE_DOCUMENTS or target in (ids or []):
        missing = None
    else:
        missing = unreadable or f"no row of the plan's status table names the target {target}"
    return _TargetJudgment(missing, valid, ids, unreadable)


def a0lite_refusal(root: Path, target: str) -> str | None:
    """The refusal of the a0lite target-only gate at `root`, None where `target` is a whole document or a
    row of the plan's status table. It judges no description; a refusal names the target, the accepted
    header form and every valid target, carrying Claude's no-plan or unreadable-table reason where that
    is why the target names no row."""
    judgment = _target_judgment(root, target)
    if judgment.missing is None:
        return None
    if judgment.unreadable is not None:
        if judgment.ids is None:
            missing = f"{judgment.unreadable}; the target is {target}"
        else:
            missing = (
                f"{judgment.unreadable}; no target names a row: no row of the plan's status table names"
                f" the target {target}"
            )
    else:
        missing = judgment.missing
        if judgment.ids == []:
            missing = f"{missing}; no target names a row"
    accepted = (
        f"accepted form: `{HEADER_WORD}: <target>` as the brief's first non-blank line, `<target>` one of"
        f" {judgment.valid}"
    )
    return f"refused: {missing}. {NESTED_TARGET} {accepted}."


def dispatch_refusal(text: str) -> str | None:
    """The refusal of the `Agent` call whose hook payload is `text`, None where the call is in form: its
    brief opens with a header line naming a row of the plan's status table or a whole document, and
    its description opens with the header line's target in brackets and a space. The refusal names
    each thing missing, the accepted form and the valid targets."""
    payload: Json = json.loads(text)
    tool_input = payload.get("tool_input") or {}
    first = first_line(brief_of(payload))
    target = header_line_target(first)
    judgment = _target_judgment(project_dir(payload.get("cwd") or os.getcwd()), target)
    missing = []
    if target is None:
        line = clip(first, ARGS_LIMIT)
        missing.append(
            f"the brief's first non-blank line opens with the header word but is no header line: {line}"
            if line.startswith(HEADER_WORD)
            else f"the brief carries no header line: its first non-blank line is {line}"
        )
    elif judgment.missing is not None:
        missing.append(judgment.missing)
    if target is not None:
        description = str(tool_input.get("description") or "")
        bracket = DESCRIPTION_TARGET.match(description)
        if bracket is None:
            missing.append(f"the description does not open with `[{target}] `: it is {clip(description, ARGS_LIMIT)}")
        elif bracket.group(1) != target:
            missing.append(f"the description's bracket names `{bracket.group(1)}` and the header line names `{target}`")
    if not missing:
        return None
    accepted = (
        f"accepted form: `{HEADER_WORD}: <target>` as the brief's first non-blank line, `<target>` one of"
        f" {judgment.valid}; a description opening `[<target>] `"
    )
    return f"refused: {'; '.join(missing)}. {NESTED_TARGET} {accepted}."
