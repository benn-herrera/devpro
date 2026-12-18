"""`devpro check-design` over a design entry's parts and an entry that runs on, run as the verb."""

import re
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

# One SPEC delta entry whose pair matches nothing in TARGET_TEXT, so the pair, were it checked, is `from not found`.
SPEC_DESIGN = """\
# A design

## SPEC delta

### [The target leaf](target.md)

**As it stands:**

```markdown
The old sentence.
```

**Becomes:**

```markdown
The new sentence.
```

#### Detail

More about the leaf.
"""
TARGET_TEXT = "A line neither passage matches.\n"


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


CODE_DESIGN = DESIGN_HEAD + "\n**CODE:** Change the thing.\n\n#### Detail\n\nMore about the change.\n\n**TEST:** none\n"


@pytest.mark.parametrize(
    ("design_text", "heading", "split_args", "refused"),
    [
        pytest.param(CODE_DESIGN, r"#+ A code change", [], True, id="code-delta"),
        pytest.param(SPEC_DESIGN, r"#+ \[The target leaf\]\(", [], True, id="spec-delta"),
        pytest.param(CODE_DESIGN, r"#+ A code change", ["--split-level", "3"], False, id="code-delta-split-level-3"),
    ],
)
def test_design_diced_below_its_entries_is_refused(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
    design_text: str,
    heading: str,
    split_args: list[str],
    refused: bool,
) -> None:
    # The dice resolves a monolith's links against the working directory.
    monkeypatch.chdir(tmp_path)
    design = tmp_path / "design.md"
    design.write_text(design_text, encoding="utf-8")
    (tmp_path / "target.md").write_text(TARGET_TEXT, encoding="utf-8")
    out_dir = tmp_path / "diced"
    with pytest.raises(SystemExit) as dice_exit:
        cli.main(["dice", str(design), "--out", str(out_dir), *split_args])
    assert dice_exit.value.code == 0
    capsys.readouterr()

    with pytest.raises(SystemExit) as check_exit:
        cli.main(["check-design", str(out_dir / "entry-point.md")])
    breaches = capsys.readouterr().err.splitlines()

    if not refused:
        assert (check_exit.value.code, breaches) == (0, [])
        return
    heading_lines = [
        f"{out_dir / path.relative_to(out_dir)}:{no}"
        for path in sorted(out_dir.rglob("*.md"))
        for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
        if re.match(heading, line)
    ]
    assert len(heading_lines) == 1
    assert check_exit.value.code == 1
    assert len(breaches) == 1
    assert breaches[0].startswith(f"{heading_lines[0]}: design diced below its entries: ")


def test_label_inside_fenced_code_is_not_a_label(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    entry_body = "\n**CODE:** Change the thing.\n\n```\n**TEST:** none\n```\n"
    status, breaches = run_check_design(tmp_path, entry_body, capsys)
    assert status == 1
    assert len(breaches) == 1
    assert f":{ENTRY_HEADING_LINE}: {ORDER_PROBLEM}: " in breaches[0]
