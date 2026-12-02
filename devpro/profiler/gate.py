"""The claude dispatch gate: one `Agent` call's `PreToolUse` payload in, its refusal or none out.

The hook runs this through the installation's wrapper (`<wrapper> profiler gate claude`), in band, on
every `Agent` call at every depth: `cli` exits 2 with the refusal on stderr, which claude hands the
dispatching agent as text, and no child starts. The header line is read by the capture's own
`header_target`, and the rows by `doccheck.planform`'s reader of the plan under way.
"""

import json
import os
import re
from pathlib import Path

from devpro.doccheck.planform import ACTIVE_PLAN, active_document, active_plan_status, document_locations, read_plan

from .capture import HEADER_WORD, brief_of, header_target
from .read import WHOLE_DOCUMENTS
from .values import ARGS_LIMIT, Json, clip, first_line, project_dir

# A description's bracketed opening, `[P2] fix the parser`: group 1 the target it names.
DESCRIPTION_BRACKET = re.compile(r"\[([^\]]*)\] ")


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


def dispatch_refusal(text: str) -> str | None:
    """The refusal of the `Agent` call whose hook payload is `text`, None where the call is in form: its
    brief opens with a header line naming a row of the plan's status table or a whole document, it
    runs in the background, and its description opens with the header line's target in brackets and
    a space. The refusal names each thing missing, the accepted form and the valid targets."""
    payload: Json = json.loads(text)
    tool_input = payload.get("tool_input") or {}
    ids, unreadable = _package_ids(project_dir(payload.get("cwd") or os.getcwd()))
    target = header_target(payload)
    missing = []
    if target is None:
        line = clip(first_line(brief_of(payload)), ARGS_LIMIT)
        missing.append(
            f"the brief's first non-blank line opens with the header word but is no header line: {line}"
            if line.startswith(HEADER_WORD)
            else f"the brief carries no header line: its first non-blank line is {line}"
        )
    elif target not in WHOLE_DOCUMENTS and target not in (ids or []):
        missing.append(unreadable or f"no row of the plan's status table names the target {target}")
    background = tool_input.get("run_in_background")
    if background is not True:
        missing.append(f"the dispatch does not run in the background: `run_in_background` is {json.dumps(background)}")
    if target is not None:
        description = str(tool_input.get("description") or "")
        bracket = DESCRIPTION_BRACKET.match(description)
        if bracket is None:
            missing.append(f"the description does not open with `[{target}] `: it is {clip(description, ARGS_LIMIT)}")
        elif bracket.group(1) != target:
            missing.append(f"the description's bracket names `{bracket.group(1)}` and the header line names `{target}`")
    if not missing:
        return None
    valid = ", ".join([*WHOLE_DOCUMENTS, *(ids or [])])
    accepted = (
        f"accepted form: `{HEADER_WORD}: <target>` as the brief's first non-blank line, `<target>` one of"
        f" {valid}; `run_in_background: true`; a description opening `[<target>] `"
    )
    return f"refused: {'; '.join(missing)}. {accepted}."
