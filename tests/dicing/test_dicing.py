"""`devpro dice` and `devpro undice`: the trees they write, their links and their shared behaviors."""

import re
from collections.abc import Callable
from pathlib import Path

import pytest

from devpro import log
from devpro.dicing.linkrewrite import Tree
from devpro.dicing.outline import plan_sections
from devpro.dicing.reassemble import check_reassembly
from tests.conftest import cli_status
from tests.logcheck import Logged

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
STDOUT_TAKES_ONE = "stdout takes one document: {tree} holds {count}"
CANNOT_READ = "undice: cannot read {tree}/{target}"
TOO_DEEP = re.compile(r"undice: (?P<file>.+) sits deeper than a document's last heading level")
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


def test_undice_to_stdout_prints_the_source(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb) -> None:
    monkeypatch.chdir(tmp_path)
    _write_notes(tmp_path)
    (tmp_path / "source.md").write_text(RESTORE_SOURCE, encoding="utf-8")
    dice_exit, _, _ = run_verb(["dice", "source.md", "--out", "tree"])
    before = _contents(tmp_path)

    stdout_exit, out, _ = run_verb(["undice", "tree", "-"])

    assert (dice_exit, stdout_exit) == (0, 0)
    assert out == RESTORE_SOURCE
    assert _contents(tmp_path) == before

    directory_exit, _, _ = run_verb(["undice", "tree", "./-"])

    assert directory_exit == 0
    assert (tmp_path / "-" / "tree.md").is_file()


def test_bytes_survive_undice_to_stdout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capfdbinary: pytest.CaptureFixture[bytes]
) -> None:
    monkeypatch.chdir(tmp_path)
    monolith = tmp_path / "doc.md"
    monolith.write_bytes(MONOLITH)
    tree = tmp_path / "tree"
    assert cli_status(["dice", str(monolith), "--out", str(tree)]) == 0
    capfdbinary.readouterr()

    status = cli_status(["undice", str(tree), "-"])

    assert status == 0
    assert capfdbinary.readouterr().out == MONOLITH + b"\n"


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


def _stray_linked_note_after_block(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    _replace(
        tmp_path / "tree" / "entry-point.md",
        "(alpha/two.md)\n",
        "(alpha/two.md)\n- [A](a.md) and a note\n",
    )
    return BELOW_BLOCK.format(file="tree/entry-point.md", line=10)


def _stray_note_inside_block(tmp_path: Path, run_verb: RunVerb) -> str:
    _dice_small_doc(tmp_path, run_verb)
    _replace(tmp_path / "tree" / "alpha" / "index.md", "(one.md)\n", "(one.md)\n- a stray note\n")
    return BELOW_BLOCK.format(file="tree/alpha/index.md", line=8)


def _several_documents(tmp_path: Path, run_verb: RunVerb) -> str:
    _write_notes(tmp_path)
    (tmp_path / "A.md").write_text(OMNIBUS_A, encoding="utf-8")
    (tmp_path / "B.md").write_text(OMNIBUS_B, encoding="utf-8")
    status, _, _ = run_verb(["dice", "A.md", "B.md", "--out", "tree"])
    assert status == 0
    return STDOUT_TAKES_ONE.format(tree="tree", count=2)


@pytest.mark.parametrize(
    ("refused_setup", "destination"),
    [
        pytest.param(_no_head, "out", id="no-head"),
        pytest.param(_out_dir_a_file, "out", id="out-dir-a-file"),
        pytest.param(_out_dir_not_empty, "out", id="out-dir-not-empty"),
        pytest.param(_prose_after_block, "out", id="prose-after-block"),
        pytest.param(_stray_note_after_block, "out", id="stray-note-after-block"),
        pytest.param(_stray_linked_note_after_block, "out", id="stray-linked-note-after-block"),
        pytest.param(_stray_note_inside_block, "out", id="stray-note-inside-block"),
        pytest.param(_several_documents, "-", id="several-documents-to-stdout"),
        pytest.param(_prose_after_block, "-", id="prose-after-block-to-stdout"),
    ],
)
def test_undice_refusals_write_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    refused_setup: Callable[[Path, RunVerb], str],
    destination: str,
) -> None:
    monkeypatch.chdir(tmp_path)
    expected = refused_setup(tmp_path, run_verb)
    before = _contents(tmp_path)

    status, out, err = run_verb(["undice", "tree", destination])

    assert status == 2
    assert out == ""
    assert expected in err.splitlines()
    logged.expect("error", expected)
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


def _place_five_deep(tree: Path) -> Path:
    """Returns the placed file, which the too-deep message names relative to the current directory or absolute."""
    # alpha/ holds level 2, so b/ to e/ hold levels 3 to 6 and a file inside e/ would be level 7.
    _replace(tree / "alpha" / "index.md", "(two.md)\n", "(two.md)\n- [B](b/index.md)\n")
    directory = tree / "alpha"
    for name, child in [("b", "c/index.md"), ("c", "d/index.md"), ("d", "e/index.md"), ("e", "x.md")]:
        directory = directory / name
        directory.mkdir()
        (directory / "index.md").write_text(f"# {name.upper()}\n\nContents:\n\n- [{name}]({child})\n", encoding="utf-8")
    placed = directory / "x.md"
    placed.write_text("# X\n\nText.\n", encoding="utf-8")
    return placed


REASSEMBLE_CANNOT_READ = "reassemble: cannot read {file}"


# Each case's self-check faults, (level, line), given the tree's resolved path: the self-check reads
# the tree from there. SMALL_DOC's head is 4 lines of its own, then `Contents:`, a blank line and one
# line per section (Alpha, One, Two), so a line appended after Two's is line 10.
@pytest.mark.parametrize(
    ("edit", "written", "self_check_faults", "destination"),
    [
        # The restored document plans `alpha/two.md` again, which the rename removed.
        pytest.param(
            _rename_leaf,
            True,
            lambda tree: [("error", REASSEMBLE_CANNOT_READ.format(file=f"{tree}/alpha/two.md"))],
            "out",
            id="renamed-leaf",
        ),
        # Two's text joins One's section: the head, Alpha and One hold 4 lines each, the document 14.
        pytest.param(
            _delete_leaf_heading,
            True,
            lambda tree: [("warning", LEAVES_HOLD.format(leaves=12, monolith=14))],
            "out",
            id="leaf-without-heading",
        ),
        pytest.param(_add_unlinked_file, True, lambda tree: [], "out", id="unlinked-file"),
        pytest.param(_add_unlinked_file, True, lambda tree: [], "-", id="unlinked-file-to-stdout"),
        pytest.param(
            _link_missing_file,
            True,
            lambda tree: [("warning", DEAD_LINK.format(file=f"{tree}/entry-point.md", line=10, target="gone.md"))],
            "out",
            id="link-to-missing-file",
        ),
        pytest.param(_place_five_deep, False, lambda tree: [], "out", id="five-directories-deep"),
        pytest.param(_place_five_deep, False, lambda tree: [], "-", id="five-directories-deep-to-stdout"),
    ],
)
def test_undice_reports_what_it_cannot_reproduce(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    edit: Callable[[Path], str | Path],
    written: bool,
    self_check_faults: Callable[[Path], list[tuple[str, str]]],
    destination: str,
) -> None:
    monkeypatch.chdir(tmp_path)
    _dice_small_doc(tmp_path, run_verb)
    expected = edit(tmp_path / "tree")

    status, out, err = run_verb(["undice", "tree", destination])

    assert status == 1
    if isinstance(expected, Path):
        named = [Path(match["file"]).resolve() for line in err.splitlines() if (match := TOO_DEEP.fullmatch(line))]
        assert named == [expected.resolve()]
        logged.expect("error", next(line for line in err.splitlines() if TOO_DEEP.fullmatch(line)))
    else:
        assert expected in err.splitlines()
        logged.expect("error" if expected.startswith("undice: cannot read ") else "warning", expected)
    for level, line in self_check_faults((tmp_path / "tree").resolve()):
        assert line in err.splitlines()
        logged.expect(level, line)
    if destination == "-":
        assert bool(out) == written
        assert not set(out.splitlines()) & set(err.splitlines())
    else:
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
    logged: Logged,
    headings: list[str],
    prefix: str,
    expected: list[str],
) -> None:
    monkeypatch.chdir(tmp_path)
    text = "# Doc\n\n" + "\n\n".join(f"## {heading}" for heading in headings) + "\n"

    status, err = _dice(run_verb, text)

    assert status == 1
    assert [line for line in err.splitlines() if line.startswith(prefix)] == expected
    for line in expected:
        logged.expect("error", line)
    assert _written(tmp_path / "tree") == set()


def test_duplicate_numbers_warn_and_resolve_to_the_last(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged
) -> None:
    monkeypatch.chdir(tmp_path)

    status, err = _dice(run_verb, "# Doc\n\nSee §1 here.\n\n## 1. A\n\n## 1. B\n\n## 1. C\n")

    assert status == 0
    assert err.splitlines().count("duplicate section number 1") == 1
    logged.expect("warning", "duplicate section number 1")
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
    logged: Logged,
    text: str,
    status: int,
    message: str,
    kept_line: str,
) -> None:
    monkeypatch.chdir(tmp_path)

    exit_status, err = _dice(run_verb, text)

    assert exit_status == status
    assert message in err.splitlines()
    logged.expect("warning", message)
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


def test_only_inline_links_are_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged
) -> None:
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
    for line in err.splitlines():
        logged.expect("warning", line)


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

    status, out, err = run_verb(["dice", "doc.md", "--out", "T"])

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
    assert "refs linked: 4; dangling: 2 distinct: §9(2) §8(1)" in out.splitlines()
    assert not any(line.startswith("refs linked:") for line in err.splitlines())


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


def test_anchors_follow_the_github_rule(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged
) -> None:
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
    for line in err.splitlines():
        logged.expect("warning", line)


ALPHA_DOC = "# 1. Alpha\n\nOpening of Alpha.\n\n## Alpha section\n\nAlpha text.\n"
BETA_DOC = "# Beta\n\nOpening of Beta.\n\n## Beta section\n\nBeta text.\n"

ONE_DOCUMENT = {"entry-point.md", "alpha-section.md"}
TWO_DOCUMENTS = {
    "entry-point.md",
    "A/entry-point.md",
    "A/alpha-section.md",
    "B/entry-point.md",
    "B/beta-section.md",
}
OMNIBUS_HEAD = ["# Omnibus", "Contents:", "- [Alpha](A/entry-point.md)", "- [Beta](B/entry-point.md)"]


@pytest.mark.parametrize(
    ("options", "documents", "files", "head", "head_lines"),
    [
        pytest.param([], ["A.md"], ONE_DOCUMENT, "entry-point.md", None, id="one-document"),
        pytest.param([], ["A.md", "B.md"], TWO_DOCUMENTS, "entry-point.md", OMNIBUS_HEAD, id="two-documents"),
        pytest.param(["--section"], ["A.md"], {"index.md", "alpha-section.md"}, "index.md", None, id="section"),
    ],
)
def test_dice_writes_each_form(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    options: list[str],
    documents: list[str],
    files: set[str],
    head: str,
    head_lines: list[str] | None,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "A.md").write_text(ALPHA_DOC, encoding="utf-8")
    (tmp_path / "B.md").write_text(BETA_DOC, encoding="utf-8")

    status, out, err = run_verb(["dice", *options, *documents, "--out", "tree"])

    assert status == 0
    assert _written(tmp_path / "tree") == files
    reported = {
        Path(match[1]).resolve()
        for line in out.splitlines()
        if (match := re.fullmatch(r"=== (?:volume head|section) (.+)", line))
    }
    assert not any(line.startswith("===") for line in err.splitlines())
    unreported = {"entry-point.md"} if len(documents) > 1 else set()
    assert reported == {(tmp_path / "tree" / name).resolve() for name in files - unreported}
    if head_lines is not None:
        text = (tmp_path / "tree" / head).read_text(encoding="utf-8")
        assert [line for line in text.splitlines() if line.strip()] == head_lines


NOT_A_FILE = "not a file: {path}"
NO_OPENING_HEADING = "volume {name}: no opening level-1 heading"
TWO_DOCUMENTS_OF_ONE_NAME = "volume {name}: two documents of one name"


def _missing_monolith(tmp_path: Path) -> tuple[list[str], str]:
    return ["missing.md"], NOT_A_FILE.format(path="missing.md")


def _out_dir_is_a_file(tmp_path: Path) -> tuple[list[str], str]:
    (tmp_path / "A.md").write_text(ALPHA_DOC, encoding="utf-8")
    (tmp_path / "tree").write_text("a file\n", encoding="utf-8")
    return ["A.md"], NOT_A_DIRECTORY.format(out="tree")


def _out_dir_holds_a_file(tmp_path: Path) -> tuple[list[str], str]:
    (tmp_path / "A.md").write_text(ALPHA_DOC, encoding="utf-8")
    (tmp_path / "tree").mkdir()
    (tmp_path / "tree" / "kept.md").write_text("# Kept\n", encoding="utf-8")
    return ["A.md"], OUT_DIR_NOT_EMPTY.format(out="tree")


def _second_document_has_no_title(tmp_path: Path) -> tuple[list[str], str]:
    (tmp_path / "A.md").write_text(ALPHA_DOC, encoding="utf-8")
    (tmp_path / "B.md").write_text("## Only\n\nText.\n", encoding="utf-8")
    return ["A.md", "B.md"], NO_OPENING_HEADING.format(name="B")


def _two_documents_of_one_name(tmp_path: Path) -> tuple[list[str], str]:
    for directory in ("a", "b"):
        (tmp_path / directory).mkdir()
        (tmp_path / directory / "X.md").write_text(ALPHA_DOC, encoding="utf-8")
    return ["a/X.md", "b/X.md"], TWO_DOCUMENTS_OF_ONE_NAME.format(name="X")


def _missing_monolith_and_out_dir_not_empty(tmp_path: Path) -> tuple[list[str], str]:
    (tmp_path / "tree").mkdir()
    (tmp_path / "tree" / "kept.md").write_text("# Kept\n", encoding="utf-8")
    return ["missing.md"], NOT_A_FILE.format(path="missing.md")


@pytest.mark.parametrize(
    "refused_setup",
    [
        pytest.param(_missing_monolith, id="missing-monolith"),
        pytest.param(_out_dir_is_a_file, id="out-dir-a-file"),
        pytest.param(_out_dir_holds_a_file, id="out-dir-not-empty"),
        pytest.param(_second_document_has_no_title, id="second-document-no-title"),
        pytest.param(_two_documents_of_one_name, id="two-documents-of-one-name"),
        pytest.param(_missing_monolith_and_out_dir_not_empty, id="missing-monolith-first"),
    ],
)
def test_dice_refusals_write_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    refused_setup: Callable[[Path], tuple[list[str], str]],
) -> None:
    monkeypatch.chdir(tmp_path)
    documents, message = refused_setup(tmp_path)
    before = _contents(tmp_path)

    status, _, err = run_verb(["dice", *documents, "--out", "tree"])

    assert status == 2
    assert any(line.endswith(message) for line in err.splitlines())
    logged.expect("error", message)
    assert _contents(tmp_path) == before


REASSEMBLY_DOC = """\
# Doc

Opening.

## One

One text.

## Two

Two text.

### Two a

Two a text.

## Three

Three text.
"""

REASSEMBLE_OK = "reassemble ok: {count} lines"
FIRST_DIFFERENCE = "reassemble: first difference at monolith line {line} ({file})"
LEAVES_HOLD = "reassemble: leaves hold {leaves} lines, monolith {monolith}"
# a line appended past the monolith's end (19 lines) is reported by either SPEC message
APPENDED_LINE_FAULTS = [
    [FIRST_DIFFERENCE.format(line=20, file="tree/three.md"), "  want: ", "  got:  Extra."],
    [LEAVES_HOLD.format(leaves=20, monolith=19)],
]


def _change_the_third_leaf(tree: Path) -> None:
    _replace(tree / "three.md", "Three text.", "Three changed.")


def _append_to_the_last_leaf(tree: Path) -> None:
    _replace(tree / "three.md", "Three text.\n", "Three text.\nExtra.\n")


def _append_below_an_index_block(tree: Path) -> None:
    index = tree / "two" / "index.md"
    index.write_text(index.read_text(encoding="utf-8") + "Added below the block.\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("edit_tree", "passes", "expected_out", "expected_err"),
    [
        pytest.param(lambda tree: None, True, [REASSEMBLE_OK.format(count=19)], [], id="as-written"),
        pytest.param(
            _change_the_third_leaf,
            False,
            [],
            [
                FIRST_DIFFERENCE.format(line=19, file="tree/three.md"),
                "  want: Three text.",
                "  got:  Three changed.",
            ],
            id="changed-line-in-third-leaf",
        ),
        pytest.param(
            _append_to_the_last_leaf,
            False,
            [],
            None,
            id="line-appended-to-last-leaf",
        ),
        pytest.param(
            _append_below_an_index_block,
            True,
            [REASSEMBLE_OK.format(count=19)],
            [],
            id="line-appended-below-contents-block",
        ),
    ],
)
def test_reassembly_reports_the_first_difference(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    logged: Logged,
    run_verb: RunVerb,
    edit_tree: Callable[[Path], None],
    passes: bool,
    expected_out: list[str],
    expected_err: list[str] | None,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "doc.md").write_text(REASSEMBLY_DOC, encoding="utf-8")
    status, _, _ = run_verb(["dice", "doc.md", "--out", "tree"])
    assert status == 0
    capsys.readouterr()
    lines = REASSEMBLY_DOC.splitlines()
    sections, _ = plan_sections(lines)
    tree = Tree(out="tree", outabs=str((tmp_path / "tree").resolve()), root=str(tmp_path.resolve()))
    edit_tree(tmp_path / "tree")
    log.configure()

    result = check_reassembly(sections, lines, tree)

    out, err = capsys.readouterr()
    assert result is passes
    assert out.splitlines() == expected_out
    if expected_err is None:
        assert err.splitlines() in APPENDED_LINE_FAULTS
    else:
        assert err.splitlines() == expected_err
    for line in err.splitlines():
        logged.expect("warning", line)


DEAD_LINK = "dead link: {file}:{line} -> {target}"
LINKS_CHECKED = "links checked: {checked}, dead: {dead}"

DEAD_LINKS_DOC = """\
# Doc

Opening.

## Section

[gone](gone.md)
[assets](assets)
[here](here.md)
[nowhere](#nowhere)
[abs](/abs.md)
[web](https://x)
"""


def test_dice_reports_dead_links(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb, logged: Logged
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "doc.md").write_text(DEAD_LINKS_DOC, encoding="utf-8")
    (tmp_path / "assets").mkdir()
    (tmp_path / "here.md").write_text("# Here\n", encoding="utf-8")

    status, out, err = run_verb(["dice", "doc.md", "--out", "tree"])

    # section.md opens "# Section", a blank line, then the links from line 3; its directory is
    # one level below the run directory, so each relative target gains `../`
    assert status == 1
    dead = [line for line in err.splitlines() if line.startswith("dead link:")]
    assert dead == [
        DEAD_LINK.format(file="tree/section.md", line=3, target="../gone.md"),
        DEAD_LINK.format(file="tree/section.md", line=4, target="../assets"),
    ]
    for line in dead:
        logged.expect("warning", line)
    assert LINKS_CHECKED.format(checked=4, dead=2) in out.splitlines()
    assert _written(tmp_path / "tree") == {"entry-point.md", "section.md"}
