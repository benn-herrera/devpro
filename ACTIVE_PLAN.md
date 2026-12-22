# Active plan — A project install keeps its agents file to itself, `uninstall` removes an installation, and `undice` prints to stdout

Release: 0.20.2

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted at `247af88a`. Each package cites the
entries it implements by their heading's anchor; the plan does not restate them. A package that
implements a SPEC or ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**`
part is its package's code scope. The package writes the tests its `**TEST:**` part designs, as
that part designs them, and no others.

The design repeats four headings across its sections, so those anchors carry a suffix:

- `#agents-file` is the SPEC delta's, `#agents-file-1` the ARCHITECTURE delta's, and
  `#agents-file-2` the Code delta's;
- `#deployed-surfaces-uninstall`, `#undice` and `#guide-and-readme` are the SPEC delta's, and
  `#deployed-surfaces-uninstall-1`, `#undice-1` and `#guide-and-readme-1` the Code delta's.

The other anchors are unique: `#deployed-surfaces`, `#install-destination`, `#write-safety`,
`#shipped-files`, `#package-and-command`, `#spec-entry-point`, `#install-entry`,
`#renders-and-copies`, `#installing-this-repository`, `#install`, `#install-uninstall`, `#logging`,
`#architecture-entry-point` and `#subsystem-map`.

## Kickoff

**Base.** HEAD `247af88a`, clean working tree at drafting (`git status --porcelain` → nothing).
Every `file:line` below is HEAD's. A package that runs after another may find lines moved; the
quoted text and the named symbol are the locators.

**The design.** At drafting, `just dev-check-design` read `entries: 23, problems: 0`.
`just dev-check-design-deltas-applied` read
`pairs: 23, landed: 0, pending: 23, drifted: 0, conflicting: 0, problems: 0` and exited 1. The two
new leaves, *Deployed Surfaces, Uninstall* and *Install, Uninstall*, are not pairs, and that check
does not read them; P4 checks them by `diff` (P4, **Check**). P4 applies all 23 pairs and writes
both leaves. No other package applies a pair.

**Docs lag the code until P4.** P1 to P3 change behavior that `PROJECT_DOCS/` still describes the
old way until P4 lands: for example, `PROJECT_DOCS/SPEC/agents-file.md:25` ("if the global agents
file holds any marker line, the install keeps it current there"). No check reads those leaves
against the code, so no done-line fails on it.

**Symbol names are the ARCHITECTURE text's.** The ARCHITECTURE leaves P4 writes name these
symbols, so P1 and P2 create them under exactly these names: `checked_block_removal`,
`BlockRemoval`, `write_block_removal` (`devpro/install/agents_file.py`); `uninstall_target`,
`uninstall_for_harness` (`devpro/install/uninstall.py`); `write_stdout`
(`devpro/dicing/textfile.py`). The install helpers the uninstall calls are `_replaced`,
`_refuse_symlinked_install_directory`, `_every_entry_below`, `_installs_agents_file`,
`_is_project_install_of_a_nested_plugin`, `_is_our_harness_file` and `is_the_running_copy`. Through
P4, each helper keeps its name (B6 renames three and replaces the uninstall's calls to three more, with the leaf that names them), because the *Install, Uninstall* leaf and
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` name them so
(`git grep -l '_is_our_harness_file' -- PROJECT_DOCS` →
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`). The uninstall imports each helper from
`install.py`. No second copy exists. Do not move a helper into `install_target.py`:
`PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:186` states that `install_target.py` imports no install
module.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte. A block's links are written relative to the repository root; rebase
each to its target leaf's directory and keep its `#fragment` exactly
([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
Then run the doc-set search P4 names
([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)).

**Reference retakes.** P1, P2, P3 and B4 to B7 each edit `devpro/`, so each changes rendered output. After
the session accepts each of them, and before the next package is dispatched, the session:

1. from the project root, runs `just render`, then
   `just render latest-gemma --family=gemma-4 --config-file="$PWD/devtools/reference-maps/claude.toml"`;
2. runs `just render-diff` and `just render-diff reference-gemma latest-gemma`, and reads both
   against the package's **Expected render-diff** list. Each listed path is below the slot's
   `devpro/skills/devpro/`, as `render-diff` prints it. A file outside the list differing is a
   finding, which the session raises before the retake;
3. runs `just retake-reference`
   ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).

`rendered/` is untracked (`git check-ignore -v rendered/latest` → `.gitignore:15:rendered/`), so a
retake commits nothing. P4, B1 to B3, B8 and B9 edit nothing under `devpro/` and need no retake.

**Battery cost.** `just test` runs pytest, then bun, `check-links` and `check-wheel`; at drafting
pytest's base run read `252 passed in 4.18s`. `just lint` takes about 2 s, `just sweep-python` under
1 s, and each document check about 0.2 s. Only P1, P2, B4, B5 and B6 add or change tests. Each executor reports the
measured time beside each run and pytest's own `N passed in X.XXs` line; the count is reported, not
held to a figure.

**A check for new behavior is seen to fail.** Each package's **Check** names the command that shows
its new behavior, the non-trivial failure it gives while the change is incomplete, and the edit
before which the executor observes that failure. The executor reports the observed output.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. The done-line
  runs once, at the package's end, apart from observing the failure the **Check** requires.
- **A failing test this package does not state it changes is a Blocker.** Report the test, the
  assertion or record it failed on, and what the code did. Do not edit code or the test to make it
  pass.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **The real `ACTIVE_*` documents stay untouched.** Record `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md`
  at the package's start, before any recipe run, and again after the done-line run. The two outputs
  match. Report both.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No agent edits or stages `ACTIVE_PLAN_STATUS.md`. The
  session alone writes the status table. Scratch goes under `.devpro-temp/` only.
- **Commits.** No executor commits or stages anything. The executor leaves its edits in the
  working tree and reports. The session audits the package's diff, then commits the package's work
  in one commit, together with the package's status row: the paths the package's **Commit** line
  names and `ACTIVE_PLAN_STATUS.md`. A package that reports a Blocker is not committed, and its
  edits stay in place.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.

**Landing.** The plan lands once the last burndown item's row is `landed`. The landing commit is
the session's. It runs `just bump-version p`, so `devpro/__init__.py`'s `__version__` moves from
`0.20.1` to `0.20.2` (`grep -n __version__ devpro/__init__.py` →
`73:__version__ = "0.20.1"`; `git tag --sort=-creatordate | head -1` → `v0.20.1`), and carries that
one edit ([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).
It deletes `ACTIVE_DESIGN.md`, `ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md` and
`ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs over that landing commit: `just test`, then
`just lint`, then `just sweep-python`
([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)). The user cuts the
release tag; no package runs `just tag`.

## Order

All packages share one build: `just test` runs pytest over all of `tests/` and `check-links` over
`PROJECT_DOCS/` and the top-level `*.md`, and `just lint` covers `tests/`, `devpro/` and
`devtools/`. They run serially, in the order below, each after the one before it lands and, where
it edits `devpro/`, its reference is retaken. No two packages run at once; P5's three reviewers
run at once, under the cap of 4.

P1 deletes the global-placement branch outright: its job goes away, so there is no replacement to
show first. B1 to B3 sit in the burndown section and run before P5, so the review reads the
corrected documents. B4 to B9 are P5's items, drafted by P6. B4, B5 and B6 each add or change tests in
`tests/install/test_install.py`; B6 runs after B4 because both edit `uninstall_target` and B6's
leaf states what B4 leaves; B8 runs after B5 because it states the redirect refusals B5 makes hold
in both branches; B9 runs after B8 because the two share one search's after answer.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| P1 | `devpro uninstall`, and a project install keeps its block to itself | shipped | expert | first |
| P2 | `undice` to stdout | shipped | expert | after P1 lands and its reference is retaken |
| P3 | The guide and the docdicer skill name the new verbs | shipped | expert | after P2 lands and its reference is retaken |
| P4 | Apply the SPEC and ARCHITECTURE deltas | persistent | mechanical | after P3 lands and its reference is retaken |
| B1 | The runner include line on a missing `import?` path | persistent | expert | after P4 lands |
| B2 | Mage's install directory in Plugins | persistent | expert | after B1 lands |
| B3 | Repo Layout's `tests/` entry | persistent | expert | after B2 lands |
| P5 | Post-plan review of P1 to P4 | persistent | expert | after B3 lands |
| P6 | Post-plan burndown: draft P5's items | persistent | expert | after P5 lands |
| B4 | The uninstall keeps a shared block for a tree standing at its project | shipped | expert | after P6 lands |
| B5 | The uninstall confines an agents-file redirect as the install does | shipped | expert | after B4 lands and its reference is retaken |
| B6 | The install–uninstall seam: public helpers, one decision each, the uninstall's own words | shipped | expert | after B5 lands and its reference is retaken |
| B7 | The guide states what the uninstall does and how to supersede an install | shipped | expert | after B6 lands and its reference is retaken |
| B8 | Project documents: removed mechanisms, the uninstall's refusals, the legacy Mage directory | persistent | expert | after B7 lands and its reference is retaken |
| B9 | README drops the legacy Mage directory | shipped | mechanical | after B8 lands |

## P1 — `devpro uninstall`, and a project install keeps its block to itself

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: a new module, and the install's managed-path and helper
wiring are the executor's to fit.

**Implements**

- [Agents File](ACTIVE_DESIGN.md#agents-file-2), the Code delta entry. Its `**TEST:**` part is none.
- [Deployed Surfaces, Uninstall](ACTIVE_DESIGN.md#deployed-surfaces-uninstall-1), the Code delta
  entry: its `**CODE:**` part, and the six new tests and one changed test its `**TEST:**` part
  designs.
- The behavior they implement is stated by
  [Deployed Surfaces, Uninstall](ACTIVE_DESIGN.md#deployed-surfaces-uninstall) and
  [Install, Uninstall](ACTIVE_DESIGN.md#install-uninstall), and the refusal's remedy by
  [Install destination](ACTIVE_DESIGN.md#install-destination); read all three, apply none (P4
  does).

**Scope.**

- `devpro/install/agents_file.py`: delete `FollowedAgentsFile` (`:299`), `checked_followed_agents_file`
  (`:312`), `write_followed_agents_file` (`:337`), `_held_plugin` (`:255`) and the module docstring's
  paragraph at `:21` to `:23` ("A project install keeps the block in one place …"); turn
  `ProjectCopyRemoval` (`:264`) and `_checked_project_copy_removal` (`:280`) into `BlockRemoval` and
  `checked_block_removal`; add `write_block_removal`.
- `devpro/install/install.py`: `install` (`:495`, its `global_dir` parameter and its docstring's
  sentence on it at `:511`, and its calls at `:578` to `:584` and `:617`), `_install_managed_paths`
  (`:649`, its docstring included), `preflighted_install` (`:729`, `global_dir=bases[3]` at
  `:756`), the imports at `:68` to `:72`, and `_refuse_beside_user_level_plugin`'s remedy (`:482`).
- `devpro/install/uninstall.py`: new.
- `devpro/cli.py`: the `uninstall` verb's parser, beside `install`'s (`:110`), and its dispatch in
  `_run`, beside `install`'s (`:177`). It takes the design's argv alone —
  `TARGET [--harness=NAME] [--subdir=DIR] [--dry-run]` — and reads no settings file: the installed
  trees, not the settings, say what it acts on.
- `devpro/preflight.py`: `run_preflighted` (`:282`) takes the verb's wording for its dry-run header
  (`:303`); its module docstring at `:5` where it stops being true.
- `devpro/__init__.py`: the module docstring's `install/` entry (`:26` to `:29`) names
  `uninstall.py`, and its Usage block (`:42` onward) gains the `devpro uninstall` line in the
  design's argv.
- `tests/install/test_install.py`: the six new tests, and `test_install_refusals_write_nothing`
  (`:185`) changed and renamed as the entry designs.

**Facts.** Run each search at the package's start and report its answer against the one below.

1. The deleted branch's sites. `git grep -n -e FollowedAgentsFile -e checked_followed_agents_file -e write_followed_agents_file -e _held_plugin -e global_dir -- devpro tests`
   → `devpro/install/agents_file.py` (`:21`, `:255`, `:299` to `:338`) and
   `devpro/install/install.py:68`, `:70`, `:72`, `:503`, `:511`, `:578` to `:584`, `:617`, `:692`
   to `:705`, `:756`. No file under `tests/`. After: nothing.
2. The renamed pair's sites. `git grep -n -e ProjectCopyRemoval -e _checked_project_copy_removal -- devpro tests`
   → `devpro/install/agents_file.py:264`, `:280`, `:289`, `:304`, `:334`. After: nothing; the new
   names stand in `agents_file.py` and `uninstall.py`.
3. The messages this package changes, and their pins. `git grep -n -e 'remove the user-level plugin' -e 'the install would change these files' -e 'removed the devpro block from' -- devpro tests`
   → `devpro/install/install.py:482`, `devpro/preflight.py:303`,
   `devpro/install/agents_file.py:346`. No test pins any of them. The install's dry-run header stays
   word for word as it is.
4. The fixtures and helpers the new tests use stand: `shared_install` and `snapshot`
   (`tests/install/conftest.py:66`, `:47`), `scratch_home` (`:29`), `_copied`, `_group` and
   `_marker_lines` (`tests/install/test_install.py:25`, `:37`, `:46`), `run_verb` and `logged`
   (`tests/conftest.py:39`, `:24`).
5. The tests that pin behavior this package keeps: `test_project_agents_file_holds_one_block_read_through_a_redirect`
   (`tests/install/test_install.py:370`), `test_rerun_is_up_to_date_and_touches_nothing` (`:61`),
   `test_mage_install_keeps_the_agents_file_and_removes_a_stray` (`:376`) and
   `test_two_harness_dry_run_reports_a_left_store_once` (`:81`). They pass unchanged.
6. The refusal parametrization. `sed -n 183p tests/install/test_install.py` →
   `    ids=["missing-target", "unexpanded-home", "subdir-outside", "two-harnesses", "no-harness", "linked-install-dir"],`.
7. The signatures this package changes, and every caller. `git grep -n -e 'run_preflighted(' -e '[^_a-z]install(' -e '_install_managed_paths(' -- devpro tests devtools | grep -v 'def '`
   → `devpro/install/install.py:746`, `:747`, `:749` (`preflighted_install`), and
   `devpro/preflight.py:175`, `:301` (calls of the `install` callback parameter, not of
   `install.install`). No test calls any of them directly.
8. The `plugin` the uninstall resolves with. `sed -n 813p devpro/install/install.py` →
   `    resolved = resolve_install_target(target, harness=harness, plugin=NAME, subdir=subdir)`.
   The install passes `components.NAME`, the one plugin name, not a settings value; the uninstall
   passes the same `NAME` for each harness it resolves, so the two verbs agree on every directory.

**Check.** `just test -k test_project_uninstall_removes_the_plugin_and_the_block`. Write the test
first. Then add the verb, `uninstall.py` and the install directory's removal, and run the check
before adding the block removal (`checked_block_removal`'s call and `write_block_removal`). It
fails on the dry run's assertion that the `changed:` group lists `AGENTS.md`: the dry run reports
the plugin directory's removal and no change to `AGENTS.md`. A failure on collection, an import, a missing
verb or a name is the trivial failure: carry the change on until it fails on that assertion. Then
add the block removal; the done-line run shows it passing.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest passes,
   the six new tests and the renamed one among them; report its count. Read the sweep's list. For each
   pair that names a file this package changed, give a verdict: one idea, or not.
2. The searches in facts 1 and 2 return their after answers.

**Expected render-diff.** In both pairs: `tools/devpro/cli.py`, `tools/devpro/preflight.py`,
`tools/devpro/install/install.py`, `tools/devpro/install/agents_file.py`, and
`tools/devpro/__init__.py`, and `tools/devpro/install/uninstall.py` on the `latest` side only.

**Commit.** The session commits `devpro/install/agents_file.py`, `devpro/install/install.py`,
`devpro/install/uninstall.py`, `devpro/cli.py`, `devpro/preflight.py`, `devpro/__init__.py` and
`tests/install/test_install.py`.

## P2 — `undice` to stdout

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: the stdout path threads the self-check and the link
root through `undice`, where a wrong root shows only as a failed self-check.

**Implements**

- [undice](ACTIVE_DESIGN.md#undice-1), the Code delta entry: its `**CODE:**` part, and the two new
  tests and two changed tests its `**TEST:**` part designs. The behavior is stated by
  [undice](ACTIVE_DESIGN.md#undice) and [Logging](ACTIVE_DESIGN.md#logging); read both, apply
  neither (P4 does).

**Scope.**

- `devpro/dicing/cli.py`: the `out` argument's help (`:87`) and the `undice` dispatch (`:120` to
  `:123`).
- `devpro/dicing/dicedoc.py`: `undice` (`:405` to `:453`).
- `devpro/dicing/textfile.py`: new `write_stdout`, beside `join_lines` (`:47`) and `write_lines`
  (`:51`).
- `tests/dicing/test_dicing.py`: the two new tests, `test_undice_refusals_write_nothing` (`:345`)
  and `test_undice_reports_what_it_cannot_reproduce` (`:433`).
- `devtools/scripts/_lint-stream-writes.sh`: the search's pathspecs (`:12`) gain
  `':!devpro/dicing/textfile.py'`, and its header comment (`:2` to `:6`) names that file as the
  third writer outside the logging layer, the document `undice` prints to stdout, as the
  [Logging](ACTIVE_DESIGN.md#logging) entry states it.
- `justfile:240`, the comment above `_lint-stream-writes`
  ("A direct `stdout`/`stderr` write under `devpro/` fails the lint; the script states the
  search."), kept true of the carve-out.

**Facts.** Run each search at the package's start and report its answer against the one below.

1. `undice` has one caller. `git grep -n -e 'import undice' -e 'undice(' -- devpro devtools tests | grep -v 'def test_'`
   → `devpro/dicing/cli.py:121`, `:123`, and the definition `devpro/dicing/dicedoc.py:405`.
2. The dicing streams are already reconfigured. `sed -n 107p devpro/dicing/cli.py` →
   `        stream.reconfigure(encoding="utf-8", errors="surrogateescape")`.
3. `log.console_to_stderr` stands at `devpro/log.py:142`; its one other caller is
   `devpro/profiler/cli.py` (`git grep -l console_to_stderr -- devpro` → `devpro/log.py`,
   `devpro/profiler/cli.py`).
4. The fixtures and helpers the tests use stand in `tests/dicing/test_dicing.py`: `MONOLITH`
   (`:19`), `test_bytes_survive_dice_and_undice` (`:22`), `_contents` (`:73`), `OMNIBUS_A` (`:147`),
   `OMNIBUS_B` (`:161`), `RESTORE_SOURCE` (`:171`), `_write_notes` (`:215`),
   `test_undice_restores_the_source` (`:274`), `_prose_after_block` (`:305`); and `cli_status` in
   `tests/conftest.py:11`.
5. The refusal test's run. `sed -n 356p tests/dicing/test_dicing.py` →
   `    status, _, err = run_verb(["undice", "tree", "out"])`.

**Check.** `just test -k test_undice_to_stdout_prints_the_source`. Write the test first and run the
check before any edit under `devpro/dicing/`. Undice takes `-` as a directory and runs: the test
fails on the assertion that stdout equals `RESTORE_SOURCE`. A failure on collection or a name is the
trivial failure: fix the test until it fails on that assertion. Then make the code edits; the
done-line run shows it passing.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest passes;
   report its count. `just lint` passes with `write_stdout` in place. Read the sweep's list. For each pair that names a file this package changed, give a
   verdict: one idea, or not.
2. `just test-undice-spec` exits 0: undice to a directory still works on a real tree.

**Expected render-diff.** In both pairs: `tools/devpro/dicing/cli.py`,
`tools/devpro/dicing/dicedoc.py` and `tools/devpro/dicing/textfile.py`.

**Commit.** The session commits `devpro/dicing/cli.py`, `devpro/dicing/dicedoc.py`,
`devpro/dicing/textfile.py`, `tests/dicing/test_dicing.py`,
`devtools/scripts/_lint-stream-writes.sh` and `justfile`.

## P3 — The guide and the docdicer skill name the new verbs

**Agent.** `devpro:prompt-engineer`.

**Lifetime.** shipped. **Rating.** expert: the guide entry states what each passage says, and the
wording is the executor's.

**Implements**

- [Guide and README](ACTIVE_DESIGN.md#guide-and-readme-1) and
  [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map), the Code delta entries. Each `**TEST:**` part is
  none. The guide follows [Guide and README](ACTIVE_DESIGN.md#guide-and-readme),
  [Deployed Surfaces, Uninstall](ACTIVE_DESIGN.md#deployed-surfaces-uninstall) and
  [Install destination](ACTIVE_DESIGN.md#install-destination) as the design words them.

**Scope.**

- `devpro/definitions/skills/guide.py`: *Global setup* (`:108` to `:124`), a new `## Uninstalling`
  section directly after it, *The agents file*'s first bullet (`:131` to `:135`), and
  *Install refusals* (`:190` onward: the user-level plugin bullet at `:198` to `:200`, and the
  uninstall's refusals added).
- `devpro/definitions/skills/docdicer.py`: the *Undice* bullet of *When* (`:26` to `:30`), one
  sentence after "It writes into a directory you name, which must be absent or empty."

**Facts.**

1. The stale guide text. `git grep -n -e 'no devpro verb uninstalls' -e 'keeps the block in one place' -- devpro/definitions`
   → `devpro/definitions/skills/guide.py:122`, `:131`. After: nothing.
2. The global-file wording left after the edit. `git grep -n 'global agents file' -- devpro/definitions/skills/guide.py`
   → `:116`, `:131`, `:134`. After: only sentences about a user-level install.
3. No test pins the guide's or the skill's wording. `git grep -n -e 'no devpro verb' -e 'absent or empty' -- tests`
   → nothing.

**Check.** None: the edits are instruction text no check observes. The done-line's render-suite
tests (`test_no_prompt_repeats_a_passage`, `test_no_rendered_definition_passes_the_line_cap`) hold
the rendered skills.

**Done.** Run these once, after the last edit: the checkpoint gate, `just test`, then `just lint`,
then `just sweep-python`. pytest passes; report its count. Read the sweep's list. For each pair that
names a file this package changed, give a verdict. Report the searches in facts 1 and 2 with their
after answers.

**Expected render-diff.** In both pairs: `skills/guide/references/installing.md`,
`skills/docdicer/SKILL.md`, `tools/devpro/definitions/skills/guide.py` and
`tools/devpro/definitions/skills/docdicer.py`.

**Commit.** The session commits `devpro/definitions/skills/guide.py` and
`devpro/definitions/skills/docdicer.py`.

## P4 — Apply the SPEC and ARCHITECTURE deltas

**Agent.** `devpro:prompt-engineer`.

**Lifetime.** persistent. **Rating.** mechanical: every block is given, and the searches are
enumerated; a hit the searches leave is reported, not rewritten.

**Implements**

- Every SPEC delta entry: [Agents File](ACTIVE_DESIGN.md#agents-file),
  [Deployed Surfaces](ACTIVE_DESIGN.md#deployed-surfaces),
  [Deployed Surfaces, Uninstall](ACTIVE_DESIGN.md#deployed-surfaces-uninstall),
  [Install destination](ACTIVE_DESIGN.md#install-destination),
  [Write Safety](ACTIVE_DESIGN.md#write-safety), [Shipped files](ACTIVE_DESIGN.md#shipped-files),
  [Package and Command](ACTIVE_DESIGN.md#package-and-command),
  [SPEC entry point](ACTIVE_DESIGN.md#spec-entry-point),
  [Guide and README](ACTIVE_DESIGN.md#guide-and-readme), [undice](ACTIVE_DESIGN.md#undice).
- Every ARCHITECTURE delta entry: [Agents File](ACTIVE_DESIGN.md#agents-file-1),
  [Install entry](ACTIVE_DESIGN.md#install-entry),
  [Renders and copies](ACTIVE_DESIGN.md#renders-and-copies),
  [Installing this repository](ACTIVE_DESIGN.md#installing-this-repository),
  [Install](ACTIVE_DESIGN.md#install), [Install, Uninstall](ACTIVE_DESIGN.md#install-uninstall),
  [Logging](ACTIVE_DESIGN.md#logging),
  [ARCHITECTURE entry point](ACTIVE_DESIGN.md#architecture-entry-point).

**Scope.**

- The pairs' target leaves: `PROJECT_DOCS/SPEC/agents-file.md`,
  `PROJECT_DOCS/SPEC/deployed-surfaces/index.md`,
  `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`, `PROJECT_DOCS/SPEC/write-safety.md`,
  `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`, `PROJECT_DOCS/SPEC/package-and-command.md`,
  `PROJECT_DOCS/SPEC/entry-point.md`, `PROJECT_DOCS/SPEC/guide-and-readme.md`,
  `PROJECT_DOCS/SPEC/dicing-and-checks/undice.md`, `PROJECT_DOCS/ARCHITECTURE/agents-file.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/index.md`, `PROJECT_DOCS/ARCHITECTURE/logging.md`,
  `PROJECT_DOCS/ARCHITECTURE/entry-point.md`.
- The new leaves: `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`, holding the fenced text at
  `ACTIVE_DESIGN.md:86` to `:132`, and `PROJECT_DOCS/ARCHITECTURE/install/uninstall.md`, holding the
  fenced text at `ACTIVE_DESIGN.md:449` to `:476`, each byte for byte with a final newline.
- `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`, the *Install machinery* paragraph (`:179` to
  `:186`), which lists the install modules and their imports and has no `uninstall.py`. This is the
  doc-set search's scheduled fix, made in this package so the commit that carries the uninstall's
  documents carries it too. Two edits, nothing else: after "`agents_file.py` checks and writes the
  agents file (Agents File)." insert " `uninstall.py` removes an installation (Install,
  Uninstall)."; and replace "`install.py` imports all of them." with "`install.py` imports all of
  them but `uninstall.py`; `uninstall.py` imports <the install modules>.", where
  `<the install modules>` lists, in the paragraph's form, the install-package modules that
  `git grep -n -E '^(from|import) ' -- devpro/install/uninstall.py` shows it imports.
- No other file. A pair's links: the four contents-entry pairs (Deployed Surfaces, SPEC entry
  point, Install, ARCHITECTURE entry point) hold root-relative links, rebased as *Applying a delta*
  directs — `uninstall.md` in each `index.md`, `deployed-surfaces/uninstall.md` and
  `install/uninstall.md` in the two entry points.

**Facts.** Run each search at the package's start and report its answer against the one below.

1. The replaced wording. `git grep -n -e checked_followed_agents_file -e write_followed_agents_file -e _checked_project_copy_removal -e global_dir -e 'no devpro verb uninstalls' -e 'moving its content into' -- PROJECT_DOCS`
   → `PROJECT_DOCS/ARCHITECTURE/agents-file.md:29`, `:30`, `:31`, `:43`, `:47`, `:63`;
   `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md:45`;
   `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:121`, `:138`;
   `PROJECT_DOCS/SPEC/guide-and-readme.md:35`; `PROJECT_DOCS/SPEC/agents-file.md:48`. After:
   nothing.
2. The rule in other words: a project install keeping the block in the global agents file.
   `git grep -n -e 'global agents file' -e 'project copy' -e 'in one place' -- PROJECT_DOCS` → at
   drafting, hits in `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/plugin-membership-has-one-home.md`
   (plugin membership, not the agents file), `PROJECT_DOCS/ARCHITECTURE/agents-file.md`,
   `PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md`,
   `PROJECT_DOCS/SPEC/agents-file.md`, `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`,
   `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` and `PROJECT_DOCS/SPEC/write-safety.md`.
   After: read each remaining hit; one that still says a project install writes or reads the global
   agents file is reported, with its `file:line`, not rewritten.
3. The symbols the applied ARCHITECTURE text names exist in the code P1 and P2 landed.
   `git grep -n -w -e checked_block_removal -e BlockRemoval -e write_block_removal -e uninstall_target -e uninstall_for_harness -e write_stdout -- devpro`
   → at least one definition of each. A name with no definition is a Blocker.
4. No link in the two new leaves, so neither needs rebasing. `sed -n 86,132p ACTIVE_DESIGN.md | grep -c ']('`
   → `0`; `sed -n 449,476p ACTIVE_DESIGN.md | grep -c ']('` → `0`.
5. The subsystem map's install modules. `git grep -n 'uninstall.py' -- PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`
   → nothing. After: the two edits **Scope** gives.

**Check.** Two checks, each observed failing before the edit that completes it:

1. `just dev-check-links`. Write the two new leaves first and run it before applying the four
   contents-entry pairs: it fails, reporting each new leaf as a document no listing reaches. Then
   apply the pairs.
2. `just dev-check-design-deltas-applied` reads `pending: 23` and exits 1 before the first pair is
   applied.

The new leaves are checked by `diff <(sed -n 86,132p ACTIVE_DESIGN.md) PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`
and `diff <(sed -n 449,476p ACTIVE_DESIGN.md) PROJECT_DOCS/ARCHITECTURE/install/uninstall.md`,
each printing nothing.

**Edits.**

1. Write the two new leaves.
2. Apply the 23 pairs, as *Applying a delta* directs.
3. The doc-set search: rerun facts 1 to 3 and read each hit against its after answer.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 23, landed: 23` and exits 0.
2. `just dev-check-design` reads `problems: 0`.
3. `just dev-check-links` passes.
4. The two `diff` commands above print nothing.

**Commit.** The session commits the 16 target leaves, the 2 new leaves and
`PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`, as **Scope** names them.

## P5 — Post-plan review of P1 to P4

**Lifetime.** persistent. **Rating.** expert.

- **Reviewers.** The post-plan reviewers for what P1 to P4 changed substantively, three at once:
  - `devpro:python-coder`: P1's and P2's changes under `devpro/` and `tests/`;
  - `devpro:architect`: the install and uninstall structure after P1, and the applied SPEC and
    ARCHITECTURE passages as claims about the code;
  - `devpro:prompt-engineer`: P3's guide and docdicer text, read as rendered in
    `rendered/reference-claude` and `rendered/reference-gemma` after P3's retake, the applied
    project-document passages, and B1 to B3's corrections.

  Each reviewer gets the project documents and the design, not this plan, and writes their own
  review under `.devpro-temp/`. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes P1 to P4 and B1 to B3 landed, judged against the project documents and
  fitness for purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp' ':!ACTIVE_PLAN_STATUS.md'` is taken before the
    reviewers are dispatched and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with P5's status row, which the session writes.

## Post-plan burndown

B4 to B9 are drafted from `ACTIVE_PLAN_REVIEW.md`, one per root-cause group or merged group it
names (R1 to R7), each citing its group. B1 to B3 are document fixes the session held independent
of the review, each a fact found while the design was drawn up. The Kickoff's rules, its
**Commits** paragraph and its **Dispatch** paragraph apply to every item. B4 to B9's `file:line`
references are at `839cb3ad`; a package that runs after another may find lines moved, and the
quoted text and the named symbol are the locators. R8 has no item: Repo Layout's `tests/` entry
stays, since every layout entry lists its files that way and no check reads any part of the layout.

P6's work is one `devpro:architect` dispatch, which drafts the review's items from
`ACTIVE_PLAN_REVIEW.md` as packages under this section. P6 is done when each of those items stands
as a package with its own status row and `just dev-check-plan` reads `problems: 0`.

Every item that edits a document, B6 to B9, holds to one standard: a removed mechanism leaves no statement that
it is absent, and text never bans behavior that nothing in the code or the documents suggests. Each
such sentence is deleted, or rewritten to what the system does; no replacement says a thing is not
handled.

For each of B1 to B3, the fix is to establish which side is current and correct the other:
`git log --format='%h %ad %s' --date=short -- <each side's file>` on both sides, then the code, the
test or the tool's own documentation the side's claim is about. Where the document is found current
and code or a test is the side to correct, that is out of scope: report it as a Blocker with what
you established, and edit nothing. Each of B1 to B3 edits only `PROJECT_DOCS/` leaves, changes no test, and
leaves `ACTIVE_DESIGN.md` untouched.

### P6 — Post-plan burndown: draft P5's items

### B1 — The runner include line on a missing `import?` path

**Agent.** `devpro:prompt-engineer`. **Lifetime.** persistent. **Rating.** expert: which statement
holds is the executor's to establish.

**Fact.** `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md` states both that a runner include line
does nothing where the snippets are absent (`:70`, "The line does nothing where the snippets are
absent: `import? '<path>'`") and that `just` refuses a missing `import?` path (`:75` to `:76`, "its
`import?` path missing under `just`, which refuses a missing `import?` path rather than passing
it").

**Scope.** `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`, the false one of the two statements.
What `just` does with a missing `import?` path is established from the `just` manual for the
version `just --version` reports, or a probe justfile under `.devpro-temp/`; report which, and its
answer. The *Uninstall* leaf P4 wrote relies on the first statement
(`git grep -n 'a line does nothing where its snippets are absent' -- PROJECT_DOCS` →
`PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`); where the first statement is the false one,
that is a Blocker: report it, and edit nothing.

**Done.** `just dev-check-links` passes.

**Commit.** The session commits `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`.

### B2 — Mage's install directory in Plugins

**Agent.** `devpro:prompt-engineer`. **Lifetime.** persistent. **Rating.** expert: which statement
holds is the executor's to establish, and the paragraphs that rest on it are the executor's to
find.

**Fact.** `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md:89` to `:90` names mage's install
directory as `Mage/Skills` itself ("under mage the install directory is `Mage/Skills` itself").
`PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md:22`'s table row gives mage's harness
directory for a `Mage/Skills` target as `<target>/devpro`, and
`tests/install/test_install.py::test_mage_install_keeps_the_agents_file_and_removes_a_stray`
(`:376`) installs into `Mage/Skills` and reads the agents file and the removed stray inside
`Mage/Skills/devpro/`.

**Scope.** `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`: the install-directory paragraph
(`:89` to `:95`, its `Mage/Skills/CLAUDE.md` included) and any paragraph after it that rests on the
same claim, such as the legacy `~/Mage/Skills/kbase/` paragraph (`:97` onward). Establish what the
install does from `devpro/install/install_target.py` (`resolve_install_target`) and the test.

**Done.** `just dev-check-links` passes.

**Commit.** The session commits `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`.

### B3 — Repo Layout's `tests/` entry

**Agent.** `devpro:prompt-engineer`. **Lifetime.** persistent. **Rating.** expert: the entry's
lines are the executor's to write from what `tests/` holds.

**Fact.** `PROJECT_DOCS/ARCHITECTURE/repo-layout.md:45` calls `tests/` "the placeholder suite", and
`:46` lists `test_placeholder.py`, "one trivial Python test". `tests/` holds the project's test
suite: `git ls-files tests` lists `tests/conftest.py`, `tests/logcheck.py`, `tests/test_log.py`,
`tests/test_logcheck.py` and the subdirectories `dashboard/`, `dicing/`, `install/`, `profiler/` and `render/`, and no
`test_placeholder.py`.

**Scope.** `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`, the `tests/` entry (`:45` to `:48`), in the
form the layout's other entries take. `placeholder.test.ts` and `tsconfig.json` stand
(`git ls-files tests/placeholder.test.ts tests/tsconfig.json` → both).

**Done.** `just dev-check-links` passes.

**Commit.** The session commits `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`.

### B4 — The uninstall keeps a shared block for a tree standing at its project

**Agent.** `devpro:python-coder`. **Lifetime.** shipped. **Rating.** expert: where the standing
judgment is computed, and its shape in `uninstall.py`, are the executor's.

**Findings.** `ACTIVE_PLAN_REVIEW.md`, R1 and R5. R5's test needs this package's test file and
commit, so it is folded in.

**Fix.** Code against `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:25-27` and
`PROJECT_DOCS/ARCHITECTURE/install/uninstall.md:26-28`, which stay as written. A block in a project
root's agents file is kept where another harness has an installed tree at that project root once
the trees this run removes, up to and including this one, are gone. The trees that can keep it are
found at that project root: each harness resolved by
`resolve_install_target(<the tree's project_root>, harness=<name>, plugin=NAME, subdir=None)`, as an
install into the project root resolves it, and kept where `_has_installed_tree` holds. The trees the
run removes are still resolved at TARGET with `--subdir` as given.

**Scope.**

- `devpro/install/uninstall.py`: `uninstall_target` (`:72` to `:95`) and `uninstall_for_harness`
  (`:98` to `:127`), where the standing trees are found and compared.
- `tests/install/test_install.py`: the two new tests below.
- No other file.

**Facts.** Run each at the package's start and report its answer against the one below.

1. The standing trees come from TARGET alone. `sed -n 80,84p devpro/install/uninstall.py` →
   `def resolved(name: str) -> InstallTarget:`, `return resolve_install_target(target, harness=name, plugin=NAME, subdir=subdir)`,
   a blank line, `trees = [found for found in map(resolved, sorted(harnesses())) if _has_installed_tree(found)]`,
   `run = trees if harness is None else [tree for tree in trees if tree.harness == harness]`.
2. The comparison. `sed -n 105p devpro/install/uninstall.py` →
   `    if block is not None and any(_agents_file(other) == block for other in standing):`.
3. Resolved targets compare by value. `sed -n 31,32p devpro/install/install_target.py` →
   `@dataclass(frozen=True)`, `class InstallTarget:`.
4. A harness directory as TARGET resolves to itself under its parent as project root.
   `sed -n 165,167p devpro/install/install_target.py` →
   `    elif not selected.is_harness_dir_plugin and _is_own_dir(target, selected):`,
   `        harness_dir = target`, `        project_root = target.parent`.
5. No test runs a successful `--subdir`. `git grep -n -- '--subdir' -- tests/install/test_install.py`
   → `tests/install/test_install.py:154` alone, the refusal case.
6. The fixtures and helpers the tests use stand: `shared_install`, `snapshot` and
   `expect_left_store` (`tests/install/conftest.py:66`, `:47`, `:38`); `_copied` (`:26`),
   `PROJECT_PLUGIN` (`:420`) and `_without_block` (`:423`) in `tests/install/test_install.py`;
   `expect_one` (`tests/logcheck.py:68`); `run_verb` (`tests/conftest.py:39`).

**Test entry.**

**TEST:**

1. New: `test_uninstall_through_a_harness_directory_keeps_the_shared_block`, parametrized over how
   the run names each tree: id `harness-dir`, `uninstall <copy>/.claude` then
   `uninstall <copy>/.opencode`; id `subdir`, `uninstall <copy> --subdir=.claude` then
   `uninstall <copy> --subdir=.opencode`.
   - Behavior: a block that an installed tree of another harness, left standing after the run, keeps
     in the same file stays with that tree, and goes with the last tree that keeps it
     (`PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:25-27`).
   - Tier: integration, through the `devpro uninstall` verb by `run_verb`; no helper is called.
   - Oracle: that SPEC sentence; `AGENTS.md`'s bytes read before the first uninstall, and
     `_without_block` of its text.
   - Setup: `_copied(shared_install, tmp_path)`, `HOME` set to `shared_install.home`, `<copy>/.opencode/`
     made and `install <copy> --harness=opencode` run, expecting its declined-include-line and
     left-store warnings as `test_uninstall_removes_every_installed_tree_and_narrows_to_one_harness`
     does. That test keeps TARGET at the project root on every run, so the scenario is new to the
     suite; the setup is the shared fixture's, with one opencode install added. Nothing is faked.
   - Steps: the claude form with `--dry-run` exits 0, leaves `snapshot(copy)` as taken, and no line
     of its stdout names `AGENTS.md`. The claude form exits 0; `<copy>/.claude/skills/devpro` is gone,
     `<copy>/.opencode/plugins/devpro` stands, and `AGENTS.md`'s bytes, and whether
     `backup.AGENTS.md` exists, are as before. The opencode form exits 0;
     `<copy>/.opencode/plugins/devpro` is gone and `AGENTS.md` reads `_without_block` of its prior
     text.
   - Fails on: today's code, which judges standing trees at TARGET and strips the block at the claude
     step under both ids; and a fix that never removes a project-root block where TARGET is a
     harness directory or a `--subdir` run, at the opencode step.
2. New: `test_uninstall_with_subdir_removes_the_tree_there`.
   - Behavior: the uninstall resolves the harness directory as Install destination does for an
     install into TARGET, with `--subdir` as given
     (`PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:3-6`).
   - Tier: integration, through `devpro uninstall` by `run_verb`.
   - Oracle: where the test itself puts the tree, and `_without_block` of `AGENTS.md`'s prior text.
   - Setup: `_copied(shared_install, tmp_path)`, `HOME` set to `shared_install.home`, and
     `<copy>/.claude` renamed to `<copy>/alt`, so the one installed tree stands at
     `<copy>/alt/skills/devpro` and none at `<copy>/.claude`. The rename stands in for an install
     with `--subdir=alt` and costs no install run. Nothing is faked.
   - Steps: `uninstall <copy> --subdir=alt` exits 0; `<copy>/alt/skills/devpro` is gone, `<copy>/alt`
     stands, and `AGENTS.md` reads `_without_block` of its prior text.
   - Fails on: a resolution that drops `--subdir`, which looks in `<copy>/.claude`, reports
     `not installed`, exits 0 and leaves the tree.

No existing test changes or becomes obsolete.

**Check.** `just test -k test_uninstall_through_a_harness_directory_keeps_the_shared_block`. Write
both tests first, and run the check before any edit to `devpro/install/uninstall.py`. Both ids fail
on the dry run's assertion that no stdout line names `AGENTS.md`: the dry run lists `AGENTS.md`
under `changed:`. Today opencode resolved at TARGET has its install directory at
`<copy>/.claude/.opencode/plugins/devpro` (`harness-dir`, facts 1 and 4) or
`<copy>/.claude/plugins/devpro` (`subdir`), neither an installed tree, so the standing set is empty
and the block's removal is planned. A failure on collection or a name is the trivial failure: fix
the test until it fails on that assertion. Report the failure output. In the same run state,
`just test -k test_uninstall_with_subdir_removes_the_tree_there` passes: it holds the resolution the
fix keeps. Then make the fix; the done-line run shows both passing.

**Done.** Run these once, after the last edit, in this order: the checkpoint gate: `just test`, then
`just lint`, then `just sweep-python`. pytest passes, the two new tests among them; report its
count. Read the sweep's list. For each pair that names a file this package changed, give a verdict:
one idea, or not.

**Expected render-diff.** In both pairs: `tools/devpro/install/uninstall.py`.

**Commit.** The session commits `devpro/install/uninstall.py` and `tests/install/test_install.py`.

### B5 — The uninstall confines an agents-file redirect as the install does

**Agent.** `devpro:python-coder`. **Lifetime.** shipped. **Rating.** expert: where the redirect
checks' one home sits is the executor's.

**Findings.** `ACTIVE_PLAN_REVIEW.md`, R2.

**Fix.** Code against `PROJECT_DOCS/SPEC/agents-file.md:53-55` (a redirect is followed one hop,
within the directory that holds the destination; a longer chain, or a target outside that
directory, is refused with nothing written), `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:23-24`
("a redirect there followed as an install follows it") and the *Removal* paragraph of
`PROJECT_DOCS/ARCHITECTURE/agents-file.md`, which stay as written. `checked_block_removal` follows a
redirect with `_followed`'s checks — a target outside the directory, a target whose directory does
not exist, a second hop — whether or not the file reached holds a marker line, and refuses with the
install's own refusal text. The lenient read decides only whether that file holds a marker line.
The checks have one home, which `_followed` and the lenient follow both call; no second copy of a
refusal's text exists.

**Scope.**

- `devpro/install/agents_file.py`: `_followed` (`:122` to `:140`), `_followed_leniently` (`:257` to
  `:264`) and `checked_block_removal` (`:285` to `:301`).
- `tests/install/test_install.py`: the two new tests below.
- No other file.

**Facts.** Run each at the package's start and report its answer against the one below.

1. The lenient follow has no checks. `sed -n 262,264p devpro/install/agents_file.py` →
   `        return destination, text`, `    target = destination.parent / reference`,
   `    return target, _lenient_text(target)`.
2. The callers. `git grep -n 'checked_block_removal(' -- devpro tests` →
   `devpro/install/agents_file.py:285` (the definition), `devpro/install/uninstall.py:112`,
   `:147`. `git grep -n '_followed_leniently' -- devpro` → `devpro/install/agents_file.py:257`,
   `:289`. Neither signature changes.
3. No uninstall test writes a redirect into the agents file. `git grep -n -e '"@' -e 'f"@' -- tests/install/test_install.py`
   → `tests/install/test_install.py:388` alone, an install test reading the `CLAUDE.md` redirect.
4. A refusal exits 2: `test_install_and_uninstall_refusals_write_nothing`
   (`tests/install/test_install.py:199`) asserts `status == 2`.
5. The fixtures and helpers of B4's fact 6 stand.

**Test entry.**

**TEST:**

1. New: `test_uninstall_refuses_an_agents_file_redirect_outside_the_project`, parametrized over the
   project `AGENTS.md`'s one line: id `absolute`, `@<tmp_path>/shared/AGENTS.md`; id `relative`,
   `@../shared/AGENTS.md`.
   - Behavior: a redirect target outside the directory holding the agents file is refused with
     nothing written (`PROJECT_DOCS/SPEC/agents-file.md:53-55`), on an uninstall as on an install
     (`PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:23-24`), and a refusal exits 2 (Package and
     Command).
   - Tier: integration, through the `devpro uninstall` verb by `run_verb`; no helper is called.
   - Oracle: those SPEC statements, and snapshots taken before the runs.
   - Setup: `_copied(shared_install, tmp_path)`, `HOME` set to `shared_install.home`;
     `<tmp_path>/shared/AGENTS.md` written as `# shared notes\n`, holding no marker line, outside the
     copy; the copy's `AGENTS.md` replaced by the one redirect line. Nothing is faked.
   - Steps: `uninstall <copy> --dry-run`, then `uninstall <copy>`. Each exits 2 and logs one `error`
     record naming `<copy>/AGENTS.md` (`expect_one`), and `snapshot(copy)` and
     `snapshot(tmp_path / "shared")` are as taken before. The `logged` fixture fails the test on any
     record it does not expect, so the `fatal` record of an escaping exception fails it.
   - Fails on: today's lenient follow, under which the `absolute` form exits 1 with a `fatal`
     `ValueError` record and the `relative` form manages a `../` path; and a fix that confines the
     redirect only where the file reached holds a marker line.
2. New: `test_uninstall_removes_the_block_through_a_redirect`.
   - Behavior: the block goes from the file a redirect there names, one hop within the directory,
     every other byte kept and one rolling backup made beside it
     (`PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:21-25`; `PROJECT_DOCS/SPEC/agents-file.md:53-54`).
   - Tier: integration, through `devpro uninstall` by `run_verb`.
   - Oracle: `_without_block` of the moved text; the redirect line as the test wrote it.
   - Setup: `_copied(shared_install, tmp_path)`, `HOME` set to `shared_install.home`; the copy's
     `AGENTS.md` text moved to `<copy>/notes.md`, and `AGENTS.md` written as `@notes.md\n`. Nothing is
     faked.
   - Steps: `uninstall <copy>` exits 0; `notes.md` reads `_without_block` of its prior text,
     `backup.notes.md` holds its prior bytes, and `AGENTS.md` reads `@notes.md\n`.
   - Fails on: a removal that never follows a redirect (`notes.md` keeps its block); a fix that
     refuses every redirect (exit 2). It passes on today's code: it holds the following the fix
     keeps.

No existing test changes or becomes obsolete.

**Check.** `just test -k test_uninstall_refuses_an_agents_file_redirect_outside_the_project`. Write
both tests first, and run the check before any edit to `devpro/install/agents_file.py`. The
`absolute` id fails on its dry run's exit-status assertion, 1 against 2, with a `fatal` record in
the log: `_followed_leniently` returns the outside file unchecked, and
`path.relative_to(directory)` (`uninstall.py:113`) raises `ValueError` before the preflight. The
`relative` id also fails on its dry run's exit-status assertion: `<copy>/../shared/AGENTS.md` is
lexically below `<copy>`, so `relative_to` yields a managed `../shared/AGENTS.md` path, no
`InputError` is raised on that path, and the status is not 2 — report which status it is. A failure on collection or a name is
the trivial failure: fix the test until it fails there. Report both failure outputs. In the same
run state, `just test -k test_uninstall_removes_the_block_through_a_redirect` passes. Then make the
fix; the done-line run shows all passing.

**Done.** Run these once, after the last edit, in this order: the checkpoint gate: `just test`, then
`just lint`, then `just sweep-python`. pytest passes, the new tests among them; report its count.
Read the sweep's list. For each pair that names a file this package changed, give a verdict: one
idea, or not.

**Expected render-diff.** In both pairs: `tools/devpro/install/agents_file.py`.

**Commit.** The session commits `devpro/install/agents_file.py` and `tests/install/test_install.py`.

### B6 — The install–uninstall seam: public helpers, one decision each, the uninstall's own words

**Agent.** `devpro:python-coder`. **Lifetime.** shipped. **Rating.** expert: the shape of the two
deciding functions, and how the install's two agents-file sites call one, are the executor's.

**Findings.** `ACTIVE_PLAN_REVIEW.md`, R3 and R4, merged: R3's wording lives in
`_refuse_symlinked_install_directory` and the `install_target.py` refusals, the functions R4
renames or reroutes, so the two touch the same lines and close in one commit.

**Fix.** A refactor that keeps behavior, and the refusals' wording.

- `devpro/install/install.py`: `_every_entry_below`, `_refuse_symlinked_install_directory` and
  `_replaced` become `every_entry_below`, `refuse_symlinked_install_directory` and `replaced`, every
  caller updated. `_is_our_harness_file`, `_installs_agents_file` and
  `_is_project_install_of_a_nested_plugin` stay private, and no other module imports them.
- One function in `install.py` decides the directory whose agents file an install writes: the
  harness directory where `_installs_agents_file` holds, the project root where
  `_is_project_install_of_a_nested_plugin` holds, else none. The install's checks (`:569` to `:573`),
  its managed paths (`:676` to `:681`) and the uninstall's `_agents_file` (`uninstall.py:46` to
  `:57`) call it, and none of them decides it otherwise.
- One public function in `install.py` decides whether an install directory holds every owner-less
  `harness_files` entry carrying its marker. `_refuse_beside_user_level_plugin` (`:467` to `:471`)
  and the uninstall's `_has_installed_tree` (`uninstall.py:63` to `:69`) call it.
- `_has_installed_tree` takes its install directory from `_install_directory` (`uninstall.py:43`)
  instead of computing it again (`:64`).
- Wording: `require_existing_target` and `require_outside_package_source`
  (`devpro/install/install_target.py:79` to `:95`) and `refuse_symlinked_install_directory` name the
  verb that runs. Under `install` their words stay as they are. Under `uninstall` they name the
  uninstall, and the symlink refusal's remedy is removing the link, with no re-install.
  `uninstall_target` calls `require_outside_package_source` with its verb before any harness is
  resolved, as `install_selected` does (`install.py:828` to `:829`).
- Both refusals in `install_target.py` name TARGET made absolute with `..` collapsed, as
  `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md:130-131` states for every refusal but
  `--subdir`'s, under either verb; today they name it as typed. The two have disagreed since
  `8156af2f`, the commit that wrote both (`git show 8156af2f:adjagent/install_target.py`, the
  refusal in `resolve_install_target` raised before the target is normalized), so neither moved
  last; the SPEC is the contract, and the code changes.
- `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:173-176`: the user-level plugin refusal's
  parenthetical names the public function that now makes the check, in place of
  `_is_our_harness_file`.
- `PROJECT_DOCS/ARCHITECTURE/install/uninstall.md`: `:4` to `:7` states what the code does — every
  supported harness resolved and those with an installed tree kept, `--harness` narrowing them to
  one — and every symbol the leaf names is the code's after this package.
- `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`, the *Install machinery* imports sentence
  (`uninstall.py` imports …): the list `git grep -n -E '^(from|import) ' -- devpro/install/uninstall.py`
  shows after the edit, `preflight.py` included.

**Scope.** `devpro/install/install.py`, `devpro/install/install_target.py`,
`devpro/install/uninstall.py`, `tests/install/test_install.py` (the changed test below),
`PROJECT_DOCS/ARCHITECTURE/install/uninstall.md`, `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`
and `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

**Facts.** Run each at the package's start and report its answer against the one below.

1. The private names the uninstall imports. `sed -n 18,26p devpro/install/uninstall.py` →
   `from .install import (`, then `_every_entry_below,`, `_installs_agents_file,`,
   `_is_our_harness_file,`, `_is_project_install_of_a_nested_plugin,`,
   `_refuse_symlinked_install_directory,`, `_replaced,`, `is_the_running_copy,`, `)`. After: no
   underscore-led name in that import.
2. The renamed helpers' every site. `git grep -n -w -e _every_entry_below -e _refuse_symlinked_install_directory -e _replaced -- devpro tests devtools PROJECT_DOCS`
   → `devpro/install/install.py:397`, `:409`, `:421`, `:520`, `:585`, `:685`, `:689`;
   `devpro/install/uninstall.py:19`, `:23`, `:24`, `:117`, `:137`, `:155`;
   `PROJECT_DOCS/ARCHITECTURE/install/uninstall.md:17`, `:20`, `:22`. After: nothing.
3. The refusals' callers. `git grep -n -e 'resolve_install_target(' -e 'require_outside_package_source(' -e 'require_existing_target(' -e '_refuse_symlinked_install_directory(' -- devpro tests devtools`
   → `devpro/install/install.py:520`, `:793`, `:828`, `:829`; `devpro/install/install_target.py:79`,
   `:87`, `:144`, `:153`, `:154`; `devpro/install/uninstall.py:76`, `:81`, `:137`, plus the
   definition `install.py:397`.
4. No test pins the refusals' words. `git grep -n -e 'install target' -e 'install refuses' -e 're-install' -- tests`
   → nothing. `test_install_and_uninstall_refusals_write_nothing` (`tests/install/test_install.py:199`)
   asserts the path each refusal names; its cases are `REFUSAL_CASES` (`:181`) and
   `UNINSTALL_REFUSAL_CASES` (`:189`), and `expect_one` returns the record's message
   (`tests/logcheck.py:68`).
5. The other leaves that name a helper this package touches:
   `git grep -n -e _is_our_harness_file -e _installs_agents_file -e _is_project_install_of_a_nested_plugin -e _refuse_beside_user_level_plugin -- PROJECT_DOCS`
   → hits in `PROJECT_DOCS/ARCHITECTURE/agents-file.md`, `install/plugins.md`,
   `install/renders-and-copies.md` and `install/uninstall.md`. `install/uninstall.md` and
   `install/renders-and-copies.md:173-176` are edited; any other hit the edit makes false is a
   Blocker.
6. The running package's source. `grep -n 'PACKAGE_ROOT =' devpro/identity.py` →
   `9:PACKAGE_ROOT = Path(__file__).resolve().parent`.

**Test entry.**

**TEST:**

1. Changed: `test_install_and_uninstall_refusals_write_nothing`, three additions, every run through
   `run_verb`.
   - A case `relative-missing-target`, run under both verbs: TARGET `sub/../missing`, relative to
     the test's working directory (`tmp_path`), which does not exist. The error record names
     `Path.cwd() / "missing"`.
     - Behavior: every refusal but `--subdir`'s names the path made absolute with `..` collapsed
       (`PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md:130-131`).
     - Oracle: that sentence, and the working directory the test sets.
     - Fails on: today's refusal, which names `sub/../missing` as typed.
   - A case `package-source`, run under `uninstall` alone: TARGET `devpro.identity.PACKAGE_ROOT`.
     The run exits 2, writes nothing, and its error record names that path. It is not run under
     `install`, which `install_selected` already refuses there (`install.py:829`): a broken install
     refusal would write into the package source the suite runs from.
     - Behavior: an uninstall of the running package's source is refused before any harness is
       resolved (B8 states it in `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`).
     - Oracle: that statement, and `PACKAGE_ROOT`.
     - Fails on: an uninstall that leaves the refusal to `resolve_install_target`, whose message
       says `install target` (below).
   - For every `uninstall` case but `uninstall-subdir-outside`, whose refusal names no verb: the
     message `expect_one` returns contains `uninstall`, and matches neither `\binstall target\b` nor
     `re-install`. The word boundary keeps `uninstall target` from matching `install target`.
     - Behavior: a refusal tells the operator what to do for the verb that ran: the guide's
       *Install refusals* gives a symlinked install directory's remedy as "remove the link, then run
       again" (`devpro/definitions/skills/guide.py`), and the uninstall has nothing to re-install.
     - Oracle: that remedy, and the verb the test runs.
     - Fails on: today's wording, under which `uninstall-missing-target`,
       `uninstall-unexpanded-home` and `uninstall-package-source` say `install target '…'`, and
       `uninstall-linked-install-dir` says `install refuses '…' … then re-install`.
   - Setup: the test's own cases and fixtures (`tmp_path`, `scratch_home`, `run_verb`, `logged`);
     nothing is faked. The new cases add two runs of a refused verb to the suite.

The refactor keeps behavior otherwise, and no other existing test is expected to break; the
done-line run confirms it.

**Check.** `just test -k test_install_and_uninstall_refusals_write_nothing`. Make the test changes
first, and run the check before any edit under `devpro/`. It fails on `relative-missing-target`,
`uninstall-relative-missing-target`, `uninstall-missing-target`, `uninstall-unexpanded-home`,
`uninstall-linked-install-dir` and `uninstall-package-source`, each on its message assertion; every
other id passes. A failure on collection or a name is the trivial failure: fix the test until it
fails there. Report the failure output. Then make the edits; the done-line run shows all passing.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest passes;
   report its count. Read the sweep's list. For each pair that names a file this package changed,
   give a verdict: one idea, or not.
2. The searches in facts 1 and 2 return their after answers.

**Expected render-diff.** In both pairs: `tools/devpro/install/install.py`,
`tools/devpro/install/install_target.py` and `tools/devpro/install/uninstall.py`.

**Commit.** The session commits `devpro/install/install.py`, `devpro/install/install_target.py`,
`devpro/install/uninstall.py`, `tests/install/test_install.py`,
`PROJECT_DOCS/ARCHITECTURE/install/uninstall.md`,
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` and
`PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

### B7 — The guide states what the uninstall does and how to supersede an install

**Agent.** `devpro:prompt-engineer`. **Lifetime.** shipped. **Rating.** expert: the wording is the
executor's.

**Findings.** `ACTIVE_PLAN_REVIEW.md`, R6 (the guide's instance) and R7 (the guide's three).

**Scope.** `devpro/definitions/skills/guide.py`, four passages:

- *Global setup* (`:118` to `:122`): "A project installed before the user-level install keeps its
  plugin and its `AGENTS.md` block." is deleted; the next sentence's "that project's installation"
  becomes a project's installation.
- *Uninstalling* (`:132` to `:135`): one statement of what goes from the plugin directory — the
  whole directory, save under mage the agents file inside it, the file a redirect there names and
  its backup, from which only the block goes — as
  `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:17-24` states it.
- *Agents missing or doubled* (`:246` to `:250`): the shadowing paragraph's remedy names the
  commands: `devpro uninstall ~ --harness=claude` to remove the user-level plugin, or
  `devpro uninstall <project>` to work from the user-level one, as *Install refusals* and *Global
  setup* give them.
- The `references/using.md` body: what the landing commit deletes is stated once, in *The post-plan
  review, the burndown section and landing* (`:425` to `:427`); the *Worked example*'s step 7
  (`:568` to `:570`) names the landing commit without listing its deletions again.

**Facts.**

1. The sentences this package rewrites. `git grep -n -e 'installed before the user-level install keeps' -e 'and it stays there' -e 'Remove the user-level plugin, or work' -- devpro`
   → `devpro/definitions/skills/guide.py:120`, `:134`, `:249`. After: nothing.
2. The landing's deletions. `git grep -n 'deletes `ACTIVE_PLAN.md`' -- devpro/definitions/skills/guide.py`
   → `:425`, `:568`. After: `:425`'s line alone.
3. No test pins these passages. `git grep -n -e 'installed before the user-level' -e 'stays there' -e 'work from it' -- tests`
   → nothing.

**Check.** None: the edits are instruction text no check observes. The done-line's render-suite
tests (`test_no_prompt_repeats_a_passage`, `test_no_rendered_definition_passes_the_line_cap`) hold
the rendered skill.

**Done.** Run these once, after the last edit: the checkpoint gate: `just test`, then `just lint`,
then `just sweep-python`. pytest passes; report its count. Read the sweep's list. For each pair that
names a file this package changed, give a verdict. Report the searches in facts 1 and 2 with their
after answers.

**Expected render-diff.** In both pairs: `skills/guide/references/installing.md`,
`skills/guide/references/using.md` and `tools/devpro/definitions/skills/guide.py`.

**Commit.** The session commits `devpro/definitions/skills/guide.py`.

### B8 — Project documents: removed mechanisms, the uninstall's refusals, the legacy Mage directory

**Agent.** `devpro:prompt-engineer`. **Lifetime.** persistent. **Rating.** expert: the wording of
each rewrite and of the added refusals is the executor's.

**Findings.** `ACTIVE_PLAN_REVIEW.md`, R6 (the project-document instances) and R7 (the uninstall's
refusals, and the legacy `~/Mage/Skills/kbase/` directory). On the legacy directory the user's
words: "no, not required. we have no user base for it, so dragging code behind for nobody is just
useless". One more instance of R6's cause, which the review did not list, is included:
`PROJECT_DOCS/ARCHITECTURE/install/plugins.md:65-66` cites the retired docdicer set.

**Scope.** These leaves, and these edits alone:

1. `PROJECT_DOCS/ARCHITECTURE/recipes.md:13`: "(Agents File, Placement)" becomes "(Agents File)".
2. `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md:20`: "because the render's
   scratch home holds no global block (Agents File, Placement)" is deleted; the sentence ends at
   "under claude", citing (Agents File).
3. `PROJECT_DOCS/SPEC/agents-file.md:12-14`: the sentence "A user-level install leaves a project's
   copy in place, and that project's next install is refused while the user-level install is present
   (Deployed Surfaces, Install destination)." is deleted.
4. `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`: "— the retired docdicer set's is such a line —"
   (`:74`) is deleted; "; what sits beside it in `Mage/Skills/` is outside the install directory and
   stays as it is" (`:89` to `:90`) is deleted, the sentence ending at `Mage/Skills/devpro/`; the
   paragraph from "An install from a release before the kbase component was one" (`:95` to `:99`) is
   deleted whole.
5. `PROJECT_DOCS/ARCHITECTURE/install/plugins.md:65-66`: "— the retired docdicer set's among them —"
   is deleted.
6. `PROJECT_DOCS/ARCHITECTURE/agents-file.md:58-59`: ", so no conflict arises" is deleted, or the
   sentence with it where the leaf already states where mage's block goes.
7. `PROJECT_DOCS/SPEC/guide-and-readme.md`, the mage bullet (`:36` to `:39`): from "; and the
   `~/Mage/Skills/kbase/` directory an install from before the component left" through "so it is
   removed once" is deleted, the bullet ending at "restarting Mage" with its closing `;`.
8. `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`, the refusals (`:34` to `:40`), gain two the
   uninstall makes: where TARGET is the running devpro package's source or inside it (the code's
   `require_outside_package_source`, `devpro/install/install_target.py:87-95`), and where a redirect
   in the agents file is one Agents File refuses (`PROJECT_DOCS/SPEC/agents-file.md:53-55`). No SPEC
   leaf states the install's package-source refusal; state it here and cite no leaf for it.

**Facts.** Run each at the package's start and report its answer against the one below.

1. `git grep -n 'Agents File, Placement' -- PROJECT_DOCS devpro` →
   `PROJECT_DOCS/ARCHITECTURE/recipes.md:13`, `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md:20`.
   After: nothing.
2. `git grep -n -e 'retired docdicer' -e 'stays as it is' -e 'no conflict arises' -e "leaves a project's copy" -- PROJECT_DOCS`
   → `PROJECT_DOCS/ARCHITECTURE/agents-file.md:59`, `PROJECT_DOCS/ARCHITECTURE/install/plugins.md:65`,
   `PROJECT_DOCS/SPEC/agents-file.md:13`, `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md:74`, `:90`.
   After: nothing.
3. `git grep -n -F 'Mage/Skills/kbase' -- PROJECT_DOCS devpro tests README.md` →
   `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md:96`, `PROJECT_DOCS/SPEC/guide-and-readme.md:38`,
   `README.md:259`, `:262`. After: the two `README.md` lines alone (B9 removes them).
4. No SPEC leaf states the package-source refusal today:
   `git grep -n -i "package's source" -- PROJECT_DOCS/SPEC` → nothing.

**Check.** None: the edits are document text no check observes beyond the link check.

**Done.** `just dev-check-links` passes, and the searches in facts 1 to 3 return their after
answers.

**Commit.** The session commits `PROJECT_DOCS/ARCHITECTURE/recipes.md`,
`PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md`, `PROJECT_DOCS/SPEC/agents-file.md`,
`PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`, `PROJECT_DOCS/ARCHITECTURE/install/plugins.md`,
`PROJECT_DOCS/ARCHITECTURE/agents-file.md`, `PROJECT_DOCS/SPEC/guide-and-readme.md` and
`PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`.

### B9 — README drops the legacy Mage directory

**Agent.** `devpro:tech-writer`. **Lifetime.** shipped. **Rating.** mechanical: one paragraph is
deleted whole, and nothing replaces it.

**Findings.** `ACTIVE_PLAN_REVIEW.md`, R7, the legacy `~/Mage/Skills/kbase/` directory, as B8.

**Scope.** `README.md`: the paragraph opening "Under Mage, an install from before the kbase
component wrote a second plugin directory" (`:258` to `:262`), deleted with one of the blank lines
around it. No text says the directory is not handled.

**Facts.** `git grep -n -F 'Mage/Skills/kbase' -- PROJECT_DOCS devpro tests README.md` →
`README.md:259`, `:262` once B8 has landed. After: nothing.

**Check.** None: the edit is document text.

**Done.** `just dev-check-links` passes, and the search in **Facts** returns nothing.

**Commit.** The session commits `README.md`.
