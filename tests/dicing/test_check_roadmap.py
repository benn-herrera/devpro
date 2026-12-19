"""`devpro check-roadmap`: the layout's and `ROADMAP.md`'s breaches, and the summary's ticket count."""

import re
from collections.abc import Callable
from pathlib import Path

import pytest

from tests.logcheck import Logged

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# `<file>:<line>: <problem>: <found>; accepted: <accepted form>`, the found text `found an empty line` where it is
# empty, else in a code span padded with a space each side and delimited by one backtick more than its longest run.
BREACH_LINE = re.compile(
    r"(?P<file>.+?):(?P<line>\d+): .+?: "
    r"(?:found an empty line|found (?P<fence>`+) (?P<found>.*?) (?P=fence)); accepted: .+"
)


@pytest.mark.parametrize(
    ("name", "text", "expected_breaches", "expected_tickets"),
    [
        pytest.param(
            "ROADMAP.md",
            "# Roadmap\n\n## Cat\n\n### T1\n\n#### Detail\n\n### T2\n",
            [],
            2,
            id="well-formed-with-level-4",
        ),
        pytest.param(
            "ROADMAP.md",
            "# Roadmap\n\n### Loose\n\n## Cat\n\n### T\n",
            [(3, "### Loose")],
            1,
            id="ticket-outside-a-category",
        ),
        pytest.param(
            "ROADMAP.md",
            "# Roadmap\n\n## Cat\n\n- **item**\n1. **item**\n2) **item**\n\n### T\n\n- **item**\n1. **item**\n2) **item**\n",
            [(5, "- **item**"), (6, "1. **item**"), (7, "2) **item**")],
            1,
            id="old-form-items",
        ),
        pytest.param("ROADMAP.md", "# Roadmap\n\n## Cat\n\n### [](x)\n", [(5, "### [](x)")], 1, id="empty-title"),
        pytest.param(
            "ROADMAP.md", "# Roadmap\n\n```\n### Fenced\n```\n\n## Cat\n", [], 0, id="fenced-heading-before-category"
        ),
        pytest.param("ROADMAP.md", "Intro.\n\n# Roadmap\n\nProse.\n", [(3, "# Roadmap")], 0, id="no-category-at-h1"),
        pytest.param("ROADMAP.md", "Just prose.\n", [(1, "Just prose.")], 0, id="no-category-no-h1"),
        pytest.param("ROADMAP.md", "", [(1, "")], 0, id="empty-file"),
        pytest.param("notes.md", "# Notes\n\n## Cat\n\n- **item**\n", [(5, "- **item**")], 0, id="named-notes"),
    ],
)
def test_roadmap_layout_breaches(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    name: str,
    text: str,
    expected_breaches: list[tuple[int, str]],
    expected_tickets: int,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / name).write_text(text, encoding="utf-8")

    status, out, err = run_verb(["check-roadmap", name])

    assert status == (1 if expected_breaches else 0)
    assert out == f"roadmap checked: {name}, tickets: {expected_tickets}, problems: {len(expected_breaches)}\n"
    lines = err.splitlines()
    assert len(lines) == len(expected_breaches)
    for line, (expected_line, expected_found) in zip(lines, expected_breaches, strict=True):
        match = BREACH_LINE.fullmatch(line)
        assert match, line
        assert match["file"].endswith(name)
        assert (int(match["line"]), match["found"] or "") == (expected_line, expected_found)
        logged.expect("warning", line)
