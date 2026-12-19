# Active plan — Tests for the dicing and check verbs

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted. Each package cites the entries it implements
by their heading's anchor. The design carries its setup and its tests whole; the plan does not
restate them. The package that implements the one SPEC delta entry applies its
`**As it stands:**`/`**Becomes:**` pair verbatim. A Code delta entry's `**CODE:**` part is its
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
- **The failures D2 and D3 name, before their fixes, are the only failures this plan expects.**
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

### D12 — Post-plan burndown: draft D11's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.

## D13 — Patch version bump, 0.20.0 to 0.20.1

**Agent.** `devpro:python-coder`.

**Why patch.** D2 and D3 fix two shipped verbs to behave as SPEC already states. No verb gains or
loses an interface, and no definition's text changes.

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
