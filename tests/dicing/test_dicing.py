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


def _written(out: Path) -> set[str]:
    """The files beneath out as posix paths relative to it; empty where out does not exist."""
    return {path.relative_to(out).as_posix() for path in out.rglob("*") if path.is_file()}


def _dice(run_verb: RunVerb, text: str, *options: str) -> tuple[int, str]:
    """text diced from the current directory into ./tree; returns the exit status and stderr."""
    Path("doc.md").write_text(text, encoding="utf-8")
    status, _, err = run_verb(["dice", *options, "doc.md", "--out", "tree"])
    return status, err


CHAIN_DOC = "# Title\n\n## A\n\n### B\n\n#### C\n\n##### D\n"


@pytest.mark.parametrize(
    ("level", "files"),
    [
        pytest.param("2", {"entry-point.md", "a.md"}, id="level-2"),
        pytest.param("3", {"entry-point.md", "a/index.md", "a/b.md"}, id="level-3"),
        pytest.param("4", {"entry-point.md", "a/index.md", "a/b/index.md", "a/b/c.md"}, id="level-4"),
        pytest.param(None, {"entry-point.md", "a/index.md", "a/b/index.md", "a/b/c.md"}, id="omitted"),
        pytest.param("1", None, id="refused-1"),
        pytest.param("5", None, id="refused-5"),
        pytest.param("04", None, id="refused-04"),
    ],
)
def test_split_level_sets_the_deepest_split(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, level: str | None, files: set[str] | None
) -> None:
    monkeypatch.chdir(tmp_path)
    options = [] if level is None else ["--split-level", level]

    status, _ = _dice(run_verb, CHAIN_DOC, *options)

    if files is None:
        assert status == 2
        assert not (tmp_path / "tree").exists()
    else:
        assert status == 0
        assert _written(tmp_path / "tree") == files


FENCED_DOC = """\
# Doc

Opening.

## Alpha

```
## Fake
```

## Beta

~~~~
## Fake
~~~~~

## Gamma

````
## Fake
```
## Fake
````

## Delta

```
## Fake
``` text
## Fake
```

## Epsilon

  ```
## Fake
```

## Zeta

```js`x
## Real

 ## Indented

## Top

#### Skipped

## Last

```
## Swallowed
"""


def test_only_headings_outside_fences_split(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)

    status, _ = _dice(run_verb, FENCED_DOC)

    assert status == 0
    assert _written(tmp_path / "tree") == {
        "entry-point.md",
        "alpha.md",
        "beta.md",
        "gamma.md",
        "delta.md",
        "epsilon.md",
        "zeta.md",
        "real.md",
        "top/index.md",
        "top/skipped.md",
        "last.md",
    }


NAMING_DOC = """\
# Doc

## 1. Intro

## 2 Setup & Run

### 2.1. Über Straße

### [Plan Status Form](https://example.org)

## A`b`c

## 2.5 Setup

## 4. !!!
"""


def test_section_paths_follow_their_names(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)

    status, _ = _dice(run_verb, NAMING_DOC)

    assert status == 0
    assert _written(tmp_path / "tree") == {
        "entry-point.md",
        "1-intro.md",
        "2-setup-run/index.md",
        "2-setup-run/2.1-ber-stra-e.md",
        "2-setup-run/plan-status-form.md",
        "abc.md",
        "2.5-setup.md",
        "4.md",
    }


@pytest.mark.parametrize(
    ("headings", "prefix", "expected"),
    [
        pytest.param(["!!!", "!!!"], "empty slug", ["empty slug for heading at line 3"], id="empty-slug-first-only"),
        pytest.param(
            ["A b", "A-B", "a  b"],
            "path collision",
            ["path collision: a-b.md (lines 3 and 5)", "path collision: a-b.md (lines 5 and 7)"],
            id="collisions-against-the-previous-holder",
        ),
    ],
)
def test_planning_errors_write_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    headings: list[str],
    prefix: str,
    expected: list[str],
) -> None:
    monkeypatch.chdir(tmp_path)
    text = "# Doc\n\n" + "\n\n".join(f"## {heading}" for heading in headings) + "\n"

    status, err = _dice(run_verb, text)

    assert status == 1
    assert [line for line in err.splitlines() if line.startswith(prefix)] == expected
    assert _written(tmp_path / "tree") == set()


def test_duplicate_numbers_warn_and_resolve_to_the_last(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb
) -> None:
    monkeypatch.chdir(tmp_path)

    status, err = _dice(run_verb, "# Doc\n\nSee §1 here.\n\n## 1. A\n\n## 1. B\n\n## 1. C\n")

    assert status == 0
    assert err.splitlines().count("duplicate section number 1") == 1
    head = (tmp_path / "tree" / "entry-point.md").read_text(encoding="utf-8").splitlines()
    assert "See [§1](1-c.md) here." in head


CONTENT_DOC = """\
# Title

Opening paragraph.

## 1. A

A text.

### 1.1 B

B text.

##### E

```
## not split
```

### C

C text.

## D

####### Seven
"""

CONTENT_FILES = {
    "entry-point.md": """\
# Title

Opening paragraph.

Contents:

- [§1 A](1-a/index.md)
  - [§1.1 B](1-a/1.1-b.md)
  - [§1 C](1-a/c.md)
- [D](d.md)
""",
    "1-a/index.md": """\
# 1. A

A text.

Contents:

- [§1.1 B](1.1-b.md)
- [§1 C](c.md)
""",
    "1-a/1.1-b.md": """\
# 1.1 B

B text.

### E

```
## not split
```

""",
    "d.md": """\
# D

###### Seven
""",
}


@pytest.mark.parametrize(
    ("text", "files"),
    [
        pytest.param(CONTENT_DOC, CONTENT_FILES, id="with-sections"),
        pytest.param(
            "# Title\n\nOpening paragraph.\n",
            {"entry-point.md": "# Title\n\nOpening paragraph.\nContents:\n\n"},
            id="without-sections",
        ),
    ],
)
def test_files_hold_their_sections_rebased_with_contents(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, text: str, files: dict[str, str]
) -> None:
    monkeypatch.chdir(tmp_path)

    status, _ = _dice(run_verb, text)

    assert status == 0
    for name, expected in files.items():
        assert (tmp_path / "tree" / name).read_text(encoding="utf-8") == expected


@pytest.mark.parametrize(
    ("text", "status", "message", "kept_line"),
    [
        pytest.param(
            "# Doc\n\n## A\n\nText.\n\n######## Deep\n",
            1,
            "heading too deep to rebase at line 7: written at its monolith level",
            "######## Deep",
            id="deeper-than-level-6",
        ),
        pytest.param(
            "# Doc\n\nOpening.\n\n## A\n\nText.\n\n# Extra\n\nMore.\n",
            0,
            "extra level-1 heading at line 9 kept as text",
            "# Extra",
            id="kept-level-1-heading",
        ),
    ],
)
def test_a_ladder_without_a_rebased_form_keeps_source_levels(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    text: str,
    status: int,
    message: str,
    kept_line: str,
) -> None:
    monkeypatch.chdir(tmp_path)

    exit_status, err = _dice(run_verb, text)

    assert exit_status == status
    assert message in err.splitlines()
    section = (tmp_path / "tree" / "a.md").read_text(encoding="utf-8").splitlines()
    assert section[0] == "## A"
    assert kept_line in section


CODE_DOC = """\
# Doc

## 1. A

Span `[t](f.md)` stays.
Double `` x ` [t](f.md) `` stays.

```text
[t](f.md) and §1
```

`unmatched [t](f.md)
"""


def test_code_is_never_rewritten(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "f.md").write_text("# F\n", encoding="utf-8")
    (tmp_path / "doc.md").write_text(CODE_DOC, encoding="utf-8")

    status, _, _ = run_verb(["dice", "doc.md", "--out", "T"])

    assert status == 0
    lines = (tmp_path / "T" / "1-a.md").read_text(encoding="utf-8").splitlines()
    for unchanged in [
        "Span `[t](f.md)` stays.",
        "Double `` x ` [t](f.md) `` stays.",
        "[t](f.md) and §1",
    ]:
        assert unchanged in lines
    assert "`unmatched [t](../f.md)" in lines


def test_only_inline_links_are_links(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "present.md").write_text("# Present\n", encoding="utf-8")
    (tmp_path / "doc.md").write_text(
        "![img](missing.png)\n"
        '[a](present.md "t")\n'
        "[r][ref]\n"
        "<absent.md>\n"
        "[x]y](absent.md)\n"
        "\n"
        "[ref]: absent.md\n",
        encoding="utf-8",
    )

    status, out, err = run_verb(["check-links", "doc.md"])

    assert status == 1
    assert "links checked: 2, broken: 2" in out.splitlines()
    problems = [line.split(":", 1)[1] for line in err.splitlines()]
    assert problems == ["1: missing.png: missing file", '2: present.md "t": missing file']


REFS_DOC = """\
# Doc

## 1. A

### 1.1 B

Ref §1 here.
End §1.1.
See §2 `beta` now.
See §2 `gamma` now.
SPEC §3 and ARCHITECTURE.md §3 stay.
Lost §9.
Lost §9 again.
Lost §8.
Code `§1` stays.
Text [§1 text](https://example.org) stays.

## 2. C

### Use `beta`

### Also `beta`

### Other
"""


def test_section_references_link_their_sections(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "doc.md").write_text(REFS_DOC, encoding="utf-8")

    status, _, err = run_verb(["dice", "doc.md", "--out", "T"])

    assert status == 0
    lines = (tmp_path / "T" / "1-a" / "1.1-b.md").read_text(encoding="utf-8").splitlines()
    for expected in [
        "Ref [§1](index.md) here.",
        "End [§1.1](1.1-b.md).",
        "See [§2 `beta`](../2-c/use-beta.md) now.",
        "See [§2](../2-c/index.md) `gamma` now.",
        "SPEC §3 and ARCHITECTURE.md §3 stay.",
        "Lost §9.",
        "Lost §9 again.",
        "Lost §8.",
        "Code `§1` stays.",
        "Text [§1 text](https://example.org) stays.",
    ]:
        assert expected in lines
    assert "refs linked: 4; dangling: 2 distinct: §9(2) §8(1)" in err.splitlines()


ANCHORS_DOC = """\
### [Plan Status Form](https://example.org)

## Über Straße

## Title ##

   ## Indented

    ## Code block

## C++ & Rust!

## Setup

## Setup

## Setup

```text
## Fenced
```

[a](#plan-status-form)
[b](#über-straße)
[c](#title)
[d](#indented)
[e](#c--rust)
[f](#setup-2)
[g](#code-block)
[h](#setup-3)
[i](#Setup)
[j](#fenced)
"""


def test_anchors_follow_the_github_rule(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "doc.md").write_text(ANCHORS_DOC, encoding="utf-8")
    lines = ANCHORS_DOC.splitlines()
    broken = {
        "[g](#code-block)": "#code-block",
        "[h](#setup-3)": "#setup-3",
        "[i](#Setup)": "#Setup",
        "[j](#fenced)": "#fenced",
    }

    status, _, err = run_verb(["check-links", "doc.md"])

    assert status == 1
    problems = [line.split(":", 1)[1] for line in err.splitlines()]
    assert problems == [f"{lines.index(link) + 1}: {target}: missing anchor" for link, target in broken.items()]
