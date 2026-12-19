"""Fixtures for the tests of the dicing and check verbs."""

from collections.abc import Callable

import pytest

from devpro import cli


@pytest.fixture
def run_verb(capsys: pytest.CaptureFixture[str]) -> Callable[[list[str]], tuple[int, str, str]]:
    """A runner of an argv through `devpro.cli.main`, returning its exit status, stdout and stderr.

    The streams are what the process wrote since the last read, so a run from a thread beside
    another run collects both runs' output."""

    def run(argv: list[str]) -> tuple[int, str, str]:
        with pytest.raises(SystemExit) as exit_info:
            cli.main(argv)
        captured = capsys.readouterr()
        return exit_info.value.code, captured.out, captured.err

    return run
