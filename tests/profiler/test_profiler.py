from collections.abc import Callable
from pathlib import Path

import pytest

from devpro.profiler.hooks import USAGE
from tests.logcheck import Logged


@pytest.mark.parametrize("subcommand", [None, "init"])
def test_non_hook_output_prints_on_stdout(
    subcommand: str | None,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
) -> None:
    if subcommand is None:
        argv = ["profiler"]
    else:
        (tmp_path / ".git").mkdir()
        monkeypatch.chdir(tmp_path)
        argv = ["profiler", "init", "claude"]
    status, out, err = run_verb(argv)
    assert status == 0
    assert err == ""
    if subcommand is None:
        assert out == "".join(f"{line}\n" for line in USAGE.splitlines())
    else:
        assert out != ""


def test_failed_capture_is_named_on_stderr(
    monkeypatch: pytest.MonkeyPatch,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    def boom(harness: str, text: str) -> None:
        raise RuntimeError("boom")

    monkeypatch.setattr("devpro.profiler.capture.capture", boom)
    logged.expect("error", "capture: RuntimeError: boom: nothing recorded")
    status, _, err = run_verb(["profiler", "capture", "claude"])
    assert status == 0
    assert err == "capture: RuntimeError: boom: nothing recorded\n"
