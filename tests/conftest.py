"""Fixtures every test shares: the verb runner and the per-test `DEVPRO_LOG` file."""

from collections.abc import Callable, Iterator

import pytest

from devpro import cli, log
from tests.logcheck import Logged, reconcile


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
        try:
            cli.main(argv)
            status = 0
        except SystemExit as exit_info:
            status = exit_info.code
        captured = capsys.readouterr()
        return status, captured.out, captured.err

    return run
