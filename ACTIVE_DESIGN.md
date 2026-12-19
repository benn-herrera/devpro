# Tests for the dicing and check verbs

The dicing verbs (`dice`, `undice`, `check-links`, `check-tree`) and the check verbs
(`check-design`, `check-plan`, `check-roadmap`, `edit-plan-ticket`) get a test suite that holds
what SPEC's Dicing and Checks volume states as invariants, so a maintainer or agent changing those
verbs learns from `just test` when a stated outcome breaks. The tests run the verbs in-process through `devpro.cli.main`,
take their expected answers from SPEC, and keep `just test` fast. Two places where the code breaks
a SPEC statement are fixed, and the check-plan SPEC gains the wording of a breach it already states.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [check-plan](PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md)

**As it stands:**

```markdown
| burndown without review | `post-plan burndown has no post-plan review package` |
```

**Becomes:**

```markdown
| burndown without review | `post-plan burndown has no post-plan review package` |
| package without a heading | `no heading opens with the package ID` |
```

### [Shared behaviors: paths in messages](PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md)

**As it stands:**

```markdown
written is terminated by `\n`, so a file whose last line was unterminated gains a final newline.
```

**Becomes:**

```markdown
written is terminated by `\n`, so a file whose last line was unterminated gains a final newline.

**Paths in messages.** A path a verb's message prints to name a file — one the verb reads, writes
or checks, or one a link of its input reaches — opens that file from the verb's current directory:
it is relative to that directory, or absolute. A link target a message quotes, as the link check's
`-> <target>` does, is written as the link writes it. A placeholder's name, such as `<file>`,
states no form of its own; a section that states a path's form in words, as
[moves between Roadmap and Design](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md)
states its paths from the project root, holds for its own messages.
```

### [undice: the too-deep message](PROJECT_DOCS/SPEC/dicing-and-checks/undice.md)

**As it stands:**

```markdown
`undice: <document path> sits deeper than a document's last heading level`
```

**Becomes:**

```markdown
`undice: <file> sits deeper than a document's last heading level`
```

### [File names and layout: the collision path](PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/file-names-and-layout.md)

**As it stands:**

```markdown
`path collision: <path> (lines <A> and <B>)`: two sections would write the same path.
```

**Becomes:**

```markdown
`path collision: <path> (lines <A> and <B>)`: two sections would write the same path, `<path>`
given within its document's volume, since no file is written.
```

## Code delta

### [Shared behaviors](PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md)

**CODE:** none

**TEST:**

Setup common to every entry of this delta:

- **The surface.** Every test runs a verb through `devpro.cli.main([...])` under
  `pytest.raises(SystemExit)`, reading the exit status from the exception and the streams from
  `capsys`, as `tests/dicing/test_check_design_parts.py` does. One helper in
  `tests/dicing/conftest.py` returns `(exit, stdout, stderr)` for an argv; the existing test keeps
  its own helper. Every test this design names lives in a module under `tests/dicing/`, so that
  helper reaches them all. Tests run the verbs in-process: a test that needs a second contender uses a
  thread in the test process, not a subprocess.
- **The current directory.** The verbs read `os.getcwd()`; each test sets it with
  `monkeypatch.chdir`, to `tmp_path` unless its entry names another directory.
- **The project root.** `just test` puts `tmp_path` under `.devpro-temp/tmp/` inside this
  repository, so a verb that finds the project root by walking up from the current directory finds
  this repository and reads, or for `edit-plan-ticket` writes, its real `ACTIVE_*` files. Every test
  that runs a verb without a document argument, and every `edit-plan-ticket` test, first creates an
  empty `.git` directory in `tmp_path`.
- **Messages.** A message SPEC states as contract — every message of `dice`, `undice`,
  `check-links`, `check-tree`, `edit-plan-ticket` and *Reassembly*, every summary line, the
  `found ...` rendering, the `interference:` line, and a check verb's messages outside its
  `<problem>` table — a test asserts as SPEC words it, with the values it carries, as a line of the
  stream SPEC names. A check verb's `<problem>` phrase, which SPEC calls current wording, is
  asserted only where it is the sole signal separating two breaches at the same line with the same
  found text, the cases each entry names; every other breach is asserted by the breach count and
  each breach's file, line and found text. A usage error is asserted as exit 2 and a stderr line
  ending with SPEC's message: the verbs print a usage line, then `devpro <verb>: error: <message>`
  (`devpro/dicing/cli.py:46`, `devpro/doccheck/cli.py:103,111,119`,
  `devpro/doccheck/ticketedit.py:110-114`). Each verb's asserted phrases are held once in its test
  module as constants copied from SPEC, never from the code's output. Where SPEC gives no wording,
  a test asserts the values only: the file, the line number, the count.
- **Expected values.** Every expected file name, line and count is worked out by hand from the
  SPEC statement the test cites, and a test that fails is resolved against that statement. Writing
  the verb's output into an expected value is not a resolution.

Tests:

- **`test_bytes_survive_dice_and_undice`** — new; integration. Shows *Text*: lines split on `\n`
  only; a line's `\r` and its bytes that are not valid UTF-8 are preserved from input to output; a
  last line without a newline gains one. Oracle: that statement. Setup: a monolith written as bytes
  holding a body line of a section (not its heading) ending in `\r`, a line holding the byte `0xff`, and no final newline; it is
  diced, and the tree undiced into a second directory. Asserts both verbs exit 0, the section file's
  bytes hold the `\r` line and the `0xff` byte unchanged, and the undiced document's bytes equal the
  monolith's with one `\n` appended. Fails on: reading with universal newlines, which drops the
  `\r`; strict UTF-8 decoding, which fails the verb; `errors="replace"`, which writes U+FFFD; and
  writing the last line unterminated.
- **`test_abbreviated_options_are_usage_errors`** — new; integration; parametrized over `dice`
  given `--sec` for `--section`, `undice` given `--split 3` for `--split-level`, `check-design`
  given `--deltas` for `--deltas-applied`, and `edit-plan-ticket` given `--set=landed` for
  `--set-state`. Shows: an unknown option is a usage error. Oracle: that statement; an
  abbreviation names no option SPEC states. Setup: real files each verb would otherwise accept, the
  `.git` directory for `edit-plan-ticket`. Asserts exit 2 and that nothing was written: no output
  directory, the plan's bytes unchanged. Fails on: argparse's default abbreviation matching, which
  accepts `--sec` as `--section`.

The streams and the current-directory rule are asserted inside the tests of the entries that
state their verbs' messages and links, the second in *Link targets*' first test.

### [Split level](PROJECT_DOCS/SPEC/dicing-and-checks/split-level.md)

**CODE:** none

**TEST:**

- **`test_split_level_sets_the_deepest_split`** — new; integration; parametrized over `2`, `3`,
  `4`, the option omitted, and the refused values `1`, `5` and `04`. Shows: `--split-level` takes
  `2`, `3` or `4`, default `4`, and sets the deepest level that splits; any other value is a usage
  error. Oracle: this leaf and *Which headings split*'s level table. Setup: a monolith holding a
  title and one chain `## A`, `### B`, `#### C`, `##### D`. Asserts the set of files written: at 2,
  `entry-point.md` and `a.md`; at 3, `a/index.md` and `a/b.md` besides the entry point; at 4 and
  omitted, `a/index.md`, `a/b/index.md` and `a/b/c.md`; never a file for `D`. A refused value exits
  2 with no output directory. Fails on: an off-by-one deepest level; a default of 3; parsing the
  value as an integer, which accepts `04`.

### [Which headings split](PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/which-headings-split.md)

**CODE:** none

**TEST:**

- **`test_only_headings_outside_fences_split`** — new; integration. Shows: a heading is `#` runs
  at column 0 and a space, outside fenced code; a fence opens at three or more backticks or tildes,
  indented by spaces or not, a backtick fence's info string holding no backtick, and closes at a
  line of the same character, at least as many, followed only by spaces; an unclosed fence runs to
  the end; a split heading's parent is the nearest preceding split heading of a lower level, levels
  skipped. Oracle: this leaf. Setup: one monolith holding, each between split headings, a
  `## Fake` line inside a backtick fence, inside a `~~~~` fence closed by `~~~~~`, inside a
  ```` ```` ```` fence that a ```` ``` ```` line does not close, inside a fence whose would-be closer
  carries text after it, and inside a fence opened by a line indented two spaces; a line
  ```` ```js`x ```` that opens no fence, with a `## Real` heading after it; a ` ## Indented` line;
  `## Top` followed by `#### Skipped` with no level 3 between; and, last, an unclosed fence holding
  `## Swallowed`. The ```` ```` ```` fence and the fence whose would-be closer carries text are each
  then closed by a valid closer before the next split heading. Asserts the set of files written: one per real split heading, `top/index.md` and
  `top/skipped.md` among them, and none for a `Fake`, `Indented` or `Swallowed` heading. Fails on: a
  fence tracker that closes on any fence line, ignores tildes or indentation, opens at an info
  string holding a backtick, or ends an unclosed fence at the next heading; reading an indented
  `##` line as a heading; making a skipped level's heading a root child.

The extra level-1 heading's report is shown in *File content*'s second test, and the run of seven
or more `#` in its first.

### [File names and layout](PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/file-names-and-layout.md)

**CODE:** none

**TEST:**

- **`test_section_paths_follow_their_names`** — new; integration. Shows: the number, title, slug
  and name rules and the path table. Oracle: this leaf. Setup: a monolith with the headings
  `## 1. Intro`, `## 2 Setup & Run`, below it `### 2.1. Über Straße` and
  `### [Plan Status Form](https://example.org)`, then ``## A`b`c``, `## 2.5 Setup` and
  `## 4. !!!`. Asserts the files are exactly `entry-point.md`, `1-intro.md`,
  `2-setup-run/index.md`, `2-setup-run/2.1-ber-stra-e.md`, `2-setup-run/plan-status-form.md`,
  `abc.md`, `2.5-setup.md` and `4.md`. Fails on: transliterating non-ASCII letters; reading
  backticks as separators, which writes `a-b-c.md`; slugging the number, which writes
  `2-5-setup.md`; requiring a `.` after a number; naming a file from the heading's link markup;
  naming a numbered heading with an empty slug as an error.
- **`test_planning_errors_write_nothing`** — new; integration; parametrized. Shows: an unnumbered
  heading with an empty slug reports `empty slug for heading at line <N>` for the first such heading
  only; two sections of one path report `path collision: <path> (lines <A> and <B>)`, every
  collision against the previous holder; both exit 1 with no file written in the tree. Oracle: this
  leaf's *Errors*. Cases: two `## !!!` headings, the first's line reported and the second's not;
  `## A b`, `## A-B` and `## a  b`, reported as `a-b.md` at the first and second lines, then the
  second and third. Asserts exit 1, those stderr lines and no `.md` file under the output directory.
  Fails on: writing sections before planning finishes; reporting every empty slug; reporting each
  collision against the first holder; overwriting the colliding file.
- **`test_duplicate_numbers_warn_and_resolve_to_the_last`** — new; integration. Shows: headings
  sharing a number report `duplicate section number <number>` once per document, dicing continues,
  and a reference to the number resolves to the last heading carrying it. Oracle: this leaf's
  *Duplicate numbers*. Setup: `## 1. A`, `## 1. B` and a third `## 1. C`, and prose `§1` in the
  head's text. Asserts exit 0, exactly one such stderr line, and the head's line linking `1-c.md`.
  Fails on: one warning per repeat; resolving to the first heading; refusing the document.

### [File content](PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/file-content.md)

**CODE:** none

**TEST:**

- **`test_files_hold_their_sections_rebased_with_contents`** — new; integration; parametrized over
  a monolith with sections and one without any. Shows: each file holds exactly its section's lines
  with the ladder rebased, its top at level 1 and every other heading shifted by the top's level
  minus 1; a run of seven or more `#` written at the level its distance below the top gives it;
  fenced lines untouched; the head holds the title and opening text as the source has them; the
  head and each index end with a Contents block appended with no separator, the head's lines
  indented two spaces per depth, an index's unindented, link text `§<n> <title>` taking the nearest
  numbered ancestor's number and the title alone where none is numbered; a block with nothing to
  list is `Contents:` and a blank line. Oracle: this leaf; the expected lines of `entry-point.md`,
  one `index.md` and two leaves are written out by hand from it. Setup: a title and opening
  paragraph; `## 1. A` holding `### 1.1 B`, which holds `##### E` and a fenced `## not split` line;
  `### C` under `## 1. A`; `## D` unnumbered holding `####### Seven`. Fails on: rebasing only the
  top heading; rebasing fenced lines; a blank line before `Contents:`; the head listing children
  only; link text from the section's own number alone, so `C` lacks `§1`; indenting an index's
  lines; writing the head's title at another level.
- **`test_a_ladder_without_a_rebased_form_keeps_source_levels`** — new; integration; parametrized.
  Shows: a heading the shift would carry below level 6 reports
  `heading too deep to rebase at line <N>: written at its monolith level`, the section written at
  its source levels, exit 1; a kept level-1 heading inside a section (planning reports
  `extra level-1 heading at line <N> kept as text`, *Which headings split*) leaves the section at
  its source levels with nothing failing. Oracle: this leaf's second paragraph and *Which headings
  split*'s level table. Cases: `## A` holding an eight-`#` heading, exit 1 and that heading's
  source line reported; `## A` holding `# Extra`, exit 0, the extra heading's line reported, and
  `# Extra` in `a.md` as text. Both assert `a.md` opens `## A`. Fails on: clamping the deep
  heading to level 6; failing without writing; splitting at or dropping the extra level-1 heading;
  rebasing the section so `# Extra` moves.

### [Link rewriting](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/index.md)

**CODE:** none

**TEST:**

- **`test_code_is_never_rewritten`** — new; integration. Shows: rewriting skips fenced code and
  code spans; a code span closes at the next backtick run of the same length; an unmatched run is
  literal text. Oracle: this leaf. Setup: a section holding, with the target file present at the
  current directory, a link inside a code span, a link inside a double-backtick span standing after
  a single backtick the span holds (``` `` x ` [t](f.md) `` ```), a link and a `§1` inside a fenced
  block, and a line opening with an unmatched
  backtick followed by a link. Asserts the first three lines are written as the source has them and
  the last line's link is rebased. Fails on: a whole-line pattern rewrite; closing a span at a run
  of another length; treating an unmatched backtick as opening a span to the line's end.

### [What is a link](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/what-is-a-link.md)

**CODE:** none

**TEST:**

- **`test_only_inline_links_are_links`** — new; integration through `check-links`. Shows: a link
  is `[text](target)`, the target running to the first `)`, images included; no title,
  angle-bracket or escape syntax is read; reference-style links and autolinks are not links.
  Oracle: this leaf. Setup: one file with `![img](missing.png)`, `[a](present.md "t")` beside a real
  `present.md`, `[r][ref]` with `[ref]: absent.md`, `<absent.md>`, and `[x]y](absent.md)`.
  Asserts exit 1 and broken links exactly `missing.png` and `present.md "t"`, each `missing file`.
  Fails on: a CommonMark parser, which reads the title and resolves the reference link; skipping
  images.

### [Section references](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md)

**CODE:** none

**TEST:**

- **`test_section_references_link_their_sections`** — new; integration. Shows: steps 1 to 3 and
  the `refs linked` summary. Oracle: this leaf; the expected lines and counts worked out by hand.
  Setup: sections `## 1. A` holding `### 1.1 B`, and `## 2. C` with children ``### Use `beta` ``,
  ``### Also `beta` `` and `### Other`; inside `1.1`'s file: `§1`, `§1.1.` ending a sentence, ``§2 `beta` ``,
  ``§2 `gamma` ``, `SPEC §3`, `ARCHITECTURE.md §3`, `§9` twice and then `§8` once, `` `§1` `` and
  `[§1 text](https://example.org)`. Asserts those lines: `§1` links `index.md`, section 1's index
  beside the referencing file, not `1-a/index.md`; `§1.1` links its own file and the `.` stays
  text; ``§2 `beta` `` links `../2-c/use-beta.md` over the name, the first matching child and not
  `also-beta.md`; ``§2 `gamma` `` links `§2` alone; the other-document, code-span and
  link-text references unchanged; and the stderr line `refs linked: <R>; dangling: 2 distinct:
  §9(2) §8(1)`, `<R>` the hand count. Fails on: taking the trailing `.` into the number; a path
  relative to the root; linking inside code spans or link text; counting other-document references
  as dangling; listing dangling numbers sorted instead of by first occurrence; taking the last
  matching child.

### [Link targets](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/link-targets.md)

**CODE:** `dice` treats a relative link as naming a second document of the run when the path it
names, resolved against the current directory, is the file of a document named on the command
line, and only then; the comparison is between resolved paths, not base names. Today
`devpro/dicing/dicedoc.py:197` keys the run's documents by base name and
`devpro/dicing/linkrewrite.py:207` looks the link's path text up in that map, so a link spelled
`docs/B.md` to a document given as `docs/B.md` is rebased to the source file instead of linking
B's head, and a link `B.md` to a file of that name in the current directory that is not the run's
document is wrongly retargeted to B's head.

`Tree.documents` has two readers, and the change keeps both: `_rebase`, on `dice`'s write side
and in the reassembly check `dice` and `undice` both run; and `_document_linked`
(`devpro/dicing/linkrewrite.py:131-145`), on `undice`'s restoring side, which returns the matched
key as the restored link text. `Tree.documents` becomes a map from each document's resolved path —
its path joined to `Tree.root` and made absolute with symbolic links resolved — to its head's tree
path; `_rebase` resolves a link's path part the same way and looks the result up. `dice` builds the
map from each command-line path. `undice` (`devpro/dicing/dicedoc.py:425`) builds it from each
volume's written document, `<out-dir>/<volume.source>` resolved, which is what the self-check's
`_rebase` reaches, since its `Tree.root` is the resolved `<out-dir>` and the written documents'
links are relative to it. `_document_linked` returns the matched key made relative to
`Tree.root`, which is `<out-dir>` on the restoring side, so the restored link text stays the
document's name, `<volume.source>`, as today and as *undice*'s restore rule states it.

**TEST:**

- **`test_links_are_retargeted_from_each_file`** — new; integration. Shows: step 1, a link to a
  heading becomes its file relative to the linking file, plus the anchor within that file unless
  the heading opens a non-head file, repeats counted over that file's headings, a head's own
  headings keeping theirs; step 2, unchanged targets; step 3, any other relative path rebased to
  reach the same file, fragment kept, relative to the current directory and not the document's
  directory (*Shared behaviors*). Oracle: this leaf, *Anchors*, *Shared behaviors*. Setup: the
  current directory holds `notes/x.md`; the monolith sits at `docs/S.md`, titled `# Title of S`,
  with `## 1. A`, which holds
  `##### Setup`, and `## 2. B`, which holds `##### Setup`; links from `2-b.md`'s source lines to
  `#setup-1`, `#2-b`, `#title-of-s`, `#missing`, `()`, `/abs.md`, `https://x`, `mailto:a@b`, and
  `notes/x.md#frag`. Asserts exit 0 and those lines: `2-b.md#setup`, `2-b.md`, `entry-point.md`
  with the title's anchor, the next five as written, `../notes/x.md#frag` from a file at the tree's
  root under an output directory at the current directory. Fails on: resolving relative paths
  against the document's directory, which the link check then also reports dead; counting anchor
  repeats over the whole document in the file; adding a fragment to a section's own heading;
  rewriting a scheme or root-absolute target.
- **`test_a_link_to_a_second_document_targets_its_head`** — new; integration; parametrized. Shows
  step 3's second-document rule: a relative path naming a second document given to the same run
  becomes the tree path of that document's head, fragment dropped; any other path is rebased.
  Oracle: this leaf and *Shared behaviors*' current directory. Setup: the current directory holds
  `docs/A.md`, `docs/B.md` and an unrelated `B.md`; the run is `dice docs/A.md docs/B.md --out T`.
  Cases, each a link in a section of `A`: `docs/B.md`, linking `../B/entry-point.md` from
  `T/A/<section>.md`; `docs/B.md#part`, the same with no fragment; `B.md`, rebased to the current
  directory's `B.md` and not to the volume; `./docs/B.md`, spelled otherwise than the command
  line's `docs/B.md` but naming the same file, linking `../B/entry-point.md`. Fails on: matching
  documents by base name, the current code, which fails all four cases; comparing path text
  rather than resolved paths, which fails the fourth; keeping the fragment.

The first test shows both halves of *Anchors*' repeat rule: `#setup-1` names B's `##### Setup` by
the repeat count over the whole source document, and is written `2-b.md#setup` by the count over
that file's headings.

### [Anchors](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/anchors.md)

**CODE:** none

**TEST:**

- **`test_anchors_follow_the_github_rule`** — new; integration through `check-links`. Shows: an
  anchor is the heading's plain text with its closing `#` run removed, lowercased, every character
  but a letter, digit, space, `-` or `_` deleted, non-ASCII letters kept, spaces made `-`; up to
  three leading spaces; the Nth repeat in a file takes `-<N-1>`; fenced lines hold no heading.
  Oracle: this leaf. Setup: one file with `### [Plan Status Form](https://example.org)`, `## Über Straße`,
  `## Title ##`, `   ## Indented`, `    ## Code block`, `## C++ & Rust!`, `## Setup` three times
  and a fenced `## Fenced`; links to `#plan-status-form`, `#über-straße`, `#title`, `#indented`,
  `#c--rust`, `#setup-2`, and to `#code-block`, `#setup-3`, `#Setup` and `#fenced`. Asserts the
  first six resolve and the last four are each `missing anchor`. Fails on: ASCII-only letters;
  repeats suffixed from `-2`; keeping the closing hashes; reading four-space or fenced lines as
  headings; case-insensitive matching.

### [dice](PROJECT_DOCS/SPEC/dicing-and-checks/dice.md)

**CODE:** `dice`'s `=== volume head <path>` and `=== section <path>` lines print each file as it
was written, `<out-dir>/<tree path>` with `<out-dir>` as given (`devpro/dicing/split.py`, the
`print` after `write_lines`), so the path opens the file from the current directory (*Shared
behaviors*, *Paths in messages*). Today they print the tree path alone.

**TEST:**

- **`test_dice_writes_each_form`** — new; integration; parametrized over one document, two
  documents, and one document with `--section`. Shows *The form written* and *The omnibus's
  head*: one document's head at `<out>/entry-point.md`; several documents each a directory named
  for its base name holding its `entry-point.md`, the root's head a `# Omnibus` title and a
  Contents block whose lines link each volume's `entry-point.md`, text its title without its
  number, and no other text; `--section` heads the tree at `<out>/index.md` with no omnibus.
  Oracle: this leaf and *The model*. Setup: `A.md` titled `# 1. Alpha` and `B.md` titled `# Beta`,
  each with one section. Asserts exit 0, each case's file set, and the omnibus head's link lines
  and texts `Alpha` and `Beta`, its only other non-blank lines `# Omnibus` and `Contents:`; and
  that the set of paths on stderr's `=== ` lines, each resolved from the test's current
  directory, is the set of files written, less the omnibus head `<out>/entry-point.md` in the
  two-documents case, which `dice` writes without a `=== ` line. Fails on: carrying a volume's opening text into the
  omnibus; a link text with the number; writing `entry-point.md` under `--section`; printing a
  `=== ` line's tree path without its `<out-dir>`, the current code.
- **`test_dice_refusals_write_nothing`** — new; integration; parametrized. Shows the table's
  refusals, each exit 2 with `<out-dir>` untouched, and their order. Oracle: the table and *A
  refusal writes nothing*. Cases: a missing monolith (`not a file: <path>`); `<out-dir>` a file
  (`not a directory`); `<out-dir>` holding a file (`out-dir not empty`, the file's bytes
  unchanged); two documents, the second with no level-1 heading but a level-2 heading
  (`volume <name>: no opening level-1 heading`, naming the second); two
  documents `a/X.md` and `b/X.md` (`volume X: two documents of one name`); a missing monolith and
  a non-empty `<out-dir>` together, reporting `not a file`. Asserts exit 2, the message on stderr,
  and `<out-dir>` absent or holding only what it held. Fails on: writing the omnibus head or a
  volume before a later refusal, which the second-document case catches by the first volume's
  absence; checking `<out-dir>` before the monoliths; titling a document from its first heading
  of any level, which titles the second document from its level-2 heading.

The heading-too-deep and planning rows are shown under *File content* and *File names and
layout*; the link-check failure under *Link check*.

`tests/dicing/test_dicing.py`'s placeholder is deleted: the module holds this design's `dice`,
`undice`, tree-content and link-rewriting tests, so the category directory keeps real tests.

### [undice](PROJECT_DOCS/SPEC/dicing-and-checks/undice.md)

**CODE:** `undice` refuses a head file carrying, below its Contents block, a line that is not a
Contents line (`- [<link text>](<path>)`, indented by spaces, per *The head files*), a list item
among them. Today `devpro/dicing/heads.py:44-50` (`block_end`) ends the block at the last line
opening `- `, so a head ending `- a stray note` passes the refusal and the stray line is then
dropped with the block, losing text the refusal exists to keep.

*The head files* states that a Contents block opens at its `Contents:` line and that its lines are
each a Contents line, so a line that is not one is not the block's: the block ends at the first
non-blank line after `Contents:` that is not a Contents line, and that line is the first line below
it. A non-Contents `- ` line between two Contents lines is therefore refused, reported at its own
line. Blank lines neither end the block nor are reported, as today. A Contents line is, after
leading spaces, `- ` and one link (*What is a link*) ending the line. `block_end` is the one place
this is decided. `heads_of` is unchanged; through `block_end` it, and so check-tree's volume
classification and undice's volume list (`devpro/dicing/dicedoc.py:258-273`), reads only lines before the block's end.

`undice`'s too-deep message prints the part's file as `undice: cannot read` prints a tree file,
`<tree-dir>/<tree path>` with `<tree-dir>` as given (`devpro/dicing/dicedoc.py:301`); `_document`
gives `_restored` what the message needs. Today it prints the part's path within its document,
which names no file from the current directory.

**TEST:**

- **`test_round_trip_reproduces_the_tree`** — new; integration; parametrized over a one-document
  tree at split level 4, the same at split level 2, a two-document omnibus with links between its
  documents, and a `--section` tree. Shows *Round trip*: move the tree aside, `undice` it, `dice`
  the documents from the output directory as the current directory into the tree's place, every
  file equal byte for byte. Oracle: that statement. Setup: a monolith holding section references,
  links to headings, to a file outside the tree and between documents, fenced code, unnumbered and
  numbered sections and a level-5 heading; diced from the test's current directory. Asserts all
  three runs exit 0 and the two trees hold the same paths with the same bytes. Fails on: an undice
  that leaves rebased ladders at level 1, restores a link against the tree's directory, or drops a
  file; a dice that is not deterministic.
- **`test_undice_restores_the_source`** — new; integration. Shows *Content*: a volume's head and
  then each Contents-reached file, ladders restored to the shallowest level the place permits,
  section links back to `§<number>` text, heading links back to `#<anchor>`, other links rebased
  to `<out-dir>`. Oracle: those rules applied by hand; for a source already in that form, they give
  the source back, but for the one link to a file outside the tree, which is rebased from the
  current directory to `<out-dir>`. Setup: a source with no skipped levels, `§` references, links
  to headings and one link to `notes/x.md`; diced from the current directory, undiced into `O/`.
  Asserts exit 0 and `O/<tree>.md` equal to the source with that link written `../notes/x.md`.
  Fails on: leaving `[§1](…)` links, which the round trip alone does not catch; restoring heading
  links as file paths; rebasing against the tree.
- **`test_undice_refusals_write_nothing`** — new; integration; parametrized. Shows the table's
  refusals, each exit 2 with nothing written. Cases: a directory with no head (`not a tree`);
  `<out-dir>` a file; `<out-dir>` not empty; a head with prose after its Contents block, a head
  with a `- a stray note` line after its last Contents line, a head with a
  `- [A](a.md) and a note` line after its last Contents line, and an index with a
  `- a stray note` line between two Contents lines, each reported as
  `<file>: text below the Contents block at line <N>: …` with the stray line's number. Asserts
  exit 2, the stderr line, and `<out-dir>` absent or unchanged. Fails on: writing documents before
  the head check; reading any `- ` line as a Contents line, which fails both stray note cases;
  ending the block at its last Contents line, which passes the first stray note case and fails
  the second; reading any line opening `- [` as a Contents line, which passes both stray note
  cases and fails the linked one.
- **`test_undice_reports_what_it_cannot_reproduce`** — new; integration; parametrized. Shows the
  self-check table, the unreadable-link failure and the too-deep place; the documents are kept
  except for a volume with a part it cannot place. Oracle: *Content*, *Self-check* and *Shared
  behaviors*' *Paths in messages*. Setup: a tree `dice` wrote, then one edit per case: a leaf
  renamed with its Contents link changed to the new name (`would be re-diced as <tree>/<path>`); a
  leaf whose heading line is deleted (`opens no section`); an extra unlinked `.md`
  (`not reproduced: <file>`); a Contents link to a missing file
  (`undice: cannot read <tree>/<target>`); a rebased file placed five directories deep and linked
  from each index above it (`undice: <file> sits deeper than a document's last heading level`).
  Asserts exit 1, the message naming the file, and the document written in the first four cases
  and not in the last. In the last case, the `<file>` read from the message names the placed file
  from the test's current directory, whether written relative or absolute. Fails on: dropping a
  stray file silently; refusing to write the document on a self-check failure; writing a heading
  of seven `#`; printing the placed file's path within its document, the current code, which names
  no file from the current directory.

### [Reassembly](PROJECT_DOCS/SPEC/dicing-and-checks/reassembly.md)

**CODE:** none

**TEST:**

- **`test_reassembly_reports_the_first_difference`** — new; unit, over
  `devpro.dicing.reassemble.check_reassembly`: the comparison is tricky logic, and only a
  defective dicer reaches its failure branches through the verbs, so no verb test can fail on a
  check that always passes. Shows: success prints `reassemble ok: <N> lines` to the output stream;
  a changed line prints `reassemble: first difference at monolith line <N> (<file>)` with its
  `want` and `got` lines; an extra line in the last leaf fails the check, reported by either
  SPEC message that describes it, `<M>` the monolith's line count: a first difference at monolith
  line `<M>+1` naming the last leaf, or `reassemble: leaves hold <M>+1 lines, monolith <M>`; lines after a head's Contents block are not checked. Oracle: this leaf. Setup: a
  monolith diced by `dice`, its sections planned by `devpro.dicing.outline.plan_sections`, the
  check given a `devpro.dicing.linkrewrite.Tree` over the tree and `io.StringIO` streams; cases:
  as written; one line changed in the third leaf in document order, a file after the first, the
  message naming that leaf; a line appended to the last leaf; a line appended after an index's
  Contents block. Asserts the pass or the message with the hand-worked line numbers and file; for the appended
  line, `False`, nothing on the output stream, and on the error stream either of its two hand-worked
  messages. Fails on: a
  compare that stops at the first file, counts Contents lines, or ignores a leaf's extra line.

### [Link check](PROJECT_DOCS/SPEC/dicing-and-checks/link-check.md)

**CODE:** none

**TEST:**

- **`test_dice_reports_dead_links`** — new; integration. Shows: every link in every assigned file,
  without its fragment, must name a readable file relative to that file's directory; bare
  `#frag`, root-absolute and scheme targets are skipped; a directory is dead; each dead link prints
  `dead link: <file>:<line> -> <target>` to stderr and the summary `links checked: <N>, dead: <D>`
  goes to stdout; the verb exits 1 with its files kept. Oracle: this leaf and *dice*'s last
  paragraph. Setup: a monolith with one section linking a missing `gone.md`, the directory
  `assets/`, a present `here.md`, `#nowhere`, `/abs.md` and `https://x`. Asserts exit 1, exactly
  the two dead-link lines, the summary with `<N>` the hand count including the head's Contents
  link and `<D>` 2, and the tree on disk. Fails on: counting a directory as live; probing relative
  to the current directory; checking skipped targets; deleting the tree on failure.

### [check-links](PROJECT_DOCS/SPEC/dicing-and-checks/check-links.md)

**CODE:** none

**TEST:**

- **`test_check_links_reports_each_broken_link`** — new; integration. Shows: every link outside
  fenced code and code spans is checked but empty, root-absolute and scheme targets; the path part,
  or the linking file where empty, must exist, else `missing file`; a fragment must name a heading
  of a markdown file, else `missing anchor`; each problem prints `<file>:<line>: <target>:
  <problem>`, the summary `links checked: <N>, broken: <B>` to stdout, exit 1; a file reached twice
  is checked once. Oracle: this leaf. Setup: `docs/b.md` holding `## Real` and no link;
  `docs/a.md` holding `## Own` and linking `b.md`, `b.md#real`, `b.md#nope`,
  `c.md`, `#own`, `#nope`, `sub/` (a directory), `img.png#x` beside a real `img.png`, `()`,
  `/abs.md`, `https://x`, one link in a fence and one in a code span; the roots `docs` and
  `docs/a.md`. Asserts the four problem lines, `links checked: 8, broken: 4`, exit 1. Fails on:
  skipping bare `#frag`; reporting an existing directory; checking a file once per root; checking
  fenced links.
- **`test_link_and_tree_checks_refuse_bad_roots`** — new; integration; parametrized over
  `check-links` and `check-tree`. Shows: a missing root exits 2 naming it (`no such root`, or for
  `check-tree` a root that is no directory, `no such directory`); a `.md` under a root that cannot
  be read as a file prints `cannot read: <path>` and exits 2 before any link is checked. Oracle:
  this leaf and *check-tree*'s first paragraph. Cases: a missing root; a dangling symbolic link
  `x.md` under the root. Asserts exit 2, the stderr line and an empty stdout. Fails on: treating a
  missing root as holding no files; checking links before the readability pass.

Both verbs' real-tree case is the `check-links` recipe that `test.sh` runs over `PROJECT_DOCS/`.

### [check-tree](PROJECT_DOCS/SPEC/dicing-and-checks/check-tree.md)

**CODE:** none

**TEST:**

- **`test_check_tree_reports_each_problem`** — new; integration; parametrized over hand-built
  trees. Shows: the problem table, the summary `documents checked: <N>, problems: <P>` counting
  every `.md` under a root, and *The model*'s rule that the root head's Contents block alone decides
  a volume tree. Oracle: this leaf and *The model*. Cases: a well-formed one-document tree (exit 0);
  a leaf whose Contents line is removed (`not linked from its parent`, `not reachable`); a `.md` in
  a directory with no head (`no parent document`); an omnibus root whose Contents links
  `A/entry-point.md` and `S/index.md` (the volume message for `S/index.md`, and no other); a
  one-document root whose Contents links a top-level `S/index.md` (exit 0); a one-document root
  whose Contents links a top-level `S/index.md` and whose prose, not its Contents block, links
  `V/entry-point.md` (exit 0); a root
  without `entry-point.md` (`<root>: no entry-point.md`, documents checked 0). Asserts each case's
  exit, problem lines and summary. Fails on: reporting every top-level `index.md` directory;
  classifying the tree from the files present or from prose links; counting a root that has no
  entry point.

### [check-design](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md)

**CODE:** none

**TEST:**

- **`test_design_form_breaches`** — new; integration; parametrized over design texts. Shows the
  form table's heading and layout rows, each reported once at its line with its `found` text, and
  a design in form passing with `design checked: <design>, entries: <N>, problems: 0`. Oracle: this
  leaf's *The form, as checked* and *Output*, and *check-roadmap*'s layout. Cases: `## spec  Delta`
  (misspelled); `## Notes` (not a delta); `## SPEC delta`, `## Code delta`, `## SPEC delta`
  (repeated only, no order breach); `## Code delta` then `## SPEC delta` (out of order); no delta,
  at the H1, and with no H1 at line 1; a delta with prose before its first entry; an entry heading
  carrying two links and a title; `### Loose` before any `##` (ticket outside a category); prose
  before the first `##` (passes). Asserts exit, the breach count, each breach's file, line and
  found text, and the summary where it passes; the `<problem>` phrase is asserted for the
  misspelled and not-a-delta cases (`delta heading misspelled`, `section is not a delta`) and the
  repeated and out-of-order cases (`delta heading repeated`, `delta heading out of order`), each
  pair reported at one line with one found text. Fails on:
  case-sensitive misspelling; reporting a misspelling as not a delta; reporting a repeat as also out
  of order; reading prose outside a delta as a breach.
- **`test_pairs_match_their_targets`** — new; integration; parametrized. Shows, without
  `--deltas-applied`: a pair passes where its from or, failing that, its becomes matches the
  target, whitespace runs read as one space, relative links read as the file they name from each
  side's own directory, a passage also matching as written; a pair where neither matches is a
  breach at its `**As it stands:**` line, found its from's first line; an unreadable target is a
  breach, found the target's path; a label with no block is a breach; an entry heading whose link
  is a URL or a bare `#fragment` has no pairs. Each failing case asserts exit 1, one breach, and
  its file, line and found text; each passing case exit 0 and no breach. Oracle: *The delta claims* and the form table. Setup: the design at
  `design/d.md`, its targets under `docs/`, each entry heading linking `../docs/<target>.md`.
  Cases: from present; from absent and becomes present; neither; from re-wrapped across lines; a
  from holding a link written from `design/` whose target holds it written from `docs/`; a from
  quoted from inside a fenced block of the target; a missing target; a removal with its from gone
  and an empty becomes; `**As it stands:**` with no block after it; an `https:` heading over a
  broken pair. Fails on: resolving an entry's link from the current directory; exact-whitespace
  matching; comparing link text without resolving it; checking pairs under a URL heading.
- **`test_deltas_applied_classifies_each_pair`** — new; integration; parametrized over a design
  whose pairs are all landed (exit 0) and one holding one pair of each state. Shows: each pair's
  stdout line `<file>:<line>: <state>: <target>` in document order; pending, landed, drifted,
  conflicting, unreadable as defined, an addition never conflicting, a removal conflicting while
  its from is present; one stderr breach each, by file, line and found text, for the drifted pair,
  the two conflicting pairs (the plain one and the removal with its from present) and the
  unreadable pair, the breach count four; the
  `interference:` line after a drifted or conflicting pair whose target holds a landed pair's
  becomes; the summary's counts, `conflicting: 2` among them, unreadable counted in no state; exit
  0 only where every pair has
  landed. Oracle: *The delta claims*, *Output* and *Exit status*. Cases in the second design: a
  pending, a landed, a drifted and a conflicting pair; a missing target; an addition with only its
  from present (pending) and one with both present (landed); a removal with its from present
  (conflicting) and one with its from gone (landed); the drifted pair's target shared with a
  landed pair; every other pair has a target of its own. Fails on: classifying an addition with both present as conflicting; a removal with
  its from present as landed; counting unreadable as drifted; exit 0 while a pair is pending.
- **`test_diced_design_breaches_follow_document_order`** — new; integration. Shows *design*'s
  document order: the entry point, then the files its Contents links reach depth first, then the
  files no link reaches, a directory's own files before its subdirectories', in name order; a
  Contents link to a missing `.md` beneath the entry point is `cannot read: <file>`, exit 2.
  Oracle: *Terms* and *Exit status*. Setup: a design with a breaching `SPEC delta` entry and a
  breaching `Code delta` entry, diced with `--split-level 3`, so its `spec-delta/` directory sorts
  after `code-delta/` by name though it comes first in the Contents; plus an unlinked `zz.md` at
  the tree's root holding `## Stray`, and an unlinked `aa/stray.md` holding `## Stray` too.
  Asserts the breaches, by file and line, in the order SPEC entry, Code entry, `zz.md`,
  `aa/stray.md`, each entry's at line 1 of its own file, where `dice` wrote its heading at level 1: the root's own unreached file before a subdirectory's, though `aa` sorts first;
  then, with a Contents line added that links a missing `.md`, exit 2 and that message. Fails on:
  ordering files by path; ordering unreached files by path, which puts `aa/stray.md` first;
  skipping unlinked files; reading a link to a missing file as ignorable.

`tests/dicing/test_check_design_parts.py` is unchanged: it holds the parts rules and the runs-on
breach, which no test above repeats. The active-design lookup is shown under *check-plan*.

### [check-plan](PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md)

**CODE:** none

**TEST:**

- **`test_plan_form_breaches`** — new; integration; parametrized over plans. Shows each row of the
  breach table at its line with its `found` text, the `<found>` rendering, and a plan in form or
  with no status table passing with `plan checked: <plan>, work packages: <N>, problems: 0`.
  Oracle: this leaf's *Terms*, *The form, as checked* and *Output*. Each failing case asserts exit
  1, the breach count, and each breach's file, line and found text; the `<problem>` phrase is
  asserted only for the pairs it alone separates: a State cell opening with no state word against
  one holding more than its word, the Rating cell's same two, and a release line placed elsewhere
  against one naming no version. Cases: a repeated ID (found `P1 (first row:
  line <N>)`); `P 2`; State cells `Landed`, `**landed**` and empty (`found an empty cell`);
  `landed today`; a table without `Rating` (at the header line); Rating cells `high` and `expert
  now`; a State cell ``a`b`` (found ``found `` a`b `` ``); a `Release:` line after a blank line and
  a paragraph below the H1; `Release:` with no version; a package titled `Post-plan review` with
  no burndown, and the reverse; a heading `### P2 — Post-plan review` beside `### P3 Post-plan
  burndown` (passes); package `P1` whose only heading is `### P10 Other` (no heading); a plan with
  no `## Status`. Fails on: case-insensitive state words; prefix-matching IDs, so `P10` titles
  `P1`; rendering found text in a span its own backticks break; requiring a status table.
- **`test_status_document_holds_the_table`** — new; integration; parametrized over a monolith and
  a diced plan. Shows: where `<name>_STATUS.md` sits beside the monolith or the diced plan's
  directory, its table is read and the plan is read for headings and its release line; breaches of
  the table are reported in the status document's file. Oracle: *The plan checked*. Setup:
  `ACTIVE_PLAN.md`, or `ACTIVE_PLAN/entry-point.md` with a leaf, whose own `## Status` table is in
  form, and `ACTIVE_PLAN_STATUS.md` whose table has a breaching State cell; checked by name.
  Asserts exit 1 and one breach, its file the status document and its line and found text the
  breaching row's. Fails on: reading the plan's own
  table when a status document exists; looking for the status document inside the diced plan's
  directory.
- **`test_check_verbs_find_and_refuse_their_documents`** — new; integration; parametrized over
  `check-plan`, `check-design` and `check-roadmap`, run without a document. Shows: the project root
  is the nearest ancestor holding `.git`; no active document prints `no active plan in <root>`,
  `no active design in <root>` or `no roadmap in <root>` to stdout, exit 0; both forms of the
  active plan or design exit 2 with `both forms of the active <noun> exist: <monolith> and
  <entry-point>: remove one`, both paths absolute; a diced document's unreadable `.md`, or a plan's
  unreadable status document, prints `cannot read: <file>` and exits 2 before any breach or
  summary; a named document that is not a file is the usage error naming it. Oracle: this leaf's
  *The plan checked* and *Exit status*, and the changes *check-design* and *check-roadmap* state.
  Setup: `.git` and an `ACTIVE_PLAN.md` in `tmp_path`, a second `.git` in `tmp_path/sub`, the
  current directory `tmp_path/sub/x`; the other cases build their documents in `tmp_path/sub`.
  Cases per verb as SPEC gives them; for `check-plan`, the no-document case expects
  `no active plan in <tmp_path>/sub`, the plan above it unread. The unreadable cases use a dangling
  symbolic link. Fails on: walking up past the nearest `.git`, which finds `tmp_path`'s plan; preferring one form silently; printing breaches before the refusal; relative
  paths in the both-forms message.
- **`test_verbs_refuse_without_a_project_root`** — new; integration; parametrized over
  `check-plan`, `check-design`, `check-roadmap` and `edit-plan-ticket --note=x P1`. Shows: run
  without a document where no ancestor holds `.git`, each exits 2 with its no-project-root message.
  Oracle: this leaf's exit table, the changes *check-design* and *check-roadmap* state, and
  *edit-plan-ticket*'s table. Setup: the current directory is the file-system root, the one
  directory no `.git` sits above, the test skipped where `/.git` exists; nothing is written there.
  Asserts exit 2 and the message. Fails on: a crash on a missing root; falling back to the current
  directory as the root.

### [check-roadmap](PROJECT_DOCS/SPEC/dicing-and-checks/check-roadmap.md)

**CODE:** none

**TEST:**

- **`test_roadmap_layout_breaches`** — new; integration; parametrized over roadmaps checked by
  name. Shows the layout's and `ROADMAP.md`'s breach tables, `found an empty line`, and the summary
  `roadmap checked: <roadmap>, tickets: <N>, problems: <P>` counting `###` tickets inside
  categories. Oracle: this leaf. Each failing case asserts exit 1, the breach count, and each
  breach's file, line and found text; no `<problem>` phrase is asserted. Cases: a well-formed roadmap with a `####` heading inside a ticket
  (passes; tickets counts the `###` headings only); `### Loose` before any `##`; `- **item**`,
  `1. **item**` and `2) **item**` under a category before its first ticket, and the same inside a
  ticket (passes); `### [](x)`; a fenced `### Fenced` before any `##` (passes); no category, at
  the H1 and, with none, line 1; an empty file (`found an empty line`); a file named `notes.md`
  holding one breach, reported under `notes.md`. Fails on: counting `####` headings as tickets; reading fenced lines;
  reporting old-form items inside tickets; matching only `-` markers.

### [edit-plan-ticket](PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md)

**CODE:** none

**TEST:**

- **`test_edit_changes_only_the_named_cells`** — new; integration; parametrized. Shows: each
  option's change; cells found by header without regard to case wherever the column stands;
  several options in one call; `--add-row` after the last row with unnamed cells empty;
  `--delete-row`; no other row, cell or file touched; the table read from `ACTIVE_PLAN_STATUS.md`
  where it exists, else the active plan, a diced plan's table in its leaf; stdout a line opening
  `plan-ticket edited: <package> ` (`<what changed>` has no SPEC form and is not asserted), exit 0. Oracle: this leaf. Setup: `.git` in `tmp_path`; a
  status table with headers `STATE | Package | notes | Rating | Dispatch | Lifetime` in that order
  and three rows, prose around it. Cases: `--set-state=In-Progress` (`in progress`);
  `--rating=EXPERT`; `--note=` emptying a note; `--add-agent-id=a1` on a cell holding `a1` (cell
  unchanged) and on one holding `a0` (`a0 a1`); `--lifetime=prototype`; `--set-state=landed
  --note=done` together; `--add-row --set-state=drafted --rating=mechanical`; `--delete-row`; the
  same `--note` edit with `ACTIVE_PLAN_STATUS.md` present (the plan's bytes unchanged); a diced
  plan. Asserts every line but the edited row byte-equal to before, the edited row's cells, split
  on `|` and stripped, as SPEC gives them, and no `.lock` file left. Fails on: finding columns by
  position; reformatting the table; case-sensitive words; editing the plan when a status document
  exists; leaving the lockfile.
- **`test_edit_refusals_change_nothing`** — new; integration; parametrized. Shows the table's
  refusals, exit 1, and usage errors, exit 2, each leaving the table's file byte-equal. Oracle:
  this leaf's table. Cases: no status table; an unknown package; `--add-row` for an existing
  package; `--add-row` for `P 9`; `--set-state=done`; `--rating=easy`; `--lifetime=x` without a
  `Lifetime` column; `--set-state=landed --rating=easy` together; no option; `--add-row` without
  `--rating`; `--delete-row --note=x`. Fails on: applying an option of a call before refusing
  another; accepting `--add-row` with a state alone.
- **`test_overlapping_edits_serialize`** — new; integration, in-process. Shows: the edit runs
  under an exclusive lock on the table file's path with `.lock` appended, so an overlapping
  invocation waits, and the lockfile is removed as the verb exits. Oracle: this leaf's first option
  bullet. Setup: `.git` in `tmp_path`; `ACTIVE_PLAN.md` holding the status table of
  `test_edit_changes_only_the_named_cells`, no `ACTIVE_PLAN_STATUS.md`; the verb names that
  table's first package. An `fcntl.flock` lock belongs to an open file description,
  so two `open()` calls on the lockfile in one process contend as two processes would: the test
  reads the plan's bytes, opens `ACTIVE_PLAN.md.lock` and takes `fcntl.flock(LOCK_EX)` on it
  itself, standing in for the other editor, then runs the verb with `--add-agent-id=a1` in a thread
  through the shared helper, the thread appending the helper's `(exit, stdout, stderr)` to a list
  the test reads after the join; an empty list fails the test. After starting the thread it calls
  `thread.join(timeout=0.2)` and asserts `thread.is_alive()` and the plan's bytes equal to those
  read before the thread started — 0.2 s, paid on every run of the suite, is enough for an
  unlocked edit of a file this small to have landed. It then releases the lock, calls
  `thread.join(timeout=10)`, and asserts the thread finished, exit 0, `a1` in the Dispatch cell
  and no lockfile. The test releases its lock in a `finally`, so a failing assertion
  frees the verb's thread to finish rather than leaving it blocked. The thread is safe to run the
  verb from: the verb reads the process-wide current directory with `os.getcwd()` and nothing on
  its path calls `os.chdir`, so `monkeypatch.chdir` before the thread starts sets the directory
  `find_project_root` walks (`devpro/doccheck/ticketedit.py:122`); the lock is `os.open` and
  `fcntl.flock` on a descriptor (`devpro/doccheck/ticketedit.py:246-248`); `replace_lines` names
  its temporary file by pid and thread identifier (`devpro/dicing/textfile.py:62`); and no signal
  handler is installed anywhere on the path. This test pins `fcntl.flock`
  (`devpro/doccheck/ticketedit.py:248`); a change of primitive changes this test with it. Fails on:
  no lock, which writes while the test holds it; a lock on another path; a lockfile left behind.

The `cannot read` and `cannot write` rows are not tested: `devpro.cli.main` turns any uncaught
`OSError` into exit 2 naming the error, so no plausible wrong implementation fails such a test.
