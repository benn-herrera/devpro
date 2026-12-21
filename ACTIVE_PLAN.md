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
`_is_project_install_of_a_nested_plugin`, `_is_our_harness_file` and `is_the_running_copy`. Each
helper keeps its name, because the *Install, Uninstall* leaf and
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

**Reference retakes.** P1, P2 and P3 each edit `devpro/`, so each changes rendered output. After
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
retake commits nothing. P4 and the burndown items edit only `PROJECT_DOCS/` and need no retake.

**Battery cost.** `just test` runs pytest, then bun, `check-links` and `check-wheel`; at drafting
pytest's base run read `252 passed in 4.18s`. `just lint` takes about 2 s, `just sweep-python` under
1 s, and each document check about 0.2 s. Only P1 and P2 add tests. Each executor reports the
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
corrected documents.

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

The items below are document fixes the session holds independent of the review: B1 to B3, each a
fact found while the design was drawn up. P6 drafts the review's items beside them. The Kickoff's
rules, its **Commits** paragraph and its **Dispatch** paragraph apply to every item.

P6's work is one `devpro:architect` dispatch, which drafts the review's items from
`ACTIVE_PLAN_REVIEW.md` as packages under this section. P6 is done when each of those items stands
as a package with its own status row and `just dev-check-plan` reads `problems: 0`. Where the
review finds nothing needing a fix, P6 drafts no items and its row reads `landed`.

For each of B1 to B3, the fix is to establish which side is current and correct the other:
`git log --format='%h %ad %s' --date=short -- <each side's file>` on both sides, then the code, the
test or the tool's own documentation the side's claim is about. Where the document is found current
and code or a test is the side to correct, that is out of scope: report it as a Blocker with what
you established, and edit nothing. Each item edits only `PROJECT_DOCS/` leaves, changes no test, and
leaves `ACTIVE_DESIGN.md` untouched.

### P6 — Post-plan burndown: draft P5's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.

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
