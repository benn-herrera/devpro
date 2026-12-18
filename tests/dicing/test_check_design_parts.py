"""`devpro check-design` over a Code delta entry's part labels, run as the verb."""

from pathlib import Path

import pytest

from devpro import cli

ORDER_PROBLEM = "entry parts are not CODE then TEST"
PREFACE_PROBLEM = "entry holds text before its parts"

# Each entry heading is plain text, so no entry has a target and no target file is needed.
DESIGN_HEAD = """\
# A design

## SPEC delta

### A spec leaf

Prose about the leaf, with no part label.

## ARCHITECTURE delta

### An architecture leaf

Prose about the leaf, with no part label.

## Code delta

### A code change
"""
ENTRY_HEADING_LINE = DESIGN_HEAD.count("\n")


def run_check_design(tmp_path: Path, entry_body: str, capsys: pytest.CaptureFixture[str]) -> tuple[int, list[str]]:
    """Exit status and stderr lines of check-design over DESIGN_HEAD followed by entry_body."""
    design = tmp_path / "design.md"
    design.write_text(DESIGN_HEAD + entry_body, encoding="utf-8")
    with pytest.raises(SystemExit) as exit_info:
        cli.main(["check-design", str(design)])
    return exit_info.value.code, capsys.readouterr().err.splitlines()


def test_well_formed_parts_pass(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    status, breaches = run_check_design(tmp_path, "\n**CODE:** Change the thing.\n\n**TEST:** none\n", capsys)
    assert (status, breaches) == (0, [])


@pytest.mark.parametrize(
    ("entry_body", "line_offset", "problem"),
    [
        pytest.param("\n**CODE:** Change the thing.\n", 0, ORDER_PROBLEM, id="no-test"),
        pytest.param("\n**TEST:** none\n\n**CODE:** Change the thing.\n", 0, ORDER_PROBLEM, id="test-before-code"),
        pytest.param(
            "\n**CODE:** Change the thing.\n\n**CODE:** Again.\n\n**TEST:** none\n", 0, ORDER_PROBLEM, id="code-twice"
        ),
        pytest.param("", 0, ORDER_PROBLEM, id="heading-only"),
        pytest.param("\nChange the thing.\n", 0, ORDER_PROBLEM, id="text-only"),
        pytest.param(
            "\nA preface.\n\nAnother.\n\n**CODE:** Change the thing.\n\n**TEST:** none\n",
            2,
            PREFACE_PROBLEM,
            id="text-before-parts",
        ),
    ],
)
def test_malformed_parts_are_refused(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], entry_body: str, line_offset: int, problem: str
) -> None:
    status, breaches = run_check_design(tmp_path, entry_body, capsys)
    assert status == 1
    assert len(breaches) == 1
    assert f":{ENTRY_HEADING_LINE + line_offset}: {problem}: " in breaches[0]


def test_label_inside_fenced_code_is_not_a_label(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    entry_body = "\n**CODE:** Change the thing.\n\n```\n**TEST:** none\n```\n"
    status, breaches = run_check_design(tmp_path, entry_body, capsys)
    assert status == 1
    assert len(breaches) == 1
    assert f":{ENTRY_HEADING_LINE}: {ORDER_PROBLEM}: " in breaches[0]
