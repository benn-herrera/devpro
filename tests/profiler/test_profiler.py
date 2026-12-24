import json
import re
import sys
from collections.abc import Callable
from io import BytesIO, TextIOWrapper
from pathlib import Path

import pytest

from devpro.identity import INSTALLED_MARK
from devpro.profiler.address import address_file, post_agent_state
from devpro.profiler.capture import dispatch_end_record, dispatch_launch_record, session_file
from devpro.profiler.directives import PROJECT_HARNESS_DIRS, directive_files, read_stamp
from devpro.profiler.gate import dispatch_refusal
from devpro.profiler.hooks import USAGE
from devpro.profiler.pages.presentation import format_duration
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
        assert any(
            line.strip() == "devpro profiler gate a0lite --target <target>  (run by the plugin entry, not by hand)"
            for line in out.splitlines()
        )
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


def _write_status_plan(root: Path) -> None:
    (root / "ACTIVE_PLAN.md").write_text(STATUS_PLAN, encoding="utf-8")


def test_claude_dispatch_refusal_keeps_target_and_description_contract(scratch_project: Path) -> None:
    _write_status_plan(scratch_project)

    def refusal(prompt: str, description: str) -> str | None:
        payload = {"cwd": str(scratch_project), "tool_input": {"prompt": prompt, "description": description}}
        return dispatch_refusal(json.dumps(payload))

    missing_header = refusal("Fix the parser", "[P1] fix")
    assert missing_header is not None
    assert "Fix the parser" in missing_header
    assert "devpro-dispatch: <target>" in missing_header

    assert refusal("devpro-dispatch: P1", "[P1] fix") is None

    mismatch = refusal("devpro-dispatch: P1", "[P2] fix")
    assert mismatch is not None
    assert "`P2`" in mismatch
    assert "`P1`" in mismatch

    unknown = refusal("devpro-dispatch: P9", "[P9] fix")
    assert unknown is not None
    for text in ("P9", "design", "plan", "no-doc-or-ticket", "P1", "P2"):
        assert text in unknown


@pytest.mark.parametrize("target", ["P1", "P2", "design", "plan", "no-doc-or-ticket"])
def test_a0lite_gate_accepts_package_and_whole_document_targets(
    target: str,
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
) -> None:
    _write_status_plan(scratch_project)
    status, out, err = run_verb(["profiler", "gate", "a0lite", "--target", target])
    assert (status, out, err) == (0, "", "")


def test_a0lite_gate_refuses_an_unknown_target_naming_the_valid_ones(
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    _write_status_plan(scratch_project)
    status, out, err = run_verb(["profiler", "gate", "a0lite", "--target", "P9"])
    assert status == 2
    assert out == ""
    for text in ("P9", "devpro-dispatch: <target>", "design", "plan", "no-doc-or-ticket", "P1", "P2"):
        assert text in err
    assert "[P9]" not in err
    expect_one(logged, "error", "P9", "accepted form:")


def test_a0lite_gate_without_a_plan_accepts_whole_documents_and_refuses_a_package(
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    status, out, err = run_verb(["profiler", "gate", "a0lite", "--target", "design"])
    assert (status, out, err) == (0, "", "")

    status, out, err = run_verb(["profiler", "gate", "a0lite", "--target", "P1"])
    assert status == 2
    assert out == ""
    for text in (
        "P1",
        "devpro-dispatch: <target>",
        "design",
        "plan",
        "no-doc-or-ticket",
        "no plan is under way",
        "no target names a row",
    ):
        assert text in err
    expect_one(logged, "error", "no plan is under way", "P1")


def test_gate_claude_payload_contract_through_cli(
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    monkeypatch: pytest.MonkeyPatch,
    logged: Logged,
) -> None:
    _write_status_plan(scratch_project)

    def run_payload(prompt: str, description: str) -> tuple[int, str, str]:
        payload = json.dumps(
            {"cwd": str(scratch_project), "tool_input": {"prompt": prompt, "description": description}}
        ).encode("utf-8")
        monkeypatch.setattr(sys, "stdin", TextIOWrapper(BytesIO(payload), encoding="utf-8"))
        return run_verb(["profiler", "gate", "claude"])

    assert run_payload("devpro-dispatch: P1", "[P1] fix") == (0, "", "")

    status, out, err = run_payload("devpro-dispatch: P1", "[P2] fix")
    assert status == 2
    assert out == ""
    assert "`P2`" in err
    assert "`P1`" in err
    expect_one(logged, "error", "description's bracket names `P2`", "header line names `P1`")


def test_a0lite_gate_with_an_unreadable_status_table_refuses_a_package(
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    _write_status_plan(scratch_project)
    (scratch_project / "ACTIVE_PLAN_STATUS.md").symlink_to(scratch_project / "missing-status.md")
    status, out, err = run_verb(["profiler", "gate", "a0lite", "--target", "P1"])
    assert status == 2
    assert out == ""
    for text in (
        "P1",
        "devpro-dispatch: <target>",
        "design",
        "plan",
        "no-doc-or-ticket",
        "the plan's status table cannot be read",
    ):
        assert text in err
    expect_one(logged, "error", "the plan's status table cannot be read", "P1")


def test_a0lite_gate_malformed_command_line_is_a_gate_failure(
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
    logged: Logged,
) -> None:
    status, out, err = run_verb(["profiler", "gate", "a0lite"])
    assert status == 2
    assert out == ""
    assert "dispatch gate failed" in err
    assert "--target" in err
    expect_one(logged, "error", "dispatch gate failed", "--target")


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


@pytest.mark.parametrize(
    ("relative", "body"),
    [
        pytest.param(Path("AGENTS.md"), "# Project\n\nOrdinary directives.\n", id="ordinary-agents-file"),
        pytest.param(
            Path(".a0lite", "plugins", "devpro.md"),
            f"# {INSTALLED_MARK} plugin devpro\n\nOrdinary directives.\n",
            id="a0lite-harness-directory",
        ),
    ],
)
def test_directive_files_cover_an_ordinary_agents_file(tmp_path: Path, relative: Path, body: str) -> None:
    """The digest covers a project's agents file and each harness directory's installed files, and their
    bytes decide the digest."""
    path = tmp_path / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    assert path in directive_files(tmp_path)
    first = read_stamp(tmp_path)[0]["directives"]
    path.write_text(body.replace("Ordinary", "Other"), encoding="utf-8")
    assert read_stamp(tmp_path)[0]["directives"] != first


def test_the_opencode_capture_walks_the_python_capture_s_directories() -> None:
    """The opencode capture's `HARNESS_DIRS` names the directories `PROJECT_HARNESS_DIRS` does, so the two
    captures hash one byte string; the TypeScript is a harness resource copied verbatim and imports no
    constant."""
    source = (Path(__file__).resolve().parents[2] / "devpro/harnesses/resources/opencode/profiler.ts").read_text(
        encoding="utf-8"
    )
    array = re.search(r"\bHARNESS_DIRS\s*=\s*\[(.*?)\]", source, re.DOTALL)
    assert array is not None
    assert set(re.findall(r"[\"']([^\"']*)[\"']", array.group(1))) == set(PROJECT_HARNESS_DIRS)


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


def test_an_a0lite_dispatch_row_ends_at_its_end_record_beside_its_child_s_store(
    scratch_project: Path,
    run_verb: Callable[[list[str]], tuple[int, str, str]],
) -> None:
    """An a0lite dispatch row ends at its dispatching store's `SubagentStop`; the child's store, read
    beside it, moves neither its start nor its end."""
    parent, child = "parent-session", "child-session"
    launch = dispatch_launch_record(
        harness="a0lite", session=parent, dispatch_id=child, agent="devpro-architect", target="P1"
    )
    end = dispatch_end_record(harness="a0lite", session=parent, dispatch_id=child, agent="devpro-architect")
    launch["at"] = "2026-01-01T00:00:00.000Z"
    end["at"] = "2026-01-01T00:00:10.000Z"
    child_call = {
        "v": SCHEMA_VERSION,
        "harness": "a0lite",
        "at": "2026-01-01T00:00:04.000Z",
        "session": child,
        "tool": "terminal",
        "name": "ls",
        "ok": True,
        "duration_ms": 1000,
    }
    for session, records in ((parent, [launch, end]), (child, [child_call])):
        store = session_file(scratch_project, session, harness="a0lite")
        store.parent.mkdir(parents=True, exist_ok=True)
        store.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")

    status, out, _ = run_verb(["profiler", "tree", parent])

    assert status == 0
    (agent_line,) = [line for line in out.splitlines() if "(agent)" in line]
    assert format_duration(10000) in agent_line
    assert format_duration(14000) not in agent_line
