"""The profiler verb's argparse surface and dispatch: `devpro profiler <subcommand>`.

The verb's subcommand line is parsed where it is dispatched, so registering the verb
imports only this module.
"""

import argparse
import os
import sys
from io import TextIOWrapper
from pathlib import Path
from typing import cast

# The hook payload a capture reads at most: a hook's stdin is bounded by what the host writes there, and
# a read with no bound waits out a host that never closes the pipe. Every read of it is bounded, the
# capture's included, so the bound is module scope rather than the capture's own.
PAYLOAD_LIMIT = 8 * 1024 * 1024


def add_verbs(subparsers: "argparse._SubParsersAction[argparse.ArgumentParser]") -> None:
    """Add the `profiler` verb to subparsers, carrying its subcommand and options as one remainder.

    The remainder is passed through as the profiler's own command line: the subcommands parse their
    options themselves, and the wrapper's arguments reach them unchanged."""
    profiler = subparsers.add_parser(
        "profiler",
        help="record a session's tool calls and show them as a tree or a page",
        allow_abbrev=False,
    )
    profiler.add_argument(
        "arguments",
        nargs=argparse.REMAINDER,
        help="tree | init <harness> | capture <harness> | gate <harness> | report <harness> --pid <pid>",
    )


def read_stdin() -> str:
    """The hook payload on stdin, bounded to `PAYLOAD_LIMIT` bytes and nothing where it cannot be read:
    a hook's stdin is a pipe a host writes, and a capture that read it whole would wait out a host that
    never closes it."""
    try:
        return sys.stdin.buffer.read(PAYLOAD_LIMIT).decode("utf-8", "replace")
    except OSError:
        return ""


def silent_stdout() -> None:
    """Point this process's stdout at the null device, for the capture's duration: the child writes
    nothing to the hook's stdout, which Claude Code reads as its hook JSON. An unbuffered write still
    reaches the terminal it was opened on, and `print(..., file=sys.stdout)` takes what is now here."""
    sys.stdout.flush()
    sys.stdout = open(os.devnull, "w", encoding="utf-8")


def run(args: argparse.Namespace) -> int:
    """Run the profiler subcommand `args.arguments` names, and return its exit status. A refusal is
    reported as `error: <message>` on stderr with status 2, as every verb's is."""
    from devpro.errors import InputError, UsageError

    from .capture import capture
    from .hooks import USAGE, init
    from .pages.session import tree
    from .values import project_dir

    stdout = cast(TextIOWrapper, sys.stdout)
    stdout.reconfigure(encoding="utf-8")
    arguments = args.arguments
    command = arguments[0] if arguments else None
    rest = arguments[1:]
    # The never-block contract, owned here for `capture` and `report` alike: a profiler must never break
    # or slow down the session it watches, so the payload read is bounded, the child's stdout never
    # reaches the hook's own — Claude Code reads hook JSON there — and no error leaves either.
    if command == "capture":
        silent_stdout()
        try:
            capture(rest[0] if rest else "unknown", read_stdin())
        except Exception:
            pass
        return 0
    if command == "report":
        from datetime import datetime, timezone

        taken_at = datetime.now(timezone.utc).isoformat()
        silent_stdout()
        try:
            # Imported here alone: the bridge's HTTP client is no cost the capture, run on every call, pays.
            from .report import report

            report(rest, read_stdin(), stderr=sys.stderr, taken_at=taken_at)
        except Exception as error:
            print(f"report: {error!r}: nothing reported", file=sys.stderr)
        return 0
    # The dispatch gate holds the opposite contract: it runs in band, nothing reaches stdout, and a call
    # it cannot judge is refused like one out of form — claude lets through only a call whose hook
    # exits 0, or one whose hook runs past its timeout.
    if command == "gate":
        try:
            from .gate import dispatch_refusal

            refusal = dispatch_refusal(read_stdin())
        except Exception as error:
            print(
                f"refused: the dispatch gate failed, not the brief: {error!r}. A reissued call is refused the"
                " same way until the gate is fixed: report the failure rather than retry.",
                file=sys.stderr,
            )
            return 2
        if refusal is None:
            return 0
        print(refusal, file=sys.stderr)
        return 2
    try:
        if command == "tree":
            color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
            print(tree(rest, project_dir(os.getcwd()), color=color))
            return 0
        if command == "init":
            print(init(rest, Path.cwd()))
            return 0
    except (InputError, UsageError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(USAGE)
    return 1 if command else 0
