"""The check and plan-ticket verbs' argparse surface and dispatch: `devpro check-plan`,
`devpro check-design` and `devpro check-roadmap`, and `devpro edit-plan-ticket`.

`add_verbs` adds the four verbs to `devpro.cli.build_parser`'s subparsers; `run` dispatches one and
returns its exit status: 0 on success, 1 when a check fails or the plan-ticket edit is refused, 2 on
a usage error or a refusal to run. Each verb's implementation is imported where that verb is
dispatched, so registering the verbs imports none: the plan-ticket verb's is
`devpro.doccheck.ticketedit`.
"""

import argparse
import os
import sys
from io import TextIOWrapper
from typing import cast

CHECK_PLAN = "check-plan"
CHECK_DESIGN = "check-design"
CHECK_ROADMAP = "check-roadmap"
EDIT_PLAN_TICKET = "edit-plan-ticket"
VERBS = (CHECK_PLAN, CHECK_DESIGN, CHECK_ROADMAP, EDIT_PLAN_TICKET)
"""The verbs `add_verbs` adds and `run` dispatches."""


def add_verbs(subparsers: "argparse._SubParsersAction[argparse.ArgumentParser]") -> None:
    """Add the four verbs — the three checks and edit-plan-ticket — to subparsers, each refusing abbreviations."""
    plan = subparsers.add_parser(
        CHECK_PLAN, help="check a plan's status form, as the board reads it", allow_abbrev=False
    )
    plan.add_argument(
        "plan",
        nargs="?",
        help="the plan, or a diced plan's entry-point.md; default the active plan of the project the current"
        " directory is in",
    )

    checked_design = subparsers.add_parser(
        CHECK_DESIGN,
        help="check a design's final form and its delta pairs against their targets",
        allow_abbrev=False,
    )
    checked_design.add_argument(
        "--deltas-applied",
        action="store_true",
        help="check the design's delta claims as applied: every pair must have landed",
    )
    checked_design.add_argument(
        "design",
        nargs="?",
        help="the design, or a diced design's entry-point.md; default the active design of the project the"
        " current directory is in",
    )

    checked_roadmap = subparsers.add_parser(
        CHECK_ROADMAP, help="check ROADMAP.md's ticket layout, as the board reads it", allow_abbrev=False
    )
    checked_roadmap.add_argument(
        "roadmap",
        nargs="?",
        help="the roadmap's markdown file; default ROADMAP.md of the project the current directory is in",
    )

    ticket = subparsers.add_parser(
        EDIT_PLAN_TICKET,
        help="edit the active plan's status table: one row's cells, or a row added or deleted",
        allow_abbrev=False,
    )
    ticket.add_argument("package", metavar="PACKAGE", help="the package ID whose row to edit, add or delete")
    ticket.add_argument(
        "--set-state",
        metavar="WORD",
        default=None,
        help="the State cell: one of drafted, dispatchable, in-progress, landed",
    )
    ticket.add_argument("--rating", metavar="WORD", default=None, help="the Rating cell: mechanical or expert")
    ticket.add_argument("--lifetime", metavar="TEXT", default=None, help="the Lifetime cell")
    ticket.add_argument("--note", metavar="TEXT", default=None, help="the Notes cell; an empty text empties it")
    ticket.add_argument(
        "--add-agent-id",
        metavar="ID",
        default=None,
        help="a dispatch's identifier to append to the row's Dispatch cell",
    )
    ticket.add_argument(
        "--add-row",
        action="store_true",
        help="add the package's row after the table's last; takes --set-state and --rating",
    )
    ticket.add_argument("--delete-row", action="store_true", help="delete the package's row; takes no other option")


def run(args: argparse.Namespace, *, parser: argparse.ArgumentParser) -> int:
    """Run the verb `args.verb` names and return its exit status. parser reports a refusal as
    a usage error, exiting 2. The stdout and stderr this writes are reconfigured to utf-8 with
    surrogateescape, as the checks quote whatever bytes the documents hold."""
    for stream in (cast(TextIOWrapper, sys.stdout), cast(TextIOWrapper, sys.stderr)):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")
    out, err = sys.stdout, sys.stderr
    run_dir = os.getcwd()  # the one read of the working directory: every check below is given it
    verb = args.verb
    if verb == CHECK_PLAN:
        if args.plan is not None and not os.path.isfile(args.plan):
            parser.error(
                f"no such plan file: {args.plan} (name a plan's markdown file, or a diced plan's entry-point.md)"
            )
        from .plancheck import check_plan

        return check_plan(args.plan, start=run_dir, stdout=out, stderr=err)
    if verb == CHECK_DESIGN:
        if args.design is not None and not os.path.isfile(args.design):
            parser.error(
                f"no such design file: {args.design} (name a design's markdown file, or a diced design's entry-point.md)"
            )
        from .plancheck import check_design

        return check_design(args.design, start=run_dir, stdout=out, stderr=err, deltas_applied=args.deltas_applied)
    if verb == CHECK_ROADMAP:
        if args.roadmap is not None and not os.path.isfile(args.roadmap):
            parser.error(f"no such roadmap file: {args.roadmap} (name a roadmap's markdown file)")
        from .plancheck import check_roadmap

        return check_roadmap(args.roadmap, start=run_dir, stdout=out, stderr=err)
    if verb == EDIT_PLAN_TICKET:
        from .ticketedit import run as run_plan_ticket

        return run_plan_ticket(args, parser=parser)
    raise AssertionError(f"{verb} is no check verb")
