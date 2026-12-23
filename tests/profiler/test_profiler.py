import json
from collections.abc import Callable
from pathlib import Path

import pytest

from devpro.profiler.address import address_file, post_agent_state
from devpro.profiler.capture import dispatch_launch_record, session_file
from devpro.profiler.directives import directive_files, read_stamp
from devpro.profiler.hooks import USAGE
from devpro.profiler.read import dispatch_hues
from devpro.profiler.values import SCHEMA_VERSION, TRACE_HARNESSES
from tests.conftest import STATUS_PLAN
from tests.logcheck import Logged, expect_one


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


@pytest.fixture
def scratch_project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """tmp_path made the project root and the working directory, the root `project_dir` resolves."""
    (tmp_path / ".git").mkdir()
    monkeypatch.delenv("CLAUDE_PROJECT_DIR", raising=False)
    monkeypatch.chdir(tmp_path)
    return tmp_path


DISPATCH_OPTIONS = ["--session", "s1", "--id", "d1", "--agent", "devpro-architect"]


@pytest.mark.parametrize(
    ("argv", "failure"),
    [
        (
            ["profiler", "dispatch", "a0lite", "start"],
            ("dispatch: ValueError", "--session", "--id", "--agent", "--target", "nothing recorded"),
        ),
        (
            ["profiler", "dispatch", "opencode", "start", *DISPATCH_OPTIONS, "--target", "P1"],
            ("dispatch: ValueError", "'opencode'", "nothing recorded"),
        ),
    ],
)
def test_a_dispatch_run_it_cannot_make_records_nothing(
    argv: list[str],
    failure: tuple[str, ...],
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    status, _, err = run_verb(argv)
    assert status == 0
    expect_one(logged, "error", *failure)
    (line,) = err.splitlines()
    assert all(part in line for part in failure)
    assert list((scratch_project / ".devpro-temp").glob(".profiler-*")) == []


@pytest.mark.parametrize("target", ["P9", "design"])
def test_a_background_start_for_no_package_row_writes_no_note(
    target: str,
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    """A background launch records itself whatever its target; a target the table lacks is named on
    stderr, and a whole document takes no note at all."""
    plan = scratch_project / "ACTIVE_PLAN.md"
    plan.write_text(STATUS_PLAN, encoding="utf-8")
    if target == "P9":
        logged.expect("error", "cannot write the note for P9 d1: no such package: P9")
    argv = ["profiler", "dispatch", "a0lite", "start", *DISPATCH_OPTIONS, "--target", target, "--background"]
    status, _, err = run_verb(argv)
    assert status == 0
    store = scratch_project / ".devpro-temp" / ".profiler-a0lite" / "s1.jsonl"
    (record,) = [json.loads(line) for line in store.read_text(encoding="utf-8").splitlines()]
    assert (record["tool"], record["child_agent_id"]) == ("Agent", "d1")
    assert plan.read_text(encoding="utf-8") == STATUS_PLAN
    if target == "P9":
        assert "P9" in err
    else:
        assert err == ""


def test_a_store_path_for_an_unknown_harness_is_refused(tmp_path: Path) -> None:
    """A harness no store is named for is refused, naming it, rather than built into a path."""
    assert "../outside" not in TRACE_HARNESSES
    with pytest.raises(ValueError, match="../outside"):
        session_file(tmp_path, "s", harness="../outside")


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


def test_an_a0lite_launch_record_is_a_dispatch() -> None:
    """An a0lite launch record is a dispatch beside a claude `Agent` call: each id takes a hue, ranked
    by its launch's `at` and not by the sessions' order."""
    launch = dispatch_launch_record(
        harness="a0lite", session="a0lite-session", dispatch_id="a0lite-child", agent="devpro-architect", target="P1"
    )
    claude_call = {
        "v": SCHEMA_VERSION,
        "harness": "claude",
        "at": "2026-01-01T00:00:00.000Z",
        "session": "claude-session",
        "tool": "Agent",
        "name": "devpro:architect",
        "child_agent_id": "claude-child",
    }
    sessions = [{"records": [launch]}, {"records": [claude_call]}]
    assert dispatch_hues(sessions) == {"claude-child": 1, "a0lite-child": 2}
