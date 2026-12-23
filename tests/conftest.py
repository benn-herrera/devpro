"""Fixtures every test shares: the verb runner and the per-test `DEVPRO_LOG` file."""

from collections.abc import Callable, Iterator

import pytest

from devpro import cli, log
from devpro.identity import GENERATED_MARK
from tests.logcheck import Logged, reconcile

# An `ACTIVE_PLAN.md` whose status table holds rows `P1` and `P2`, their `Dispatch` cells empty, for
# the tests that run a dispatch's note.
STATUS_PLAN = """# Plan

## Status

| STATE | Package | notes | Rating | Dispatch | Lifetime |
|---|---|---|---|---|---|
| dispatchable | P1 |  | mechanical |  | shipped |
| dispatchable | P2 |  | expert |  | shipped |
"""


def cli_status(argv: list[str]) -> int:
    """Run `devpro.cli.main` on an argv and return the status a process would exit with: 0 where
    `main` returns, else the `SystemExit` code, read as the interpreter reads it."""
    try:
        cli.main(argv)
    except SystemExit as exit_info:
        if exit_info.code is None:
            return 0
        return exit_info.code if isinstance(exit_info.code, int) else 1
    return 0


def carrier_and_body(text: str) -> tuple[str, str]:
    """A rendered definition split into its banner carrier and its body: through the closing `---` of a
    file that opens with `---`, else through the line closing its opening HTML comment and the blank
    line after it."""
    lines = text.splitlines(keepends=True)
    assert lines, "an empty rendered file"
    if lines[0].rstrip("\n") == "---":
        closing = next((index for index in range(1, len(lines)) if lines[index].rstrip("\n") == "---"), None)
        assert closing is not None, f"frontmatter that does not close: {lines[:3]}"
        split = closing + 1
    else:
        closing = next((index for index, line in enumerate(lines) if "-->" in line), None)
        assert lines[0].startswith("<!--") and closing is not None, f"neither frontmatter nor a comment: {lines[:3]}"
        assert closing + 1 < len(lines) and not lines[closing + 1].strip(), "no blank line after the comment"
        split = closing + 2
    return "".join(lines[:split]), "".join(lines[split:])


def frontmatter_fields(text: str) -> dict[str, str]:
    """The field lines of a rendered file's frontmatter carrier, the `---` fences and the banner left out,
    each value unquoted."""
    carrier, _ = carrier_and_body(text)
    lines = [line for line in carrier.splitlines() if line != "---" and GENERATED_MARK not in line]
    pairs = [line.split(":", 1) for line in lines]
    assert all(len(pair) == 2 for pair in pairs), lines
    assert len({key for key, _ in pairs}) == len(pairs), lines
    return {key: value.strip().strip('"') for key, value in pairs}


@pytest.fixture(autouse=True)
def logged(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> Iterator[Logged]:
    """Point `DEVPRO_LOG` at the test's own file, outside its `tmp_path`, and configure the log; at
    teardown, fail the test on a `warning`-and-above record it did not expect, or an expectation no
    record met."""
    path = tmp_path_factory.mktemp("devpro-log") / "devpro.log"
    monkeypatch.setenv(log.LOG_PATH_VARIABLE, str(path))
    log.configure()
    logged = Logged(path)
    yield logged
    unconsumed, unmet = reconcile(logged.records(), logged.expectations)
    if unconsumed or unmet:
        pytest.fail(f"log records not expected: {unconsumed}; expectations not met: {unmet}", pytrace=False)


@pytest.fixture
def run_verb(capsys: pytest.CaptureFixture[str]) -> Callable[[list[str]], tuple[int, str, str]]:
    """A runner of an argv through `devpro.cli.main`, returning its exit status, stdout and stderr. A
    return from `main`, as a successful install makes, reads as status 0.

    The streams are what the process wrote since the last read, so a run from a thread beside
    another run collects both runs' output."""

    def run(argv: list[str]) -> tuple[int, str, str]:
        status = cli_status(argv)
        captured = capsys.readouterr()
        return status, captured.out, captured.err

    return run
