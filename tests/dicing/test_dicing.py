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


BELOW_BLOCK = "{file}: text below the Contents block at line {line}: remove it or rehome it above the Contents: line"
NOT_A_TREE = "not a tree: {tree}"
NOT_A_DIRECTORY = "not a directory: {out}"
OUT_DIR_NOT_EMPTY = "out-dir not empty: {out}"
CANNOT_READ = "undice: cannot read {tree}/{target}"
TOO_DEEP = "undice: {path} sits deeper than a document's last heading level"
REDICED_AS = "undice: {file} would be re-diced as {tree}/{path}: rename the file or edit its heading to match"
OPENS_NO_SECTION = (
    "undice: {file} opens no section: start it with a heading the document splits on"
    " (level 2 to {level} in the document, written at level 1), or remove it and its Contents line"
)
NOT_REPRODUCED = "undice: not reproduced: {file}: link it from {tree}/entry-point.md's Contents, or remove it"

ROUND_TRIP_DOC = """\
# Doc

Opening, see §1, [the deep part](#deep-part) and [notes](notes/x.md).

## 1. Alpha

Alpha text, see §2 `beta` and [the deep heading](#111-deep).

### 1.1. Alpha one

```text
## not a heading
```

#### 1.1.1. Deep

##### Deep part

Text under a level-5 heading.

## 2. Two

Back to [alpha](#1-alpha), and §1.1.

### The `beta` part

Beta text.

## Unnumbered

Unnumbered text.
"""

OMNIBUS_A = """\
# Alpha document

Opening of A, see [the B document](B.md) and [notes](notes/x.md).

## 1. First

First text, see §2.

## 2. Second

Back to [first](#1-first).
"""

OMNIBUS_B = """\
# Beta document

Opening of B, see [the A document](A.md).

## Only

Only text.
"""

RESTORE_SOURCE = """\
# Doc

Opening, see §1 and [the beta part](#the-beta-part).

## 1. Alpha

Alpha text, see §2 `beta` and [notes](notes/x.md).

### 1.1. Alpha one

One text.

## 2. Two

Back to [alpha](#1-alpha).

### The `beta` part

Beta text.
"""

# Diced at the default level 4, tree/entry-point.md holds lines 1-9 and tree/alpha/index.md lines 1-8:
#   entry-point.md: # Doc | | Opening. | | Contents: | | - [Alpha](alpha/index.md) | ..One | ..Two
#   alpha/index.md: # Alpha | | Text. | | Contents: | | - [One](one.md) | - [Two](two.md)
SMALL_DOC = """\
# Doc

Opening.

## Alpha

Text.

### One

Text.

### Two

Text.
"""


def _write_notes(root: Path) -> None:
    """The file outside the tree that the documents link."""
    (root / "notes").mkdir()
    (root / "notes" / "x.md").write_text("# Notes\n", encoding="utf-8")


def _tree_files(root: Path) -> dict[Path, bytes | None]:
    """_contents keyed by each path relative to root, so two trees compare by their layout."""
    return {path.relative_to(root): content for path, content in _contents(root).items()}


def _replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")


def _dice_small_doc(tmp_path: Path, run_verb: RunVerb) -> None:
    """SMALL_DOC diced from tmp_path into tmp_path/tree."""
    (tmp_path / "doc.md").write_text(SMALL_DOC, encoding="utf-8")
    status, _, _ = run_verb(["dice", "doc.md", "--out", "tree"])
    assert status == 0


@pytest.mark.parametrize(
    ("sources", "split_level", "section", "undiced"),
    [
        pytest.param({"doc.md": ROUND_TRIP_DOC}, "4", False, ["aside.md"], id="one-document-level-4"),
        pytest.param({"doc.md": ROUND_TRIP_DOC}, "2", False, ["aside.md"], id="one-document-level-2"),
        pytest.param({"A.md": OMNIBUS_A, "B.md": OMNIBUS_B}, "4", False, ["A.md", "B.md"], id="omnibus"),
        pytest.param({"doc.md": ROUND_TRIP_DOC}, "4", True, ["aside.md"], id="section"),
    ],
)
def test_round_trip_reproduces_the_tree(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    sources: dict[str, str],
    split_level: str,
    section: bool,
    undiced: list[str],
) -> None:
    monkeypatch.chdir(tmp_path)
    _write_notes(tmp_path)
    for name, text in sources.items():
        (tmp_path / name).write_text(text, encoding="utf-8")
    level = ["--split-level", split_level]
    section_option = ["--section"] if section else []

    first_exit, _, _ = run_verb(["dice", *level, *section_option, *sources, "--out", "tree"])
    (tmp_path / "tree").rename(tmp_path / "aside")
    undice_exit, _, _ = run_verb(["undice", *level, "aside", "out"])
    monkeypatch.chdir(tmp_path / "out")
    second_exit, _, _ = run_verb(["dice", *level, *section_option, *undiced, "--out", "../tree"])

    assert (first_exit, undice_exit, second_exit) == (0, 0, 0)
    assert _tree_files(tmp_path / "tree") == _tree_files(tmp_path / "aside")


def test_undice_restores_the_source(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)
    _write_notes(tmp_path)
    (tmp_path / "source.md").write_text(RESTORE_SOURCE, encoding="utf-8")
    dice_exit, _, _ = run_verb(["dice", "source.md", "--out", "tree"])

    undice_exit, _, _ = run_verb(["undice", "tree", "O"])

    assert (dice_exit, undice_exit) == (0, 0)
    expected = RESTORE_SOURCE.replace("](notes/x.md)", "](../notes/x.md)")
    assert (tmp_path / "O" / "tree.md").read_text(encoding="utf-8") == expected


def _no_head(tmp_path: Path, run_verb: RunVerb) -> str:
    (tmp_path / "tree").mkdir()
    return NOT_A_TREE.format(tree="tree")


def _out_dir_a_file(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    (tmp_path / "out").write_text("a file\n", encoding="utf-8")
    return NOT_A_DIRECTORY.format(out="out")


def _out_dir_not_empty(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    (tmp_path / "out").mkdir()
    (tmp_path / "out" / "kept.md").write_text("# Kept\n", encoding="utf-8")
    return OUT_DIR_NOT_EMPTY.format(out="out")


def _prose_after_block(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    _replace(tmp_path / "tree" / "entry-point.md", "(alpha/two.md)\n", "(alpha/two.md)\n\nMore prose.\n")
    return BELOW_BLOCK.format(file="tree/entry-point.md", line=11)


def _stray_note_after_block(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    _replace(tmp_path / "tree" / "entry-point.md", "(alpha/two.md)\n", "(alpha/two.md)\n- a stray note\n")
    return BELOW_BLOCK.format(file="tree/entry-point.md", line=10)


def _stray_note_inside_block(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    _replace(tmp_path / "tree" / "alpha" / "index.md", "(one.md)\n", "(one.md)\n- a stray note\n")
    return BELOW_BLOCK.format(file="tree/alpha/index.md", line=8)


@pytest.mark.parametrize(
    "refused_setup",
    [
        pytest.param(_no_head, id="no-head"),
        pytest.param(_out_dir_a_file, id="out-dir-a-file"),
        pytest.param(_out_dir_not_empty, id="out-dir-not-empty"),
        pytest.param(_prose_after_block, id="prose-after-block"),
        pytest.param(_stray_note_after_block, id="stray-note-after-block"),
        pytest.param(_stray_note_inside_block, id="stray-note-inside-block"),
    ],
)
def test_undice_refusals_write_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    refused_setup: Callable[[Path, RunVerb], str],
) -> None:
    monkeypatch.chdir(tmp_path)
    expected = refused_setup(tmp_path, run_verb)
    before = _contents(tmp_path)

    status, _, err = run_verb(["undice", "tree", "out"])

    assert status == 2
    assert expected in err.splitlines()
    assert _contents(tmp_path) == before


def _rename_leaf(tree: Path) -> str:
    (tree / "alpha" / "two.md").rename(tree / "alpha" / "second.md")
    _replace(tree / "entry-point.md", "(alpha/two.md)", "(alpha/second.md)")
    _replace(tree / "alpha" / "index.md", "(two.md)", "(second.md)")
    return REDICED_AS.format(file="tree/alpha/second.md", tree="tree", path="alpha/two.md")


def _delete_leaf_heading(tree: Path) -> str:
    _replace(tree / "alpha" / "two.md", "# Two\n", "")
    return OPENS_NO_SECTION.format(file="tree/alpha/two.md", level=4)


def _add_unlinked_file(tree: Path) -> str:
    (tree / "alpha" / "extra.md").write_text("# Extra\n\nText.\n", encoding="utf-8")
    return NOT_REPRODUCED.format(file="tree/alpha/extra.md", tree="tree")


def _link_missing_file(tree: Path) -> str:
    _replace(tree / "entry-point.md", "(alpha/two.md)\n", "(alpha/two.md)\n- [Gone](gone.md)\n")
    return CANNOT_READ.format(tree="tree", target="gone.md")


def _place_five_deep(tree: Path) -> str:
    # alpha/ holds level 2, so b/ to e/ hold levels 3 to 6 and a file inside e/ would be level 7.
    _replace(tree / "alpha" / "index.md", "(two.md)\n", "(two.md)\n- [B](b/index.md)\n")
    directory = tree / "alpha"
    for name, child in [("b", "c/index.md"), ("c", "d/index.md"), ("d", "e/index.md"), ("e", "x.md")]:
        directory = directory / name
        directory.mkdir()
        (directory / "index.md").write_text(f"# {name.upper()}\n\nContents:\n\n- [{name}]({child})\n", encoding="utf-8")
    (directory / "x.md").write_text("# X\n\nText.\n", encoding="utf-8")
    return TOO_DEEP.format(path="alpha/b/c/d/e/x.md")


@pytest.mark.parametrize(
    ("edit", "written"),
    [
        pytest.param(_rename_leaf, True, id="renamed-leaf"),
        pytest.param(_delete_leaf_heading, True, id="leaf-without-heading"),
        pytest.param(_add_unlinked_file, True, id="unlinked-file"),
        pytest.param(_link_missing_file, True, id="link-to-missing-file"),
        pytest.param(_place_five_deep, False, id="five-directories-deep"),
    ],
)
def test_undice_reports_what_it_cannot_reproduce(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    edit: Callable[[Path], str],
    written: bool,
) -> None:
    monkeypatch.chdir(tmp_path)
    _dice_small_doc(tmp_path, run_verb)
    expected = edit(tmp_path / "tree")

    status, _, err = run_verb(["undice", "tree", "out"])

    assert status == 1
    assert expected in err.splitlines()
    assert (tmp_path / "out" / "tree.md").is_file() == written


RETARGETED_DOC = """\
# Title of S

Opening.

## 1. A

##### Setup

A text.

## 2. B

##### Setup

To [b's setup](#setup-1).
To [b](#2-b).
To [the title](#title-of-s).
To [nothing](#missing).
To [empty]().
To [root](/abs.md).
To [web](https://x).
To [mail](mailto:a@b).
To [notes](notes/x.md#frag).
"""


def test_links_are_retargeted_from_each_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb
) -> None:
    monkeypatch.chdir(tmp_path)
    _write_notes(tmp_path)
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "S.md").write_text(RETARGETED_DOC, encoding="utf-8")

    status, _, _ = run_verb(["dice", "docs/S.md", "--out", "T"])

    assert status == 0
    lines = (tmp_path / "T" / "2-b.md").read_text(encoding="utf-8").splitlines()
    for expected in [
        "To [b's setup](2-b.md#setup).",
        "To [b](2-b.md).",
        "To [the title](entry-point.md#title-of-s).",
        "To [nothing](#missing).",
        "To [empty]().",
        "To [root](/abs.md).",
        "To [web](https://x).",
        "To [mail](mailto:a@b).",
        "To [notes](../notes/x.md#frag).",
    ]:
        assert expected in lines


@pytest.mark.parametrize(
    ("target", "written"),
    [
        pytest.param("docs/B.md", "../B/entry-point.md", id="command-line-spelling"),
        pytest.param("docs/B.md#part", "../B/entry-point.md", id="fragment-dropped"),
        pytest.param("B.md", "../../B.md", id="same-base-name-elsewhere"),
        pytest.param("./docs/B.md", "../B/entry-point.md", id="other-spelling-same-file"),
    ],
)
def test_a_link_to_a_second_document_targets_its_head(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, target: str, written: str
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "A.md").write_text(f"# Alpha\n\nOpening.\n\n## Part\n\nSee [b]({target}).\n", encoding="utf-8")
    (tmp_path / "docs" / "B.md").write_text("# Beta\n\nOpening.\n", encoding="utf-8")
    (tmp_path / "B.md").write_text("# Unrelated\n", encoding="utf-8")

    status, _, _ = run_verb(["dice", "docs/A.md", "docs/B.md", "--out", "T"])

    assert status == 0
    assert f"See [b]({written})." in (tmp_path / "T" / "A" / "part.md").read_text(encoding="utf-8").splitlines()
