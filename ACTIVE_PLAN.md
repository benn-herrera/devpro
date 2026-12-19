# Active plan — Install integration tests and a scratch directory that ignores itself

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted at `485daf41`. Each package cites the
entries it implements by their heading's anchor; the plan does not restate them. A package that
implements a SPEC or ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**`
part is its package's code scope. The package writes the tests its `**TEST:**` part designs, as
that part designs them, and no others.

The design repeats three headings across its sections, so those anchors carry suffixes. The SPEC
delta's entries are `#installed-tree`, `#write-safety` and `#guide-and-readme`. The ARCHITECTURE
delta's are `#renders-and-copies` and `#subsystem-map`. The Code delta's are `#write-safety-1`,
`#installed-tree-1`, `#guide-and-readme-1`, `#install-destination`, `#plugins` and `#agents-file`.

## Kickoff

**Base.** HEAD `485daf41`, clean working tree at drafting (`git status --porcelain` → nothing).
Every `file:line` below is HEAD's. A package that runs after another may find lines moved; the
quoted text and the named symbol are the locators.

**The design.** At drafting, `just dev-check-design` read `entries: 11, problems: 0`.
`just dev-check-design-deltas-applied` read
`pairs: 8, landed: 0, pending: 8, drifted: 0, conflicting: 0, problems: 0` and exited 1. T2 applies
seven pairs. After T2, the run reads `landed: 7, pending: 1` and exits 1, and its one `pending:`
line names `PROJECT_DOCS/SPEC/guide-and-readme.md`. That breakage is T3's to resolve. T3 applies
the eighth pair, after which the run reads `landed: 8` and exits 0.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte. No block holds a link. After each pair, run the doc-set search that
[A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)
requires, as the package gives it, and report each hit. Edit no leaf the entry does not target.

**Reference retakes.** No package edits `devpro/definitions/`, `devpro/families/`,
`devpro/harnesses/` or `devpro/clauses.py`. The definition text that mentions `.gitignore` is
unrelated to the scratch directory:
`git grep -n -i gitignore -- devpro/definitions devpro/families devpro/harnesses devpro/clauses.py`
→ `devpro/definitions/agents/architect.py:143`, `devpro/definitions/agents/go_coder.py:83` and
`devpro/definitions/agents/python_coder.py:123`, each about build outputs. So no package runs
`just render` or `just render-diff`. The four reference slots do carry the package's own copy,
`rendered/reference-*/…/tools/devpro/`
(`ls rendered/reference-claude/devpro/skills/devpro/tools/devpro/install/` lists `install.py`
among others). T1 and T2 change package code under `devpro/`. So after the session accepts T1,
and again after it accepts T2, the session runs `just retake-reference`, as
[Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)
directs. Each retake comes before the next package is dispatched. `rendered/` is untracked
(`git check-ignore -v rendered/latest` → `.gitignore:15:rendered/`), so no package refreshes or
commits a slot, and a retake commits nothing.

**No version bump.** `devpro/__init__.py:74` holds `__version__ = "0.20.1"`, and
`git tag --sort=-v:refname | head -1` answers `v0.20.0`. This release cycle has bumped once already
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

**Battery cost.** `just test` takes about 6 to 7 s. pytest's 202 tests take about 1.0 s of that,
then bun, `check-links` and `check-wheel`. After T2, the design estimates pytest at about 3.4 s.
`just lint` takes about 1.4 to 1.9 s, and `just sweep-python` under 1 s. Each document check takes
about 0.2 s. Each executor reports the measured time beside each run, and pytest's own
`N passed in X.XXs` line.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. The done-line
  runs once, at the package's end, never between edits.
- **A failing test this package does not state it changes is a Blocker.** Report the test, the
  assertion or record it failed on, and what the code did. Do not edit code or the test to make it
  pass.
- **A new test that fails against code a landed package wrote is a Blocker.** Report the test, the
  assertion and what the code did. Edit neither the code nor the test.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **The real `ACTIVE_*` documents stay untouched.** Record `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md`
  at the package's start, before any recipe run, and again after the done-line run. The two outputs
  match. Report both. `ACTIVE_PLAN_STATUS.md` is left out: the session and the dispatch-note hook
  write it during a run.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No agent edits `ACTIVE_PLAN_STATUS.md`, and no executor
  stages it. The session alone writes the status table. Scratch goes under `.devpro-temp/` only.
- **Commits.** A package that reports no Blocker closes in one commit of its own, made by its
  executor over its own paths only: `git commit -- <paths>`, with the paths its **Commit** line
  names. The commit has a body. As its own paragraph, last, it carries this attribution line,
  verbatim:

  ```
  ai assisted by [devpro](https://github.com/benn-herrera/devpro) on claude code. submitter takes full responsibility.
  ```

  No `Co-Authored-By` trailer, and no other attribution. The session commits the package's status
  row in the commit immediately after. A package that reports a Blocker commits nothing and leaves
  its edits in place.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.
- **Post-plan burndown items.** An item under *Post-plan burndown* also follows that section's
  opening, which adds to these rules and changes some of them.

**Landing.** The plan lands once the last burndown item's row is `landed`, or once T5 lands having
drafted no items. The landing commit is the session's:

- it deletes `ACTIVE_DESIGN.md`, `ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md` and
  `ACTIVE_PLAN_REVIEW.md`;
- it removes the ROADMAP.md ticket `### devpro has no central logging`, which the owner approved
  removing. `grep -n 'central logging' ROADMAP.md` → `130:### devpro has no central logging`. The
  ticket runs through `ROADMAP.md:137`, the blank line before `## Testing` at `:138`;
- `just dev-check-roadmap` reads `problems: 0` after that edit.

The checkpoint gate runs over that landing commit: `just test`, then `just lint`, then
`just sweep-python` ([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)).

## Order

T1 and T2 share one build: `just test` runs pytest over all of `tests/`, and `just lint` covers
`tests/`, `devpro/` and `devtools/`. T3 changes documents only, and its done-line runs only
document checks. The packages still run serially, in table order, so each done-line's
`check-design --deltas-applied` count is the one this plan states.

T1 lands the left-store warning, a fix that retires no mechanism, and the one existing test it
moves. T2 lands the scratch directory's new preparation, which retires the project `.gitignore`
line and `prepared_directories`. It lands that change together with the suite whose tests show
the new preparation doing the job, so no commit leaves the job unshown. Its SPEC and ARCHITECTURE
pairs all describe that preparation. T2 also lands the fix that lets a rerun pass a canonical
include line without a report. T3 lands the README and its SPEC pair. T4 reviews T1 to T3. T5
drafts T4's findings into items under *Post-plan burndown*.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| T1 | The left-store warning | shipped | expert | first |
| T2 | The self-ignoring scratch directory and the install integration suite | shipped | expert | after T1 lands and the reference is retaken |
| T3 | The README's install section drops the scratch directory's `.gitignore` line | shipped | mechanical | after T2 lands and the reference is retaken |
| T4 | Post-plan review of T1 to T3 | persistent | expert | after T3 lands |
| T5 | Post-plan burndown: draft T4's items | persistent | expert | after T4 lands |

## T1 — The left-store warning

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: the return type that tells `rename_stores`' two kinds
apart is the executor's to choose.

**Implements**

- [Write Safety](ACTIVE_DESIGN.md#write-safety-1), the Code delta entry's `**CODE:**` part. Of
  its `**TEST:**` part, T1 writes the one change to an existing test:
  `tests/profiler/test_profiler.py::test_non_hook_output_prints_on_stdout`, its `init` case. The
  entry's common setup and its other tests are T2's. Those tests show this fix on the install's
  changing and up-to-date runs.

**Scope.**

- `devpro/profiler/stores.py` (`rename_stores`);
- `devpro/profiler/hooks.py` (the `init` text's use of `rename_stores`, and the module docstring's
  mention of it at `:19`);
- `devpro/install/install.py`: the store report at `:645` to `:646`; the `store_migration` and
  `store_migrations` types; `_one_project_renamed_once`; and `install`'s docstring at `:520` to
  `:522`, whose "returning the lines the report names" becomes the two kinds the change returns;
- `tests/profiler/test_profiler.py` (the `init` case).

**Facts.**

1. `rename_stores`'s signature and every reference to it.
   `sed -n 26p devpro/profiler/stores.py` → `def rename_stores(directory: Path | str) -> list[str]:`.
   `git grep -n 'rename_stores\|migrate_stores' -- devpro tests devtools` →
   `devpro/install/install.py:54` (imported as `migrate_stores`), `:806`,
   `devpro/profiler/hooks.py:19` (docstring), `:31` (import), `:228` (`*rename_stores(repo),`
   inside the `init` text), and `devpro/profiler/stores.py:26`. No test calls it.
2. The store-migration callable's type, which carries `rename_stores`' result into `install`.
   `git grep -n 'store_migration\|Callable\[\[Path\], list\[str\]\]' -- devpro tests devtools` →
   `devpro/install/install.py:510`, `:520`, `:645`, `:746`, `:753`, `:774`, `:794`, `:842`, `:848`,
   `:854`, `:855`, `:864`, `:908` and `:925`, and nowhere outside `devpro/install/install.py`. Lines
   `:645` to `:646` log every line at `INFO`: `for line in store_migration(project):` /
   `_logger.info("%s", line)`.
3. `report_left_alone` is the `WARNING` reporter. `sed -n 32,35p devpro/install/install_base.py` →
   `def report_left_alone(message: str) -> None:` … `_logger.warning("%s", message)`.
4. The tests pinning the changed behavior. `git grep -n "init" -- tests/profiler` →
   `tests/profiler/test_profiler.py:10` and `:22`. Its `init` case seeds no store and asserts only
   `status == 0`, `err == ""` and `out != ""`. The Write Safety entry changes it. No test asserts the
   install's store report: `git grep -n -e 'profiler' -e 'left' -- tests/install` → nothing.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 8, landed: 0, pending: 8` and exits 1. T1
   applies no pair.
2. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. Report pytest's
   `N passed` count: T2's done-line counts from it. Read the sweep's list. For each pair that names
   a file this package changed, give a verdict: one idea, or not.

**Commit.** `git commit -- devpro/profiler/stores.py devpro/profiler/hooks.py
devpro/install/install.py tests/profiler/test_profiler.py`.

## T2 — The self-ignoring scratch directory and the install integration suite

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: the test helpers' shapes are the executor's.

**Implements**

- [Installed tree](ACTIVE_DESIGN.md#installed-tree), the SPEC pair, in
  `PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md`.
- [Write Safety](ACTIVE_DESIGN.md#write-safety), the SPEC pair, in
  `PROJECT_DOCS/SPEC/write-safety.md`.
- [Renders and copies](ACTIVE_DESIGN.md#renders-and-copies), the four ARCHITECTURE pairs, in
  `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`.
- [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map), the ARCHITECTURE pair, in
  `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.
- [Installed tree](ACTIVE_DESIGN.md#installed-tree-1), the Code delta entry's `**CODE:**` and
  `**TEST:**` parts.
- [Write Safety](ACTIVE_DESIGN.md#write-safety-1), the `**TEST:**` part's common setup and its
  three tests in `tests/install/test_install.py`. Its `init` case is T1's.
- [Install destination](ACTIVE_DESIGN.md#install-destination), the `**TEST:**` part.
- [Plugins](ACTIVE_DESIGN.md#plugins), the `**TEST:**` part.
- [Agents File](ACTIVE_DESIGN.md#agents-file), the `**TEST:**` part.

**Scope.**

- `devpro/install/runner_file.py`: the module docstring at `:1` to `:4`, and
  `prepare_scratch_directory` at `:55` to `:72`.
- `devpro/install/install.py`:
  - `_install_managed_paths`, the `.gitignore` entry at `:684` to `:687`;
  - its docstring at `:671`, where "the scratch `.gitignore`" becomes "the scratch directory's
    `.gitignore`";
  - the comments at `:552` to `:556` and `:641`;
  - `preflighted_install`'s `prepared_directories` argument and the comment on it at `:778` to
    `:781`, and the two locals only that argument reads, `scratch` at `:760` and
    `nested_project_install` at `:761`.
- `devpro/preflight.py`: `run_preflighted`'s `prepared_directories` parameter, at `:301`, `:304`,
  `:311` and `:319`, and its docstring.
- `tests/conftest.py` (`run_verb`), `tests/install/conftest.py` (new) and
  `tests/install/test_install.py`.
- The five pairs' target leaves named under **Implements**.

**Additions after T2's Blocker.** T2's first run reported a Blocker: the rerun and dry-run tests
failed their `logged` reconcile on one record,
`no include line written: <copy>/Makefile line 4 already names the installed devpro snippets for harness 'claude'`.
The work already in the tree stays. T2 also takes in:

- **Implements:** [Plugins](ACTIVE_DESIGN.md#plugins), the Code delta entry's `**CODE:**` part, and
  the new test its `**TEST:**` part designs,
  `test_include_lines_report_only_a_line_naming_another_tree`, in
  `tests/install/test_install.py`. That entry's opencode test is already T2's.
- **Scope:** `devpro/install/runner_file.py`, `_with_include_line`'s `if rewritten == prior:`
  branch. `sed -n 160,165p devpro/install/runner_file.py` → that `if`, a `report_left_alone(`
  call naming `already names the installed`, and `return text, None`. The branch keeps its
  `return text, None` and loses the report. The function's docstring, at `:133` to `:134`, ends
  "`text` unchanged and None where the line is reported and left." It becomes "`text` unchanged
  and None where the line is already in place, or is reported and left." The two other `report_left_alone` calls in the
  function stay: the one for more than one line naming the set, and the one for a line naming
  another tree. `grep -n 'report_left_alone' devpro/install/runner_file.py` → `:139`, `:153` and
  `:161`. These line numbers are the working tree's, with T2's first-run edits in place, not HEAD's.
- **Scope:** `devpro/preflight.py:221`, the comment in `_base_difference` that reads "each
  directory it made and left holding nothing — the scratch directory among them — which is the
  install's own write". The scratch directory now always holds its `.gitignore`, so the
  parenthetical is false, as T2's applied Renders and copies pair states. Lines `:220` to `:221`
  become `# What the run wrote: each file under its own name, and each directory it made and left`
  / `# holding nothing, which is the install's own write.` The comment's last two lines stay as
  they stand.
- **Facts:** no test pins the canonical-line report.
  `git grep -n 'already names the installed' -- tests devtools` → nothing, exit 1. The design's
  `#plugins` pair count is unchanged: the entry adds no pair, and
  `just dev-check-design` reads `entries: 11, problems: 0`.
- **Done:** pytest's count rises by one more, as step 4 below states.

**Facts.**

1. `prepared_directories` and every reference to it.
   `git grep -n 'prepared_directories' -- devpro tests devtools` → `devpro/install/install.py:781`
   (the one caller), `devpro/preflight.py:301` (the parameter), `:304` (docstring), `:311` and
   `:319`. No test passes it.
2. `scratch` and `nested_project_install` in `preflighted_install` are read only by that argument.
   `sed -n 760,761p devpro/install/install.py` → `scratch = project / clauses.PROJECT_TEMP_DIR` and
   `nested_project_install = _is_project_install_of_a_nested_plugin(...)`.
   `git grep -n -e 'scratch' -e 'nested_project_install' -- devpro/install/install.py` → within
   `preflighted_install` (`:756` to `:782`), only `:760`, `:761`, `:773` (a comment), `:779`
   (a comment) and `:781`.
3. The scratch preparation. `git grep -n 'prepare_scratch_directory' -- devpro tests devtools` →
   `devpro/install/install.py:88` (import), `:642` (the call) and `devpro/install/runner_file.py:55`
   (the definition). The text that states the old preparation:
   `git grep -n -i gitignore -- devpro/install devpro/preflight.py` → `install.py:168` (about
   package copies, unrelated; it stays), `:553`, `:641`, `:671`, `:684`, `:687`, and
   `runner_file.py:3`, `:57`, `:58` and `:62` to `:72`.
4. `run_verb` and every reference to it. `sed -n 26,39p tests/conftest.py` → the fixture. Its
   runner wraps `cli.main(argv)` in `with pytest.raises(SystemExit) as exit_info:`.
   `git grep -ln 'run_verb' -- tests devtools` → `tests/conftest.py`,
   `tests/dicing/test_check_design.py`, `tests/dicing/test_check_links_and_tree.py`,
   `tests/dicing/test_check_plan.py`, `tests/dicing/test_check_roadmap.py`,
   `tests/dicing/test_dicing.py`, `tests/dicing/test_edit_plan_ticket.py`,
   `tests/profiler/test_profiler.py` and `tests/test_log.py`. Each runs a verb that ends in
   `sys.exit(...)`: `sed -n 236,251p devpro/cli.py` → the dashboard, dicing, check and profiler
   branches each call `sys.exit(run_…(…))`. So none of these callers sees a return from `main`.
5. `main` returns from a successful install. `sed -n 259,273p devpro/cli.py` → `_run(args,
   parser=parser)` inside a `try` whose only `sys.exit` calls are in the `except` branches.
6. The tests pinning the changed behaviors.
   - The scratch preparation: `git grep -n -i gitignore -- tests devtools/tests` → nothing, exit 1.
   - The preflight: `git grep -n 'preflight' -- tests` → `tests/install/test_install.py`, whose
     one test calls `preflight(...)`, not `run_preflighted`, so the deleted parameter reaches no
     test. `ls tests/install` → `test_install.py` alone. That test stays as it is.
7. The claude install-time probe needs `perl` with `JSON::PP`. `perl -MJSON::PP -e 1; echo $?` →
   `0` on the drafting host.
8. Test scratch. `devtools/scripts/test.sh` exports `TMPDIR="${PROJECT_ROOT}/.devpro-temp/tmp"`, so
   `tmp_path` and `tmp_path_factory` directories sit there, inside this checkout but outside
   `devpro/`.
9. The left-store warning appears once on a changing run. `devpro/preflight.py:176` to `:182` holds
   the scratch run's records and logs each again at `DEBUG`. `:183` to `:187` keep the
   `WARNING`-and-above ones as reports, which `_print_reports` logs only on the up-to-date outcome
   (`:313`) and the dry run (`:329`). A changing run goes to `install(...)` at `:316`, which logs
   the warning once more, from the real run. So the shared fixture's changing install, and each
   rerun or dry run over the shared tree, carries exactly one `warning` record of it.
10. The pairs' targets at drafting. `just dev-check-design-deltas-applied` lists them as
    `pending:` at `ACTIVE_DESIGN.md:19`, `:50`, `:84`, `:111`, `:125`, `:144` and `:162`.

**Edits.**

1. Apply the seven pairs, as *Applying a delta* directs.
2. Make the Installed tree entry's code change.
3. Change `run_verb`, then write `tests/install/conftest.py` and the tests, as the Write Safety
   entry's common setup and each entry's `**TEST:**` part design them.

**Doc-set searches.** After the pairs, run
`git grep -n -i -e gitignore -e 'prepares the project' -- PROJECT_DOCS`. At drafting, these were
the hits outside the pairs' own text:

- `ARCHITECTURE/harness-profiler/wiring.md:21`, which the design leaves as it stands because it is
  still true;
- `ARCHITECTURE/install/renders-and-copies.md:38` and `SPEC/deployed-surfaces/installed-tree.md:37`,
  both about a package's copied `.gitignore`;
- `SPEC/guide-and-readme.md:109`, which is T3's pair;
- build-output mentions in `ARCHITECTURE/homebrew-delivery.md`,
  `ARCHITECTURE/install/opencode-entry.md`, `ARCHITECTURE/packaging.md`,
  `ARCHITECTURE/repo-layout.md`,
  `CONVENTIONS/code-definitions-and-install/untracked-output-is-not-source.md` and
  `CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md`.

Report each hit, and whether it states the old preparation.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 8, landed: 7, pending: 1` and exits 1. Its
   one `pending:` line names `PROJECT_DOCS/SPEC/guide-and-readme.md`, which T3 applies.
2. `just dev-check-design` reads `problems: 0`.
3. `just dev-check-links` passes.
4. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`.
   - pytest reports 17 more passed than T1's done-line run: 219 where that run reported 202. The
     new tests are three under Write Safety, one under Installed tree, six refusal cases and three
     others under Install destination, two under Plugins, and two under Agents File.
   - Read the sweep's list. For each pair that names a file this package changed, give a verdict:
     one idea, or not.
5. `just test-durations`. Report the suite's total, and each new test's time, against the
   design's estimate of about 2.4 s added in all.

**Commit.** `git commit -- devpro/install/install.py devpro/install/runner_file.py
devpro/preflight.py tests/conftest.py tests/install/conftest.py tests/install/test_install.py
PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md PROJECT_DOCS/SPEC/write-safety.md
PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md
PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

## T3 — The README's install section drops the scratch directory's `.gitignore` line

**Agent.** `devpro:tech-writer`.

**Lifetime.** shipped. **Rating.** mechanical: the edit's text is given below.

**Implements**

- [Guide and README](ACTIVE_DESIGN.md#guide-and-readme), the SPEC pair, in
  `PROJECT_DOCS/SPEC/guide-and-readme.md`.
- [Guide and README](ACTIVE_DESIGN.md#guide-and-readme-1), the Code delta entry's `**CODE:**`
  part. Its `**TEST:**` part is none.

**Scope.** `README.md` (lines `:88` to `:101`) and `PROJECT_DOCS/SPEC/guide-and-readme.md` (the
pair).

**Facts.**

1. No other README line states the old preparation. `grep -n -i -e gitignore -e 'devpro-temp/'
   README.md` → `88`, `91` and `96`, all in the passage below, and `125`, `211` and `215`. Those
   three name the `.devpro-temp/` stores, as outside the plugin directory and as the profiler's
   stores, which stays true.
2. The pair's target at drafting. `just dev-check-design-deltas-applied` lists it as `pending:` at
   `ACTIVE_DESIGN.md:66`.

**Edits.**

1. Apply the pair, as *Applying a delta* directs.
2. In `README.md`, lines `:88` to `:101`.

   **As it stands:**

   ````markdown
   Add the installed tree and the agents file's backup to the project's `.gitignore`, listing the lines of
   the harness you installed: each install replaces the plugin directory whole, so the tree is output,
   not source, and keeping it out of git keeps the diff to what you wrote. The install writes the
   `.devpro-temp/` line itself, once, to the one directory of that name; leave it to the install, and run
   the install again if you write it by hand in another form:

   ```text
   # the install wrote:
   .devpro-temp/
   # claude
   .claude/
   # opencode: .opencode/ instead
   # the agents file's rolling backup
   backup.AGENTS.md
   ````

   **Becomes:**

   ````markdown
   Add the installed tree and the agents file's backup to the project's `.gitignore`, listing the lines of
   the harness you installed: each install replaces the plugin directory whole, so the tree is output,
   not source, and keeping it out of git keeps the diff to what you wrote. The scratch directory,
   `.devpro-temp/`, needs no line: the install writes a `.gitignore` inside it that ignores everything
   there. A `.devpro-temp/` line an earlier install wrote stays where it is, and no install removes it:

   ```text
   # claude
   .claude/
   # opencode: .opencode/ instead
   # the agents file's rolling backup
   backup.AGENTS.md
   ````

   The block's closing fence at `:102` stays as it stands.

**Doc-set search.** After the edits, `git grep -n -e 'adds itself' -e 'install wrote:' --
PROJECT_DOCS README.md`. It answers nothing once both edits are in. Report each hit.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 8, landed: 8` and exits 0.
2. `just dev-check-design` reads `problems: 0`.
3. `just dev-check-links` passes.

**Commit.** `git commit -- README.md PROJECT_DOCS/SPEC/guide-and-readme.md`.

## T4 — Post-plan review of T1 to T3

**Lifetime.** persistent. **Rating.** expert.

- **Reviewers.** These are the post-plan reviewers for what T1 to T3 changed substantively:
  - `devpro:python-coder`: T1's changes under `devpro/` and to `tests/profiler/test_profiler.py`,
    and T2's changes under `devpro/`, `tests/conftest.py`, `tests/install/conftest.py` and
    `tests/install/test_install.py`;
  - `devpro:architect`: the applied ARCHITECTURE passages in
    `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` and
    `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`, as claims about the code, against
    `devpro/install/install.py`, `devpro/install/runner_file.py` and `devpro/preflight.py`;
  - `devpro:prompt-engineer`: the project-document passages T2 and T3 applied, in
    `PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md`, `PROJECT_DOCS/SPEC/write-safety.md`,
    `PROJECT_DOCS/SPEC/guide-and-readme.md`,
    `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` and
    `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`;
  - `devpro:tech-writer`: T3's `README.md` install section.

  Each reviewer gets the project documents and the design, not this plan, and writes their own
  review under `.devpro-temp/`. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes T1 to T3 landed, judged against the project documents and fitness for
  purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp' ':!ACTIVE_PLAN_STATUS.md'` is taken before the
    reviewers are dispatched and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with T4's status row, which the session writes.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, one per finding group that needs a fix,
R1 to R6. T12 reworks R1 after T6 landed. Each item names its group. The review's "Recorded, no fix
proposed" findings get no item.
These items correct the doc set and the code. None of them is a design delta, and none edits
`ACTIVE_DESIGN.md`.

The Kickoff's rules, its **Commits** paragraph and its **Dispatch** paragraph apply to every item,
with these changes:

- **Base.** HEAD `5b59a446`. Every `file:line` below is HEAD's. An item that runs after another may
  find lines moved. The quoted text and the named symbol are the locators.
- **Battery cost.** `just test` takes about 7.5 s. pytest's 219 tests take about 2.1 s of that.
  `just lint` takes about 1.4 to 1.9 s, `just sweep-python` under 1 s, and each document check about
  0.2 s. Each executor reports the measured time beside each run, and pytest's own
  `N passed in X.XXs` line.
- **The `ACTIVE_*` documents.** The shasum rule covers three files here:
  `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md ACTIVE_PLAN_REVIEW.md`.
- **Code a landed package wrote.** The Kickoff rule on a new test failing against a landed package's
  code covers code outside the item's **Scope**. Code the item's **Scope** names is the item's to
  change. T6's new test fails against the code T1 landed, and T6 changes that code. T12 rewrites the
  code T6 landed and replaces T6's test, both in its **Scope**.
- **The design checks.** T9 rewrites text that two of the design's landed ARCHITECTURE pairs wrote,
  and T8 may rewrite a third pair's text. After that, `just dev-check-design` reports those pairs
  and `just dev-check-design-deltas-applied` reads them as `drifted`. That is expected: these are
  corrections, and the landing commit deletes the design. No item's done-line runs either check. At
  this base, `just dev-check-design-deltas-applied` reads
  `pairs: 8, landed: 8, pending: 0, drifted: 0, conflicting: 0, problems: 0` and exits 0.
- **Reference retakes.** T6, T7, T8, T9 and T12 change files under `devpro/`, which the reference slots
  carry in their copy of the package (Kickoff, **Reference retakes**). After the session accepts
  each of them, it runs `just retake-reference`. The retake comes before the next item is
  dispatched. T10 and T11 change nothing under `devpro/` and get no retake. No item edits
  `devpro/definitions/`, `devpro/families/`, `devpro/harnesses/` or `devpro/clauses.py`, so no item
  runs `just render` or `just render-diff`.
- **Order.** T6 to T10 share one build: `just test` runs pytest over all of `tests/`, and `just lint`
  covers `tests/`, `devpro/` and `devtools/`. T6, T7 and T9 all edit `devpro/install/install.py`.
  T8 and T9 both edit `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`. T6 and T10 both
  edit the install suite. So T6 to T10 run serially, in that order, each after the one before it
  lands and its retake, where it has one, is done. T11 edits `README.md` only, and its done-line runs
  only a document check. It may run beside any one of them. T12 edits `devpro/install/install.py`,
  `devpro/profiler/stores.py`, the install suite and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md`, and shares T6 to T10's
  build. It runs last, after T10 lands.

| ID | Group | Title | Agent | Lifetime | Rating |
| --- | --- | --- | --- | --- | --- |
| T6 | R1 | A left store is reported once per run per project | `devpro:python-coder` | shipped | expert |
| T7 | R2 | The scratch `.gitignore`'s path has one spelling | `devpro:python-coder` | shipped | mechanical |
| T8 | R3 | The code the self-ignoring scratch directory obviated | `devpro:python-coder` | shipped | expert |
| T9 | R4 | The install ARCHITECTURE wording and the include-line comment | `devpro:python-coder` | shipped | mechanical |
| T10 | R5 | The tests read a verb's exit status in one place | `devpro:python-coder` | persistent | mechanical |
| T11 | R6 | The README's install section on the scratch directory | `devpro:tech-writer` | shipped | mechanical |
| T12 | R1 | A left store is reported from outside the preflight | `devpro:python-coder` | shipped | expert |

### T5 — Post-plan burndown: draft T4's items

**Lifetime.** persistent. **Rating.** expert.

Drafts T6 to T11 from `ACTIVE_PLAN_REVIEW.md`, and T12 after T6 landed. Then one `devpro:prompt-engineer` usability review
covers them together, the revision is applied, and the session sets each item's row by its state.

### T6 — A left store is reported once per run per project

**Agent.** `devpro:python-coder`. **Group.** R1.

**Lifetime.** shipped. **Rating.** expert: how the store migration tells the first harness's calls
from a later harness's calls is the executor's choice.

**The fix.** One `devpro install` invocation reports a store left in place once for each project,
whatever the number of harnesses it installs there. That holds on a changing run, an up-to-date
rerun and a dry run. `_one_project_renamed_once`'s docstring already claims it: "the report names
each rename once". A single-harness install, which passes no `store_migrations`, reports as it
does now.

**Scope.**

- `devpro/install/install.py`: the fix stays inside `_one_project_renamed_once` (`:793` to `:807`)
  and its docstring. Its signature and the store-migration callable's type stay as they are, so no
  reference in Fact 3 changes. `install`'s store loop (`:646` to `:650`) and `preflighted_install`
  are not in scope. `install`'s docstring at `:520` to `:523`, and `install_for_harness`'s at
  `:847` to `:848`, are in scope where their account of the store report changes. If the fix
  cannot be made inside the closure, report that as a Blocker.
- `tests/install/test_install.py`: one new test (**Test** below). Where the test needs a helper,
  `tests/install/conftest.py` is in scope for it.
- `devpro/preflight.py` is not in scope. Its report handling serves every held warning, and the
  repeat comes from the store migration. If the fix cannot be made without changing
  `devpro/preflight.py`, report that as a Blocker.

**Facts.**

1. Which call's reports reach the console. `install` makes one store-migration call each time it
   reaches its store loop: `sed -n 646,650p devpro/install/install.py` → `for move in
   store_migration(project):`, with `report_left_alone(move.line)` for a `StoreLeftInPlace` and
   `_logger.info` otherwise. For each harness, `run_preflighted` (`devpro/preflight.py:294` to
   `:325`) runs `install` once into the scratch copy, which makes the scratch call. Then exactly one
   of these happens:
   - up to date: the scratch call's held `WARNING` records are logged by `_print_reports` (`:310`);
   - dry run with a difference: the same (`:325`);
   - changing: the scratch call's records are dropped, and `install` runs on the real paths (`:313`),
     which makes the real call and logs its records.
   So each harness emits the reports of exactly one call: its scratch call, or its real call. Each
   harness makes its scratch call before its real call, and the harnesses go one after another.
2. The current closure suppresses only a second real call. `sed -n 799,805p
   devpro/install/install.py` → `in_preflight = Path(directory).resolve() != project.resolve()`,
   `if renamed and not in_preflight: return []`, `renamed = renamed or not in_preflight`,
   `return migrate_stores(directory)`. Every scratch call returns `StoreLeftInPlace`, so two
   harnesses that are both up to date log the warning twice.
3. The store-migration callable and every reference to it.
   `git grep -n -e 'store_migration' -e 'list\[StoreMove\]' -e '_one_project_renamed_once' -- devpro
   tests devtools` → `devpro/install/install.py:510`, `:520`, `:646`, `:750`, `:757`, `:776`,
   `:793`, `:799`, `:841`, `:847`, `:852`, `:853`, `:854`, `:863`, `:907`, `:924`, and
   `devpro/profiler/stores.py:57` (`rename_stores`' return type) and `:66` (its local list). `install_selected` builds one
   closure per project root and shares it across the harnesses: `:854`,
   `store_migrations.setdefault(resolved.project_root, _one_project_renamed_once(...))`.
4. The tests that pin the left-store report today.
   `git grep -n 'expect_left_store' -- tests` → `tests/install/conftest.py:51` (the helper), `:109`
   (the shared fixture's setup, which expects one), `tests/install/test_install.py:12` (the
   import), and `tests/install/test_install.py:78`
   (`test_rerun_is_up_to_date_and_touches_nothing`, a claude-only rerun, which expects one). Both
   install one harness, and both stay as they are. `expect_one` (`tests/install/conftest.py:38` to
   `:48`) asserts exactly one matching record in the whole log, so a test that makes three runs
   cannot call it three times for the same message.
5. The shared fixture's project. `sed -n 85,94p tests/install/conftest.py` makes an empty
   `.claude/`, `claude-profiler` beside a taken `.profiler-claude`, and `opencode-profiler` alone.
   The settings file names `[claude]` and `[opencode]`, both `detect`. After the fixture's install,
   only the claude store is left in place.

**Test.** One new test in `tests/install/test_install.py`,
`test_two_harness_install_reports_a_left_store_once_per_run`.

- Shows: one invocation reports a store left in place once for each project (`_one_project_renamed_once`'s
  docstring; ARCHITECTURE, Harness profiler, The stores and their rename: "the old one is left in
  place and named instead").
- Tier: integration, through `devpro install` with `run_verb`.
- Setup: `_copied(shared_install, tmp_path)`, then `.opencode/` made in the copy, and `HOME` set to
  `shared_install.home`, as `test_rerun_is_up_to_date_and_touches_nothing` does. Nothing is faked.
  It uses the shared fixture because that fixture already holds the left store and a settings file
  naming both harnesses.
- Runs, each with `_argv_for(shared_install, copy)`, each expected to exit 0:
  1. with `--dry-run`: claude is up to date, and opencode would change;
  2. without it: claude is up to date, and opencode installs;
  3. again: both are up to date.
- Oracle: the requirement, one per run. After each run, the log holds exactly one more `warning`
  record naming both `<copy>/.devpro-temp/claude-profiler` and `<copy>/.devpro-temp/.profiler-claude`
  than before the run. Each record is expected through `logged.expect`, so the `logged` fixture's
  teardown passes.
- Fails on: the current closure, which logs two on each run; and a fix confined to the up-to-date
  outcome, which logs two on run 1. A fix that keeps only a scratch call's report, so that a
  changing run reports nothing, fails the shared fixture's setup, which expects one.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports
   220 passed, one more than 219. Read the sweep's list. For each pair that names a file this item
   changed, give a verdict: one idea, or not.
2. `just test-durations`. Report the new test's time.

**Commit.** `git commit -- devpro/install/install.py tests/install/test_install.py`, plus
`tests/install/conftest.py` where the item changed it.

### T7 — The scratch `.gitignore`'s path has one spelling

**Agent.** `devpro:python-coder`. **Group.** R2.

**Lifetime.** shipped. **Rating.** mechanical: every edit is given below.

**Scope.** `devpro/install/runner_file.py` (a new constant, and `prepare_scratch_directory`) and
`devpro/install/install.py` (its `runner_file` import and `_install_managed_paths`).

**Facts.**

1. The two spellings. `git grep -n -e "/.gitignore" -e '".gitignore"' -- devpro/install` →
   `devpro/install/install.py:691`, `f"{clauses.PROJECT_TEMP_DIR}/.gitignore",`, and
   `devpro/install/runner_file.py:62`, `gitignore = scratch / ".gitignore"`, after `:60`,
   `scratch = project / clauses.PROJECT_TEMP_DIR`.
2. The precedent. `sed -n 20,21p devpro/install/runner_file.py` → `JUSTFILE_NAMES` and
   `MAKEFILE_NAMES`, which `install.py` imports (`:83` and `:84`) and lists at `:686` and `:687`.
3. Incumbent search: no constant already names this path.
   `git grep -n 'SCRATCH_GITIGNORE' -- devpro tests devtools` → nothing, exit 1.
4. The tests that pin the behavior, which must keep passing unchanged:
   `test_project_install_prepares_a_self_ignoring_scratch_directory`,
   `test_dry_run_lists_stray_files_as_removed_and_writes_nothing` (it asserts
   `.devpro-temp/.gitignore` is under `created:`), and
   `test_rerun_is_up_to_date_and_touches_nothing`, all in `tests/install/test_install.py`.

**Edits.**

1. In `devpro/install/runner_file.py`, below `MAKEFILE_NAMES`, add
   `SCRATCH_GITIGNORE = f"{clauses.PROJECT_TEMP_DIR}/.gitignore"`, with a one-line comment above it,
   as `CREATED_MAKEFILE_BANNER` has: `# The scratch directory's .gitignore, relative to the project
   root.`
2. In `prepare_scratch_directory`, set `gitignore = project / SCRATCH_GITIGNORE` and make its
   directory with `gitignore.parent.mkdir(exist_ok=True)`. Drop the `scratch` local. The behavior
   and the docstring stay as they are.
3. In `devpro/install/install.py`, import `SCRATCH_GITIGNORE` beside `JUSTFILE_NAMES` and
   `MAKEFILE_NAMES`, and put it in place of the f-string at `:691`. If `clauses` is still used
   elsewhere in the file (`:307` and `:314` use it at this base), the `clauses` import stays.

**Test.** None. No behavior changes, and the tests in Fact 4 pin it.

**Done.** Run the checkpoint gate once, after the last edit: `just test`, then `just lint`, then
`just sweep-python`. pytest's count is unchanged from T6's done-line run. Read the sweep's list.
For each pair that names a file this item changed, give a verdict: one idea, or not.

**Commit.** `git commit -- devpro/install/runner_file.py devpro/install/install.py`.

### T8 — The code the self-ignoring scratch directory obviated

**Agent.** `devpro:python-coder`. **Group.** R3.

**Lifetime.** shipped. **Rating.** expert: the executor settles from the code whether any install
leaves a directory it made with nothing in it.

**Part 1: `appended_paragraph`'s `ending` keyword.** No caller passes it, so it goes
([Obviated code is deleted, not parked](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/obviated-code-is-deleted-not-parked.md)).

- Fact. `sed -n 337,346p devpro/render.py` → `def appended_paragraph(text: str, paragraph: str, *,
  ending: str = "\n") -> str:` and a body that uses `ending` on each of its six lines from `:340`
  to `:346`.
  `git grep -n -e 'appended_paragraph' -e 'ending=' -- devpro devtools tests` →
  `devpro/install/agents_file.py:40` (import), `:264` (`appended_paragraph(existing,
  "\n".join(block))`), `devpro/install/runner_file.py:14` (import), `:145`
  (`appended_paragraph(text, line)`), and `devpro/render.py:337`. Neither call passes `ending`.
  `git grep -n 'appended_paragraph' -- PROJECT_DOCS` → nothing.
- Edit. The signature becomes `def appended_paragraph(text: str, paragraph: str) -> str:`. Each use
  of `ending` becomes `"\n"`. The docstring becomes: "`text` unchanged, then `paragraph` after one
  blank line, ending with a newline." Neither caller changes.

**Part 2: `left_empty` and `created_directories` in `devpro/preflight.py`.** They were added so
the comparison would read a scratch directory the run made empty. That directory now always holds
its `.gitignore`.

- Facts.
  - The branch. `sed -n 224,229p devpro/preflight.py` → `made = after_directories -
    prior_directories` and `left_empty`, the made directories (moved stores excluded) holding no
    other path. `:232` unions `left_empty` into `created`, and `:238` sets `created_directories`
    from it.
  - Every reference. `git grep -n -e 'left_empty' -e 'created_directories' -e 'Difference' -- devpro
    tests devtools` → only `devpro/preflight.py`: `:24` (`class Difference`), `:29`, `:36`, `:154`,
    `:192`, `:197`, `:202`, `:225`, `:231`, `:232`, `:238`, `:317` and `:328`. No test names any of
    them. `Difference` itself stays.
  - Every call on the install path that makes a directory.
    `git grep -n -e 'mkdir' -e 'makedirs' -e 'copytree' -e '\.rename(' -- devpro/install
    devpro/profiler/stores.py devpro/render.py` → `install.py:467` (`target.parent`, before a
    file write), `:598` (`root`, which the renders then fill), `:620` (`target.parent`, before a
    resource copy), `runner_file.py:61` (the scratch directory), `render.py:357` (`target.parent`,
    before a render's write), and `stores.py:74` (a store's rename, which `_moves` excludes). The
    guardrail probe (`install.py:305` onward) runs a script on a payload and writes nothing itself.
    `devpro/preflight.py`'s own `mkdir` and `copytree` calls build the copy before the `before`
    snapshot, so they are not the run's.
- Settle it. Read each call in the facts, and anything the run reaches that writes and is not
  listed there, such as `write_agents_file` and `write_followed_agents_file`. Decide whether any
  install path leaves a directory it made with nothing in it. Report the call sites read and the
  answer.
- **If no path does**, delete the branch:
  - `devpro/preflight.py`:
    - the `Difference` field `created_directories` (`:36`) goes, and the class docstring
      (`:25` to `:30`) reads in full: "What an install would do to its target, each path a real one:
      the files it would create, those files whose bytes or mode it would change, the files and
      directories it would remove, and the `WARNING`-and-above records it would log — what it would
      leave alone or skip — each as its level and its message naming the real target. `removed`
      holds every removed path, `removed_directories` the ones that are directories, which the dry
      run prints with a trailing `/`.";
    - `preflight`'s `created_directories=` line (`:197`) goes;
    - in `_base_difference`, `made` and `left_empty` (`:224` to `:229`) go, `:232` drops
      `| left_empty`, and the `created_directories=` line (`:238`) goes. The comment at `:220` to
      `:223` becomes "What the run wrote: each file under its own name; a directory made to hold
      one is that file's, and the dry run names the file.";
    - in `_shown`'s docstring (`:286` to `:289`), the sentence becomes "Which paths are directories
      is the difference's to say, never the path on disk: a removed directory is gone.";
    - in `run_preflighted`, the `created` row of the group table at `:317` becomes
      `("created", difference.created, ())`, as the `changed` row's directories argument is `()`.
  - `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`, lines `:161` to `:168`.

    **As it stands:**

    ```markdown
    - **The comparison** is of files and of the directories the run makes. A file in the scratch copy
      only is created, in the real paths only is removed, and in both is changed when
      `filecmp.cmp(shallow=False)` is false or `stat.S_IMODE` differs. A directory the run made and left
      holding nothing is created, while a directory made to hold
      a file the run wrote is that file's, named by the file alone. One in the scratch copy before the run
      and gone after it is removed, and a store the install renamed reads as its old directory removed and each of its files created under the new name, the new directory named by its files alone. The scratch
      copy never creates a directory the real tree does not hold: the run makes it, and that is what the
      comparison reads.
    ```

    **Becomes:**

    ```markdown
    - **The comparison** is of files and of the directories the run removes. A file in the scratch copy
      only is created, in the real paths only is removed, and in both is changed when
      `filecmp.cmp(shallow=False)` is false or `stat.S_IMODE` differs. A directory the run made is the
      files it holds, named by them alone. A directory in the scratch copy before the run
      and gone after it is removed, and a store the install renamed reads as its old directory removed and each of its files created under the new name, the new directory named by its files alone. The scratch
      copy never creates a directory the real tree does not hold: the run makes it, and the files the
      run writes there are what the comparison reads.
    ```

- **If a path does**, keep the branch and the ARCHITECTURE text. The comment at
  `devpro/preflight.py:220` to `:221` names that path where it now says "each directory it made and
  left holding nothing", for example "each directory it made and left holding nothing — <the
  path> — which is the install's own write". Report the path, and the call that leaves it empty.

**Test.** None. No behavior a consumer sees changes. In the delete outcome, the premise is that no
install leaves such a directory. Every test must pass unchanged, including
`test_dry_run_lists_stray_files_as_removed_and_writes_nothing`, which asserts
`.devpro-temp/.gitignore` under `created:`, and the agents-file and include-line tests that run
`appended_paragraph` through an install. A test that fails is a Blocker, under the Kickoff rule.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest's count is
   unchanged from T7's done-line run. `just test` runs `check-links`, which covers the ARCHITECTURE
   edit. Read the sweep's list. For each pair that names a file this item changed, give a verdict:
   one idea, or not.

**Commit.** `git commit -- devpro/render.py devpro/preflight.py`, plus
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` in the delete outcome.

### T9 — The install ARCHITECTURE wording and the include-line comment

**Agent.** `devpro:python-coder`. It applies the text below verbatim. The one file outside
`PROJECT_DOCS/` it edits is `devpro/install/install.py`. **Group.** R4.

**Lifetime.** shipped. **Rating.** mechanical: every edit's text is given below.

**Scope.** `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` (three passages) and
`devpro/install/install.py` (the comment at `:553` to `:557`).

**Facts.**

1. The managed-set condition. `sed -n 684,692p devpro/install/install.py` → `if
   nested_project_install:` guarding the runner-file names and the scratch `.gitignore` together.
   `sed -n 363p devpro/install/install.py` → `return not user_level and not
   harness.is_harness_dir_plugin`, the body of `_is_project_install_of_a_nested_plugin`.
2. The passages. `git grep -n -e 'every line it writes' -e 'unless the harness' -e 'Beyond the
   stores' -- PROJECT_DOCS README.md` → `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:61`,
   `:131` and `:136`, and nothing else.
3. The managed-set bullet restates the comparison bullet's rule. Its "a missing directory or file
   reads as the file created, the directory named by that file" (`:135` to `:136`) is the
   comparison bullet's "a directory made to hold a file the run wrote is that file's, named by the
   file alone" (`:164` to `:165`), or, after T8's delete outcome, its "A directory the run made is
   the files it holds, named by them alone". The restatement goes.
4. The followed agents-file paths. `sed -n 705,713p devpro/install/install.py` → `if
   nested_project_install:`, then `checked_followed_agents_file(...)`, each of its `paths` inside
   the project added to `under_project` and each outside added to `under_global_dir`. No
   `_installs_agents_file` test guards it, and mage never reaches it (Fact 1). The leaf's
   `:138` to `:141` say the paths are managed "where `_installs_agents_file` decides" and "under
   mage its `CLAUDE.md`". The code moved last:
   `git log --format='%h %ad' --date=short -L138,144:PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`
   → latest `36dfbfc3 2026-11-27`, and
   `git log --format='%h %ad' --date=short -L705,713:devpro/install/install.py` → latest
   `f66dd33f 2026-12-15`. The passage is stale, and Edit 3 makes it say what the code does.

**Edits.**

1. `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`, the scratch-directory paragraph,
   lines `:60` to `:62`.

   **As it stands:**

   ```markdown
   is left as it stands, whatever it holds. The preparation is the install's and not the runner file's:
   an install whose project already holds every line it writes still prepares, and its idempotence is
   what leaves a prepared directory as it stands. A mage install and a user-level install prepare
   ```

   **Becomes:**

   ```markdown
   is left as it stands, whatever it holds. The preparation is the install's and not the runner file's:
   an install whose runner file already holds every include line it writes still prepares, and its
   idempotence is what leaves a prepared directory as it stands. A mage install and a user-level install prepare
   ```

2. The same file, the managed-set bullet, lines `:131` to `:137`.

   **As it stands:**

   ```markdown
     replacement stays predicted. Under the project root, on a project install: the justfile and Makefile names unless the harness
     is a harness-directory plugin, and `.devpro-temp/.gitignore`, the file the installation prepares
     (The scratch directory). That file is managed, not left to the preparation alone, so the scratch
     copy holds it where the project does: a run that finds it standing writes nothing there and the
     up-to-date judgment holds, while a missing directory or file reads as the file created, the
     directory named by that file. Beyond the stores' rename pairs, nothing inside the scratch
     directory is managed, and the comparison does not read what else the project holds there. Also under the
   ```

   **Becomes:**

   ```markdown
     replacement stays predicted. Under the project root, on a project install of a nested plugin
     (`_is_project_install_of_a_nested_plugin`), never on a mage or a user-level install: the justfile
     and Makefile names, and `.devpro-temp/.gitignore`, the file the installation prepares
     (The scratch directory). That file is managed, not left to the preparation alone, so the scratch
     copy holds it where the project does: a run that finds it standing writes nothing there and the
     up-to-date judgment holds. Beyond that file and the stores' rename pairs, nothing inside the scratch
     directory is managed, and the comparison does not read what else the project holds there. Also under the
   ```

3. The same file, the managed-set bullet, lines `:138` to `:141`, after Edit 2.

   **As it stands:**

   ```markdown
     project root, on the same condition, where `_installs_agents_file` decides
     the install writes an agents file: every path of the `checked_followed_agents_file` decision that
     falls inside the
     project — the project's `AGENTS.md`, and under mage its `CLAUDE.md`, that harness's `agents_file`
   ```

   **Becomes:**

   ```markdown
     project root, on the same condition: every path of the `checked_followed_agents_file` decision that
     falls inside the project — the project's `AGENTS.md` among them
   ```

4. `devpro/install/install.py`, lines `:553` to `:557`.

   **As it stands:**

   ```python
       # A project install of a nested plugin touches the project's runner file: it writes each shipped
       # set's include line, whichever shipped packages it carries. Its scratch directory and the
       # `.gitignore` inside it are prepared on the same condition but not by this write: a project already
       # holding the line writes nothing here and is still prepared below. Nothing else — a mage or
       # user-level install — reads or writes any of them.
   ```

   **Becomes:**

   ```python
       # A project install of a nested plugin touches the project's runner file: it writes each shipped
       # set's include line, whichever shipped packages it carries. Its scratch directory and the
       # `.gitignore` inside it are prepared on the same condition but not by this write: a project whose
       # runner file already holds every include line writes nothing here and is still prepared below.
       # Nothing else — a mage or user-level install — reads or writes any of them.
   ```

**Doc-set search.** After the edits, run `git grep -n -e 'every line it writes' -e 'unless the
harness' -e 'Beyond the stores' -e 'under mage its' -- PROJECT_DOCS README.md devpro`, then
`git grep -n 'holding the line' -- devpro`. Both answer nothing once the edits are in. Report each
hit.

**Test.** None.

**Done.** Run these once, after the last edit, in this order: `just dev-check-links`, then
`just lint`.

**Commit.** `git commit -- PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md
devpro/install/install.py`.

### T10 — The tests read a verb's exit status in one place

**Agent.** `devpro:python-coder`. **Group.** R5.

**Lifetime.** persistent. **Rating.** mechanical: every edit is given below.

**Scope.** `tests/conftest.py` (a new helper, and `run_verb`) and `tests/install/conftest.py`
(`shared_install`, and its imports).

**Facts.**

1. The two copies. `sed -n 35,39p tests/conftest.py` and `sed -n 101,105p tests/install/conftest.py`
   each read: `cli.main(argv)`, `status = 0`, `except SystemExit as exit_info:`,
   `status = exit_info.code`. The second sits inside a `pytest.MonkeyPatch.context()`.
2. The annotation. `SystemExit.code` is `int`, `str` or `None`. `run_verb` and every `RunVerb` alias
   annotate the status as `int`. `git grep -n 'tuple\[int, str, str\]' -- tests` →
   `tests/conftest.py:27` and `:34`, `tests/install/test_install.py:15`, `tests/test_log.py:18` and
   `:196`, `tests/dicing/test_dicing.py:15`, and the other dicing and profiler suites' aliases
   (`git grep -ln 'run_verb' -- tests devtools` → `tests/conftest.py`,
   `tests/dicing/test_check_design.py`, `tests/dicing/test_check_links_and_tree.py`,
   `tests/dicing/test_check_plan.py`, `tests/dicing/test_check_roadmap.py`,
   `tests/dicing/test_dicing.py`, `tests/dicing/test_edit_plan_ticket.py`,
   `tests/install/test_install.py`, `tests/profiler/test_profiler.py` and `tests/test_log.py`).
   The helper returns `int`, the status the process would exit with, so each of these annotations
   becomes true and none changes.
3. Importing from a conftest is this suite's practice: `sed -n 12p tests/install/test_install.py` →
   `from tests.install.conftest import ...`.

**Edits.**

1. In `tests/conftest.py`, add a module-level function `cli_status(argv: list[str]) -> int`. It
   runs `cli.main(argv)` and returns the status a process would exit with: `0` where `main`
   returns; where it raises `SystemExit`, its `code` where that is an `int`, `0` where it is
   `None`, and `1` otherwise, as the interpreter maps a `str` code.
2. `run_verb`'s inner `run` calls `cli_status(argv)` for its status. Its docstring keeps saying that
   a return from `main` reads as status 0.
3. In `tests/install/conftest.py`, `shared_install` calls `cli_status(argv)` inside its
   `MonkeyPatch` context in place of its `try`. Import `cli_status` from `tests.conftest`, and drop
   the `cli` import if nothing else in the file uses it.

**Test.** None. Every `run_verb` caller in the suite, and the shared fixture, confirm the change,
and no test's assertions change. `cli_status`'s `None` → 0 and `str` → 1 branches go untested:
no verb exits with a `None` or a `str` code. `git grep -n -e 'sys.exit(' -e 'SystemExit' --
devpro/cli.py devpro/__init__.py` → `sys.exit` calls passing `2`, `1`, or a verb's `run(...)`, each
`run` annotated `-> int`, and argparse exits with an `int` too. The two branches mirror Python's own
exit semantics, so the `int` annotation holds.

**Done.** Run the checkpoint gate once, after the last edit: `just test`, then `just lint`, then
`just sweep-python`. pytest's count is unchanged from T8's done-line run. Read the sweep's list.
For each pair that names a file this item changed, give a verdict: one idea, or not.

**Commit.** `git commit -- tests/conftest.py tests/install/conftest.py`.

### T11 — The README's install section on the scratch directory

**Agent.** `devpro:tech-writer`. **Group.** R6.

**Lifetime.** shipped. **Rating.** mechanical: every edit's text is given below.

**Scope.** `README.md`, lines `:88` to `:94` and `:123`.

**Facts.**

1. The passages. `grep -n -e 'no install removes it:' -e 'stores beside the project' README.md` →
   `92` and `123`. Line `:123` sits in the paragraph on the plugin directory's replacement.
2. The README states the include-line rule this item mirrors. `sed -n 106,107p README.md` → "No
   install edits a line it did not write, so a line an earlier release wrote and this one no longer
   writes is yours to delete."
3. SPEC's requirement for this passage. `sed -n 108,110p PROJECT_DOCS/SPEC/guide-and-readme.md` →
   the harness lines to add to `.gitignore`, "the project's scratch directory needing none, since it
   ignores itself". The edits keep that.

**Edits.**

1. `README.md`, lines `:88` to `:94`.

   **As it stands:**

   ````markdown
   Add the installed tree and the agents file's backup to the project's `.gitignore`, listing the lines of
   the harness you installed: each install replaces the plugin directory whole, so the tree is output,
   not source, and keeping it out of git keeps the diff to what you wrote. The scratch directory,
   `.devpro-temp/`, needs no line: the install writes a `.gitignore` inside it that ignores everything
   there. A `.devpro-temp/` line an earlier install wrote stays where it is, and no install removes it:

   ```text
   ````

   **Becomes:**

   ````markdown
   Add the installed tree and the agents file's backup to the project's `.gitignore`, listing the lines of
   the harness you installed: each install replaces the plugin directory whole, so the tree is output,
   not source, and keeping it out of git keeps the diff to what you wrote. The scratch directory,
   `.devpro-temp/`, needs no line: the install writes a `.gitignore` inside it that ignores everything
   there. A `.devpro-temp/` line an earlier install wrote to the project's `.gitignore` does no harm,
   and it is yours to delete: no install removes it.

   The lines to add:

   ```text
   ````

   The block after the opening fence stays as it stands.

2. `README.md`, line `:123`.

   **As it stands:**

   ```markdown
   The `.devpro-temp/` stores beside the project, the agents file's backup and your runner file's
   ```

   **Becomes:**

   ```markdown
   The scratch directory at the project root, the agents file's backup and your runner file's
   ```

**Doc-set search.** After the edits, run `git grep -n -e 'no install removes it:' -e 'stores beside
the project' -- README.md PROJECT_DOCS`. It answers nothing once both edits are in. Report each hit.

**Test.** None.

**Done.** Run `just dev-check-links` once, after the last edit.

**Commit.** `git commit -- README.md`.

### T12 — A left store is reported from outside the preflight

**Agent.** `devpro:python-coder`. **Group.** R1.

**Lifetime.** shipped. **Rating.** expert: the docstrings' wording is the executor's.

**Base.** HEAD `0e746d61` (T10 landed). Every `file:line` below is that HEAD's. The quoted text
and the named symbol are the locators.

**The fix.** T6 (`0ce90dc1`) made `_one_project_renamed_once` infer which call's report reaches the
log from the order of the preflight's calls. That ties the store migration to the preflight's
internals. A store left in place is a property of the project, not of one harness's install. So
T12 reports it once per run per project from outside the preflight, by a read that renames nothing.
The per-harness rename stops reporting it. One `devpro install` invocation still logs the
left-store warning once for each project, on a changing run, an up-to-date run and a dry run, and
through either install entry point.

**Scope.**

- `devpro/profiler/stores.py`: a private walk helper, a new `stores_left_in_place`, and
  `rename_stores` rewritten over the helper, its return unchanged.
- `devpro/install/install.py`: its `devpro.profiler.stores` imports; `install` (the
  `store_migration` parameter, its docstring sentence, and the store loop under "# The profiler's
  stores from before their rename"); `preflighted_install` (the `store_migration` parameter, its
  docstring sentence, and the lambda's `store_migration=` keyword and the comment above it);
  `_one_project_renamed_once`, deleted; `install_for_harness` and `install_selected` (the
  `store_migrations` parameter and local, and `install_for_harness`'s docstring).
- `tests/install/test_install.py`: `test_two_harness_install_reports_a_left_store_once_per_run`
  replaced (**Test** below).
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md`: one pair (**Edits**,
  item 5).
- Not in scope: `devpro/preflight.py`, `devpro/profiler/hooks.py`, `devpro/cli.py`, and
  `_install_managed_paths`, whose rename pairs still show the preflight a move.

**Facts.**

1. T6's closure. `git show 0ce90dc1 -- devpro/install/install.py` adds `left_reported` and
   `scratch_left_pending` to `_one_project_renamed_once` (`devpro/install/install.py:794` to
   `:826`). Its docstring: "a scratch call's report reaches the log exactly when the next call is
   another scratch call".
2. Without the left store, the closure is a plain call. `rename_stores`
   (`devpro/profiler/stores.py:57` to `:76`) moves each old store whose new name is free. Its
   docstring says "a second run touches nothing". A second harness's real call meets the first
   harness's renames, and a later harness's scratch copy is staged from the real tree as that tree
   stands. So the second real call returns no `StoreRenamed`, closure or not. The closure came in
   at `4ddc9a28`. `git show 4ddc9a28:devpro/profiler/hooks.py`, lines `:137` to `:159`, shows that
   `rename_stores` then returned the "left … in place" line on every call. Once `install` logs only
   renames, nothing remains for the closure to suppress. It, the `store_migration` parameter and the
   `store_migrations` map all go, and `install` calls `migrate_stores(project)` itself.
3. Every reference to a changed name.
   `git grep -n -e 'store_migration' -e '_one_project_renamed_once' -e 'StoreMove' -e
   'StoreLeftInPlace' -e 'StoreRenamed' -e 'migrate_stores' -- devpro tests devtools PROJECT_DOCS
   README.md` → `devpro/install/install.py:53`, `:54`, `:511`, `:521`, `:647`, `:648`, `:751`, `:758`,
   `:777`, `:794`, `:807`, `:812`, `:814`, `:817`, `:818`, `:860`, `:866`, `:872`, `:873`, `:874`,
   `:883`, `:927`, `:944`, and `devpro/profiler/stores.py:28`, `:40`, `:54`, `:57`, `:61`, `:62`,
   `:66`, `:72`, `:75`. No test, devtools file or document names any of them. The callers of the
   changed functions: `git grep -n -e 'preflighted_install(' -e 'install_for_harness(' -e
   'install_selected(' -e 'install=lambda bases: install(' -- devpro tests devtools` →
   `devpro/cli.py:197` (`install_for_harness`), `:209` (`install_selected`),
   `devpro/install/install.py:743`, `:767`, `:849`, `:876`, `:887` and `:934`. Neither cli call
   passes `store_migrations`, so `devpro/cli.py` does not change.
4. The entry points that reach a project's old stores.
   - `devpro install --harness=NAME`, or with no settings file: `devpro/cli.py:197` calls
     `install_for_harness` with no shared state.
   - `devpro install` with a settings file naming harnesses: `devpro/cli.py:209` calls
     `install_selected`, which calls `install_for_harness` once per selected harness
     (`devpro/install/install.py:934`).
   - `devpro install-agents-file` renames nothing:
     `git grep -n -e store -e rename -- devpro/install/agents_file.py` → nothing, exit 1.
   - `devpro profiler init claude` prints its own text:
     `sed -n 228p devpro/profiler/hooks.py` → `*(move.line for move in rename_stores(repo)),`.
     `test_non_hook_output_prints_on_stdout[init]` (`tests/profiler/test_profiler.py:10`) pins one
     claude line (left) before one opencode line (renamed).
5. The project root is the harness's. `sed -n 159,167p devpro/install/install_target.py` →
   `project_root = target`, then `project_root = target.parent` where the target is the harness's
   own directory. So the check keys on `resolve_install_target`'s `project_root`, read inside
   `install_for_harness`. A check before `install_selected`'s loop would repeat the loop's harness
   selection and that resolution.
6. Incumbent search for a read of the stores left in place:
   `git grep -n -e 'old_store_name' -e 'OLD_STORE_SUFFIX' -e 'stores_left' -- devpro devtools` →
   `devpro/profiler/stores.py:11`, `:19`, `:22`, `:23`, `:67`, `:68`, and
   `devpro/install/install.py:53` and `:698` (the managed rename pairs). The old-store walk lives
   only inside `rename_stores` (`stores.py:65` to `:69`), and nothing reads it without renaming.
7. The tests that pin the left-store report.
   `git grep -n 'expect_left_store' -- tests` → `tests/install/conftest.py:52` (the helper), `:106`
   (the shared fixture: a changing claude-only run, one warning), `tests/install/test_install.py:12`
   (import), `:78` (`test_rerun_is_up_to_date_and_touches_nothing`: an up-to-date claude-only run,
   one warning). T6's test is `tests/install/test_install.py:81` to `:114`, and it makes three runs.

**Edits.**

1. `devpro/profiler/stores.py`.
   - A private helper, `_old_stores(directory: Path | str) -> list[tuple[Path, Path]]`, returns each
     old-pattern store under `directory`'s `.devpro-temp/` beside the path of its new name, in walk
     order. It holds the walk now in `rename_stores`: the `sorted(stores.glob(...))`, the
     `old_store_name` check and the `old.is_dir()` check.
   - A new `stores_left_in_place(directory: Path | str) -> list[StoreLeftInPlace]` returns a
     `StoreLeftInPlace` for each `(old, new)` of `_old_stores` whose `new` exists. It reads, and
     renames nothing. Its docstring says it names the stores `rename_stores` leaves in place.
   - `rename_stores` iterates `_old_stores`. Its signature, return, order and docstring stay as
     they are.
2. `devpro/install/install.py`, imports. `StoreLeftInPlace` and `StoreMove` leave the
   `devpro.profiler.stores` import. `StoreRenamed` and `stores_left_in_place` join it.
   `rename_stores as migrate_stores` stays.
3. `devpro/install/install.py`, `install` and `preflighted_install`.
   - Both drop the `store_migration` parameter, and each docstring drops its `store_migration`
     sentence. `install`'s docstring says instead that the project's old stores are renamed, each
     rename logged at `INFO`, and that a store left in place is not reported here.
   - The store loop becomes:

     ```python
         # The profiler's stores from before their rename, for the project written: the preflight's scratch run
         # renames its copy, which is what shows the preflight a move. A store left in place is reported once
         # per project per run, before the preflight, so only the renames are logged here.
         for move in migrate_stores(project):
             if isinstance(move, StoreRenamed):
                 _logger.info("%s", move.line)
     ```

   - In `preflighted_install`'s lambda, the comment "# The preflight's scratch run renames its own
     copy, and the real run renames the real project." and `store_migration=store_migration,` go.
4. `devpro/install/install.py`, the per-project report.
   - `_one_project_renamed_once` is deleted.
   - `install_for_harness` replaces `store_migrations` with
     `stores_checked: set[Path] | None = None`, the project roots whose left stores this run has
     already reported. After `resolved = resolve_install_target(...)`, and before
     `preflighted_install`:

     ```python
         checked = set() if stores_checked is None else stores_checked
         if resolved.project_root not in checked:
             checked.add(resolved.project_root)
             for store in stores_left_in_place(resolved.project_root):
                 report_left_alone(store.line)
     ```

     The `migration = (...)` assignment and `store_migration=migration,` go. The docstring's
     `store_migrations` sentence becomes one on `stores_checked`. It says that where `stores_checked`
     is not given, the install reports its own project's stores.
   - `install_selected`: `store_migrations: dict[...] = {}` becomes `stores_checked: set[Path] =
     set()`, passed as `stores_checked=stores_checked`.
   - A refusal in `preflighted_install` now follows the warning. The store stands left in place
     whatever the install does, so that order is accepted.
5. `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md`, lines `:12` to `:13`.

   **As it stands:**

   ```markdown
   name is already taken, the old one is left in place and named instead — the stores' contents are
   never merged, and merging or deleting the old store is the operator's call. A second run touches
   ```

   **Becomes:**

   ```markdown
   name is already taken, the old one is left in place and named instead — the stores' contents are
   never merged, and merging or deleting the old store is the operator's call. `devpro install` names
   it once per run for each project, from a read made before that project's first harness installs, and
   its per-harness rename names only the moves; `init` names it among its moves. A second run touches
   ```

   `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` gets no pair.
   `git grep -n -i store -- PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` → `:130`,
   `:136` and `:164`: the rename pairs and the comparison's reading of a rename, which T12 does not
   change. Its held-record passage covers every held `WARNING` record and names none.

**The type split.** `StoreRenamed` and `StoreLeftInPlace` (T1) stay, and so does `StoreMove`.
`profiler init` prints both kinds from one `rename_stores` call, in walk order (Fact 4). The
install keeps only `StoreRenamed`. Splitting `rename_stores` into renames-only plus
`stores_left_in_place` would reorder `init`'s lines wherever a renamed store sorts before a store
left in place. What changes is the install's use of the split: its `isinstance` test now selects
`StoreRenamed`.

**Doc-set search.** After the edits, run `git grep -n -e '_one_project_renamed_once' -e
'store_migration' -e 'StoreMove' -- devpro tests devtools PROJECT_DOCS README.md`. It answers
`devpro/profiler/stores.py` alone: `StoreMove`'s alias definition (`:54` at this base) and
`rename_stores`' return type (`:57`), plus the local (`:66`), where the rewrite keeps it. The rewrite
may move these lines.
Report each hit.

**Test.** `test_two_harness_install_reports_a_left_store_once_per_run` is deleted.
`test_two_harness_dry_run_reports_a_left_store_once` takes its place.

- Shows: one invocation over two harnesses of one project logs the store left in place once
  (ARCHITECTURE, Harness profiler, The stores and their rename, as Edit 5 leaves it).
- Tier: integration, through `devpro install` with `run_verb`.
- Setup: `_copied(shared_install, tmp_path)`, then `.opencode/` made in the copy, and `HOME` set to
  `shared_install.home`, as T6's test does. Nothing is faked.
- Run: one, `[*_argv_for(shared_install, copy), "--dry-run"]`, expected to exit 0. Claude is up to
  date there, and opencode would change.
- Oracle: `expect_left_store(logged, copy)`, exactly one left-store warning. Then
  `expect_one(logged, "warning", "no include line written", str(copy / "Makefile"), "for harness
  'claude'")`: SPEC's other-tree case, which opencode's run reports once. The `logged` fixture's
  teardown fails on any other warning.
- Why one dry run suffices. It reaches both re-log paths: claude's up-to-date scratch call and
  opencode's dry-run scratch call. A changing run's real call is the one path it leaves out. The
  shared fixture's setup shows that path (one changing claude run, one warning). Only a store left in
  place that `install` still logs could make that call report twice, and that defect already fails
  this test through the scratch calls. A second, changing run would add about 0.5 s and catch no
  further defect.
- Fails on: a check with no run-scoped `stores_checked`, which logs two; an `install` still logging
  `StoreLeftInPlace`, which logs three; and a check that is missing, which logs none.
- Not shown: the `--harness` entry point's own check. It runs the same lines with a fresh set, and
  showing it would cost one more one-harness dry run.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports
   220 passed, the count T6 to T10 leave, since the new test replaces T6's.
   `test_non_hook_output_prints_on_stdout[init]` passes unchanged. Read the sweep's list. For each
   pair that names a file this item changed, give a verdict: one idea, or not.
2. `just test-durations`. Report the new test's time, which should be about 0.3 s, and pytest's
   total against T10's done-line run, `220 passed in 4.39s`.

**Commit.** `git commit -- devpro/profiler/stores.py devpro/install/install.py
tests/install/test_install.py PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md`.
After the session accepts T12, it runs `just retake-reference` (**Reference retakes**).
