"""`devpro dice` and `devpro undice`: the trees they write, their links and their shared behaviors."""

from collections.abc import Callable
from pathlib import Path

import pytest

RunVerb = Callable[[list[str]], tuple[int, str, str]]

CR_LINE = b"A line ending in a carriage return\r\n"
FF_LINE = b"A line holding the byte \xff\n"
MONOLITH = b"# Doc\n\nOpening.\n\n## Section\n\n" + CR_LINE + FF_LINE + b"An unterminated last line"


def test_bytes_survive_dice_and_undice(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)
    monolith = tmp_path / "doc.md"
    monolith.write_bytes(MONOLITH)
    tree = tmp_path / "tree"
    undiced = tmp_path / "undiced"

    dice_exit, _, _ = run_verb(["dice", str(monolith), "--out", str(tree)])
    undice_exit, _, _ = run_verb(["undice", str(tree), str(undiced)])

    assert (dice_exit, undice_exit) == (0, 0)
    section = (tree / "section.md").read_bytes()
    assert CR_LINE in section
    assert FF_LINE in section
    assert (undiced / "tree.md").read_bytes() == MONOLITH + b"\n"


def _dice_argv(tmp_path: Path) -> list[str]:
    monolith = tmp_path / "doc.md"
    monolith.write_text("# Doc\n\nOpening.\n\n## Section\n\nText.\n", encoding="utf-8")
    return ["dice", "--sec", str(monolith), "--out", str(tmp_path / "out")]


def _undice_argv(tmp_path: Path) -> list[str]:
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / "entry-point.md").write_text("# Doc\n\nOpening.\n\nContents:\n\n", encoding="utf-8")
    return ["undice", "--split", "3", str(tree), str(tmp_path / "out")]


def _check_design_argv(tmp_path: Path) -> list[str]:
    design = tmp_path / "design.md"
    design.write_text(
        "# A design\n\n## Code delta\n\n### A change\n\n**CODE:** none\n\n**TEST:** none\n", encoding="utf-8"
    )
    return ["check-design", "--deltas", str(design)]


def _edit_plan_ticket_argv(tmp_path: Path) -> list[str]:
    (tmp_path / ".git").mkdir()
    (tmp_path / "ACTIVE_PLAN.md").write_text("# A plan\n\n## P1 — A package\n\nWork.\n", encoding="utf-8")
    (tmp_path / "ACTIVE_PLAN_STATUS.md").write_text(
        "# Status\n\n## Status\n\n"
        "| Package | State | Rating | Dispatch | Notes |\n"
        "|---|---|---|---|---|\n"
        "| P1 | dispatchable | expert |  |  |\n",
        encoding="utf-8",
    )
    return ["edit-plan-ticket", "P1", "--set=landed"]


def _contents(root: Path) -> dict[Path, bytes | None]:
    """Every path beneath root, a file's bytes beside it and None beside a directory."""
    return {path: path.read_bytes() if path.is_file() else None for path in root.rglob("*")}


@pytest.mark.parametrize(
    "write_argv",
    [
        pytest.param(_dice_argv, id="dice"),
        pytest.param(_undice_argv, id="undice"),
        pytest.param(_check_design_argv, id="check-design"),
        pytest.param(_edit_plan_ticket_argv, id="edit-plan-ticket"),
    ],
)
def test_abbreviated_options_are_usage_errors(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, write_argv: Callable[[Path], list[str]]
) -> None:
    monkeypatch.chdir(tmp_path)
    argv = write_argv(tmp_path)
    before = _contents(tmp_path)

    status, _, _ = run_verb(argv)

    assert status == 2
    assert _contents(tmp_path) == before
