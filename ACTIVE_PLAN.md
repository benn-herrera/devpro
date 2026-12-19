# Active plan — Tests for the dicing and check verbs

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted. Each package cites the entries it implements
by their heading's anchor. The design carries its setup and its tests whole; the plan does not
restate them, except the entry text a burndown item drafts for the session to enter, which stands
here only until it is entered (*Post-plan burndown*). A package that implements a SPEC delta entry
applies its `**As it stands:**`/`**Becomes:**` pairs verbatim. A Code delta entry's `**CODE:**` part is its
package's code scope. A package writes the tests it names from that entry's `**TEST:**` part, as
the part designs them, and no others.

## Kickoff

**Base.** HEAD `bb7480d3`, with a clean working tree at drafting. Every `file:line` below is
HEAD's. A package that runs after another may find lines moved. The quoted text and the named
symbol are the locators.

**The design.** `just dev-check-design` read `entries: 21, problems: 0` at drafting.
`just dev-check-design-deltas-applied` read
`pairs: 1, landed: 0, pending: 1, drifted: 0, conflicting: 0, problems: 0`, exit 1. The pending
pair is the [check-plan](ACTIVE_DESIGN.md#check-plan) SPEC entry. D9 applies it.

**Tests today.** `tests/dicing/` holds `test_dicing.py`, a placeholder
(`def test_placeholder() -> None: assert True`), and `test_check_design_parts.py`, which runs
verbs through `devpro.cli.main` with a helper of its own. No `conftest.py` exists under `tests/`.
`test_check_design_parts.py` is not edited by any package.

**The verbs walk up to this repository.** `devtools/scripts/test.sh` sets
`TMPDIR="${PROJECT_ROOT}/.devpro-temp/tmp"`, so every `tmp_path` sits inside this repository. A
verb run without a document argument, and every `edit-plan-ticket` run, finds the project root by
walking up from the current directory. Without a `.git` directory in `tmp_path` it finds this
repository and reads, or for `edit-plan-ticket` writes, the real `ACTIVE_*` files. The design's
setup (*The project root*, in [Shared behaviors](ACTIVE_DESIGN.md#shared-behaviors)) creates that
`.git` directory. Every test package checks that its run left those files untouched
(*Rules for every package*).

**Battery cost.** `just test` takes about 5 s: pytest over `tests/` and `devtools/tests/`, then
bun, `check-links` and `check-wheel`. `just lint` takes about 2 s. `just sweep-python` takes under
1 s. Each executor reports the measured figure beside each run. Each also reports pytest's own time
line (`N passed in X.XXs`), so the suite's growth is measured package by package. The done-line
runs once, at the package's end, never between edits. `just test` has no narrower form: a path
argument only adds to pytest's collection, so pass none.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. A test runs only
  where an edit's correctness is genuinely in doubt, and then it is a `just test` run (about 5 s,
  the battery's smallest form), to its own log.
- **Expected values come from SPEC.** Work every expected file name, line, count and message out
  by hand from the SPEC leaf the test cites. Copy each message constant from that leaf's text,
  never from the verb's output.
- **The failures D2, D3, B1, B4 and B6 name, before their fixes, are the only failures this plan
  expects.**
- **A new test that fails on code this plan does not change is a Blocker.** Before calling a
  failure a Blocker, re-derive the failing expected value from the SPEC leaf; where the derivation
  differs from the test, correct the test to the derivation; where it matches, it is a Blocker.
  Report the test, the SPEC statement it holds, and what the verb did instead. Do not edit code to
  make it pass. Do not loosen the test or write the verb's output into it. The session enters the
  finding in the design as a new entry once the user decides it. One exception: where the verb
  printed a different message that the SPEC leaf also gives for this input, work that message out by
  hand from the leaf as you did the first, values included. If the verb's message matches that
  derivation exactly, correct the test to accept either derived message, exactly, and report the
  correction under Verification; if it matches neither, it is a Blocker.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **The real `ACTIVE_*` files stay untouched.** Record
  `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md ACTIVE_PLAN_STATUS.md` at the package's start, before any
  recipe run, and again after the done-line run. The two outputs match. Report both.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No package edits `ACTIVE_PLAN_STATUS.md`. Scratch goes under
  `.devpro-temp/` only.
- **Commits.** Each package that reports no Blocker closes in one commit that carries its work and
  its own paths; one that reports a Blocker commits nothing and leaves its edits in place. The commit
  has a body and the attribution line from the development skill's *Commits and pull requests*.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.

## Order

Every package shares one build: `just test` runs pytest over all of `tests/`, and `just lint`
covers `tests/`, `devpro/` and `devtools/`. So packages run serially, in table order.

D1 lays down the shared helper every later test calls. D2 and D3 fix the two code defects, each
with the tests that fail before the fix. D2 runs first because its round-trip test includes a
two-document omnibus with links between its documents, and that test guards `undice`'s side of
the document map D3 then changes. D4 to D10 write the remaining tests, grouped by verb, against the
fixed code.

D11 reviews D2 and D3, the shipped packages. D12 drafts D11's findings into items under
*Post-plan burndown*. D13, the version bump, runs last, after every item D12 drafts has landed, so
the bumped version ships all of this plan's work.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| D1 | The shared verb helper and the shared-behavior tests | persistent | expert | first |
| D2 | `undice` refuses a stray list line in a Contents block | shipped | expert | after D1 lands |
| D3 | `dice` matches a second document by resolved path | shipped | expert | after D2 lands |
| D4 | Tests of the diced tree's layout and content | persistent | mechanical | after D3 lands |
| D5 | Tests of link rewriting | persistent | mechanical | after D4 lands |
| D6 | Tests of `dice`, reassembly and the link check | persistent | mechanical | after D5 lands |
| D7 | Tests of `check-links` and `check-tree` | persistent | mechanical | after D6 lands |
| D8 | Tests of `check-design` and `check-roadmap` | persistent | expert | after D7 lands |
| D9 | Tests of `check-plan`, and its SPEC row | persistent | mechanical | after D8 lands |
| D10 | Tests of `edit-plan-ticket` | persistent | expert | after D9 lands |
| D11 | Post-plan review of D2 and D3 | persistent | expert | after D10 lands |
| D12 | Post-plan burndown: draft D11's items | persistent | expert | after D11 lands |
| B1 | `dice` reads `..` in a second document's path as text | shipped | mechanical | after D12 lands, and the user's decision |
| B2 | `below_block` drops the guard `block_end` made dead | shipped | mechanical | after the row above lands |
| B3 | `undice` names each document in one place | shipped | mechanical | after the row above lands |
| B4 | The kanban board reads a Contents list as `undice` does | shipped | expert | after the row above lands, and the user's decision |
| B5 | A refusal case for a stray line that holds a link | persistent | mechanical | after the row above lands, and the user's decision |
| B6 | A path in a message opens its file from the current directory | shipped | expert | after the row above lands, and the user's decision |
| D13 | Patch version bump, 0.20.0 to 0.20.1 | shipped | mechanical | last, after every burndown item D12 drafts lands |

## D1 — The shared verb helper and the shared-behavior tests

**Agent.** `devpro:python-coder`.

**Implements** [Shared behaviors](ACTIVE_DESIGN.md#shared-behaviors): its setup's helper, and its
two tests, `test_bytes_survive_dice_and_undice` and `test_abbreviated_options_are_usage_errors`.

**Scope.**

- `tests/dicing/conftest.py`: new. It holds the one helper the setup names, which runs an argv
  through `devpro.cli.main` and returns `(exit, stdout, stderr)`. Every later package calls it. Its
  form, a fixture or otherwise, is yours. D10 calls it from a thread, through
  `test_overlapping_edits_serialize`, so it must not depend on running in the main thread.
- `tests/dicing/test_dicing.py`: the placeholder test is deleted, and the two tests are added. The
  design names this module as the home of its `dice`, `undice`, tree-content and link-rewriting
  tests ([dice](ACTIVE_DESIGN.md#dice), last paragraph).

**Facts.**

1. The existing pattern. `grep -n 'SystemExit\|capsys\|cli.main' tests/dicing/test_check_design_parts.py`
   → `cli.main(...)` at `:67`, `:133` and `:138`, each under `pytest.raises(SystemExit)`.
   `devpro/cli.py` exits through `sys.exit` on success too, so a pass raises `SystemExit(0)`.
2. Abbreviation is refused today. `git grep -n 'allow_abbrev=False' -- devpro/dicing/cli.py devpro/doccheck/cli.py`
   → `dice` (`dicing/cli.py:72`), `undice` (`:86`), `check-design` (`doccheck/cli.py:40`) and
   `edit-plan-ticket` (`:66`), among others. The abbreviation test is expected to pass.
3. The usage-error form. The verbs print a usage line, then `devpro <verb>: error: <message>`
   (`devpro/dicing/cli.py:46`, `devpro/doccheck/cli.py:103,111,119`,
   `devpro/doccheck/ticketedit.py:110-114`).

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/conftest.py` and `tests/dicing/test_dicing.py`.

## D2 — `undice` refuses a stray list line in a Contents block

**Agent.** `devpro:python-coder`.

**Implements** [undice](ACTIVE_DESIGN.md#undice): its `**CODE:**` part, and all four tests of its
`**TEST:**` part: `test_round_trip_reproduces_the_tree`, `test_undice_restores_the_source`,
`test_undice_refusals_write_nothing` and `test_undice_reports_what_it_cannot_reproduce`.

**Scope.**

- `devpro/dicing/heads.py`: `block_end`, the one place the block's end is decided, and the
  docstrings of `block_end`, `below_block` and the module that describe the block's end.
  `heads_of` and `below_block` keep their code.
- `tests/dicing/test_dicing.py`: the four tests.

**Facts.**

1. The current rule. `sed -n 44,50p devpro/dicing/heads.py` → `block_end`, which walks back from
   the file's end to the last line whose `lstrip()` opens `- `:
   `while end > start and not lines[end - 1].lstrip().startswith("- "):`.
2. Its callers, unchanged in signature. `git grep -n 'block_end' -- devpro devtools tests` →
   `heads.py:44` (the definition), `heads.py:60` (`below_block`) and `heads.py:78` (`heads_of`). No
   type, signature or test double changes.
3. What reads through it. `below_block` is called at `devpro/dicing/dicedoc.py:250`
   (`_head_refusals`, undice's refusal). `heads_of` is called at `dicedoc.py:268`
   (`_volume_documents`, undice's volume list) and `devpro/dicing/treecheck.py:35` (check-tree's
   volume classification). The entry states both readers keep their code.
4. The refusal message. `sed -n 251,254p devpro/dicing/dicedoc.py` →
   `f"{f}: text below the Contents block at line {no}:" " remove it or rehome it above the Contents: line"`.
   SPEC's form is `<file>: text below the Contents block at line <N>: …`.
5. A link is read by the incumbent scanner. `grep -n '^def ' devpro/dicing/linkscan.py` →
   `scan` (`:15`), `plain_text` (`:51`) and `link_targets` (`:56`). `heads.py` already imports
   `link_targets`. Read a Contents line's one link through this module, not a new pattern.
6. No existing test pins the block's end. `git grep -n 'block_end\|below_block\|heads_of' -- tests`
   → nothing.

**The run that fails before the fix.** Write the four tests first. Before editing `heads.py`, run
`just test < /dev/null > .devpro-temp/D2-test-before.log 2>&1`. It exits non-zero. Its pytest
lines show exactly two failures: the two stray-note cases of `test_undice_refusals_write_nothing`,
the head with `- a stray note` after its last Contents line and the index with it between two
Contents lines. Every other test passes. Any other failure is a Blocker (Kickoff). Report the run
under Verification.

The omnibus case of `test_round_trip_reproduces_the_tree` writes its monoliths in the current
directory and names them `A.md B.md`; a directory-prefixed spelling hits the defect D3 fixes. The
design's case allows this: its setup dices from the test's current directory and names no monolith
paths.

**The real-tree runs.** Before editing `heads.py`, run `just test-undice-spec`,
`just test-undice-architecture` and `just test-undice-conventions`, each to its own
`.devpro-temp/D2-<target>-before.log`. Run them again after the fix, each to
`.devpro-temp/D2-<target>-after.log`. Each undices one `PROJECT_DOCS/` volume and runs `undice`'s
self-check over it. Each exits 0 at drafting (`reassemble ok`, `dead: 0`). A non-zero exit before
the fix, or after it, is a Blocker: quote the line it names and edit no `PROJECT_DOCS/` file.
Report each run's exit for both sides.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict:
  one idea, or not.
- The three real-tree runs above, after the fix, exit 0.

**Commit.** `devpro/dicing/heads.py` and `tests/dicing/test_dicing.py`.

## D3 — `dice` matches a second document by resolved path

**Agent.** `devpro:python-coder`.

**Precondition.** D2 is `landed`. Its round-trip test, with a two-document omnibus linking between
its documents, guards `undice`'s side of the map this package changes.

**Implements** [Link targets](ACTIVE_DESIGN.md#link-targets): its `**CODE:**` part, and both tests
of its `**TEST:**` part: `test_links_are_retargeted_from_each_file` and
`test_a_link_to_a_second_document_targets_its_head`.

**Scope.**

- `devpro/dicing/linkrewrite.py`: `Tree`'s docstring for `documents`, `_document_linked` and
  `_rebase`.
- `devpro/dicing/dicedoc.py`: the map `dice` builds and the map `undice` builds.
- `tests/dicing/test_dicing.py`: the two tests.

**Facts.**

1. `dice`'s map. `sed -n 197,198p devpro/dicing/dicedoc.py` →
   `documents = {os.path.basename(volume.source): volume.head for volume in volumes}` and
   `tree.documents = documents`.
2. `undice`'s map. `sed -n 425p devpro/dicing/dicedoc.py` →
   `documents = {volume.source: volume.head for volume in volumes if volume.source}`. `undice`
   sets `volume.source` at `dicedoc.py:271`: `posixpath.basename(directory) + ".md"`.
3. The two readers. `sed -n 207p devpro/dicing/linkrewrite.py` →
   `document = self.tree.documents.get(path)`, in `_rebase`. `sed -n 142,144p devpro/dicing/linkrewrite.py`
   → the loop in `_document_linked` that returns the matched key as the restored link text.
4. The field and every reference. `sed -n 37,46p devpro/dicing/linkrewrite.py` → `Tree`, whose
   docstring states `documents maps a document's base name`, and
   `documents: dict[str, str] = field(default_factory=dict)`. The type stays `dict[str, str]`; its
   key changes from a name to a resolved path.
   `git grep -n '\.documents\b\|documents=' -- devpro devtools tests` → `dicedoc.py:198`,
   `:399`, `:430`, `:477`, `:509`, and `linkrewrite.py:142` and `:207`. `dicedoc.py:399`, `:430`,
   `:477` and `:509` pass the map on unchanged: to `_document`'s `Tree`, and to `_write_check` and
   `_self_check`. Read each to confirm. `git grep -n 'Tree(' -- devpro/dicing tests` →
   `dicedoc.py:60`, `:147` and `:395`, and nothing under `tests`.
5. No existing test pins the map. `git grep -n 'documents' -- tests` → nothing.

**The run that fails before the fix.** Write the two tests first. Before editing code, run
`just test < /dev/null > .devpro-temp/D3-test-before.log 2>&1`. It exits non-zero. Its pytest
lines show exactly four failures: the four cases of
`test_a_link_to_a_second_document_targets_its_head`. `test_links_are_retargeted_from_each_file`
passes. Every other test passes. Any other failure is a Blocker (Kickoff). Report the run under
Verification.

**The real-tree runs.** As in D2: `just test-undice-spec`, `just test-undice-architecture` and
`just test-undice-conventions`, before the first code edit and after the last, each to
`.devpro-temp/D3-<target>-before.log` and `.devpro-temp/D3-<target>-after.log`. Each exits 0 at
drafting (`reassemble ok`, `dead: 0`). A non-zero exit before the fix, or after it, is a Blocker:
quote the line it names and edit no `PROJECT_DOCS/` file. Report each exit.

**Done-line.** Run once, at the package's end:

- `just test` passes. D2's round-trip test is among its passing tests.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- The three real-tree runs, after the fix, exit 0.

**Commit.** `devpro/dicing/linkrewrite.py`, `devpro/dicing/dicedoc.py` and
`tests/dicing/test_dicing.py`.

## D4 — Tests of the diced tree's layout and content

**Agent.** `devpro:python-coder`.

**Implements** the `**TEST:**` parts of:

- [Split level](ACTIVE_DESIGN.md#split-level): `test_split_level_sets_the_deepest_split`;
- [Which headings split](ACTIVE_DESIGN.md#which-headings-split): `test_only_headings_outside_fences_split`;
- [File names and layout](ACTIVE_DESIGN.md#file-names-and-layout): `test_section_paths_follow_their_names`,
  `test_planning_errors_write_nothing` and `test_duplicate_numbers_warn_and_resolve_to_the_last`;
- [File content](ACTIVE_DESIGN.md#file-content): `test_files_hold_their_sections_rebased_with_contents`
  and `test_a_ladder_without_a_rebased_form_keeps_source_levels`.

Seven tests. Each entry's `**CODE:**` is none.

**Scope.** `tests/dicing/test_dicing.py`, calling the helper in `tests/dicing/conftest.py`.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/test_dicing.py`.

## D5 — Tests of link rewriting

**Agent.** `devpro:python-coder`.

**Implements** the `**TEST:**` parts of:

- [Link rewriting](ACTIVE_DESIGN.md#link-rewriting): `test_code_is_never_rewritten`;
- [What is a link](ACTIVE_DESIGN.md#what-is-a-link): `test_only_inline_links_are_links`;
- [Section references](ACTIVE_DESIGN.md#section-references): `test_section_references_link_their_sections`;
- [Anchors](ACTIVE_DESIGN.md#anchors): `test_anchors_follow_the_github_rule`.

Four tests. Each entry's `**CODE:**` is none.

**Scope.** `tests/dicing/test_dicing.py`.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/test_dicing.py`.

## D6 — Tests of `dice`, reassembly and the link check

**Agent.** `devpro:python-coder`.

**Implements** the `**TEST:**` parts of:

- [dice](ACTIVE_DESIGN.md#dice): `test_dice_writes_each_form` and `test_dice_refusals_write_nothing`;
- [Reassembly](ACTIVE_DESIGN.md#reassembly): `test_reassembly_reports_the_first_difference`, the
  one unit test, over `devpro.dicing.reassemble.check_reassembly`;
- [Link check](ACTIVE_DESIGN.md#link-check): `test_dice_reports_dead_links`.

Four tests. Each entry's `**CODE:**` is none.

**Scope.** `tests/dicing/test_dicing.py`.

**Facts.** The unit test's callables.

1. `sed -n 47,54p devpro/dicing/reassemble.py` →
   `check_reassembly(sections: list[Section], lines: list[str], tree: Tree, *, out: TextIO, err: TextIO) -> bool`.
2. `sed -n 55,62p devpro/dicing/outline.py` → `plan_sections(lines: list[str], *, err: TextIO,
   deepest: int = DEEPEST_SPLIT_LEVEL, root_path: str = ENTRY_POINT, titled: bool = True)
   -> tuple[list[Section], bool]`.
3. `sed -n 43,46p devpro/dicing/linkrewrite.py` → `Tree`'s required fields `out`, `outabs` and
   `root` (`:43-45`), then `documents`, defaulted. D3 made `Tree.documents` keyed by resolved
   path. The test dices one document and needs no entry in that map.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/test_dicing.py`.

## D7 — Tests of `check-links` and `check-tree`

**Agent.** `devpro:python-coder`.

**Implements** the `**TEST:**` parts of:

- [check-links](ACTIVE_DESIGN.md#check-links): `test_check_links_reports_each_broken_link` and
  `test_link_and_tree_checks_refuse_bad_roots`;
- [check-tree](ACTIVE_DESIGN.md#check-tree): `test_check_tree_reports_each_problem`.

Three tests. Each entry's `**CODE:**` is none.

**Scope.** `tests/dicing/test_check_links_and_tree.py`, new.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/test_check_links_and_tree.py`.

## D8 — Tests of `check-design` and `check-roadmap`

**Agent.** `devpro:python-coder`.

**Implements** the `**TEST:**` parts of:

- [check-design](ACTIVE_DESIGN.md#check-design): `test_design_form_breaches`,
  `test_pairs_match_their_targets`, `test_deltas_applied_classifies_each_pair` and
  `test_diced_design_breaches_follow_document_order`;
- [check-roadmap](ACTIVE_DESIGN.md#check-roadmap): `test_roadmap_layout_breaches`.

Five tests. Each entry's `**CODE:**` is none.

**Scope.**

- `tests/dicing/test_check_design.py`, new: the four `check-design` tests.
- `tests/dicing/test_check_roadmap.py`, new: the `check-roadmap` test.

`tests/dicing/test_check_design_parts.py` is not edited (the [check-design](ACTIVE_DESIGN.md#check-design)
entry's closing paragraph).

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/test_check_design.py` and `tests/dicing/test_check_roadmap.py`.

## D9 — Tests of `check-plan`, and its SPEC row

**Agent.** `devpro:python-coder`.

**Implements:**

- [check-plan](ACTIVE_DESIGN.md#check-plan), the SPEC delta entry: its one pair, in
  `PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md`, applied verbatim. The Becomes adds one table
  row under the As it stands row and holds no link.
- [check-plan](ACTIVE_DESIGN.md#check-plan-1), the Code delta entry: the four tests of its
  `**TEST:**` part, `test_plan_form_breaches`, `test_status_document_holds_the_table`,
  `test_check_verbs_find_and_refuse_their_documents` and `test_verbs_refuse_without_a_project_root`.
  Its `**CODE:**` is none.

**Scope.**

- `PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md`: the one row.
- `tests/dicing/test_check_plan.py`, new: the four tests.

**Facts.**

1. The pair's target. `grep -n 'burndown without review' PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md`
   → `109:| burndown without review | `post-plan burndown has no post-plan review package` |`, the
   last row of the `<problem>` table.
2. The code already prints that wording. `git grep -n 'no heading opens with the package ID' -- devpro`
   → `devpro/doccheck/plancheck.py:46:    BreachKind.HEADING_MISSING: "no heading opens with the package ID",`.
3. The doc-set search. `git grep -n -i 'no heading opens\|without a heading' -- PROJECT_DOCS` →
   nothing at drafting. After the application it returns the new row alone. Report any other hit
   and any statement the row leaves false, without editing it.
4. One test runs a verb from the file-system root: `test_verbs_refuse_without_a_project_root` is
   skipped where `/.git` exists, and writes nothing there (the entry's Setup).

**Done-line.** Run once, at the package's end:

- `just dev-check-design-deltas-applied` exits 0 and reports
  `pairs: 1, landed: 1, pending: 0, drifted: 0, conflicting: 0, problems: 0`.
- `just test` passes. Its `check-links` covers the edited leaf.
- `just lint` passes.

**Commit.** `PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md` and `tests/dicing/test_check_plan.py`.

## D10 — Tests of `edit-plan-ticket`

**Agent.** `devpro:python-coder`.

**Implements** the `**TEST:**` part of [edit-plan-ticket](ACTIVE_DESIGN.md#edit-plan-ticket):
`test_edit_changes_only_the_named_cells`, `test_edit_refusals_change_nothing` and
`test_overlapping_edits_serialize`. Its `**CODE:**` is none.

**Scope.** `tests/dicing/test_edit_plan_ticket.py`, new.

**Facts.**

1. Every test here writes through the verb. Without `.git` in `tmp_path` the verb edits this
   repository's `ACTIVE_PLAN_STATUS.md` (Kickoff). The `shasum` check in *Rules for every package*
   catches that.
2. The lock and the thread-safety facts the concurrency test rests on are the entry's own, with
   their `file:line`. Re-read each before writing the test: `devpro/doccheck/ticketedit.py:122`
   (`find_project_root(os.getcwd())`), `:246-248` (`os.open` and `fcntl.flock`) and
   `devpro/dicing/textfile.py:62` (the temporary file's name).
3. The concurrency test adds 0.2 s to every run of the suite, by design. Report pytest's time line
   so the cost is measured.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** `tests/dicing/test_edit_plan_ticket.py`.

## D11 — Post-plan review of D2 and D3

- **Reviewers.** These are the post-plan reviewers for what D2 and D3 changed substantively:
  - `devpro:python-coder`: the two fixes in `devpro/dicing/heads.py`, `devpro/dicing/linkrewrite.py`
    and `devpro/dicing/dicedoc.py`, and their tests in `tests/dicing/test_dicing.py`;
  - `devpro:architect`: the structure of the two fixes. `Tree.documents` changes its key from a name
    to a resolved path under two readers, and `block_end` stays the one place the block's end is
    decided.

  No README or human-facing guide changes, so there is no `devpro:tech-writer` seat. The one
  project-document change is D9's SPEC row, which records wording the code already prints.
  `check-design --deltas-applied` verifies it, so it is not a substantive change, and there is no
  `devpro:prompt-engineer` seat. The tests D1 and D4 to D10 add are persistent, and get no
  post-plan review. Each reviewer gets the project documents and the design, not this plan, and
  writes their own review under `.devpro-temp/`. The session synthesizes the reviews into
  `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes D2 and D3 landed, judged against the project documents and fitness for
  purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp'` is taken before the reviewers are dispatched
    and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with D11's status row, which the session writes.

## Post-plan burndown

B1 to B6 are drafted from `ACTIVE_PLAN_REVIEW.md`, one per finding R1 to R6; its two notes are
drafted into no item. Their `file:line`s are HEAD `76ca2c63`'s.

An item headed **Needs the user's decision** runs only after the user says yes to its question.
An item the user declines is deleted, its section and its status row, in the turn the user
declines it.

Where an item's **Precondition** quotes entry text for `ACTIVE_DESIGN.md`, the session enters it
there verbatim, then replaces the quoted blocks here with a link to the entry, and turns any
entry the item cites as code into a link. The design's copy is the one the item implements.

### D12 — Post-plan burndown: draft D11's items

### B1 — `dice` reads `..` in a second document's path as text

**Needs the user's decision:** Should the design's `test_a_link_to_a_second_document_targets_its_head` gain a fifth case, a link `docs/sub/../B.md` with `docs/sub` a symbolic link, which fails until B1's fix to `resolved_path` lands?

**Agent.** `devpro:python-coder`.

**Finding.** R1 in `ACTIVE_PLAN_REVIEW.md`. `resolved_path` follows a symbolic link before it
applies a `..` after it. `_rebase`'s other branch, `_unrebase` and markdown renderers read `..` as
text. So with `docs/sub` a symbolic link, a link `docs/sub/../B.md` is not matched to the run's
`docs/B.md`, and `dice`'s own reassembly check fails on its own output, exit 1.

**Precondition.** The user has said yes to the question above. In
[Link targets](ACTIVE_DESIGN.md#link-targets), the session has appended the paragraph below to
the `**CODE:**` part, and the bullet below has replaced the
`test_a_link_to_a_second_document_targets_its_head` bullet in the `**TEST:**` part. The entry's
test review (the development skill's *Design*) is done, and `just dev-check-design` reports
`problems: 0`. This package edits no `ACTIVE_*` file.

```markdown
`resolved_path` (`devpro/dicing/linkrewrite.py`) normalizes the joined path before it resolves
symbolic links, `os.path.realpath(os.path.normpath(os.path.join(root, path)))`, so a `..` in a
link's path is read as text, as `_rebase`'s other branch and `_unrebase` read it, whatever
symbolic link stands before it. Today it resolves symbolic links first: with `docs/sub` a symbolic
link, `docs/sub/../B.md` misses the run's `docs/B.md`, and `dice`'s reassembly check fails on its
own output.
```

```markdown
- **`test_a_link_to_a_second_document_targets_its_head`** — new; integration; parametrized. Shows
  step 3's second-document rule: a relative path naming a second document given to the same run
  becomes the tree path of that document's head, fragment dropped; any other path is rebased. A
  `..` in the path is read as text, as the rebase reads it, whatever symbolic link stands before
  it. Oracle: this leaf, *Shared behaviors*' current directory, and *Reassembly*, which `dice`
  runs over its own output. Setup: the current directory holds `docs/A.md`, `docs/B.md`, an
  unrelated `B.md`, the directory `elsewhere/deep`, and `docs/sub`, a symbolic link to it written
  `../elsewhere/deep`; the run is `dice docs/A.md docs/B.md --out T`. Cases, each a link in a
  section of `A`: `docs/B.md`, linking `../B/entry-point.md` from `T/A/<section>.md`;
  `docs/B.md#part`, the same with no fragment; `B.md`, rebased to the current directory's `B.md`
  and not to the volume; `./docs/B.md`, spelled otherwise than the command line's `docs/B.md` but
  naming the same file, linking `../B/entry-point.md`; `docs/sub/../B.md`, which read as text
  names `docs/B.md`, linking `../B/entry-point.md`. Asserts exit 0 and the link line. Fails on:
  matching documents by base name, which fails every case; comparing path text rather than
  resolved paths, which fails the fourth; resolving symbolic links before reading `..`, which
  fails the fifth, `dice` writing `../../docs/B.md` and its reassembly check exiting 1; keeping
  the fragment.
```

**Implements** [Link targets](ACTIVE_DESIGN.md#link-targets) as the session enters it: the
paragraph appended to its `**CODE:**` part, and the fifth case of
`test_a_link_to_a_second_document_targets_its_head`.

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.**

- `devpro/dicing/linkrewrite.py`: `resolved_path`, its body and its docstring. Its signature does
  not change.
- `tests/dicing/test_dicing.py`: `test_a_link_to_a_second_document_targets_its_head`, its setup
  and its parametrize list.

**Facts.**

1. The rule today. `sed -n 37,40p devpro/dicing/linkrewrite.py` → `resolved_path`, whose body is
   `return os.path.realpath(os.path.join(root, path))`.
2. Every reference. `git grep -n 'resolved_path' -- devpro devtools tests` → `linkrewrite.py:37`
   (the definition), `:46` (`Tree`'s docstring) and `:215` (`_rebase`'s lookup); `dicedoc.py:33`
   (the import), `:197` (`dice`'s map) and `:425` (`undice`'s map). Keys and lookups all go
   through it, so they change together, and no other file changes.
3. The other branch reads `..` as text. `sed -n 220p devpro/dicing/linkrewrite.py` →
   `destination = posixpath.normpath(f"{self.tree.root}/{path}")`.
4. The cases today. `sed -n 464,472p tests/dicing/test_dicing.py` → four `pytest.param`s:
   `command-line-spelling`, `fragment-dropped`, `same-base-name-elsewhere` and
   `other-spelling-same-file`.

**The run that fails before the fix.** Write the case first. Before editing `linkrewrite.py`, run
`just test < /dev/null > .devpro-temp/B1-test-before.log 2>&1`. It exits non-zero. Its pytest
lines show exactly one failure: the new case. This package names that failure, so it is expected,
as the Kickoff expects D2's and D3's. Any other failure is a Blocker. Report the run under
Verification.

**The real-tree runs.** As in D3: `just test-undice-spec`, `just test-undice-architecture` and
`just test-undice-conventions`, before the first code edit and after the last, each to
`.devpro-temp/B1-<target>-before.log` and `.devpro-temp/B1-<target>-after.log`. A non-zero exit is
a Blocker: quote the line it names and edit no `PROJECT_DOCS/` file. Report each exit.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- The three real-tree runs, after the fix, exit 0.

**Commit.** One commit: `devpro/dicing/linkrewrite.py` and `tests/dicing/test_dicing.py`.

### B2 — `below_block` drops the guard `block_end` made dead

**Agent.** `devpro:python-coder`.

**Finding.** R2 in `ACTIVE_PLAN_REVIEW.md`. `block_end` starts at `start + 1` and only counts up,
so in `below_block`, `max(block_end(lines, cut), cut + 1)` is always `block_end(lines, cut)`. A
guard that never changes the result breaks
[Obviated code is deleted, not parked](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/obviated-code-is-deleted-not-parked.md).

**Implements** the removal: `below_block`'s loop runs over `range(block_end(lines, cut), len(lines))`.
No behavior changes, so no test is added, and no test fails before the edit.

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.** `devpro/dicing/heads.py`: `below_block`, its one `range(...)` line.

**Facts.**

1. The guard. `sed -n 78p devpro/dicing/heads.py` →
   `for no in range(max(block_end(lines, cut), cut + 1), len(lines)):`.
2. Why it is dead. `sed -n 65,68p devpro/dicing/heads.py` → `end = start + 1`, then a `while` loop
   that only does `end += 1`, then `return end`.
3. Its callers. `git grep -n 'below_block' -- devpro devtools tests` → `heads.py:71` (the
   definition), `dicedoc.py:26` (the import) and `dicedoc.py:250` (`_head_refusals`). The
   signature does not change.
4. The tests that hold its result: `test_undice_refusals_write_nothing`'s `prose-after-block`,
   `stray-note-after-block` and `stray-note-inside-block` cases (`grep -n 'stray note' tests/dicing/test_dicing.py`
   → `:311` and `:317`).

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** One commit: `devpro/dicing/heads.py`.

### B3 — `undice` names each document in one place

**Agent.** `devpro:python-coder`.

**Finding.** R4 in `ACTIVE_PLAN_REVIEW.md`. The name `undice` writes a document under is computed
twice: `_volume_documents` sets `volume.source`, which keys the restoring map, and `undice`
computes the written path again from `volume.directory` or the tree's base name. A restored link
is right only while the two agree. They agree for every input today, so no test can fail before
the change; the change removes the second computation.

**Implements** the single home:

- `_volume_documents` sets `volume.source` on every volume it returns: the directory's base name
  plus `.md` for a volume directory, as today, and the tree directory's base name plus `.md` for a
  tree's single volume. Here the tree directory is `_volume_documents`' own parameter `out`, which
  `undice` passes `tree_dir`: `os.path.basename(os.path.normpath(out))`.
- `undice` writes each document at `os.path.join(out, volume.source)`, where `out` is `undice`'s own
  parameter, the output directory. Its `tree_base` and `name` go.
- The restoring map keeps the volumes that have a directory (`if volume.directory`), the same keys
  it holds today.
- The docstrings of `_volume_documents` and `undice` say where the name is decided.

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.** `devpro/dicing/dicedoc.py`: `_volume_documents` and `undice`.

**Facts.**

1. The first home. `sed -n 271p devpro/dicing/dicedoc.py` →
   `volume.source = posixpath.basename(directory) + ".md"`.
2. The second. `sed -n 435,436p devpro/dicing/dicedoc.py` →
   `name = os.path.basename(volume.directory) if volume.directory else tree_base` and
   `document = os.path.join(out, f"{name}.md")`. `sed -n 419p devpro/dicing/dicedoc.py` →
   `tree_base = os.path.basename(os.path.normpath(tree_dir))`.
3. The map. `sed -n 425p devpro/dicing/dicedoc.py` →
   `documents = {resolved_path(document_root, volume.source): volume.head for volume in volumes if volume.source}`.
4. Every reader of the field. `git grep -n '\.source\b' -- devpro/dicing` → `dicedoc.py:181`
   (`dice`'s refusal message, on `dice`'s own volumes), `:197` (`dice`'s map), `:271` and `:425`.
   `grep -n 'tree_base' devpro/dicing/dicedoc.py` → `:419` and `:435` only.
5. The tests that hold the written names. `test_round_trip_reproduces_the_tree`'s `omnibus` case
   (two volumes, links between them). `test_undice_restores_the_source` and
   `test_undice_reports_what_it_cannot_reproduce` (a single volume written as `out/tree.md`,
   `sed -n 408p tests/dicing/test_dicing.py` → `assert (tmp_path / "out" / "tree.md").is_file() == written`).

**The real-tree runs.** As in B1, each to `.devpro-temp/B3-<target>-before.log` and
`.devpro-temp/B3-<target>-after.log`.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- The three real-tree runs, after the change, exit 0.

**Commit.** One commit: `devpro/dicing/dicedoc.py`.

### B4 — The kanban board reads a Contents list as `undice` does

**Needs the user's decision:** Should SPEC's kanban leaf define the Contents list a move adds to and removes from as the Contents lines of the head's Contents block, which ends at its first line that is neither blank nor a Contents line (a list item that is not one included), so the board and `undice` read a head by one rule?

**Agent.** `devpro:python-coder`.

**Finding.** R3 in `ACTIVE_PLAN_REVIEW.md`. `devpro/kanban/board.py` holds a second definition of a
Contents block. `_ITEM` takes any `-`, `*` or `+` list item as a block line, and `_listing` ends the
list at the first line that is not one, a blank line included. `heads.block_end` reads blank lines
as part of the block, and ends the block at its first line that is neither blank nor a Contents
line. So a move into a head holding a stray `- a stray note` after its Contents lines writes its
new Contents line after the note. The fix gives the rule one home: `_listing` reads the block's
end from `heads.block_end`. SPEC's kanban leaf says "the list under the last `Contents:` line",
which this narrows, so the leaf changes with it.

**Precondition.** The user has said yes to the question above. The session has entered in
`ACTIVE_DESIGN.md` two entries, each headed
`### [Moves between Roadmap and Design](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md)`:
under `## SPEC delta`, one holding the four pairs below; under `## Code delta`, one holding the
`**CODE:**` paragraph and the `**TEST:**` bullet below. Their anchors are
`#moves-between-roadmap-and-design` and `#moves-between-roadmap-and-design-1`. The Code delta
entry's test review is done, and `just dev-check-design` reports `problems: 0`.

The pairs, their links written from the repository root:

**As it stands:**

```markdown
In a diced design, a **leaf** is a file other than a head file
```

**Becomes:**

```markdown
In a diced design, a head file's **Contents list** is the Contents lines of its Contents block
([the head files](PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/the-head-files.md#the-head-files)):
the block opens at its last `Contents:` line and ends at its first line that is neither blank nor
a Contents line, a list item that is not one included. The list's end is just after its last
Contents line. A **leaf** is a file other than a head file
```

**As it stands:**

```markdown
and the **full listing** is the list under the last
`Contents:` line of `entry-point.md`, where that list holds a line linking a file that is not
```

**Becomes:**

```markdown
and the **full listing** is the Contents list of `entry-point.md`, where that list holds a line
linking a file that is not
```

**As it stands:**

```markdown
is added at the end of the list under that `index.md`'s last `Contents:` line
```

**Becomes:**

```markdown
is added at the end of that `index.md`'s Contents list
```

**As it stands:**

```markdown
are added at the end of the list under the last `Contents:` line of `entry-point.md`, or in a Contents block added at its end where it has none
```

**Becomes:**

```markdown
are added at the end of the Contents list of `entry-point.md`, or in a Contents block added at its end where it has none
```

The code and the test:

```markdown
`devpro/kanban/board.py` reads a head's Contents list by the rule `undice` reads a Contents block
by: `_listing` takes the block's end from `heads.block_end`, the list ending after the block's last
Contents line, and `_ITEM`, which takes any `-`, `*` or `+` list item as a Contents line, is
deleted. Today a move into a head holding a stray `- a stray note` after its Contents lines writes
its new Contents line after the note.
```

```markdown
- **`test_a_move_adds_at_the_end_of_the_contents_list`** — new; integration through
  `devpro.kanban.board.move_to_design`. Shows: the line a move adds for a new leaf goes at the end
  of its head's Contents list, whose block ends at its first line that is neither blank nor a
  Contents line, a list item among them. Oracle: this leaf's row for a diced tree whose `## Drafts` heading opens an
  `index.md`, and *The head files*. Setup: a project root in `tmp_path` holding `ROADMAP.md`
  (`# ROADMAP`, `## General`, `### Ticket` and a line of text) and a diced design:
  `ACTIVE_DESIGN/entry-point.md`, `# Design` and a Contents block of `- [Drafts](drafts/index.md)`
  and `  - [Old](drafts/old.md)`; `ACTIVE_DESIGN/drafts/index.md`, `## Drafts` and a Contents block
  of `- [Old](old.md)` then `- a stray note`; `ACTIVE_DESIGN/drafts/old.md`, `# Old` and a line of
  text. The board is read with `read_board`, and the roadmap card titled `Ticket` is moved with
  the board's `sha256`. Asserts the move returns, and that `drafts/index.md`'s non-blank lines
  after `Contents:` are `- [Old](old.md)`, `- [Ticket](ticket.md)` and `- a stray note`, in that
  order. Fails on: reading any list item as a Contents line, the current code, which writes
  `- [Ticket](ticket.md)` after the note.
```

**Implements** the two entries the session enters, cited here as code until they exist, so
`check-links` passes meanwhile: `ACTIVE_DESIGN.md#moves-between-roadmap-and-design`, its four
pairs applied verbatim to the leaf with their links rebased to it, and
`ACTIVE_DESIGN.md#moves-between-roadmap-and-design-1`, its `**CODE:**` part and its one test. In `_listing`, `first` stays as today, the first non-blank line
after the cut. `end` is `block_end(lines, cut)` stepped back over blank lines, never past `first`.
The docstrings of `_listing`, `_items_added` and `_listed` that say "the list under the last
`Contents:` line" say "Contents list".

**Lifetime.** shipped. **Rating.** expert.

**Scope.**

- `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md`: the four pairs.
- `devpro/kanban/board.py`: the import from `..dicing.heads`, `_ITEM`, `_listing` and the three
  docstrings. `devpro/dicing/heads.py` does not change.
- `tests/kanban/test_board.py`: new, the one test.

**Facts.**

1. The second rule. `sed -n 72p devpro/kanban/board.py` →
   `_ITEM = re.compile(r" *[-*+] ")  # a list item, as a Contents block's lines are`.
   `sed -n 580p devpro/kanban/board.py` →
   `end = next((k for k in range(first, len(lines)) if not _ITEM.match(lines[k])), len(lines))`.
2. Its references. `git grep -n '_ITEM\b' -- devpro` → `board.py:72` and `:580` alone.
   `git grep -n '_listing(' -- devpro` → `board.py:572` (the definition), `:587` (`_listing_line`),
   `:597` (`_items_added`) and `:610` (`_listed`). Their signatures do not change.
3. The rule to read. `sed -n 61,68p devpro/dicing/heads.py` → `block_end(lines, start)`, which
   starts at `end = start + 1` and steps on while a line is blank or a Contents line
   (`while end < len(lines) and (not lines[end].strip() or _is_contents_line(lines[end])):`), so it
   returns the index of the block's first line that is neither, or `len(lines)`. A blank line
   neither ends the block nor counts as a list line.
4. The import. `sed -n 21p devpro/kanban/board.py` →
   `from ..dicing.heads import CONTENTS, ENTRY_POINT, HEADS, INDEX, contents_cut, contents_line, section_head, volume_head`.
5. No kanban test exists. `git grep -ln 'devpro.kanban\|move_to_design' -- tests` → nothing, exit 1.
   `tests/kanban/` does not exist.
6. The passages' targets. `git grep -n 'list under the last\|Contents list' -- PROJECT_DOCS` →
   `moves-between-roadmap-and-design.md:14` and `:39`, which hold the second and fourth from
   passages, and `:59` and `:90`, which already say "Contents list". The third from passage is on
   `:38`.

**The run that fails before the fix.** Apply the pairs, then write the test. Before editing code,
run `just test < /dev/null > .devpro-temp/B4-test-before.log 2>&1`. It exits non-zero. Its pytest
lines show exactly one failure: the new test. This package names that failure, so it is expected.
Any other failure is a Blocker. Report the run under Verification.

**The doc-set search.** After applying the pairs, run `git grep -n 'list under' -- PROJECT_DOCS`
and read each hit. Report any statement the change leaves false, without editing it.

**Done-line.** Run once, at the package's end:

- `just dev-check-design-deltas-applied` reports each of this package's four pairs `landed`, and
  `drifted: 0, conflicting: 0, problems: 0`. Where B6's entries are in the design, their pairs read
  `pending` and the run exits 1; that is expected.
- `just test` passes. Its `check-links` covers the edited leaf.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.

**Commit.** One commit:
`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md`,
`devpro/kanban/board.py` and `tests/kanban/test_board.py`.

### B5 — A refusal case for a stray line that holds a link

**Needs the user's decision:** Should the design's `test_undice_refusals_write_nothing` gain a case for a line that holds a link and text after it, `- [A](a.md) and a note`, which today's code refuses but no test holds?

**Agent.** `devpro:python-coder`.

**Finding.** R5 in `ACTIVE_PLAN_REVIEW.md`. Neither stray-line case of
`test_undice_refusals_write_nothing` holds a link. So a Contents-line test that accepts any line
opening `- [` passes every test, and would drop `- [A](a.md) and a note` with the block. The code
refuses that line today. The case guards against a later change that does not.

**Precondition.** The user has said yes to the question above. The bullet below has replaced the
`test_undice_refusals_write_nothing` bullet in [undice](ACTIVE_DESIGN.md#undice)'s `**TEST:**`
part. Its test review is done, and `just dev-check-design` reports `problems: 0`.

```markdown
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
```

**Implements** [undice](ACTIVE_DESIGN.md#undice) as the session enters it: the new case of
`test_undice_refusals_write_nothing`. Its `**CODE:**` part does not change, and no code changes.

**Lifetime.** persistent. **Rating.** mechanical.

**Scope.** `tests/dicing/test_dicing.py`: one new case function beside `_stray_note_after_block`,
and its `pytest.param` in `test_undice_refusals_write_nothing`'s list.

**Facts.**

1. The cases today. `grep -n 'stray note' tests/dicing/test_dicing.py` → `:311`
   (`_stray_note_after_block`, which inserts `- a stray note` after `(alpha/two.md)` in
   `tree/entry-point.md`) and `:317` (`_stray_note_inside_block`).
2. The code refuses the line today. No earlier burndown item edits `heads.py`'s predicate.
   `sed -n 45,58p devpro/dicing/heads.py` → `_is_contents_line`,
   which takes a line as a Contents line only where its one link is all of it after `- `
   (`return links == [item[2:]]`). The new case is expected to pass. Its failure is a Blocker
   (Kickoff).

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** One commit: `tests/dicing/test_dicing.py`.

### B6 — A path in a message opens its file from the current directory

**Needs the user's decision:** Should SPEC state that a path a dicing or check verb's message prints for a file opens that file from the verb's current directory, relative or absolute, and should `undice`'s too-deep message print its file that way rather than as a path within the document?

**Agent.** `devpro:python-coder`.

**Finding.** R6 in `ACTIVE_PLAN_REVIEW.md`. No SPEC leaf says how a path in a verb's message is
spelled, and the verbs agree on no one spelling. A path that names a file named on the command line
is that path joined to the file below it. Where the verb found its document by walking up from the
current directory, it is the project root's absolute path joined the same way. `undice`'s self-check
prints a resolved absolute path. Each of these opens its file from the current directory. One
message does not: `undice`'s too-deep message prints the file's path within its document, as in
`alpha/b/c/d/e/x.md` for `tree/alpha/b/c/d/e/x.md`.

**Precondition.** The user has said yes to the question above. The session has entered in
`ACTIVE_DESIGN.md`:

- under `## SPEC delta`, two entries, one per pair below, headed
  `### [Shared behaviors: paths in messages](PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md)`
  and `### [undice: the too-deep message](PROJECT_DOCS/SPEC/dicing-and-checks/undice.md)`. Their
  anchors are `#shared-behaviors-paths-in-messages` and `#undice-the-too-deep-message`. The
  heading text differs from the Code delta entries' so it takes none of the anchors
  `#shared-behaviors` and `#undice`, which D1, D2 and B5 cite;
- in [undice](ACTIVE_DESIGN.md#undice), the `**CODE:**` paragraph below appended to its
  `**CODE:**` part, and the bullet below in place of the
  `test_undice_reports_what_it_cannot_reproduce` bullet in its `**TEST:**` part.

The entry's test review is done, and `just dev-check-design` reports `problems: 0`.

In `PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md`, an addition:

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

In `PROJECT_DOCS/SPEC/dicing-and-checks/undice.md`:

**As it stands:**

```markdown
`undice: <document path> sits deeper than a document's last heading level`
```

**Becomes:**

```markdown
`undice: <file> sits deeper than a document's last heading level`
```

The code and the test:

```markdown
`undice`'s too-deep message prints the part's file as `undice: cannot read` prints a tree file,
`<tree-dir>/<tree path>` with `<tree-dir>` as given (`devpro/dicing/dicedoc.py:301`); `_document`
gives `_restored` what the message needs. Today it prints the part's path within its document,
which names no file from the current directory.
```

```markdown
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
```

**Implements** the two SPEC entries the session enters, cited here as code until they exist, so
`check-links` passes meanwhile: `ACTIVE_DESIGN.md#shared-behaviors-paths-in-messages` and
`ACTIVE_DESIGN.md#undice-the-too-deep-message`, each pair applied
verbatim with its links rebased to the leaf; and [undice](ACTIVE_DESIGN.md#undice) as the session
enters it: the paragraph appended to its `**CODE:**` part, and the last case of
`test_undice_reports_what_it_cannot_reproduce` as its revised bullet states it.

**Lifetime.** shipped. **Rating.** expert.

**Scope.**

- `PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md` and
  `PROJECT_DOCS/SPEC/dicing-and-checks/undice.md`: one pair each.
- `devpro/dicing/dicedoc.py`: `_restored` (its `restore_ladder` message, and what it is given) and
  `_document`.
- `tests/dicing/test_dicing.py`: `TOO_DEEP`, `_place_five_deep` and the assertion that reads the
  last case's message.

**Facts.**

1. The message. `sed -n 336,341p devpro/dicing/dicedoc.py` → `restore_ladder`, which prints
   `f"undice: {document_path} sits deeper than a document's last heading level"`.
   `sed -n 394p devpro/dicing/dicedoc.py` →
   `relative = [(_document_path(volume, path), own) for path, own in rest]`: `_restored` is given
   document paths, not tree paths. `_restored`'s one caller: `grep -n '_restored(' devpro/dicing/dicedoc.py`
   → `:316` (the definition) and `:402` (`_document`).
2. The spelling to follow. `sed -n 301p devpro/dicing/dicedoc.py` →
   `print(f"undice: cannot read {out}/{tree_path}", file=err)`. `_document` is called with
   `out=tree_dir` (`dicedoc.py:430`).
3. How `devpro/doccheck` builds its paths. `sed -n 905,923p devpro/doccheck/planform.py` →
   `find_project_root` starts from `os.path.abspath(start)`, and `document_locations` joins the
   root to the document's name. `just dev-check-design-deltas-applied` →
   `/Users/benn/projects/devpro/ACTIVE_DESIGN.md:16: landed: /Users/benn/projects/devpro/PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md`:
   absolute, with the design found by walking up.
4. The dicing side. `devpro/dicing/linkcheck.py:30` and `devpro/dicing/reassemble.py:62` →
   `path = f"{tree.out}/{s.path}"`. `undice`'s self-check builds its tree from
   `tree_root = os.path.realpath(tree_dir)` (`dicedoc.py:421`, `:508`), so its reassembly and
   link-check messages print absolute paths.
5. The test today. `grep -n 'TOO_DEEP' tests/dicing/test_dicing.py` →
   `:103: TOO_DEEP = "undice: {path} sits deeper than a document's last heading level"` and
   `:380: return TOO_DEEP.format(path="alpha/b/c/d/e/x.md")`.
6. The SPEC text. `sed -n 37p PROJECT_DOCS/SPEC/dicing-and-checks/undice.md` → the from passage,
   the one hit of `git grep -n 'document path' -- PROJECT_DOCS`.
   `grep -n 'final newline' PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md` → `:18`, the
   addition's from passage.

**The run that fails before the fix.** Apply the pairs, then write the test change. Before editing
`dicedoc.py`, run `just test < /dev/null > .devpro-temp/B6-test-before.log 2>&1`. It exits
non-zero. Its pytest lines show exactly one failure: the `five-directories-deep` case of
`test_undice_reports_what_it_cannot_reproduce`. This package names that failure, so it is
expected. Any other failure is a Blocker. Report the run under Verification.

**The message survey.** Run `git grep -n 'print(' -- devpro/dicing devpro/doccheck`. For each hit
that prints a path naming a file, report one verdict: whether, after the fix, that path opens its
file from the verb's current directory. Do not change any that does not.

**The doc-set search.** After applying the pairs, run
`git grep -n -i 'document path\|path in the document\|relative to its volume' -- PROJECT_DOCS` and
read each hit. Report any statement the change leaves false, without editing it.

**The real-tree runs.** As in B1, each to `.devpro-temp/B6-<target>-before.log` and
`.devpro-temp/B6-<target>-after.log`.

**Done-line.** Run once, at the package's end:

- `just dev-check-design-deltas-applied` exits 0 and reports `pending: 0, drifted: 0,
  conflicting: 0, problems: 0`.
- `just test` passes. Its `check-links` covers the edited leaves.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- The three real-tree runs, after the fix, exit 0.

**Commit.** One commit: `PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md`,
`PROJECT_DOCS/SPEC/dicing-and-checks/undice.md`, `devpro/dicing/dicedoc.py` and
`tests/dicing/test_dicing.py`.

## D13 — Patch version bump, 0.20.0 to 0.20.1

**Agent.** `devpro:python-coder`.

**Why patch.** D2 and D3 fix two shipped verbs to behave as SPEC already states. Of the burndown
items, B1 fixes `dice` against SPEC as written, B2 and B3 simplify code without a change of
behavior, and B5 adds a test. B4 narrows the Contents list a kanban move adds to and removes from
to the head's Contents block, and B6 states that a message's path opens its file from the current
directory and brings `undice`'s too-deep message to that. Each corrects an outcome where SPEC left
it loose. No verb gains or loses an interface, and no definition's text changes. The plan bumps
once, as a patch, whichever items land.

**Scope.** `devpro/__init__.py`'s `__version__` line alone. The version has one home there
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).
This plan carries no `Release:` line, so the bump is not a formal release, and no tag is cut.

**Precondition.** Every burndown item D12 drafts is `landed`. Where D12 drafts none, D11 and D12
are `landed`.

- Fact: `grep -n '__version__ = ' devpro/__init__.py` → `74:__version__ = "0.20.0"`.
- Edit: run `just bump-version p`, which rewrites that line to `__version__ = "0.20.1"`. Edit the
  file by no other means.

**Verification.** Render `d13-before-claude` before the bump and `d13-after-claude` after it, each
with `just render <slot>`. Then `just render-diff d13-before-claude d13-after-claude` lists exactly
four files, each under `rendered/<slot>/`: the plugin manifest,
`devpro/skills/devpro/.claude-plugin/plugin.json`; the two agents files that carry the begin
marker, `devpro/AGENTS.md` and `devpro/harness/claude/CLAUDE.md`; and the copy of the edited source
each slot carries, `devpro/skills/devpro/tools/devpro/__init__.py`. Their `diff -u` changes only
the manifest's `version` line, each agents file's begin marker line and the copy's `__version__`
line. Any other file or changed line is a Blocker: report the diff. Report the
output and the slot paths. Never run `just retake-reference`.

**Done-line.** `just test` passes, once, at the package's end. Its `check-wheel` builds and proves
the wheel at the new version.

**Commit.** `devpro/__init__.py`.
