from collections.abc import Callable
from pathlib import Path

import pytest

from devpro.profiler.address import address_file, post_agent_state
from devpro.profiler.directives import directive_files, read_stamp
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
        scratch = tmp_path / ".devpro-temp"
        for store in ("claude-profiler", "opencode-profiler"):
            (scratch / store).mkdir(parents=True)
            (scratch / store / "session.jsonl").write_text('{"seeded": true}\n', encoding="utf-8")
        (scratch / ".profiler-claude").mkdir()
        monkeypatch.chdir(tmp_path)
        argv = ["profiler", "init", "claude"]
    status, out, err = run_verb(argv)
    assert status == 0
    assert err == ""
    if subcommand is None:
        assert out == "".join(f"{line}\n" for line in USAGE.splitlines())
    else:
        assert out != ""
        lines = out.splitlines()

        def naming(*paths: str) -> list[int]:
            return [index for index, line in enumerate(lines) if all(path in line for path in paths)]

        claude = naming(".devpro-temp/claude-profiler", ".devpro-temp/.profiler-claude")
        opencode = naming(".devpro-temp/opencode-profiler", ".devpro-temp/.profiler-opencode")
        assert len(claude) == 1
        assert len(opencode) == 1
        assert naming(".devpro-temp/claude-profiler", ".devpro-temp/opencode-profiler") == []
        assert claude[0] < opencode[0]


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


def test_directive_files_cover_an_ordinary_agents_file(tmp_path: Path) -> None:
    """The digest covers the project root's `AGENTS.md`, and its bytes decide the digest."""
    agents_file = tmp_path / "AGENTS.md"
    agents_file.write_text("# Project\n\nOrdinary directives.\n", encoding="utf-8")
    assert agents_file in directive_files(tmp_path)
    first = read_stamp(tmp_path)[0]["directives"]
    agents_file.write_text("# Project\n\nOther directives.\n", encoding="utf-8")
    assert read_stamp(tmp_path)[0]["directives"] != first


def test_post_agent_state_raises_file_not_found_without_an_address_file(tmp_path: Path) -> None:
    """A root with no address file raises `FileNotFoundError`, not a wider `OSError`, naming the file."""
    with pytest.raises(FileNotFoundError, match="no dashboard address at") as raised:
        post_agent_state(tmp_path, {})
    assert str(address_file(tmp_path)) in str(raised.value)
