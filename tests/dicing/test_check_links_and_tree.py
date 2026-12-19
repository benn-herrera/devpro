"""`devpro check-links` and `devpro check-tree`: the problems they report and the roots they refuse."""

from collections.abc import Callable
from pathlib import Path

import pytest

from tests.logcheck import Logged

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# Phrases copied from the SPEC leaf check-tree, asserted only where they separate two problems of one file.
NOT_LINKED = "not linked from its parent"
NOT_REACHABLE = "not reachable from"
VOLUME_OPENS_AT_INDEX = "a volume directory of this tree opens at entry-point.md, not index.md"


def _write_files(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def test_check_links_reports_each_broken_link(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged
) -> None:
    monkeypatch.chdir(tmp_path)
    _write_files(
        tmp_path,
        {
            "docs/b.md": "# B\n\n## Real\n",
            "docs/img.png": "not markdown\n",
            "docs/a.md": (
                "## Own\n"
                "\n"
                "[ok](b.md)\n"
                "[ok](b.md#real)\n"
                "[bad](b.md#nope)\n"
                "[bad](c.md)\n"
                "[ok](#own)\n"
                "[bad](#nope)\n"
                "[ok](sub/)\n"
                "[bad](img.png#x)\n"
                "[skipped]()\n"
                "[skipped](/abs.md)\n"
                "[skipped](https://x)\n"
                "```\n"
                "[fenced](fenced.md)\n"
                "```\n"
                "`[span](span.md)` closes the file.\n"
            ),
        },
    )
    (tmp_path / "docs" / "sub").mkdir()

    status, out, err = run_verb(["check-links", "docs", "docs/a.md"])

    assert status == 1
    assert out == "links checked: 8, broken: 4\n"
    problems = err.splitlines()
    assert len(problems) == 4
    for line_number, target, problem in [
        (5, "b.md#nope", "missing anchor"),
        (6, "c.md", "missing file"),
        (8, "#nope", "missing anchor"),
        (10, "img.png#x", "missing anchor"),
    ]:
        assert any(line.endswith(f"a.md:{line_number}: {target}: {problem}") for line in problems)
    for line in problems:
        logged.expect("warning", line)


@pytest.mark.parametrize(
    ("verb", "case", "is_expected_line"),
    [
        pytest.param(
            "check-links", "missing-root", lambda line: line.endswith("no such root: nope"), id="check-links-missing"
        ),
        pytest.param(
            "check-tree", "missing-root", lambda line: line.endswith("no such directory: nope"), id="check-tree-missing"
        ),
        pytest.param(
            "check-links",
            "dangling-link",
            lambda line: line.startswith("cannot read: ") and line.endswith("x.md"),
            id="check-links-dangling",
        ),
        pytest.param(
            "check-tree",
            "dangling-link",
            lambda line: line.startswith("cannot read: ") and line.endswith("x.md"),
            id="check-tree-dangling",
        ),
    ],
)
def test_link_and_tree_checks_refuse_bad_roots(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    verb: str,
    case: str,
    is_expected_line: Callable[[str], bool],
) -> None:
    monkeypatch.chdir(tmp_path)
    root = "nope"
    if case == "dangling-link":
        root = "root"
        # a.md holds a broken link, so a link check run before the readability pass would print it.
        _write_files(tmp_path, {"root/entry-point.md": "# Doc\n", "root/a.md": "[bad](missing.md)\n"})
        (tmp_path / "root" / "x.md").symlink_to(tmp_path / "gone.md")

    status, out, err = run_verb([verb, root])

    assert status == 2
    assert out == ""
    assert any(is_expected_line(line) for line in err.splitlines())
    if case == "dangling-link":
        logged.expect("error", next(line for line in err.splitlines() if is_expected_line(line)))


@pytest.mark.parametrize(
    ("files", "expected_status", "expected_problems", "expected_summary"),
    [
        pytest.param(
            {
                "entry-point.md": "# Doc\n\nContents:\n\n- [Sec](sec.md)\n",
                "sec.md": "# Sec\n",
            },
            0,
            [],
            "documents checked: 2, problems: 0",
            id="well-formed",
        ),
        pytest.param(
            {
                "entry-point.md": "# Doc\n\nContents:\n\n",
                "sec.md": "# Sec\n",
            },
            1,
            [("sec.md", NOT_LINKED), ("sec.md", NOT_REACHABLE)],
            "documents checked: 2, problems: 2",
            id="leaf-without-contents-line",
        ),
        pytest.param(
            {
                "entry-point.md": "# Doc\n\nContents:\n\n- [X](sub/x.md)\n",
                "sub/x.md": "# X\n",
            },
            1,
            [("sub/x.md", None)],
            "documents checked: 2, problems: 1",
            id="no-head-in-directory",
        ),
        pytest.param(
            {
                "entry-point.md": "# Doc\n\nContents:\n\n- [A](A/entry-point.md)\n- [S](S/index.md)\n",
                "A/entry-point.md": "# A\n",
                "S/index.md": "# S\n",
            },
            1,
            [("S/index.md", VOLUME_OPENS_AT_INDEX)],
            "documents checked: 3, problems: 1",
            id="omnibus-index-volume",
        ),
        pytest.param(
            {
                "entry-point.md": "# Doc\n\nContents:\n\n- [S](S/index.md)\n",
                "S/index.md": "# S\n",
            },
            0,
            [],
            "documents checked: 2, problems: 0",
            id="one-document-index-section",
        ),
        pytest.param(
            {
                "entry-point.md": "# Doc\n\nSee [V](V/entry-point.md).\n\nContents:\n\n- [S](S/index.md)\n",
                "S/index.md": "# S\n",
                "V/entry-point.md": "# V\n",
            },
            0,
            [],
            "documents checked: 3, problems: 0",
            id="prose-link-declares-no-volume",
        ),
        pytest.param(
            {},
            1,
            [("tree", None)],
            "documents checked: 0, problems: 1",
            id="no-entry-point",
        ),
    ],
)
def test_check_tree_reports_each_problem(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    files: dict[str, str],
    expected_status: int,
    expected_problems: list[tuple[str, str | None]],
    expected_summary: str,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "tree").mkdir()
    _write_files(tmp_path / "tree", files)

    status, out, err = run_verb(["check-tree", "tree"])

    assert status == expected_status
    assert out == expected_summary + "\n"
    lines = err.splitlines()
    assert len(lines) == len(expected_problems)
    for file_name, phrase in expected_problems:
        assert any(line.partition(": ")[0].endswith(file_name) and (phrase is None or phrase in line) for line in lines)
    for line in lines:
        logged.expect("warning", line)
