"""The claude dispatch gate, run as `devpro profiler gate claude` on an `Agent` call's `PreToolUse`
payload: exit 2 with the refusal on stderr for a dispatch out of form or a failure of its own, exit 0
with nothing written for one in form."""

import io
import json
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

from devpro.cli import main
from devpro.profiler.gate import NESTED_TARGET

from .conftest import _HERE, _run_ts

_PLAN = "# Plan\n\n## Status\n\n| Package | State | Dispatch |\n|---|---|---|\n| P7 | in progress | |\n"

Gate = Callable[..., tuple[int, str, str]]


def _project(tmp_path: Path, *, plan: bool = True) -> Path:
    """A git project, holding a plan whose status document has the P7 row where `plan` says so."""
    project = tmp_path / "project"
    project.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    if plan:
        (project / "ACTIVE_PLAN.md").write_text(_PLAN, encoding="utf-8")
        (project / "ACTIVE_PLAN_STATUS.md").write_text(_PLAN, encoding="utf-8")
    return project


@pytest.fixture
def gate(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Gate:
    """The gate run in-process on one `Agent` call's payload in `project`: its exit status, stdout and
    stderr. `background` None leaves `run_in_background` out of the call."""
    monkeypatch.delenv("CLAUDE_PROJECT_DIR", raising=False)

    def run(
        project: Path,
        *,
        prompt: str = "devpro-dispatch: P7\nWork the package.",
        description: str = "[P7] work the package",
        background: bool | None = True,
    ) -> tuple[int, str, str]:
        tool_input: dict[str, object] = {
            "description": description,
            "prompt": prompt,
            "subagent_type": "general-purpose",
        }
        if background is not None:
            tool_input["run_in_background"] = background
        payload = {
            "hook_event_name": "PreToolUse",
            "session_id": "s-gate",
            "cwd": str(project),
            "tool_name": "Agent",
            "tool_use_id": "toolu_gate",
            "tool_input": tool_input,
        }
        monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(json.dumps(payload).encode("utf-8"))))
        capsys.readouterr()
        with pytest.raises(SystemExit) as exited:
            main(["profiler", "gate", "claude"])
        out = capsys.readouterr()
        return exited.value.code, out.out, out.err

    return run


def test_a_brief_with_no_header_line_is_refused(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here a brief
    opening with no header line."""
    status, out, err = gate(_project(tmp_path), prompt="Work the package.")

    assert (status, out) == (2, "")
    assert "the brief carries no header line" in err and "accepted form" in err


def test_a_refusal_tells_an_agent_inside_dispatched_work_which_target_its_own_dispatches_take(
    tmp_path: Path, gate: Gate
) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: an agent refused inside dispatched work is not told
    which target its own dispatches take. The sentence stands between the missing part and the
    accepted form."""
    _, _, err = gate(_project(tmp_path), prompt="Work the package.")

    at = err.index(NESTED_TARGET)
    assert err.index("the brief carries no header line") < at < err.index("accepted form")


def test_the_two_gates_refusals_are_one_text(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a wording change to one gate's refusal leaves the
    other's unchanged, and the two harnesses teach different forms. Over one root and one brief, the
    opencode gate's refusal, its final `.` removed, opens claude's, which adds its background and
    description clauses after it."""
    project = _project(tmp_path)
    _, _, claude = gate(project, prompt="Say hello.")
    opencode = _run_ts(
        _HERE / "profiler_gate_runner.ts",
        directory=tmp_path,
        stdin=json.dumps({"root": str(project), "brief": "Say hello."}),
    ).stdout.strip()

    assert claude.startswith(opencode.removesuffix("."))


def test_a_header_word_that_does_not_parse_leaves_the_refusal_alone_on_stderr(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: the capture's "no note" line reaches the dispatching
    agent beside the refusal, for a first line opening with the header word that is no header line."""
    status, _, err = gate(_project(tmp_path), prompt="devpro-dispatch: P7 extra\nWork the package.")

    assert status == 2
    assert [line for line in err.splitlines() if line] == [err.strip()]
    assert err.startswith("refused: ") and "opens with the header word but is no header line" in err


def test_a_target_no_row_names_is_refused(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here a header
    line naming a package the plan's status table holds no row for."""
    status, _, err = gate(_project(tmp_path), prompt="devpro-dispatch: P99\nWork it.", description="[P99] work it")

    assert status == 2
    assert "no row of the plan's status table names the target P99" in err
    assert "P7" in err  # the valid targets name the row the table holds


def test_a_package_target_with_no_plan_is_refused(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here a package
    target where no plan is under way."""
    status, _, err = gate(_project(tmp_path, plan=False))

    assert status == 2
    assert "no plan is under way" in err


def test_a_package_target_whose_status_document_cannot_be_read_is_refused(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here a package
    target judged against a status document that cannot be read, a dangling link."""
    project = _project(tmp_path)
    status_document = project / "ACTIVE_PLAN_STATUS.md"
    status_document.unlink()
    status_document.symlink_to(project / "missing.md")

    status, _, err = gate(project)

    assert status == 2
    assert "the plan's status table cannot be read" in err


@pytest.mark.parametrize("background", [None, False], ids=["absent", "false"])
def test_a_dispatch_not_run_in_the_background_is_refused(tmp_path: Path, gate: Gate, background: bool | None) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here one whose
    `run_in_background` is absent or false."""
    status, _, err = gate(_project(tmp_path), background=background)

    assert status == 2
    assert "does not run in the background" in err


def test_a_description_with_no_bracket_is_refused(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here a
    description that does not open with the target in brackets."""
    status, _, err = gate(_project(tmp_path), description="work the package")

    assert status == 2
    assert "the description does not open with `[P7] `" in err


def test_a_bracket_differing_from_the_header_line_is_refused_naming_both(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a malformed claude dispatch launches — here a
    description whose bracket names another target than the header line, the refusal naming both."""
    status, _, err = gate(_project(tmp_path), description="[P8] work the package")

    assert status == 2
    assert "`P8`" in err and "`P7`" in err


def test_a_failure_of_the_gates_own_refuses_the_call(
    tmp_path: Path, gate: Gate, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`clauses.TEST_PRECONDITION`. The defects: a failing gate lets the call through, and the
    dispatcher retries a refusal that cannot pass. The plan's read raises: the call exits 2, its stderr
    naming the gate's failure, not the brief, and telling the dispatcher to report it, not retry."""

    def broken(*args: object, **kwargs: object) -> None:
        raise RuntimeError("the reader broke")

    monkeypatch.setattr("devpro.profiler.gate.read_plan", broken)

    status, out, err = gate(_project(tmp_path))

    assert (status, out) == (2, "")
    assert "the dispatch gate failed, not the brief" in err and "the reader broke" in err
    assert "report the failure rather than retry" in err


def test_a_well_formed_dispatch_passes(tmp_path: Path, gate: Gate) -> None:
    """`clauses.TEST_PRECONDITION`. The defect: a well-formed dispatch is refused."""
    assert gate(_project(tmp_path)) == (0, "", "")
