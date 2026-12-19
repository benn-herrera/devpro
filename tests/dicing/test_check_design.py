"""`devpro check-design`: the design form, the delta claims, `--deltas-applied` and a diced design's order."""

import re
from collections.abc import Callable
from pathlib import Path

import pytest

from tests.logcheck import Logged

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# Phrases copied from the SPEC leaf check-design, asserted only where they separate two breaches of one line.
MISSPELLED = "delta heading misspelled"
NOT_A_DELTA = "section is not a delta"
REPEATED = "delta heading repeated"
OUT_OF_ORDER = "delta heading out of order"

INTERFERENCE_TAIL = " also holds the becomes passage of a landed pair of this design"

# `<file>:<line>: <problem>: <found>; accepted: <accepted form>`, the found text in a code span padded with a
# space each side and delimited by one backtick more than its longest backtick run.
BREACH_LINE = re.compile(
    r"(?P<file>.+?):(?P<line>\d+): (?P<problem>.+?): "
    r"found (?:an empty line|(?P<fence>`+) (?P<found>.*?) (?P=fence)); accepted: .+"
)
PAIR_LINE = re.compile(r"(?P<file>.+?):(?P<line>\d+): (?P<state>\w+): (?P<target>.+)")


def _breaches(err: str) -> list[tuple[str, int, str, str]]:
    """Each stderr breach line as its file, line number, problem and found text."""
    parsed = []
    for line in err.splitlines():
        match = BREACH_LINE.fullmatch(line)
        assert match, line
        parsed.append((match["file"], int(match["line"]), match["problem"], match["found"] or ""))
    return parsed


def _write_files(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def _pair(from_text: str, becomes_text: str) -> str:
    return f"**As it stands:**\n\n```markdown\n{from_text}```\n\n**Becomes:**\n\n```markdown\n{becomes_text}```\n"


@pytest.mark.parametrize(
    ("design_text", "expected_breaches", "expected_entries"),
    [
        pytest.param(
            "# D\n\n## SPEC delta\n\n## spec  Delta\n",
            [(5, "## spec  Delta", MISSPELLED)],
            None,
            id="misspelled",
        ),
        pytest.param(
            "# D\n\n## SPEC delta\n\n## Notes\n",
            [(5, "## Notes", NOT_A_DELTA)],
            None,
            id="not-a-delta",
        ),
        pytest.param(
            "# D\n\n## SPEC delta\n\n## Code delta\n\n## SPEC delta\n",
            [(7, "## SPEC delta", REPEATED)],
            None,
            id="repeated",
        ),
        pytest.param(
            "# D\n\n## Code delta\n\n## SPEC delta\n",
            [(5, "## SPEC delta", OUT_OF_ORDER)],
            None,
            id="out-of-order",
        ),
        pytest.param("Prose.\n\n# D\n\nMore prose.\n", [(3, "# D", None)], None, id="no-delta-at-h1"),
        pytest.param("Just prose.\n", [(1, "Just prose.", None)], None, id="no-delta-no-h1"),
        pytest.param(
            "# D\n\n## SPEC delta\n\nProse here.\n\nMore prose.\n\n### Entry\n",
            [(5, "Prose here.", None)],
            None,
            id="prose-before-first-entry",
        ),
        pytest.param(
            "# D\n\n## SPEC delta\n\n### [A](a.md) and [B](b.md)\n",
            [(5, "### [A](a.md) and [B](b.md)", None)],
            None,
            id="two-links-and-a-title",
        ),
        pytest.param(
            "# D\n\n### Loose\n\n## SPEC delta\n",
            [(3, "### Loose", None)],
            None,
            id="ticket-outside-a-category",
        ),
        pytest.param("# D\n\nSome prose.\n\n## SPEC delta\n\n### Entry\n", [], 1, id="prose-before-first-h2"),
    ],
)
def test_design_form_breaches(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    design_text: str,
    expected_breaches: list[tuple[int, str, str | None]],
    expected_entries: int | None,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "d.md").write_text(design_text, encoding="utf-8")

    status, out, err = run_verb(["check-design", "d.md"])

    breaches = _breaches(err)
    for line in err.splitlines():
        logged.expect("warning", line)
    if expected_entries is not None:
        assert status == 0
        assert breaches == []
        assert out == f"design checked: d.md, entries: {expected_entries}, problems: 0\n"
        return
    assert status == 1
    assert len(breaches) == len(expected_breaches)
    for (file, line, problem, found), (expected_line, expected_found, expected_problem) in zip(
        breaches, expected_breaches, strict=True
    ):
        assert file.endswith("d.md")
        assert (line, found) == (expected_line, expected_found)
        if expected_problem is not None:
            assert problem == expected_problem


# The entry heading is line 5, so a pair's `**As it stands:**` line is line 7.
PAIR_DESIGN_HEAD = "# D\n\n## SPEC delta\n\n### [T]({link})\n\n"
PAIR_LABEL_LINE = 7
LINK = "../docs/t.md"


def _is(expected: str) -> Callable[[str], bool]:
    return lambda found: found == expected


@pytest.mark.parametrize(
    ("link", "body", "target_text", "found_matches"),
    [
        pytest.param(LINK, _pair("Old sentence.\n", "New sentence.\n"), "Old sentence.\n", None, id="from-present"),
        pytest.param(LINK, _pair("Old sentence.\n", "New sentence.\n"), "New sentence.\n", None, id="becomes-present"),
        pytest.param(
            LINK, _pair("Old sentence.\n", "New sentence.\n"), "Other.\n", _is("Old sentence."), id="neither-present"
        ),
        pytest.param(
            LINK, _pair("Old sentence\nthat wraps.\n", "New.\n"), "Old sentence that\nwraps.\n", None, id="rewrapped"
        ),
        pytest.param(
            LINK, _pair("See [x](../docs/x.md).\n", "New.\n"), "See [x](x.md).\n", None, id="link-from-each-side"
        ),
        pytest.param(
            LINK,
            _pair("See [x](y.md).\n", "New.\n"),
            "Intro.\n\n```markdown\nSee [x](y.md).\n```\n",
            None,
            id="quoted-from-a-fenced-block",
        ),
        pytest.param(
            "../docs/missing.md",
            _pair("Old sentence.\n", "New sentence.\n"),
            "Unused.\n",
            lambda found: found.endswith("docs/missing.md"),
            id="missing-target",
        ),
        pytest.param(LINK, _pair("Gone sentence.\n", ""), "Other.\n", None, id="removal-from-gone"),
        pytest.param(
            LINK,
            "**As it stands:**\n\nProse, not a fence.\n",
            "Other.\n",
            _is("**As it stands:**"),
            id="label-no-block",
        ),
        pytest.param(
            "https://example.com/t.md",
            _pair("Old sentence.\n", "New sentence.\n"),
            "Other.\n",
            None,
            id="url-heading",
        ),
    ],
)
def test_pairs_match_their_targets(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    link: str,
    body: str,
    target_text: str,
    found_matches: Callable[[str], bool] | None,
) -> None:
    monkeypatch.chdir(tmp_path)
    _write_files(
        tmp_path,
        {
            "design/d.md": PAIR_DESIGN_HEAD.format(link=link) + body,
            "docs/t.md": target_text,
            "docs/x.md": "# X\n",
        },
    )

    status, _, err = run_verb(["check-design", "design/d.md"])

    breaches = _breaches(err)
    for line in err.splitlines():
        logged.expect("warning", line)
    if found_matches is None:
        assert (status, breaches) == (0, [])
        return
    assert status == 1
    assert len(breaches) == 1
    file, line, _, found = breaches[0]
    assert file.endswith("design/d.md")
    assert line == PAIR_LABEL_LINE
    assert found_matches(found)


# A pair as its target's name, its from and becomes passages, and the state SPEC gives it.
ALL_LANDED_PAIRS = [
    ("one", "One old.\n", "One new.\n", "landed"),
    ("two", "Two old.\n", "Two new.\n", "landed"),
]
ALL_LANDED_TARGETS = {"one": "One new.\n", "two": "Two new.\n"}

MIXED_PAIRS = [
    ("p", "P old.\n", "P new.\n", "pending"),
    ("s", "L old.\n", "L new.\n", "landed"),
    ("s", "D old.\n", "D new.\n", "drifted"),
    ("c", "C old.\n", "C new.\n", "conflicting"),
    ("m", "M old.\n", "M new.\n", "unreadable"),
    ("a1", "A1 anchor.\n", "A1 anchor.\n\nA1 added.\n", "pending"),
    ("a2", "A2 anchor.\n", "A2 anchor.\n\nA2 added.\n", "landed"),
    ("r1", "R1 keep.\nR1 drop.\n", "R1 keep.\n", "conflicting"),
    ("r2", "R2 keep.\nR2 drop.\n", "R2 keep.\n", "landed"),
]
# `m` has no file, so its pair is unreadable.
MIXED_TARGETS = {
    "p": "P old.\n",
    "s": "L new.\n\nUnrelated.\n",
    "c": "C old.\n\nC new.\n",
    "a1": "A1 anchor.\n",
    "a2": "A2 anchor.\n\nA2 added.\n",
    "r1": "R1 keep.\nR1 drop.\n",
    "r2": "R2 keep.\n",
}
# Each stderr line by the index of its pair: a breach and its found text, or an unreadable target's breach or the
# interference line, each with its target's name.
MIXED_STDERR = [
    ("breach", 2, "D old."),
    ("interference", 2, "s"),
    ("breach", 3, "C old."),
    ("unreadable", 4, "m"),
    ("breach", 7, "R1 keep."),
]


@pytest.mark.parametrize(
    ("pairs", "targets", "expected_stderr", "expected_status", "expected_summary"),
    [
        pytest.param(
            ALL_LANDED_PAIRS,
            ALL_LANDED_TARGETS,
            [],
            0,
            "pairs: 2, landed: 2, pending: 0, drifted: 0, conflicting: 0, problems: 0",
            id="all-landed",
        ),
        pytest.param(
            MIXED_PAIRS,
            MIXED_TARGETS,
            MIXED_STDERR,
            1,
            "pairs: 9, landed: 3, pending: 2, drifted: 1, conflicting: 2, problems: 4",
            id="one-of-each",
        ),
    ],
)
def test_deltas_applied_classifies_each_pair(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    pairs: list[tuple[str, str, str, str]],
    targets: dict[str, str],
    expected_stderr: list[tuple[str, int, str]],
    expected_status: int,
    expected_summary: str,
) -> None:
    monkeypatch.chdir(tmp_path)
    design_text = "# D\n\n## SPEC delta\n" + "".join(
        f"\n### [P{index}](../docs/{target}.md)\n\n" + _pair(from_text, becomes_text)
        for index, (target, from_text, becomes_text, _) in enumerate(pairs)
    )
    label_lines = [
        number for number, line in enumerate(design_text.splitlines(), start=1) if line == "**As it stands:**"
    ]
    _write_files(
        tmp_path,
        {"design/d.md": design_text} | {f"docs/{name}.md": text for name, text in targets.items()},
    )

    status, out, err = run_verb(["check-design", "--deltas-applied", "design/d.md"])

    assert status == expected_status
    out_lines = out.splitlines()
    assert out_lines[-1] == f"design checked: design/d.md, {expected_summary}"
    assert len(out_lines) == len(pairs) + 1
    for out_line, label_line, (target, _, _, state) in zip(out_lines[:-1], label_lines, pairs, strict=True):
        match = PAIR_LINE.fullmatch(out_line)
        assert match, out_line
        assert match["file"].endswith("design/d.md")
        assert (int(match["line"]), match["state"]) == (label_line, state)
        assert match["target"].endswith(f"docs/{target}.md")

    err_lines = err.splitlines()
    assert len(err_lines) == len(expected_stderr)
    for err_line, (kind, pair_index, value) in zip(err_lines, expected_stderr, strict=True):
        if kind == "interference":
            assert err_line.startswith("interference: ")
            assert err_line.endswith(f"docs/{value}.md{INTERFERENCE_TAIL}")
            continue
        [(file, line, _, found)] = _breaches(err_line)
        assert file.endswith("design/d.md")
        assert line == label_lines[pair_index]
        assert found.endswith(f"docs/{value}.md") if kind == "unreadable" else found == value
    for err_line in err_lines:
        logged.expect("warning", err_line)


# The SPEC delta comes first in the Contents, though `spec-delta/` sorts after `code-delta/` by name.
DICED_DESIGN = """\
# D

## SPEC delta

### [A](https://a.example) and [B](https://b.example)

Prose of the SPEC entry.

## Code delta

### Code entry

Prose of the Code entry, with no part label.
"""


def _heading_file(tree: Path, heading: str) -> Path:
    """The one file of tree whose first line is heading, as dice wrote it."""
    [path] = [path for path in tree.rglob("*.md") if path.read_text(encoding="utf-8").splitlines()[:1] == [heading]]
    return path


def test_diced_design_breaches_follow_document_order(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "d.md").write_text(DICED_DESIGN, encoding="utf-8")
    assert run_verb(["dice", "d.md", "--out", "tree", "--split-level", "3"])[0] == 0
    tree = tmp_path / "tree"
    _write_files(tree, {"zz.md": "## Stray\n", "aa/stray.md": "## Stray\n"})
    spec_entry = _heading_file(tree, "# [A](https://a.example) and [B](https://b.example)")
    code_entry = _heading_file(tree, "# Code entry")
    expected_files = [spec_entry, code_entry, tree / "zz.md", tree / "aa" / "stray.md"]

    status, _, err = run_verb(["check-design", "tree/entry-point.md"])

    assert status == 1
    breaches = _breaches(err)
    assert len(breaches) == len(expected_files)
    for (file, line, _, _), expected_file in zip(breaches, expected_files, strict=True):
        assert file.endswith(expected_file.relative_to(tmp_path).as_posix())
        assert line == 1
    for err_line in err.splitlines():
        logged.expect("warning", err_line)

    entry_point = tree / "entry-point.md"
    entry_point.write_text(entry_point.read_text(encoding="utf-8") + "- [Gone](gone.md)\n", encoding="utf-8")

    status, _, err = run_verb(["check-design", "tree/entry-point.md"])

    assert status == 2
    assert any(line.startswith("cannot read: ") and line.endswith("gone.md") for line in err.splitlines())
    for err_line in err.splitlines():
        logged.expect("error", err_line)
