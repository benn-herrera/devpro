"""The profiler verb's argparse surface and dispatch: `devpro profiler <subcommand>`.

The verb's subcommand line is parsed where it is dispatched, so registering the verb
imports only this module.
"""

import argparse
import logging
import os
import sys
from collections.abc import Callable
from io import TextIOWrapper
from pathlib import Path
from typing import NoReturn, cast

from devpro import log

# The hook payload a capture reads at most: a hook's stdin is bounded by what the host writes there, and
# a read with no bound waits out a host that never closes the pipe. Every read of it is bounded, the
# capture's included, so the bound is module scope rather than the capture's own.
PAYLOAD_LIMIT = 8 * 1024 * 1024

# The one harness whose plugin entry records its dispatches through `dispatch`.
DISPATCH_HARNESS = "a0lite"

_logger = logging.getLogger(__name__)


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
        help="tree | init <harness> | capture <harness> | gate <harness> | report <harness> --pid <pid>"
        " | dispatch a0lite start|end ...",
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
    reaches the terminal it was opened on, and the console handler, which looks up `sys.stdout` at each
    record, takes what is now here."""
    sys.stdout.flush()
    sys.stdout = open(os.devnull, "w", encoding="utf-8")


class _RaisingParser(argparse.ArgumentParser):
    """A parser that raises its refusal rather than exiting, so a capture's exit stays its own."""

    def error(self, message: str) -> NoReturn:
        raise ValueError(message)


def _parse_dispatch(arguments: list[str]) -> argparse.Namespace:
    """The `dispatch` subcommand's options: the harness, then `start` with the launch's options or
    `end` with the end's. A line out of form raises `ValueError` naming what is wrong."""
    parser = _RaisingParser(prog="devpro profiler dispatch", add_help=False, allow_abbrev=False)
    parser.add_argument("harness")
    phases = parser.add_subparsers(dest="phase", required=True)
    start = phases.add_parser("start", add_help=False, allow_abbrev=False)
    end = phases.add_parser("end", add_help=False, allow_abbrev=False)
    for phase in (start, end):
        phase.add_argument("--session", required=True)
        phase.add_argument("--id", required=True, dest="dispatch_id")
        phase.add_argument("--agent", required=True)
    start.add_argument("--target", required=True)
    start.add_argument("--background", action="store_true")
    return parser.parse_args(arguments)


def _parse_gate_a0lite(arguments: list[str]) -> str:
    """The target of `gate a0lite --target <target>`; a line out of form raises `ValueError` naming the
    accepted form, which the gate reports as a failure of its own."""
    parser = _RaisingParser(prog="devpro profiler gate a0lite", add_help=False, allow_abbrev=False)
    parser.add_argument("--target", required=True, metavar="<target>")
    try:
        options = parser.parse_args(arguments)
    except ValueError as error:
        raise ValueError(f"{error}; accepted form: `devpro profiler gate a0lite --target <target>`") from None
    return cast(str, options.target)


def _dispatch(arguments: list[str]) -> None:
    """Record the dispatch the subcommand line names in its harness's store."""
    from .capture import dispatch_end_record, dispatch_launch_record, record_dispatch

    options = _parse_dispatch(arguments)
    if options.harness != DISPATCH_HARNESS:
        raise ValueError(f"no dispatch capture for the harness {options.harness!r}")
    if options.phase == "end":
        end = dispatch_end_record(
            harness=options.harness, session=options.session, dispatch_id=options.dispatch_id, agent=options.agent
        )
        record_dispatch(end, note_target=None)
        return
    launch = dispatch_launch_record(
        harness=options.harness,
        session=options.session,
        dispatch_id=options.dispatch_id,
        agent=options.agent,
        target=options.target,
    )
    record_dispatch(launch, note_target=options.target if options.background else None)


def _report(arguments: list[str]) -> None:
    """Report the stdin payload under `arguments`, stamped with the time taken before the payload is read."""
    from datetime import datetime, timezone

    taken_at = datetime.now(timezone.utc).isoformat()
    # Imported here alone: the bridge's HTTP client is no cost the capture, run on every call, pays.
    from .report import report

    report(arguments, read_stdin(), taken_at=taken_at)


def _info_lines(text: str) -> None:
    """Log `text` at `INFO`, one call per line."""
    for line in text.splitlines():
        _logger.info("%s", line)


def _never_block(work: Callable[[], object], *, command: str, outcome: str = "nothing recorded") -> int:
    """Run `work` with console logging on stderr and stdout silenced; log any exception it raises at
    `ERROR` as `<command>: <type>: <error>: <outcome>`, and return 0 whatever happened."""
    log.console_to_stderr()
    silent_stdout()
    try:
        work()
    except Exception as error:
        _logger.error("%s: %s: %s: %s", command, type(error).__name__, error, outcome)
    return 0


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
    # The never-block contract, owned here for `capture`, `report` and `dispatch` alike: a profiler must
    # never break or slow down the session it watches, so the payload read is bounded, the child's stdout
    # never reaches the hook's own — Claude Code reads hook JSON there — and no error leaves any of them.
    if command == "capture":
        return _never_block(lambda: capture(rest[0] if rest else "unknown", read_stdin()), command=command)
    if command == "report":
        return _never_block(lambda: _report(rest), command=command, outcome="nothing reported")
    if command == "dispatch":
        return _never_block(lambda: _dispatch(rest), command=command)
    # The dispatch gate holds the opposite contract: it runs in band, nothing reaches stdout, and a call
    # it cannot judge is refused like one out of form — claude lets through only a call whose hook
    # exits 0, or one whose hook runs past its timeout.
    if command == "gate":
        log.console_to_stderr()
        try:
            from .gate import a0lite_refusal, dispatch_refusal

            if rest[:1] == ["a0lite"]:
                refusal = a0lite_refusal(project_dir(os.getcwd()), _parse_gate_a0lite(rest[1:]))
            elif rest == ["claude"]:
                refusal = dispatch_refusal(read_stdin())
            else:
                raise ValueError(
                    "accepted forms: `devpro profiler gate claude` and"
                    " `devpro profiler gate a0lite --target <target>`"
                )
        except Exception as error:
            _logger.error(
                "refused: the dispatch gate failed, not the brief: %s: %s. A reissued call is refused the"
                " same way until the gate is fixed: report the failure rather than retry.",
                type(error).__name__,
                error,
            )
            return 2
        if refusal is None:
            return 0
        _logger.error("%s", refusal)
        return 2
    try:
        if command == "tree":
            color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
            _info_lines(tree(rest, project_dir(os.getcwd()), color=color))
            return 0
        if command == "init":
            _info_lines(init(rest, Path.cwd()))
            return 0
    except (InputError, UsageError) as error:
        _logger.error("error: %s", error)
        return 2
    _info_lines(USAGE)
    return 1 if command else 0
