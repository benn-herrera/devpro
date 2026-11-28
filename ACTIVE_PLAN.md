# Plan — Selection by the map, resumed runs recorded, the install sources grouped, verification by execution

From the accepted design [`ACTIVE_DESIGN.md`](ACTIVE_DESIGN.md) (undiced). Owner pre-approval: the plan runs to completion unattended; every package below is executable as written, no open question.

## Kickoff

- **Sequencing.** The pairs of the design are applied by the packages that carry their code; **P1 and P2 are the only pair packages**. `just dev-check-design-deltas-applied` reads the whole design, so it reports the pending pairs of later packages as misses until they land: each pair package verifies that *its own entries* show no miss, and the **full check goes clean in P2**, the last of the two. P1 changes the install product (the shipped package tree moves), P2 too (`profiler.ts`); the reference slots drift from P1 onward and **P2 retakes the reference once, after its drift is viewed**: P2 renders and runs `just render-diff` against the pre-P1 baseline *before* `just retake-reference`, so the rendered drift P1 and P2 produced is read in the report, and only then is the baseline retaken — a retake run first would absorb the drift unviewed. Retake is legitimate: the change is accepted.
- **Commits.** One commit closes each package. Every commit message of this plan carries, as its own paragraph, the line: `ai assisted by [devpro](https://github.com/benn-herrera/devpro) on opencode. submitter takes full responsibility.` — stated here once instead of per package.
- **Bindings honored** (CONVENTIONS, *The gates*): checkpoint gate = `just test`, then `just lint`, then `just sweep-python`; step-down application = the dispatch's `model` parameter; periodic review interval = 8. Unbound terms take the development skill's defaults (plan size limit 800 lines, concurrent dispatches 4). The checkpoint gate runs once, before each code package's closing commit — **P1, P2 and P3**; P4 and P5 change documents only and run only the document checks their done-lines name, the gate's targets reading nothing they change.
- **Shared tree.** Packages share one working tree: they run serially; each commit stages only its package's paths.
- **Scratch** goes to `.devpro-temp/`. No network API is involved anywhere in the plan.
- **Delta application discipline** (CONVENTIONS, *A delta application ends verified* / *ends by searching the doc set*): each pair applied verbatim, verified by the runner check before the package's commit, and the doc set searched for the replaced wording; a stale statement found is reported to the session, not rewritten in place.
- **Lifetime scale.** P1 and P2 are **shipped** (the code reaches users through the wheel); P3 and P4 are **persistent** (tests, devtools, CONVENTIONS, ROADMAP).

## Status

| Package | State | Rating | Lifetime | Note |
|---|---|---|---|---|
| P1 | landed: e5854f78 (the dead executor's tree verified then completed: three defects fixed — the structural probe's banned tuple, two monkeypatch targets reading the name binding, isort sections; the subsystem-map imports-layer correction diff-confirmed; pairs 7/7 landed). The board commit 456a028a accidentally carried the staged 100% renames — shared-index hazard, recorded here. Its vacuous-test finding is roadmap-ticketed | mechanical | shipped | usability review and architect revision applied |
| P2 | landed: 6a188a7a (resume records end to end — profiler.ts capture, read.py's `_reopened`/`_ended` with the opening `at` unchanged; both new tests proved failing on their named defects first; deltas-applied 13 landed 0 pending; render-diff before retake viewed then retaken). The pre-retake diff also showed ~23 files of reference-slot drift predating this plan — the previous plan's burndown-era renders absorbed unviewed; the render tests remain the correctness gate, the slots are drift detection only — recorded here for the morning read | expert | shipped | usability review and architect revision applied |
| P3 | landed: f54346e2 (the stray test and its helpers deleted, imports grep-verified unused; the all_surfaces literal replaced by the derivation over the map's rows — row order, ALL skipped, deduped, bash-3.2 `set -u` safe, the target caught the first form; the CONVENTIONS pair applied; test-changed selected the seven surfaces in the derived order). The design's observation wording corrected to match: the name survives as the derived variable | expert | persistent | usability review and architect revision applied |
| P4 | landed: 9b7e88fd (the ticket as scoped, both stale references named, one outcome — re-point; done-line clean: roadmap 17 tickets 0 problems, links 475/0, docs 151/0) | mechanical | persistent | usability review and architect revision applied |
| P5 | landed: e2d35012's panel returned — four seats' reviews synthesized into `ACTIVE_PLAN_REVIEW.md` (7 root-cause findings R1–R7, notes and roadmap candidates recorded; theCritical R1 and the harness-scope R2 carry the weight) | expert | persistent | usability review and architect revision applied |
| B1 | landed: 85921f8f (eight items drafted from the review document — B2–B9, one per root cause, the notes routed to a roadmap ticket; check-plan clean at 14) | expert | persistent | drafting ticket; drafted from the review document once P5 landed |
| B2 | drafted | expert | shipped | closes R1 — `resumed()`'s eligibility is a records check |
| B3 | drafted | expert | shipped | closes R2 — the resume record's harness scope decided: opencode |
| B4 | drafted | mechanical | persistent | closes R3 — one contract assertion holds the resume event name |
| B5 | drafted | mechanical | shipped | closes R4 — the pre-move spellings and the reference retake |
| B6 | drafted | mechanical | persistent | closes R5 — the stale-reference ticket widened, the vacuous test retired |
| B7 | drafted | mechanical | persistent | closes R6 — the real-tree-case leaf's citation and rule |
| B8 | drafted | mechanical | persistent | closes R7 — the surface-names docstring stated both places |
| B9 | drafted | mechanical | persistent | files the review's roadmap-candidate notes to ROADMAP.md |

## P1 — The install modules move into `devpro/install/`

Applies the design entries [Repo Layout](ACTIVE_DESIGN.md#repo-layout), [Install entry](ACTIVE_DESIGN.md#install-entry) and [Plugins](ACTIVE_DESIGN.md#plugins) (8 passage pairs) and the code change of [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map). Lifetime: shipped.

**Scope (files).** `devpro/install.py` → `devpro/install/install.py`; `devpro/install_base.py` → `devpro/install/install_base.py`; `devpro/install_target.py` → `devpro/install/install_target.py` (renamed nothing, `git mv`); new `devpro/install/__init__.py` holding a one-sentence package docstring, in the style of `devpro/dicing/__init__.py`. Import re-points, the spelling stated (the design's ruling): the moved modules import one another relatively, as the name-import `from .install_base import …` — `devpro/dicing/`'s house style; no `from . import module` line results. Every importer outside the package spells absolute (`from devpro.install.install_base import …`). The `install.py` lines this touches, concretely: line 45 `from devpro import __version__, clauses, install_base` becomes `from devpro import __version__, clauses` (the module reference moves into the sibling import); line 58 `from devpro.install_base import (` becomes `from .install_base import (`, its name list gaining `INSTALLED_MARK` and `REPO_ROOT`, because the qualified uses at `install.py:99`, `:101` and `:288` — `install_base.REPO_ROOT`, `install_base.INSTALLED_MARK` — re-spell as the bare names; line 65 `from devpro.install_target import (` becomes `from .install_target import (`. `install_target.py:26` `from devpro.install_base import PACKAGE_ROOT` becomes `from .install_base import PACKAGE_ROOT`; `install_base.py` imports no install module today and gains none.

**Facts, each with its command and its answer.**

- Importers in the package tree: `git grep -l -E 'install_base|install_target' -- 'devpro/*.py' 'devpro/profiler/*.py'` returns 10 files: `__init__.py`, `agents_file.py`, `cli.py`, `harness.py`, `render.py`, `runner_file.py`, `install.py`, `install_target.py`, `profiler/directives.py`, `profiler/hooks.py`. `devpro/preflight.py` names neither module (0 hits) — not touched.
- Test files naming a module: `git grep -l -E 'install_base|install_target' -- 'tests/*.py' 'tests/*/*.py'` returns 15 files: `tests/_structure.py`, `tests/conftest.py`, `tests/install/conftest.py`, `tests/install/test_checkout.py`, `tests/install/test_dry_run.py`, `tests/install/test_kbase.py`, `tests/install/test_runner_file.py`, `tests/install/test_scratch.py`, `tests/install/test_staging.py`, `tests/profiler/test_stamp.py`, `tests/test_clause_groups.py`, `tests/test_cold_read_tools.py`, `tests/test_devpro_floor_check.py`, `tests/test_guardrail.py`, `tests/test_install_target.py`.
- `tests/_structure.py:23` reads `from devpro.install_base import KBASE_SKILL_DIR, PACKAGE_ROOT` — re-pointed like the rest.
- `devpro/profiler/directives.py:15` spells its import relative from outside the package (`from ..install_base import GENERATED_MARK, HARNESS_OWNERSHIP_MARKERS, INSTALLED_BANNER`) — it re-points to the absolute spelling the rule states: `from devpro.install.install_base import GENERATED_MARK, HARNESS_OWNERSHIP_MARKERS, INSTALLED_BANNER`.
- Docstrings naming a moved module are re-pointed with the search, in the same commit — the rule reaches prose, not only imports. The sites: `devpro/install.py:1` spells `devpro.install_target`, which becomes `devpro.install.install_target`; `devpro/__init__.py:24-29`'s module map names the three moved files bare, and each moved entry's name gains its directory (`install/install_target.py`, `install/install_base.py`, `install/install.py`), summaries and order unchanged, `preflight.py`'s entry staying — `preflight.py` does not move. Two sites are read and left, bare names that read the same after the move: `devpro/install_target.py:14` (`install_base.PACKAGE_ROOT`, the sibling named bare) and `devpro/profiler/hooks.py:19` (`install_base` in prose).
- `devpro/harnesses/resources/opencode/profiler.ts` names the module by path in two comments: line 441 (`devpro/install_base.py` holds the same pattern as `INSTALLED_BANNER`) and line 447 (`HARNESS_OWNERSHIP_MARKERS` in `devpro/install_base.py`). Judgment, as the design asks: both name the path, so both are updated to `devpro/install/install_base.py` — a two-line comment edit, no behavior.
- `profiler.ts`'s stamp/digest logic never reads the Python modules — nothing else in the resource moves.
- Packaging: `pyproject.toml` discovers packages via `[tool.setuptools.packages.find]` `include = ["devpro", "devpro.*"]` (lines 35-36) — `devpro.install` is swept in without a `pyproject.toml` edit; `just test wheel` verifies the built wheel.
- Doc set: `git grep -l -E 'install_base|install_target' -- PROJECT_DOCS` returns 7 files. The three pair targets are edited via their pairs. `packaging.md` (2 hits), `agents-file.md` (1), `rendering/harnesses-and-families.md` (1) name the modules by bare name or read as they stand — no edit; the closing search records them read. In `subsystem-map.md`'s Install machinery bullet the modules are named bare throughout and read the same after the move — except the imports-layer sentence at `:143-146`, which is **false before the move**: `devpro/preflight.py:21` imports `devpro.errors` alone, no install module. The move re-points what exists; this one sentence is corrected in the same commit under the contract-moves rule — the correction states what the imports are, not what the move wishes they were. The corrected sentence, verbatim: `The imports layer: install_base.py imports no install module; install_target.py imports install_base.py; preflight.py imports no install module; runner_file.py imports install_base.py; agents_file.py imports install_base.py, install_target.py and preflight.py; install.py imports all of them.` This correction is the plan's one directed exception to the Kickoff's search-and-report rule, named here because the reviewer verified the sentence false today.

**Steps.** `git mv` the three modules; create `__init__.py`; fix the moved modules' mutual imports (relative, per the spelled lines); re-point the 9 other package files and the 15 test files (absolute); re-point the docstring sites the search names (the rule above); update the two `profiler.ts` comment paths; apply the 8 pairs verbatim; apply the `subsystem-map.md` imports-layer correction; run the doc-set search of the replaced wording and read each hit.

**Done-line (run once, at the end).** `just test` + `just test profiler` (the gate plus the profiler surface, whose package sources were re-pointed) + `just test wheel` (the wheel now builds with the new subpackage) + `just lint` + `just sweep-python` + `just check-links`; `just dev-check-design-deltas-applied` prints one line per pair naming its target leaf — the pairs whose target lines name `repo-layout.md`, `install-entry.md` or `plugins.md` all read `landed` (8), the capture/agents-column pairs staying `pending` until P2. Leftover, named: the reference slots hold the pre-move install tree; P2 views the rendered drift, then retakes.

## P2 — A resumed run reopens its dispatch

Applies the design entries [The agents column — SPEC](ACTIVE_DESIGN.md#the-agents-column) (1 pair), [The opencode capture](ACTIVE_DESIGN.md#the-opencode-capture) (2 pairs) and [The agents column — ARCHITECTURE](ACTIVE_DESIGN.md#the-agents-column-1) (3 pairs). Lifetime: shipped.

**Scope (files).** `devpro/harnesses/resources/opencode/profiler.ts` — the capture writes the **resume record**: at a `subagent`/`task` call's return, where the child's id already names records in the stores, the capture writes the resume record — the opening record of the child's next run, an event and no tool, its `session` the child's id, as the idle record is — into the store that id names, and writes **no second dispatch record** beside the first: the suppression alone is not the change, the resume record itself is what the follow-up's return writes. It carries its own event name, the coder's to fix (e.g. `resume`), so the read cannot confuse it with the child's idle records. The name's homes follow the idle precedent (`"experimental.idle"` is written in `profiler.ts` and matched through `IDLE` at `read.py:43`): the capture owns the name — the literal stands where `profiler.ts` writes the resume record — and the read matches it through one constant beside `IDLE` at `read.py:43`; no other `read.py` site spells the string. The new name's pin is the runner's event-set assertion, `test_capture.py:558` (`{record["event"] …} == {"experimental.idle"}`): it gains the new name, and updating it is in scope. `devpro/profiler/read.py` — the read treats a resume record as reopening the dispatch it names: the run it opens ends at the child's next empty-background idle as the first run did; the dispatch's opening `at` stays the first opening (no re-rank, the color rule unchanged). No second home: the reopen rule lives in `read.py`'s derivation, the record writing lives in `profiler.ts`.

**Tests, with the defect each fails on** (`clauses.TEST_PRECONDITION`).

- `tests/profiler/profiler_contract_runner.ts` gains a case: a second `subagent` call whose result names a child id an earlier call's record already names (`ses_output`, the first case's child). The runner writes no store — every case built on it asserts over `out["records"]` — so the store never enters this test. New test in `tests/profiler/test_capture.py`, driving the runner like the existing case `test_the_capture_builds_its_record_over_host_shape_inputs` (`test_capture.py:511`): it asserts over `out["records"]` that the follow-up yields a record carrying the resume event name and no `tool`, its `session` the child's id, and that exactly one dispatch record for `ses_output` stands. Defect — the follow-up writes a **second dispatch record** instead of the resume record, so the records show two dispatches for one child; the run fails before the fix, passes after.
- New case in `tests/profiler/test_stores.py`, beside the ended/running cases (`test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle`, `:99`), hand-writing its records as that test does: defect — a **resumed child stays read as ended**: the read holds the child's last idle final and never reopens the dispatch, so the board loses a running dispatch that is actually working. The run fails before the `read.py` change, passes after. One defect is named because only this one can fail: with no second dispatch record written and the opening `at` unchanged, a re-rank cannot arise.

**Facts.** `running_dispatches` lives at `devpro/profiler/read.py:115`; its consumers: `git grep -l 'running_dispatches' -- devpro tests` → `devpro/kanban/server.py:43,262` (import + call, unchanged), `tests/profiler/test_stores.py`. `IDLE = "experimental.idle"` at `read.py:43` is the existing event-name discriminator the resume event name must not collide with. The existing tests pinning the child's end/duration join — `tests/profiler/test_tree.py`'s `test_a_dispatch_row_reads_the_childs_own_end_and_run` (`:28`) and `test_an_intermediate_idle_fills_nothing` (`:51`), which pin `joined_session`'s `duration_ms` taken from the child's latest empty-background idle (`read.py:89`) — are outside this package's scope: if one fails, the resume record changed the child's end contract — report it, do not edit it.

**Pairs.** The 6 pairs above applied verbatim; then the doc-set search of the replaced wording, each hit read.

**Done-line.** `just test` (the gate's full run; its `tests` dir covers the profiler and kanban surfaces) + `just lint` (the shipped resource is type-checked here) + `just sweep-python` + `just render latest` + `just render-diff` — **before the retake**: the report shows the rendered drift P1 and P2 produced (at minimum the install-path re-points the reference slots hold); anything beyond the two packages' rendered changes is reported, not absorbed + `just retake-reference` + `just render-diff` (clean — `latest` is the same tree's render; this closes P1's named leftover) + `just dev-check-design-deltas-applied` (**fully clean** — last pair package) + `just check-links`.

## P3 — The wheel parity pytest retired, `all_surfaces` derived, CONVENTIONS amended

Carries the code change of [Packaging](ACTIVE_DESIGN.md#packaging) (prose entry — no pair) plus the CONVENTIONS amendment. Lifetime: persistent.

**Scope.**

- `tests/install/test_checkout.py`: delete `test_the_wheel_checks_tree_side_and_a_checkout_install_agree_on_a_stray_under_the_package` (line 85) and its helpers `_tree_side` (line 58) and `_ignored` (line 72); with them go `_DEVPRO_ROW` (line 17) and the imports only they used (`DEVPRO_COPY`, `SHIPPED_PACKAGES`, `package_copies`, `subprocess` — verify each with a grep inside the file before removal; `just lint` fails on what survives unused). The module docstring (line 1) drops the `the wheel's tree case` segment. `tests/install/conftest.py`'s `_plant_file` (line 90) stays, its other users unaffected.
- `devtools/scripts/test-changed.sh`: the literal `all_surfaces=(devpro profiler kanban render dupe_sweep docs wheel)` (line 27) is **replaced by a derivation** — the name and its two other uses stay: the `ALL` walk at line 62 and the chosen set's order at line 76. The derivation reads `TEST_SURFACE_MAP` (already read into `rows` at line 28): walk the rows in order, take each row's surface field, skip the `ALL` keyword — the `justfile` and `devtools/scripts/` rows stay in the map, `ALL` is their wildcard, not a surface — and deduplicate on first occurrence. The derived array, exactly: `render dupe_sweep profiler kanban devpro wheel docs`. `test.sh` also carries `cold-read` and `slow` arms that no map row names; the old literal never ran them either, and the derivation keeps them out. Expected consequence, accepted: the display/run order of chosen surfaces follows the map's row order — for the `ALL` rows, `render dupe_sweep profiler kanban devpro wheel docs` instead of the old literal order.
- `devtools/tests/test_changed_map.py`: the docstring (lines 6-7) states the settled wording — the **map** is the one home of the surface names, `test.sh`'s case statement is what runs them, and this suite holds the two in agreement — replacing the sentence that claimed `test.sh` as the names' one source.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md`: the amendment the contract move requires, applied as the passage pair below. No runner target reads CONVENTIONS wording: the applied text is confirmed against this pair in the closing commit's diff, and `just check-links` covers the leaf's links.

  **As it stands** — the leaf's second and third paragraphs (`:7-19`):

  ```
  The recipe's own run is not that case: a check the recipe hands this repository's tree to passes or
  fails in a target nobody counts as a test, and its fixture cases say only what the fixtures hold. The
  case is a test that hands the check the repository it ships in — the checkout's `PROJECT_DOCS` or
  `devpro/` tree — and passes where that tree does.

  Which trees the case reads is the check's to state, and a check whose own sides read different trees is
  pinned side by side. `check-wheel` holds the wheel's package data to the index — `git ls-files
  --cached --others --exclude-standard` — while an install run from a checkout stages `devpro/` from the
  filesystem. The two agree on every path `.gitignore` covers only where the walk drops it by its own rule:
  `__pycache__` is out of staging as bytecode, and the index never lists it. Every other path is on both
  sides or on neither — an untracked stray the index does not ignore is counted by both — so the case pins
  that over this checkout's `devpro/` tree, a gitignored stray excluded by both and any other stray counted
  by both.
  ```

  **Becomes:**

  ```
  A case that hands the check the repository it ships in — the checkout's `PROJECT_DOCS` or `devpro/`
  tree — is a test, and its fixture cases say only what the fixtures hold. Where the check runs its
  real-tree case itself, on every run of the recipe that carries it, and that run is a counted test
  surface, the check's own run is the case: `check-wheel` compares the whole wheel's non-`.py` set
  against the real repository tree on every wheel build (`check-wheel.sh:47-49`), and the wheel build is
  the `wheel` test surface — the pytest that re-derived that comparison as a test-side pin is retired.
  No test plants files in the regular source tree: a probe lives in the scratch space or a temp
  directory, never beside the shipped sources.

  Which trees the case reads is the check's to state, and a check whose own sides read different trees is
  stated side by side. `check-wheel` holds the wheel's package data to the index — `git ls-files
  --cached --others --exclude-standard` — while an install run from a checkout stages `devpro/` from the
  filesystem. The two agree on every path `.gitignore` covers only where the walk drops it by its own rule:
  `__pycache__` is out of staging as bytecode, and the index never lists it. Every other path is on both
  sides or on neither — an untracked stray the index does not ignore is counted by both — so the check's
  own run holds that over this checkout's `devpro/` tree: a gitignored stray excluded by both, any other
  stray counted by both.
  ```

  The leaf's first paragraph (`:3-5`) stays as it stands.

`just test-changed` reads its surface list off the working tree's uncommitted paths (`git status --porcelain -uall`, `test-changed.sh:40`), not off the plan: the observation below is read against a tree whose only uncommitted paths are this package's — each earlier package's work is committed, and a stray uncommitted path from elsewhere would name a surface this package did not earn.

**Observations a coder checks the deletions against** (the design's own). `tests/install/test_checkout.py` holds the is-checkout, uncommitted and git-refusal cases and no stray test; `devtools/scripts/test-changed.sh` names no `all_surfaces` literal array.

**Done-line.** `just test devpro` + `just test dupe_sweep` (the map suite's surface) + `just lint` (shellcheck over the edited script, and no unused-import residue) + `just sweep-python` + one `just test-changed` run read as the observation: the surfaces it lists come from the map, in the map's order, `ALL` absent + `just check-links` (the CONVENTIONS leaf edit, its links confirmed).

## P4 — ROADMAP ticket: the stale test references

Persistent. Off-plan finding recorded, not folded into another package: `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md` names two test files that do not exist — `:30` names `tests/test_devpro.py`, `:34` names `tests/test_devpro_install.py`. Verified: `ls tests/test_devpro.py tests/test_devpro_install.py` → both absent; `git grep -l 'test_devpro_install' -- tests devpro devtools` → nothing. The cases those sentences name live elsewhere today: the render-side property cases (frontmatter, placeholders, refusals, structural rules, tuning text) in `tests/render/` and `tests/install/test_tuning_table.py`; the install and agents-file cases in `tests/install/` (`tests/install/test_agents_file.py` among them) and `tests/test_opencode_entry.py`.

**Scope.** One `###` ticket under the `## Bugs` category of `ROADMAP.md`: heading naming the defect (stale test references in *Why There Is No Verification Verb*), body = the fact, the commands above and their answers, and the fix: re-point both sentences to the tests that now hold the cases they name — the tree supports it, the homes above exist; nothing is dropped. Nothing else in the leaf is touched.

**Done-line.** `just dev-check-roadmap` + `just check-links`.

## P5 Post-plan review

Dispatch the post-plan reviewers with the project documents and the design — the domains changed substantively: a Python coder (the move, `read.py`, the tests), a TypeScript coder (`profiler.ts`, the contract runner), a shell coder (`test-changed.sh`), `devpro-architect` (structure and the project documents' claims about the code) and `devpro-prompt-engineer` (the project documents changed). Each writes their own review in the scratch directory, independently; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md` at the repository root, de-duplicated and reconciled, and the commit that adds it sets this row `landed`. No user-flow audit is planned: this is not a release hardening plan.

**Done-line.** The review document exists at the root, complete; the commit that adds it carries this row's `landed`.

## Post-plan burndown

Drafted from [`ACTIVE_PLAN_REVIEW.md`](ACTIVE_PLAN_REVIEW.md) — the four-seat post-plan review's
de-duplicated findings R1–R7, one item per root-cause group. The review's roadmap-candidate notes
(the `clip()` drift, `read.py`'s never-idling read, the tsconfig runner gap) predate or outscope
this plan: they go to `ROADMAP.md`, filed by B9, not into these items.

### B1 Post-plan burndown

The section's items below, drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review landed.

### B2 — `resumed()`'s eligibility test is a records check

Closes R1 (typescript, Critical). Lifetime: shipped.

**Scope (files, symbols).** `devpro/harnesses/resources/opencode/profiler.ts` — `resumed()` (`:626-629`) and its docstring (`:621-625`); `tests/profiler/profiler_contract_runner.ts` — one new case; `tests/profiler/test_capture.py` — one new test driving it, and the docstring sentence at `:603` restated. Nothing else: the read side is B3's.

**Facts, each with its command and its answer.**

- `sed -n '621,629p' devpro/harnesses/resources/opencode/profiler.ts` → the docstring's first sentence reads "resumed is the child a call resumed: a subagent call's child, where it already stands as a dispatch in the stores", and the body decides on `existsSync(sessionFile(root, child))` (`:629`) — a path check: the store *file* for the child's id, never the records the id names.
- The design's words, applied at `ACTIVE_DESIGN.md:56` and `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md:31`: "where the child's id already names records in the stores".
- `grep -n "writes no store" tests/profiler/test_capture.py` → `:603` — the follow-up case's docstring claims "The runner writes no store the case reads", and the discriminating case does build one.
- The seat's probed consequences, per the review: a genuinely new child's acknowledgment is misclassified as a resume — no dispatch record is written (the parent's call vanishes from its store), the resume record would reopen a sibling's dispatch, and `sessionStamp` answers `UNSTAMPED` for a brand-new store; the contract runner re-run over one directory reclassified its own first acknowledgment.

**Steps.** `resumed()`'s body decides by the child's own records, per the review's fix; the two docstrings restated to what the body reads. The new runner case, the typescript seat's sketch: a fresh root, two acknowledged dispatches with distinct children, each acknowledgment writing the parent's dispatch record. The new test, beside `test_the_capture_builds_its_record_over_host_shape_inputs` (`test_capture.py:511`), asserts over `out["records"]`. `clauses.TEST_PRECONDITION`: the defect — a genuinely new child's acknowledgment is classified as a resume, so the records hold one dispatch record and one resume record where two dispatch records stand; the run fails before the fix, passes after.

**Done-line.** `just test profiler` + `just lint` (the root tsconfig type-checks the resource) + `just sweep-python` (the restated test docstring) + `just render latest` + `just render-diff` — before the retake: the drift is the resource the reference slots graft (`rendered/reference-*/…profiler.ts`); anything beyond this package's rendered change is reported, not absorbed + `just retake-reference` + `just render-diff` (clean).

**Commit.** One commit; explicit paths `devpro/harnesses/resources/opencode/profiler.ts tests/profiler/profiler_contract_runner.ts tests/profiler/test_capture.py`; the attribution line the Kickoff states.

### B3 — the resume record's harness scope: opencode

Closes R2 (prompt-engineer HIGH, architect Warning, python Note). Lifetime: shipped.

**Decision.** Scope, not produce: the SPEC sentence and the ARCHITECTURE resume sentences gain the opencode qualifier, and the unreachable claude reopen branch is retired — until a claude producer exists. Consequence: SPEC no longer promises an outcome claude does not deliver; the claude read keeps the `SubagentStop` close alone. Declined: adding a claude producer — the claude read branch would render duplicate cards, the exact defect the design closed for opencode, and no live claude run writes a resume record.

**Scope (files, symbols).** `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md` — the resume sentence (`:6-7`); `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — the resume sentences (`:13`, `:19` the close rule, `:22` the ordering sentence); `devpro/profiler/read.py` — the claude reopen branch in `_ended` (`:239-244`) retired, its docstring (`:221-224`) restated, and `_reopened` (`:248`) retuned as the review's fold note directs (the moment-returning shape to a boolean helper) where the retirement leaves it; `tests/profiler/test_stores.py` — `test_a_resumed_child_reopens_its_dispatch`'s third assertion (`:208`) re-pointed.

**Facts, each with its command and its answer.**

- `grep -n "follow-up that resumes" PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md` → `:7`, no harness qualifier. Only the opencode plugin writes a resume record: `grep -rn '"resume"\|RESUME' devpro/profiler devpro/harnesses/resources/opencode` → `read.py:46`, `profiler.ts:613` — `capture.py`'s claude side records `SubagentStop` alone (`grep -n "SubagentStop" devpro/profiler/capture.py`).
- `sed -n '239,244p' devpro/profiler/read.py` → the claude branch that skips a `SubagentStop` end where a later resume stands — reachable only from a hand-authored record.
- The seat's probe: the reopen test's third assertion (`:208`) passes with `_reopened` stubbed to return nothing — it pins nothing about the resumed run's close.
- `grep -n "resume" tests/profiler/test_stores.py` → the opencode case alone — no test builds a claude resume, so retiring the branch breaks no pinned behavior.

**Steps.** Scope the doc sentences to opencode; retire the branch, keeping the stop's own end; re-point the third assertion so it fails where `_reopened` is stubbed out; retune `_reopened` per the note.

**Done-line.** `just test` (the gate — the read side's tests live in its `tests` dir) + `just lint` + `just sweep-python` + `just check-links` (the two doc leaves) + `just dev-check-design-deltas-applied` — **expected to report misses**: the pairs whose target sentences this item scopes (the SPEC the-agents-column pair, the ARCHITECTURE the-agents-column pairs) read as drifted because the item amends their applied text deliberately; the run's only misses are those named pairs, and the drift resolves at the plan's landing, where the design is deleted.

**Commit.** One commit; explicit paths `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md devpro/profiler/read.py tests/profiler/test_stores.py`; the attribution line the Kickoff states.

### B4 — the resume event name held by one contract assertion

Closes R3 (python Warning, typescript contract gap). Lifetime: persistent.

**Scope (files, symbols).** `tests/profiler/test_stamp.py` — one contract test beside `test_the_two_masks_redact_alike` (`:20`); `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md` — the widening applied.

**Facts, each with its command and its answer.**

- `grep -n 'const RESUME' devpro/harnesses/resources/opencode/profiler.ts` → `:613`; `grep -n '^RESUME' devpro/profiler/read.py` → `:46`. No machine holds them together: the tests pin the literal's value on each side — the runner's event-set pin (`test_capture.py:558`) and the read-side records (`test_stores.py:199`) — so a rename on either side passes everything.
- The seat's probe: with `read.RESUME` rebound, a mid-run resumed store reads the dispatch *ended*.
- Reading one side's source text has house precedent: `devtools/tests/test_changed_map.py:17` (`_surfaces`) parses `test.sh`'s case arms by regex; the same leaf's rule reaches two resources carrying one text.

**Steps.** One contract test: read `read.RESUME` and the resource text's `const RESUME = "…"` literal, and fail where they differ — not a third test of the value. Apply the CONVENTIONS widening: the rule reaches record-name constants one side writes and the other matches, the new test its case.

**Done-line.** `just test profiler` + `just check-links` (the CONVENTIONS leaf).

**Commit.** One commit; explicit paths `tests/profiler/test_stamp.py PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`; the attribution line the Kickoff states.

### B5 — the pre-move spellings the searches could not reach

Closes R4 (architect Warning, python Warning). Lifetime: shipped.

**Scope (files, symbols).** `devpro/install/install.py` — the wrapper origin stamp (`:622`); `PROJECT_DOCS/ARCHITECTURE/packaging.md` — the install-module spellings (`:62`, `:65`); the reference retake the stamp change requires.

**Facts, each with its command and its answer.**

- `sed -n '622p' devpro/install/install.py` → `_write_created(wrapper, stamped(wrapper_data, origin=f"{PACKAGE_ROOT.name}/install.py"), mode=0o777)` — a format string the design's reference search and the doc closing search cannot reach; every installed wrapper carries `!INSTALLED! from devpro/install.py`.
- `grep -rln 'from devpro/install.py' rendered/` → 7 slots (`reference-claude`, `reference-gemma`, `reference-mage`, `reference-opencode`, `latest`, `pe-postplan`, `pr-pe-review`) — the retake is required, the drift is the stamp line.
- `grep -n "install_base" PROJECT_DOCS/ARCHITECTURE/packaging.md` → `:62` (`install_base.checkout_root`) and `:65` (`install_base.py` alone) — the modules' homes are `devpro/install/install_base.py` since P1.

**Steps.** The origin spelled to the moved home — `f"{PACKAGE_ROOT.name}/install/install.py"`; the leaf's names re-pointed to the moved spellings; the retake sequence run.

**Done-line.** `just test devpro` (the install surface) + `just test wheel` (the shipped stamp) + `just lint` + `just render latest` + `just render-diff` — before the retake: the drift is the stamp line in the wrapper slots; anything more is reported, not absorbed + `just retake-reference` + `just render-diff` (clean).

**Commit.** One commit; explicit paths `devpro/install/install.py PROJECT_DOCS/ARCHITECTURE/packaging.md`; the attribution line the Kickoff states.

### B6 — the stale-reference ticket widened, the vacuous test retired

Closes R5 (architect Warning, python Note, prompt-engineer LOW). Lifetime: persistent.

**Scope (files, symbols).** `ROADMAP.md` — the `## Bugs` ticket `### Stale test references in Why There Is No Verification Verb` widened to its class; the `## Testing` ticket `### The repo-root include-line test names a defect the install no longer has` removed, its work taken up here. `tests/install/test_runner_file.py` — `test_an_install_whose_project_is_this_repository_writes_the_devpro_include_line` (`:176-186`, its `usefixtures` decorator at `:175`) deleted.

**Facts, each with its command and its answer.**

- `git grep -n 'test_devpro' -- PROJECT_DOCS ROADMAP.md` → the ticket's two (`why-there-is-no-verification-verb.md:30,34`) plus: `packaging.md:31`; `rendering/structural-rules.md:27,34`; `composed-text-is-never-rescanned.md:6`, whose named test is now `tests/render/test_families.py:358` (`sed -n '355,360p' tests/render/test_families.py`); `clause-paragraphs.md:11`; `ROADMAP.md:131,187`; and `harness-profiler/the-operational-context-stamp.md:43` with `code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md:13` naming `tests/test_devpro_profiler.py` — absent like the others (`ls tests/test_devpro_profiler.py` → absent). The widened ticket names every site the search returns.
- `sed -n '30,34p' PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md` → the leaf's property list. The widened ticket's re-point statement is checked by one observation sentence listing the home file names and a grep returning nothing — the current ticket's "nothing is dropped" gives the executor no observation: the leaf names six properties, the ticket homes for five, `tests/render/test_frontmatter.py` omitted.
- `sed -n '176,186p' tests/install/test_runner_file.py` → the test; its patch target `devpro.install.install_base.REPO_ROOT` is inert post-move — `devpro/install/install.py:83` binds `REPO_ROOT` as its own import — and the include-line assertion duplicates the sibling cases (`test_runner_file.py:34`, `:201`). Ticket facts are recorded by the test's name, never by line numbers.

**Steps.** Widen the Bugs ticket — every stale site, the search command and its answer, the six-home observation; delete the test in the commit stating no behaviour is left unexercised by it — the sibling cases hold it.

**Done-line.** `just dev-check-roadmap` + `just check-links` + `just test devpro` (the install surface the retired test lived in) + `just lint` (no unused-import residue).

**Commit.** One commit; explicit paths `ROADMAP.md tests/install/test_runner_file.py`; the attribution line the Kickoff states.

### B7 — the real-tree-case leaf's citation matched, its rule observable

Closes R6 (prompt-engineer MEDIUM ×2, architect Note). Lifetime: persistent.

**Decision.** The rule narrows to the observable failure it came from — a probe lives in scratch or a temp directory, never under the checkout's `devpro/` or `PROJECT_DOCS/` — so `_plant_file` reads compliant at a glance. Declined: a mechanical `git status` check — the design's settled state rules no enforcement.

**Scope (files, symbols).** `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md` — the citation (`:11`) and the planting rule (`:13-14`).

**Facts, each with its command and its answer.**

- `sed -n '11p' PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md` → the leaf cites `check-wheel.sh:47-49`; `sed -n '30p' PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md` → the same claim cited as `devtools/scripts/check-wheel.sh:48`, the `in_tree` assignment — the two leaves disagree by one line (`check-wheel.sh:47` is the `in_wheel` assignment).
- `sed -n '13,14p' …` → the bare prohibition; `sed -n '90,91p' tests/install/conftest.py` → `_plant_file`'s call sites stage into `tmp_path`-rooted trees — the rule reads as violated by a compliant helper.

**Steps.** Cite `:48`, the `in_tree` assignment, matching `the-gates.md`'s spelling; narrow the rule as the decision states.

**Done-line.** `just check-links` + `just dev-check-design-deltas-applied` — **expected to report one miss**: the real-tree-case leaf is P3's pair target, and the item amends its applied text deliberately; the run's only miss is that pair, and the drift resolves at the plan's landing, where the design is deleted.

**Commit.** One commit; explicit path `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md`; the attribution line the Kickoff states.

### B8 — the surface-names docstring states both places

Closes R7 (python Note). Lifetime: persistent.

**Scope (files, symbols).** `devtools/tests/test_changed_map.py` — the module docstring (`:6-7`).

**Facts, each with its command and its answer.**

- `sed -n '6,7p' devtools/tests/test_changed_map.py` → "The map is the one home of the surface names; test.sh's case statement is what runs them" — backwards: `_surfaces` (`:17-24`) takes the *set of legal names* from `test.sh`'s case arms and holds the map's rows to them — a new surface is added in `test.sh` first.

**Steps.** State the two places and what each holds — `test.sh` defines the names, the map assigns paths to them.

**Done-line.** `just test dupe_sweep` (the map suite's surface).

**Commit.** One commit; explicit path `devtools/tests/test_changed_map.py`; the attribution line the Kickoff states.

### B9 — the review's roadmap candidates filed

Files the review's notes and watch items to `ROADMAP.md`; closes no finding. Lifetime: persistent.

**Scope (files, symbols).** `ROADMAP.md` — one `###` ticket under `## Bugs`.

**Facts, each with its command and its answer.**

- The `clip()` drift — the review's Node probe reports `profiler.ts:118` emitting `limit` code points against `values.py`'s `limit + 1`. The re-probe at drafting: `python3 -c "from devpro.profiler.values import clip; print(clip('abcdefghij', 5))"` → `abcd…` (5 code points), and the same one-liner over the TS `clip` body → `abcd…` (5 code points) — the divergence does not reproduce at `profiler.ts:118` against `values.py:131`. The ticket records the note and the re-probe, to be settled by a probe that shows the drift or closed as unfounded.
- The never-idling read — `sed -n '221,244p' devpro/profiler/read.py` → `_ended` adds ids only where a closing record stands; a child whose store never holds one keeps its dispatch running indefinitely — the read's assumption, recorded visible.
- The tsconfig gap — `cat tests/tsconfig.json` → `"include": ["opencode_entry_runner.ts"]` — no tsconfig program type-checks `tests/profiler/profiler_contract_runner.ts` (`just lint-runner-typescript` reads this file alone).

**Done-line.** `just dev-check-roadmap` + `just check-links`.

**Commit.** One commit; explicit path `ROADMAP.md`; the attribution line the Kickoff states.
