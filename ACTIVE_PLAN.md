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

### T5 — Post-plan burndown: draft T4's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
