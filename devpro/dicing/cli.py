"""The dicing verbs' argparse surface and dispatch: `devpro <verb>` for each of them.

`add_verbs` adds the dicing verbs to `devpro.cli.build_parser`'s subparsers; `run` dispatches one and
returns its exit status: 0 on success, 1 when a check or step fails, 2 on a refusal. A verb's
implementation is imported where that verb is dispatched, so registering the verbs imports none.
"""

import argparse
import logging
import os
import sys
from collections.abc import Callable
from io import TextIOWrapper
from typing import cast

from .. import log

_logger = logging.getLogger(__name__)


def _refuse_unreadable(roots: list[str]) -> bool:
    """Report each markdown file under roots that cannot be read as a file; True if any."""
    from .linkcheck import markdown_files

    unreadable = [f for f in markdown_files(roots) if not (os.path.isfile(f) and os.access(f, os.R_OK))]
    for f in unreadable:
        _logger.error("cannot read: %s", f)
    return bool(unreadable)


def _run_check(
    roots: list[str],
    *,
    exists: Callable[[str], bool],
    missing_wording: str,
    check: Callable[[list[str]], bool],
    parser: argparse.ArgumentParser,
) -> int:
    """Run a check verb over roots and return its exit status. A root failing exists is refused
    through parser as `<missing_wording>: <roots>`; unreadable markdown under roots, or a file that
    cannot be read during the check, is reported as `cannot read: ...` and returns 2; otherwise 0
    when check passes and 1 when it fails."""
    missing = [root for root in roots if not exists(root)]
    if missing:
        parser.error(f"{missing_wording}: {', '.join(missing)}")
    if _refuse_unreadable(roots):
        return 2
    try:
        return 0 if check(roots) else 1
    except OSError as e:
        # a file that became unreadable after the pre-check above, which cannot catch a race
        _logger.error("cannot read: %s", e.filename if e.filename is not None else ", ".join(roots))
        return 2


def _add_split_level(parser: argparse.ArgumentParser) -> None:
    # choices are compared as written, so "04" is refused like any other value outside them. The
    # options and the default are the SPEC's fixed three, and argparse prints a default from this
    # form, so registering the verb needs no import; the path imports the constant it plans with.
    parser.add_argument(
        "--split-level",
        choices=["2", "3", "4"],
        default="4",
        help="deepest heading level that splits into sections (default %(default)s)",
    )


def add_verbs(subparsers: "argparse._SubParsersAction[argparse.ArgumentParser]") -> None:
    """Add the four dicing verbs to subparsers, each refusing abbreviations."""
    dice_many = subparsers.add_parser(
        "dice", help="dice one or more documents into a tree of volumes, then check every volume", allow_abbrev=False
    )
    _add_split_level(dice_many)
    dice_many.add_argument("monoliths", nargs="+", metavar="monolith", help="each markdown document to dice")
    dice_many.add_argument("--out", required=True, metavar="DIR", help="output directory, absent or empty")
    dice_many.add_argument(
        "--section",
        action="store_true",
        help="write the tree as a broken-out section: its root's head is index.md, not entry-point.md",
    )

    undicing = subparsers.add_parser(
        "undice",
        help="write each document a diced tree holds into a directory, then check each against it",
        allow_abbrev=False,
    )
    _add_split_level(undicing)
    undicing.add_argument("tree", help="a diced tree's directory, holding its entry-point.md or its index.md")
    undicing.add_argument(
        "out",
        help="output directory, absent or empty; - prints the tree's one document to stdout (./- names a directory)",
    )

    links = subparsers.add_parser(
        "check-links", help="check the relative links and anchors of markdown files", allow_abbrev=False
    )
    links.add_argument("roots", nargs="+", metavar="root", help="a directory, walked for every .md, or one file")

    tree = subparsers.add_parser(
        "check-tree",
        help="check every document of a diced tree is linked from its parent and reachable",
        allow_abbrev=False,
    )
    tree.add_argument("roots", nargs="+", metavar="root", help="a diced tree's directory, holding its entry-point.md")


def run(args: argparse.Namespace, *, parser: argparse.ArgumentParser) -> int:
    """Run the dicing verb `args.verb` names and return its exit status. parser reports a refusal as
    a usage error, exiting 2. The stdout and stderr this writes are reconfigured to utf-8 with
    surrogateescape, as the dicing reads and writes whatever bytes the documents hold."""
    for stream in (cast(TextIOWrapper, sys.stdout), cast(TextIOWrapper, sys.stderr)):
        stream.reconfigure(encoding="utf-8", errors="surrogateescape")
    run_dir = os.getcwd()  # the one read of the working directory: every pass below is given it
    verb = args.verb
    if verb == "dice":
        from .dicedoc import dice

        return dice(
            args.monoliths,
            args.out,
            root=run_dir,
            deepest=int(args.split_level),
            section=args.section,
        )
    if verb == "undice":
        from .dicedoc import undice

        # compared as a string, never as a path: Path("./-") == Path("-"), and `./-` names a directory
        if args.out == "-":
            log.console_to_stderr()
            return undice(args.tree, None, deepest=int(args.split_level))
        return undice(args.tree, args.out, deepest=int(args.split_level))
    if verb == "check-links":
        from .linkcheck import check_markdown_links

        return _run_check(
            args.roots,
            exists=os.path.exists,
            missing_wording="no such root",
            check=check_markdown_links,
            parser=parser,
        )
    if verb == "check-tree":
        from .treecheck import check_trees

        return _run_check(
            args.roots,
            exists=os.path.isdir,
            missing_wording="no such directory",
            check=check_trees,
            parser=parser,
        )
    raise AssertionError(f"{verb} is no dicing verb")
