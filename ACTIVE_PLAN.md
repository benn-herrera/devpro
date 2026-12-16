# Active plan — Archify burndown: each decision made once

This plan implements the accepted design in [`ACTIVE_DESIGN/`](ACTIVE_DESIGN/entry-point.md): two
ARCHITECTURE delta entries and fourteen Code delta entries, in eleven packages, then the post-plan
review and its burndown, then a patch version bump. Every command's output, every file written and every message printed stays
as it is, except the one fix the design names: a profiler page no longer links an opencode call that
names its own session to the page that call sits on.

## Kickoff

**Base.** HEAD `dd5e7609`, with the design tree `ACTIVE_DESIGN/` committed. No code, test or
contract document differs from HEAD at drafting: `git status --porcelain -- devpro devtools
PROJECT_DOCS justfile` returns nothing. Every `file:line` below is HEAD's.

**Tests are transient.** Every test and probe in this plan is a one-off under `.devpro-temp/<ID>/`,
where `<ID>` is the package's ID. It is never committed and never wired into a runner target. The
pytest suite is a stub: each file under `tests/` and `devtools/tests/` holds one
`assert True` (`wc -l tests/*/*.py tests/*.py devtools/tests/*.py` gives 2 lines per file), so
`just test` is a smoke check and proves no behavior. Rebuilding the suite is the next plan's work.

**How a package verifies.**

- **Pin before you edit.** A capture or probe that pins current behavior runs on the unchanged
  code, before the package's first edit to the file it covers, and again after the change. The
  report quotes both results. A capture first taken after the change, fitted to its output, meets
  no done-line.
- **Captures.** A CLI capture runs through a runner target (`just dev-devpro <verb> …`, `just
  render`, `just dice`). It writes stdout, stderr and the exit status each to its own file under
  `.devpro-temp/<ID>/before/` and `.devpro-temp/<ID>/after/`. The two directories are compared with
  `command diff -r`. A difference is reported with the line it differs on. It is never explained
  away, and the capture is never adjusted to remove it.
- **Probes.** A probe that calls a function no verb reaches is a script under `.devpro-temp/<ID>/`.
  It runs under the repository's venv interpreter with `PYTHONPATH=.`, as the python-coder
  definition's verification clause directs, and writes its output to a file for the same
  before-and-after diff.
- **Frozen inputs.** A capture reads copies made under `.devpro-temp/<ID>/` before its first run
  whenever its input is something this plan's packages change: `ACTIVE_DESIGN/`, `ROADMAP.md`,
  `PROJECT_DOCS/ARCHITECTURE/` and the active plan. It also uses copies for anything another
  process writes while the package runs, which is the profiler stores. No package changes
  `PROJECT_DOCS/SPEC/`, so a capture over SPEC reads the live tree.
- **Scratch `HOME`.** Anything that renders or installs runs under a scratch `HOME` (CONVENTIONS.md,
  Scratch for tests and recipes). `just render` sets its own. A `just dev-devpro install` capture runs
  as `HOME=$PWD/.devpro-temp/<ID>/home-<run> just dev-devpro install …`, where `<run>` is `before`
  or `after` and the directory is new and empty when the run starts.
- **Project install captures do not consult the commit state.** A project install calls
  `uncommitted_sources` only to keep the block in a user-global agents file that already holds a
  devpro marker line. `devpro/agents_file.py:409-413` returns before `refuse_uncommitted(uncommitted())`
  where `_has_no_marker_line(global_text)`, and `_lenient_text` (`:321-324`) reads a missing file
  as empty. Under a new, empty scratch `HOME` there is no such file. So a project-install capture
  runs identically over an edited `devpro/`. A user-level install is refused while `devpro/` holds
  uncommitted changes (`agents_file.py:194-198`). No package captures one; each verifies
  user-level behavior by reading and says so in its report.
- **The live status document is not a fixture.** Never run `edit-plan-ticket` through the runner in
  this repository: it writes `ACTIVE_PLAN_STATUS.md`, whose every row is the dispatching session's.
  No package edits that file.
- **Each `just` target in a done-line runs once,** at the package's end. Captures and probes run
  when the package's verification steps say.

**Commits.** Each package closes in one commit carrying its work, with a body and the attribution
line the development skill's *Commits and pull requests* states. A package that runs concurrently
with another commits only its own paths (`git commit -- <paths>`).

**Doc-set search.** A package that removes or renames a name greps `PROJECT_DOCS` for it once its
change is made (`git grep -n -w '<name>' -- PROJECT_DOCS`) and reads each hit. The package reports a
statement its change left false to the session. It does not rewrite that statement, unless the
statement is the package's own design-entry target.

**Base evidence**, run at the base on 2026-12-15:

1. `just lint` → exit 0 (`Success: no issues found in 131 source files`). It takes 1 s.
2. `just test` → exit 0. Its tail is `links checked: 500, broken: 0`, `documents checked: 147,
   problems: 0` and `check-wheel: … devpro-0.19.0-py3-none-any.whl`. It takes 5 s.
3. `just dev-check-design` → `design checked: …/ACTIVE_DESIGN/entry-point.md, entries: 16,
   problems: 0`, exit 0. `just dev-check-roadmap` → `roadmap checked: …/ROADMAP.md, tickets: 16,
   problems: 0`, exit 0.
4. `just render ctl-a`, `just render ctl-b`, then `just render-diff ctl-a ctl-b` → empty output.
   Two renders of an unchanged tree compare empty, which A1 and A2 rely on.
5. For the sessions the A11 brief names, `just dev-devpro profiler tree <claude session>` → 64
   `new context` lines and 2 `compacted` lines. `just dev-devpro profiler tree --format html
   <opencode session>` → a page naming a dispatcher.
6. `just test-undice-spec`, `just test-undice-architecture`, `just test-undice-conventions` and
   `just dev-check-links` pass at `dd5e7609`, and bun is on PATH.

**Battery cost.** `just lint` takes 1 s and `just test` takes 5 s. A package's done-line battery is
seconds, not minutes, so a package verifies once at its end rather than repeating it between
edits.

## Order

The code packages share one build: `just lint` runs black, isort, flake8 and strict mypy over all
of `devpro/`, and `just test` builds the wheel. They therefore run serially, one at a time, in this
order:

**A1 → A2 → A4 → A5 → A6 → A7 → A8 → A9 → A10 → A11 → A12 → A13 → (burndown items) → A14.**

A3 edits only `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`. It runs after A1 lands, so its done-line
can find all three design pairs landed. It may run concurrently with A2, because A2 edits neither
`devpro/dicing/` nor `devpro/doccheck/` (the code A3's done-line runs), and A3's inserted text holds
no link that A2's `check-links` run could find broken. A3 must land before A4 is dispatched, because
A5's done-line needs every pair landed. At most two packages run at once, under the cap of 4.

A14, the version bump, runs last, after A13's burndown items have all landed.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| A1 | Install: one per-harness step, each decision made once | shipped | expert | first |
| A2 | Preflight: the wildcard branch goes, the comparison is named | shipped | expert | after A1 |
| A3 | ARCHITECTURE delta: Repo Layout | persistent | mechanical | after A1; may run with A2; lands before A4 |
| A4 | Packaging: the `ticketedit` import cycle goes | shipped | mechanical | after A2 and A3 |
| A5 | Plan Status Form: each reading decision made once | shipped | expert | after A4 |
| A6 | check-links: one refusal sequence for both check verbs | shipped | expert | after A5 |
| A7 | check-tree: one real-path map, a named reachability walk | shipped | expert | after A6 |
| A8 | File names and layout: heading records and one kind decision | shipped | expert | after A7 |
| A9 | File content and Reassembly: one placed level, one shift back | shipped | expert | after A8 |
| A10 | Board: one Contents-line search, one active-design test | shipped | expert | after A9 |
| A11 | Profiler session: one derivation per value, and the self-link fix | shipped | expert | after A10 |
| A12 | Post-plan review of A1–A11 | persistent | expert | after A1–A11 land |
| A13 | Post-plan burndown: draft A12's items | persistent | expert | after A12 |
| A14 | Patch version bump, 0.19.0 to 0.19.1 | shipped | mechanical | last, after every burndown item lands |

## Packages

### A1 — Install: one per-harness step, each decision made once

- **Implements**: [Code delta, Install entry](ACTIVE_DESIGN/code-delta/install-entry.md);
  [Code delta, Renders and copies](ACTIVE_DESIGN/code-delta/renders-and-copies.md), items 1–8;
  [ARCHITECTURE delta, Install entry](ACTIVE_DESIGN/architecture-delta/install-entry.md). The
  contract moves in the change that motivates it.
- **Scope**:
  - `devpro/install/install.py`: `install`, `_install_managed_paths`, `preflighted_install`,
    `_one_project_renamed_once` (its docstring) and `install_selected`. Two new functions go there:
    the per-harness step, and the one helper for the project and user-level decisions.
  - `devpro/cli.py`: `_run`'s `install` branch.
  - `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md`: the Install entry pair's Becomes text
    replaces its As-stands passage verbatim. The As-stands passage is `install-entry.md:27`
    ("install is user-level; `cli.py` passes the harness directory to `install`, which
    computes"). The Becomes text holds no relative link, so there is nothing to rebase.
- **Decided**:
  - The builder both routes pass is `cli._tuned` closed over `args`.
  - The builder's settings-entry parameter becomes `HarnessSettings | None`, following the
    Install entry's Becomes text.
  - The comment at `devpro/cli.py:190-191` goes with the copy it describes.
- **Facts** (each from `devpro/install/install.py` unless named otherwise):
  - The real harness directory is spelled twice. `:531` reads `user_dir_harnesses(harness_dir if
    real_harness_dir is None else real_harness_dir)` and `:537` reads `real_root = (harness_dir if
    real_harness_dir is None else real_harness_dir) / ctx.bound_harness.plugin_dir`.
  - The project and user-level decisions are made in two places. In `install`, `:530` is `project
    = _lexical(harness_dir if project_root is None else Path(project_root))` and `:531` is
    `user_level = ctx.harness.name in user_dir_harnesses(...)`. In `preflighted_install`, `:765` is
    the same `project` line and `:766` is `user_level = ctx.harness.name in
    user_dir_harnesses(harness_dir)`.
  - `guardrail = _guardrail_in_play(ctx.bound_harness, user_level=user_level)` is assigned at
    `:555` and again at `:565`. Nothing reads it between the two.
  - `nested_project_install` is set at `:562`, yet `:593` recomputes
    `if _is_project_install_of_a_nested_plugin(ctx.harness, user_level=user_level):`.
  - Two `if nested_project_install:` blocks sit at `:645` and `:650`, with a comment between them
    at `:647-649`.
  - `registers_the_hook = guardrail is not None and guardrail_skipped is None` is set at `:578`.
    Its one read is `:657`, `if guardrail is not None and not registers_the_hook:`.
  - `root / DEVPRO_COPY` is spelled at `:606` and `:609`, and is named `copy_dir` only at `:634`.
  - `store_migration` defaults to `None` (`:514`). `:655` reads `(store_migration or
    _one_project_renamed_once(project))(project)`, under the comment at `:654`, "Called straight,
    with no migration passed, …".
  - `install` has one caller. `git grep -n -E "[^_a-z]install\(" -- 'devpro/*.py'` →
    `install.py:504` (the definition), `install.py:770` (the lambda in `preflighted_install`, which
    passes `store_migration=store_migration or _one_project_renamed_once(project)` at `:781`),
    `preflight.py:184` and `preflight.py:312`. The two `preflight.py` hits are calls of that
    module's own `install` callable parameter, not of this function.
  - `_install_managed_paths` makes the nested-install decision twice, at `:689` and `:710`.
  - `prepared_directories` binds its scratch name through a walrus that is always true (`:788-794`):
    `if (scratch := project / clauses.PROJECT_TEMP_DIR) and not scratch.exists() and
    _is_project_install_of_a_nested_plugin(...)`.
  - The per-harness sequence is written twice. `devpro/cli.py:192-206` resolves the target and runs
    `preflighted_install` for one harness, under the comment at `:190-191`, "One iteration of
    `install_selected`'s loop, minus the harness prefix …". `install.py:884-903` does the same
    inside `install_selected`'s loop.
  - The render builder is typed two ways. `install_selected`'s `tuned` is `Callable[[str,
    HarnessSettings, str], Render]` (`:843`), while `devpro/cli.py:152`'s `_tuned` takes `entry:
    HarnessSettings | None`.
- **Referencing files** for the changed signatures (`install`, `preflighted_install`,
  `install_selected`):
  - `git grep -l preflighted_install` → `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`,
    `devpro/cli.py`, `devpro/install/install.py`.
  - `git grep -l install_selected` → `devpro/cli.py`, `devpro/install/install.py`.
  - `git grep -l store_migration` and `git grep -l _one_project_renamed_once` → each
    `devpro/install/install.py` alone.
  - No test references them. Read the `renders-and-copies.md` leaf once the change is made; the
    design states its account stays true.
- **Executing agent's calls**: the step's name, its exact signature, and how `install_selected`
  hands it the store rename.
- **Doc-set search**, after applying the Install entry pair. Read each hit and report to the
  session any statement left false:
  - `git grep -n -F 'passes the harness directory' -- PROJECT_DOCS`. Before application it returns
    only `install-entry.md:27`.
  - Statements of the single-harness route elsewhere in the docs: `git grep -n -E
    "single-harness|install_selected" -- PROJECT_DOCS`. Before application it returns
    `install-entry.md:18`, "`_detected_harness`'s single-harness resolution stays the no-config
    path's".
- **Verification**, transient, under `.devpro-temp/A1/`:
  1. Before the first edit, render three slots: `just render pre-a1-claude --harness=claude`,
     `just render pre-a1-opencode --harness=opencode` and `just render pre-a1-mage --harness=mage`.
     After the change, render the same three into `post-a1-*`. `just render-diff pre-a1-<h>
     post-a1-<h>` for each harness lists no pair outside the installed devpro copy, the
     `tools/devpro/` subtree. That subtree carries this package's own edited source. These renders
     pass `--harness`, so they cover the single-harness route only.
  2. Before the first edit, take each capture below, then take it again after the change. Each
     capture records stdout, stderr and the resulting tree (`command find <project> -type f | sort`
     plus `command diff -r` against the other run's tree). Each runs through
     `HOME=$PWD/.devpro-temp/A1/home-<run> just dev-devpro install …`, with a new, empty `HOME` per
     run. It installs into a project directory under `.devpro-temp/A1/`, built fresh at the same path
     in each run by that run's own code:
     - a claude install, then a second install over it (the up-to-date report);
     - `--dry-run` over an existing install;
     - a `--config-file` naming two harnesses, each `install = "always"`, over a project holding an
       old-pattern profiler store (`.devpro-temp/claude-profiler/`). This drives `install_selected`
       and shows its one store rename per run.

     None of these captures consults the commit state, as the Kickoff's project-install rule
     explains, so each pair is identical outside the installed `tools/devpro/` copy. A user-level
     install and a failed guardrail probe are verified by reading, and the report says so.
- **Done**, run once at the package's end, in this order:
  1. `just lint`. Its strict mypy checks the step's settings-entry type.
  2. `just test`. Its `check-wheel` installs the built wheel into a project.
  3. `just dev-check-links`.
  4. `just dev-check-design-deltas-applied`. It reports `pairs: 3, landed: 1, pending: 2`, with
     both pending pairs in `ACTIVE_DESIGN/architecture-delta/repo-layout.md`, and exits 1. That is
     the one breakage this package leaves; A3 resolves it by landing the Repo Layout pairs.

  Both verification comparisons are empty outside `tools/devpro/`.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/install/install.py`,
  `devpro/cli.py`, `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md`.

### A2 — Preflight: the wildcard branch goes, the comparison is named

- **Implements**: [Code delta, Renders and copies](ACTIVE_DESIGN/code-delta/renders-and-copies.md),
  items 9–11.
- **Scope**: `devpro/preflight.py`: `_copy_managed`, `preflight`, the module docstring, the `glob`
  import, and two new functions: the outermost-obstacle helper and the per-base comparison.
- **Facts** (each from `devpro/preflight.py`):
  - `import glob` is at `:10`. The wildcard branch is `:87-100`, opening `if
    glob.has_magic(relative):`. The docstring sentence that describes it is `:75-76`: "A relative
    naming a wildcard stands for every path it matches, as the install's own glob reads it, and
    nothing where it matches none."
  - No caller passes a pattern. `git grep -n -E "run_preflighted|_copy_managed" -- devpro` →
    `preflight.py:181` is `_copy_managed`'s one call. Its managed sets come from
    `install._install_managed_paths`, whose paths are fixed names plus `_every_entry_below`
    (`install.py:666-724`), and from `agents_file.preflighted_agents_file_install`, which passes
    `[str(path.relative_to(directory)) for path in write.paths]` (`agents_file.py:232`).
  - The outermost-obstacle search is the `next(...)` assigned to `obstacle` at `:104-111`.
  - The per-base comparison is `:190-235`, inside `preflight`. It computes `moves`, `left`,
    `made`, `left_empty`, `created`, `removed_at` and `removed_directories` over
    `zip(outer, before)`.
- **Edit outside the design entry**: the module docstring at `:5-6` names "the tests'
  `_assert_dry_run_predicts`", and that clause goes. `git grep -n _assert_dry_run_predicts` →
  `devpro/preflight.py:6` alone. The helper went with the suite reset in `cfacc9d1`.
- **Referencing files**: `preflight`'s and `run_preflighted`'s signatures do not change. The new
  functions are private to `preflight.py`.
- **Verification**, transient, under `.devpro-temp/A2/`:
  1. Render the slots `pre-a2` before the first edit and `post-a2` after the change (`just render
     <slot>`). `just render-diff pre-a2 post-a2` lists no pair outside `tools/devpro/`. These
     renders reach only the created arm.
  2. Before the first edit, and again after the change, capture `HOME=$PWD/.devpro-temp/A2/home-<run>
     just dev-devpro install <project> --dry-run`, with a new, empty `HOME` per run.
     - `<project>` is a `.devpro-temp/A2/` project built fresh in each run. That run's own code
       installs into it first. Then one installed file outside `tools/devpro/` is edited, one extra
       file is added under the install directory, and an old-pattern profiler store
       (`.devpro-temp/claude-profiler/`) is added. Together these exercise the moved, changed,
       removed and removed-directory arms.
     - Also capture one refused install, where the install directory is a symlink, which exercises
       the error mapping.

     None of these captures consults the commit state (Kickoff, project-install rule), so each
     pair is identical.
- **Done**: `just lint`, then `just test`, once at the package's end. Both comparisons are empty
  outside `tools/devpro/`.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/preflight.py`.

### A3 — ARCHITECTURE delta: Repo Layout

- **Implements**: [ARCHITECTURE delta, Repo Layout](ACTIVE_DESIGN/architecture-delta/repo-layout.md).
- **Precondition**: A1 is `landed`. A1 lands the Install entry pair, so this package's done-line
  can find all three pairs landed.
- **Scope**: `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`. Each Becomes block replaces its
  As-stands passage verbatim. The Becomes blocks hold no relative link, so there is nothing to
  rebase.
- **Facts**:
  - At the base, `.claude/skills/devpro/tools/devpro.sh check-design --deltas-applied
    ACTIVE_DESIGN/entry-point.md` → `pairs: 3, landed: 0, pending: 3, drifted: 0, conflicting: 0,
    problems: 0`. The three pending pairs are `ACTIVE_DESIGN/architecture-delta/repo-layout.md:3`,
    `ACTIVE_DESIGN/architecture-delta/repo-layout.md:15` and
    `ACTIVE_DESIGN/architecture-delta/install-entry.md:3`. This package lands the first two.
  - The As-stands passages are `repo-layout.md:18` (the `doccheck/` line) and
    `repo-layout.md:54-56` ("The package's modules depend one way: …").
  - The Repo Layout Becomes text states import edges the code already has. Run from the repository
    root:
    - `command grep -n -E "^from \.\.(profiler|doccheck)" devpro/kanban/server.py` → `:48` imports
      `Plan` from `doccheck.planform`, `:49` imports `SNAPSHOT_PATH, STOP_PATH` from
      `profiler.address`, and `:50` imports `DISPATCH_HUES` from `profiler.read`.
    - `profiler/gate.py:13` imports `read_plan` and its siblings from `devpro.doccheck.planform`.
    - `profiler/capture.py:16` imports `Edit, EditError, apply_edit` from
      `devpro.doccheck.ticketedit`.
    - `git grep -n -E "(from|import) .*kanban" -- devpro/profiler devpro/doccheck devpro/dicing` →
      no match (exit 1).
- **Doc-set search**, after application. Read each hit and report to the session any statement
  left false:
  - `git grep -n -F 'depend one way' -- PROJECT_DOCS`. Before application it returns only
    `repo-layout.md:54`.
  - Statements of the doccheck verbs' homes elsewhere in the docs:
    `` git grep -n -F "check-roadmap\` verbs' argparse" -- PROJECT_DOCS ``. Before application it
    returns only `repo-layout.md:18`.
- **Done**: `just dev-check-design-deltas-applied` reports `pairs: 3, landed: 3` and exits 0, then
  `just dev-check-links`, once at the package's end.
- **Lifetime**: persistent. **Rating**: mechanical. **Commit**:
  `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`, `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md`.

### A4 — Packaging: the `ticketedit` import cycle goes

- **Implements**: [Code delta, Packaging](ACTIVE_DESIGN/code-delta/packaging.md).
- **Scope**: `devpro/doccheck/ticketedit.py`, `run`; `devpro/doccheck/cli.py`, `add_verbs`'s
  docstring.
- **Edits**, every one enumerated:
  1. Delete `ticketedit.py:21`, `from .cli import EDIT_PLAN_TICKET`.
  2. At `ticketedit.py:126`, `print(f"no project root: run devpro {EDIT_PLAN_TICKET} inside a
     project", file=sys.stderr)` takes the verb's name from `args.verb` in place of
     `EDIT_PLAN_TICKET`. The message stays `no project root: run devpro edit-plan-ticket inside a
     project`. No module of verb constants is added, and no comment goes at either import site.
  3. `doccheck/cli.py:26`'s docstring, `"""Add the three check verbs to subparsers, each refusing
     abbreviations."""`, becomes `"""Add the four verbs — the three checks and edit-plan-ticket —
     to subparsers, each refusing abbreviations."""`. `VERBS` at `:21` holds four. This edit is
     outside the design entry. It corrects a docstring in the file the cycle runs through.
- **Facts**: `ticketedit.run` is reached only from `doccheck/cli.py:123-126`, under `if verb ==
  EDIT_PLAN_TICKET:`, where `verb = args.verb` (`:100`). `devpro/cli.py:110` builds the subparsers
  with `dest="verb"`, so `args.verb` is `edit-plan-ticket` there. No runner target reaches the
  no-project-root branch, because `just dev-devpro` runs inside this repository, so the message is
  confirmed by reading. The report quotes the line.
- **Referencing files**: no signature changes. `git grep -n -E "ticketedit" -- 'devpro/*.py'` →
  `doccheck/cli.py:8` (docstring), `doccheck/cli.py:124` (`run`) and `profiler/capture.py:16`
  (`Edit, EditError, apply_edit`). None changes.
- **Done**: `just lint`, once at the package's end. `command grep -n "from .cli"
  devpro/doccheck/ticketedit.py` returns nothing.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/doccheck/ticketedit.py`,
  `devpro/doccheck/cli.py`.

### A5 — Plan Status Form: each reading decision made once

- **Implements**: [Code delta, Plan Status Form](ACTIVE_DESIGN/code-delta/plan-status-form.md),
  items 1–7.
- **Precondition**: A3 is `landed`, so this package's `just dev-check-design-deltas-applied` run
  finds every pair landed.
- **Scope**: `devpro/doccheck/planform.py`: `read_layout`, `status_table`, `StatusTable` (the
  field comment on `rows`), `read_plan`, `_packages`, `design_from_files`, `_entry_target`, and
  the new document-order key and State/Rating check helper. `devpro/doccheck/plancheck.py`:
  `_document_order` (it goes) and `_design_report`. `devpro/doccheck/ticketedit.py`: `apply_edit`,
  `_table_file`, `_edited_lines`, the `file_headings` import.
- **Facts** (each from `devpro/doccheck/planform.py` unless named otherwise):
  - `read_layout` classifies each line twice. `:610` tests `(h is None or h.level > 3)` for
    `runs_on`. The chain at `:613`, `:617` and `:620` tests `h.level <= 2`, then `h.level == 3 and
    not in_category`, then `h.level == 3 and found is not None`.
  - `status_table(files, headings)` (`:358`) keeps only each file's own headings, at `:363`: `own =
    [h for h in headings if h.path == f.path]`. Its callers each pass the `file_headings` of
    exactly the files they hand over: `:489-490` in `read_plan`, `ticketedit.py:175` and
    `ticketedit.py:198`. So dropping the argument leaves its result unchanged.
  - Rows are padded in two places. `_packages` mutates the table's rows at `:516`: `cells += [""] *
    (len(header) - len(cells))`. `ticketedit._edited_lines` pads a copy at `ticketedit.py:229` and
    guards `package_col < len(cells)` at `:212`.
  - The State check is `:534-545` and the Rating check is `:549-555`. Each is the `_opening_word`
    call, a `*_WORD` breach and a `*_TEXT` breach.
  - Two document-order keys exist. `plancheck.py:300-303` is `_document_order` and
    `plancheck.py:311` uses it. `planform.py:822-823` is `design_from_files`'s inline `order` and
    its sort. `read_plan`'s own key (`:493-497`) stays.
  - `read_plan` tests `h1 is not None` at both `:482` and `:483`.
  - `design_from_files` reads an entry heading's links twice: `link_targets(part.heading)` at
    `:806`, then again inside `_entry_target` at `:713`.
  - `ticketedit.py` imports `file_headings` and uses it only at `:175` and `:198`.
- **Referencing files** for the changed signatures:
  - `status_table`: `git grep -l -w status_table` → `devpro/doccheck/planform.py`,
    `devpro/doccheck/ticketedit.py`.
  - `_document_order`: `git grep -l -w _document_order` → `devpro/doccheck/plancheck.py`.
  - `_entry_target`: `git grep -l -w _entry_target` → `devpro/doccheck/planform.py`.
  - `StatusTable`: `git grep -l -w StatusTable` → `planform.py`, `ticketedit.py`.
  - The names `kanban/board.py`, `kanban/server.py`, `profiler/gate.py` and
    `profiler/capture.py` import from `planform` and `ticketedit` stay as they are.
- **Executing agent's calls**: whether the reading state of `read_layout` (`in_category`, `ticket`,
  `awaiting`) stays in the loop or passes through helpers. The four orderings the design entry
  lists under item 1 hold either way.
- **Verification**, transient, under `.devpro-temp/A5/`:
  1. Before the first edit, make a mini-root `.devpro-temp/A5/root/` holding copies of
     `ACTIVE_DESIGN/`, `PROJECT_DOCS/` and `ROADMAP.md`, so the design copy's `../../PROJECT_DOCS`
     targets resolve inside the copy.
  2. Write fixtures under `.devpro-temp/A5/fixtures/` that between them produce every breach kind
     the change touches:
     - plans: `STATE_WORD`, `STATE_TEXT`, `RATING_WORD`, `RATING_TEXT`, `RATING_MISSING`, a status
       row shorter than its header, and a plan `<name>.md` read with `<name>_STATUS.md` beside it.
       `planform.plan_status` (`:863-875`) finds the status document only by that name.
     - designs: `TICKET_OUTSIDE`, `OLD_FORM_ITEM`, `TICKET_EMPTY`, `MULTI_LINK`, `DELTA_CONTENT`, a
       carried ticket that runs on into a later file, a level-4 heading as a category's first
       text, and a category whose first text is in a later file of a diced design.
  3. Capture, before the first edit and after the change:
     - `just dev-devpro check-design <root>/ACTIVE_DESIGN/entry-point.md`, with and without
       `--deltas-applied`;
     - `just dev-devpro check-roadmap <root>/ROADMAP.md`;
     - `just dev-devpro check-plan <fixture>` and `just dev-devpro check-design <fixture>` over
       each fixture.
  4. Probe, before and after: print every field of every `read_layout` part over the design
     fixtures and the mini-root's design, `runs_on` and `first_text` included. Call
     `ticketedit.apply_edit` on a copy of a fixture project holding `ACTIVE_PLAN.md` and an
     `ACTIVE_PLAN_STATUS.md` with a short row, and keep the edited file. The live repository is
     never the root.
  5. All outputs are identical, and the edited fixture file is byte-identical. The report names
     the fixtures and the comparison's result.
- **Done**: `just lint`, `just dev-check-plan`, `just dev-check-design`,
  `just dev-check-design-deltas-applied` (exit 0 with A1 and A3 landed, a real-tree case of the
  moved sort key) and `just dev-check-roadmap`, once at the package's end. The comparisons are empty.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/doccheck/planform.py`,
  `devpro/doccheck/plancheck.py`, `devpro/doccheck/ticketedit.py`.

### A6 — check-links: one refusal sequence for both check verbs

- **Implements**: [Code delta, check-links](ACTIVE_DESIGN/code-delta/check-links.md).
- **Scope**: `devpro/dicing/cli.py`: `run`'s `check-links` and `check-tree` branches, one new
  helper, and `add_verbs`'s docstring.
- **Facts** (each from `devpro/dicing/cli.py`):
  - The `check-links` branch is `:98-111` and the `check-tree` branch is `:112-124`. They differ
    only in three places:
    - the existence test, `os.path.exists` (`:99`) against `os.path.isdir` (`:113`);
    - the wording, `no such root` (`:101`) against `no such directory` (`:115`);
    - the check, `check_markdown_links` (`:104`) against `check_trees` (`:118`).
  - The late-`OSError` comment stands at `:109`, on the `check-links` branch only.
  - `add_verbs`'s docstring at `:38` says "Add the five dicing verbs". It adds four (`dice`,
    `undice`, `check-links`, `check-tree`; `:39-70`). It becomes "four". This edit is outside the
    design entry.
- **Referencing files**: `run`'s signature is unchanged. `git grep -n "dicing.cli" -- devpro` →
  `devpro/cli.py:38`, `:94` (docstrings), `:104` (`from devpro.dicing.cli import add_verbs`) and
  `:243` (`from devpro.dicing.cli import run as run_dicing`).
- **Verification**, transient, under `.devpro-temp/A6/`. Capture before the first edit and after
  the change, for each of `check-links` and `check-tree`, through `just dev-devpro <verb> <root>`:
  - a missing root. It exits 2 with `no such root: <root>` for check-links and `no such directory:
    <root>` for check-tree;
  - a root holding `entry-point.md` and a dangling symlink named `x.md`. It exits 2 with
    `cannot read: <path>`. `markdown_files` lists the symlink among the walked file names
    (`devpro/dicing/linkcheck.py:60`, `files.extend(os.path.join(directory, n) for n in
    sorted(names) if n.endswith(".md"))`), and `_refuse_unreadable` refuses it on `os.path.isfile`
    (`cli.py:19`). A directory named `x.md` does not work: `os.walk` lists it among `subdirs`, so
    it is never refused;
  - a passing tree (exit 0) and one with a broken link or orphan (exit 1).

  Each pair is identical. The late `OSError` path is confirmed by reading, because no capture can
  race the pre-check.
- **Done**: `just lint`, then `just dev-check-links`, once at the package's end. The comparison is
  empty.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/dicing/cli.py`.

### A7 — check-tree: one real-path map, a named reachability walk

- **Implements**: [Code delta, check-tree](ACTIVE_DESIGN/code-delta/check-tree.md).
- **Scope**: `devpro/dicing/treecheck.py`: `check_tree`, plus a new reachability function.
- **Facts** (each from `devpro/dicing/treecheck.py`):
  - `os.path.realpath` of a document is computed at `:66` (`real`), `:73` (`f` and `entry`),
    `:76` (`own_head` and `f`), `:88` (`f`), `:91` (`entry`) and `:99` (`f`).
  - The walk is `:91-97` (`seen`, `queue`), and the orphan loop is `:98-101`.
  - The parent test `startswith(root_real)` is `:84`.
- **Referencing files**: `check_tree`'s and `check_trees`'s signatures are unchanged. Their one
  importer is `devpro/dicing/cli.py:118` (`from .treecheck import check_trees`).
- **Verification**, transient, under `.devpro-temp/A7/`. Build one tree that holds a document for
  each row of SPEC.md's check-tree problem table:
  - no parent document inside the root;
  - not linked from its parent;
  - not reachable from the entry point;
  - a volume directory opening at `index.md`. This row fires only where the root's
    `entry-point.md` links one volume's `entry-point.md`, making it a volume tree
    (`treecheck.py:35-37`).

  Capture `just dev-devpro check-tree <root>` before the first edit and after the change. The
  messages, their order (every parent-and-link problem in file order, then every reachability
  problem in file order) and the `documents checked: N, problems: M` line are identical.
- **Done**: `just lint`, then `just dev-check-links`, once at the package's end. The comparison is
  empty.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/dicing/treecheck.py`.

### A8 — File names and layout: heading records and one kind decision

- **Implements**: [Code delta, File names and layout](ACTIVE_DESIGN/code-delta/file-names-and-layout.md).
- **Scope**: `devpro/dicing/outline.py`: `plan_sections`, a new heading record type, and a new
  heading-pass function.
- **Facts** (each from `devpro/dicing/outline.py`):
  - The heading tuple is `:72`, `headings = []  # (level, line number, plain text)`. It is read by
    index at `:95` (`headings[open_headings[-1] - 1][0]`), `:102` (`headings[0][1]`) and `:120`
    (`headings[i][1]`).
  - `plain_text(line[m.end() :].rstrip(" "))` is written at `:83` (the untitled level-1 branch)
    and `:89`.
  - `i in has_children` is asked at `:115` (the path) and `:121` (the kind).
  - The reports are `:86` (`extra level-1 heading at line {no} kept as text`, printed during the
    heading pass), `:110` (`empty slug …`, which returns `sections, False` at `:111`) and `:117`
    (`path collision …`).
- **Referencing files**: `plan_sections`'s signature and results are unchanged. `git grep -n
  plan_sections -- devpro` → its callers `dicing/dicedoc.py:97` and `:356`, its import at
  `dicedoc.py:35`, and a docstring mention at `dicing/reassemble.py:24`. None changes.
- **Verification**, transient, under `.devpro-temp/A8/`:
  - Probe, before the first edit and after the change. Call `plan_sections` on small documents
    giving an extra level-1 heading, an untitled document (`titled=False`) with two level-1
    headings, an empty slug (reported for the first such heading only), and a path collision.
    Print every `Section`, each report and the `ok` flag. Outputs are identical.
  - `just test-undice-spec`, `just test-undice-architecture` and `just test-undice-conventions`
    exit 0 before the first edit. The done-line's run of the same targets is the after run. Each
    plans sections over a real document that undice restores.
- **Done**: `just lint`, the three `just test-undice-*` targets, and `just dev-check-links`, once at
  the package's end. The probe comparison is empty.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/dicing/outline.py`.

### A9 — File content and Reassembly: one placed level, one shift back

- **Implements**: [Code delta, File content](ACTIVE_DESIGN/code-delta/file-content.md);
  [Code delta, Reassembly](ACTIVE_DESIGN/code-delta/reassembly.md).
- **Scope**:
  - `devpro/dicing/split.py`: `_placed`, `_overflow`, `_above_level_one`, `write_tree`.
  - `devpro/dicing/reassemble.py`: `check_reassembly`, plus the new ladder-restoring function.
  - `devpro/dicing/dicedoc.py`: `_restored`'s inner `restore_ladder`.
- **Facts**:
  - In `split.py`, the top rule `top=1 if k == s.first - 1 else None` is written at `:70`
    (`_overflow`), `:80` (`_above_level_one`) and `:113` (`write_tree`). `write_tree` calls
    `_rebased(line, delta=_shift(s), top=…)` at `:113`, bypassing `_placed` (`:45-49`), whose
    docstring calls itself "One home for the arithmetic".
  - The shift back is written twice:
    - `reassemble.py:69`, `got = _rebased(got, delta=s.level - 1, top=s.level if index == 0 else
      None)`, under its own `FenceTracker` (`:60`) and the comment at `:68`;
    - `dicedoc.py:346`, `_rebased(line, delta=level - 1, top=level if no == 0 else None)`, under the
      `FenceTracker` at `:342`.
  - `dicedoc.py:36` already imports `check_reassembly, own_end, top_is_rebased` from `.reassemble`.
  - `own_end`, `top_is_rebased` and `placed_level` keep their signatures. `git grep -n -E
    "own_end|top_is_rebased|placed_level" -- 'devpro/*.py'` → `dicedoc.py`, `reassemble.py` and
    `doccheck/planform.py:19`, `:24`, `:263`, `:298`, `:604`.
  - `check_reassembly` reads the fence state on the raw line (`reassemble.py:65`,
    `inside = fence.inside(line)`) and canonicalizes only lines outside fenced code (`:66`).
- **Referencing files**: the signatures of `check_reassembly` and `write_tree` do not change.
  - `git grep -l -w check_reassembly` → `ACTIVE_DESIGN/code-delta/reassembly.md`,
    `devpro/dicing/dicedoc.py` (`:36` import, `:483` and `:515` calls) and
    `devpro/dicing/reassemble.py`.
  - `git grep -l -w write_tree` → `ACTIVE_DESIGN/code-delta/file-content.md`,
    `devpro/dicing/dicedoc.py` (`:37` import, `:205` call) and `devpro/dicing/split.py`.
  - `dicedoc.py:37` also imports `_rebased` from `.split`. Once `restore_ladder` calls the new
    function, `dicedoc.py` no longer uses that import and drops it.
- **Verification**, transient, under `.devpro-temp/A9/`:
  1. Before the first edit, run `just test-undice-spec`. It reads the live `PROJECT_DOCS/SPEC/`,
     which no package in this plan changes (Kickoff, *Frozen inputs*). Then run `command rm -rf
     .devpro-temp/A9/redice-spec` and `just dice --out .devpro-temp/A9/redice-spec
     .devpro-temp/undice-mono-spec/SPEC.md`. Record the `reassemble ok: <N> lines` line, the
     `links checked: …, dead: …` line and the exit status as the baseline. The monolith's
     repository-rooted links go dead under `.devpro-temp/`, so a nonzero exit with a dead count is
     the expected baseline, not a failure.
  2. Copy `.devpro-temp/undice-mono-spec/` and `.devpro-temp/A9/redice-spec/` aside to
     `.devpro-temp/A9/before/`. `reassemble ok` alone cannot catch a shift moved consistently on
     both sides.
  3. After the change, the done-line's `just test-undice-spec` run regenerates
     `.devpro-temp/undice-mono-spec/`. Then re-dice as in step 1. `command diff -r` of each pair is
     empty, and the line count, dead count and exit status match the baseline.
  4. The reassembly-check and undice failure messages (`reassemble.py:51`, `:56`, `:77`, `:82`)
     are reached by no real-tree run. The report confirms by reading that the diff leaves each
     unchanged.
  5. Read `Linker.canonical` (`devpro/dicing/linkrewrite.py`) to confirm it never changes a line's
     leading backtick or tilde run. The Reassembly entry rests on that premise for the fence
     state. If it can change one, stop and report to the session before editing
     `check_reassembly`.
- **Done**: `just lint`, the three `just test-undice-*` targets, and `just dev-check-links`, once at
  the package's end, then step 3's re-dice and comparisons, which are empty.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/dicing/split.py`,
  `devpro/dicing/reassemble.py`, `devpro/dicing/dicedoc.py`.

### A10 — Board: one Contents-line search, one active-design test

- **Implements**: [Code delta, Moves between Roadmap and Design](ACTIVE_DESIGN/code-delta/moves-between-roadmap-and-design.md);
  [Code delta, The project's files](ACTIVE_DESIGN/code-delta/the-project-s-files.md).
- **Scope**: `devpro/kanban/board.py`: `_ticket_removed`, `_listed`, `_read`, and one new helper.
- **Facts** (each from `devpro/kanban/board.py`):
  - The search for the Contents line that links a path is written three times:
    - `:539`, `next((k for k in range(*_listing(head_lines)) if _links(head_lines[k], leaf)),
      None)`;
    - `:551`, `next((k for k in range(first, end) if _links(entry_lines[k], from_top)), None)`;
    - `:607`, `next((k for k in range(first, end) if directory and _links(lines[k], index)),
      None)`.
  - `_read` decides whether there is an active design four times: `:374` (`design_files(design) if
    design else []`), `:375` (`if not files`), `:381` (`if files`) and `:393` (`design is not None
    and …`).
  - `design_files` (`devpro/doccheck/planform.py:234-243`) returns `[read_file(path)]` for a
    monolith, and for a tree at least its entry point. It never returns an empty list.
- **Referencing files**: no signature changes. The functions are private to `board.py`.
- **Executing agent's calls**: whether `_read` splits into a roadmap half and a design half. If it
  stays one function, it gets a docstring. The other `board.py` functions without one (`_notice`,
  `_package_card`, `_without`, `_indent`, `_trimmed`) are out of scope.
- **Verification**, transient, under `.devpro-temp/A10/`. Probe, before the first edit and after
  the change, over two fixture projects copied before the first run. The no-design fixture holds a
  copy of `ROADMAP.md` alone. The diced fixture holds copies of `ROADMAP.md` and the diced
  `ACTIVE_DESIGN/`.
  - On the no-design fixture, the probe prints `read_board(root)`, its `sha256` map included, then
    runs one `move_to_design`.
  - On the diced fixture, it prints `read_board(root)`, then runs one `move_to_roadmap`.
  - Also on the diced fixture, it runs one move refused for a leaf its head does not list, and
    prints the `MoveRefused` text.

  Each run starts from fresh copies. The printed output and the written trees (`command diff -r`)
  are identical.
- **Done**: `just lint`, once at the package's end. The probe comparison is empty.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/kanban/board.py`.

### A11 — Profiler session: one derivation per value, and the self-link fix

- **Implements**: [Code delta, Shipped files](ACTIVE_DESIGN/code-delta/shipped-files.md) (the fix);
  [Code delta, Serving](ACTIVE_DESIGN/code-delta/serving.md);
  [Code delta, The code belongs to devpro](ACTIVE_DESIGN/code-delta/the-code-belongs-to-devpro.md).
- **Scope**:
  - `devpro/profiler/pages/session.py`: `contexts_of`, `render_tree`, `session_data`,
    `format_line`, `context_words` and `tree`, plus new functions for the markers, the hue
    assignment, the session selection, and a page's dispatcher and `Depth`.
  - `devpro/profiler/read.py`: `_child_page`, made public; `dispatcher_of`'s `contexts_of`
    annotation and unpacking.
  - `devpro/dashboard/server.py`: the page method (`:219-247`) and its imports (`:51-62`).
- **Behavior change**: `session_data`'s `childPage` (`session.py:594-598`) links any opencode
  record with a `child_agent_id`, including one whose `child_agent_id` is its own `session`
  (`read.self_naming`, `read.py:189-198`). After the change it is `read`'s child-page function
  (`read.py:412-415`, `_child_page`, which refuses through `dispatch_child`, `:361-368`), called
  with `PAGE_PREFIX`. No tracked test pins `childPage`: `git grep -l -E "childPage|self_naming" --
  tests devtools/tests` returns nothing (exit 1).
- **Facts**:
  - `contexts_of` returns `tuple[list[Json], list[Json]]` (`session.py:214-220`). Its three callers
    each use a part:
    - `read.dispatcher_of` discards the markers (`read.py:485`, `contexts, _ = contexts_of(`;
      annotation `:446`);
    - `render_tree` keeps the compaction markers only (`session.py:511`, `:527`);
    - `session_data` keeps both (`:559`, `:579`).
  - The hue block opens with the comment "Color follows history" at `session.py:272`.
  - `format_line` re-parses `context_words`' output: `session.py:491-493`, `re.sub(r"^new context
    \S+", …, words)`. `context_words` builds `new context <id>` at `:384`.
  - A page's dispatcher and `Depth` are built twice. One copy is `tree`'s html branch,
    `session.py:714-726`. The other is the dashboard's page method, `dashboard/server.py:234-247`.
  - `dashboard/server.py:51` imports `contexts_of, page_for`, and `:52-61` imports `Depth`,
    `dispatch_hues`, `dispatcher_of`, `dispatches` and `review_fanouts` from `devpro.profiler.read`.
- **Referencing files** for the changed signatures:
  - `contexts_of`: `git grep -l -w contexts_of` →
    `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md`, `devpro/dashboard/server.py`,
    `devpro/profiler/pages/session.py`, `devpro/profiler/read.py`.
  - `_child_page`: `git grep -l -w _child_page` → `devpro/profiler/read.py`.
  - `serving.md:108` names `pages.session.contexts_of` as where hues are assigned. That stays true
    once `contexts_of` assigns them by calling the new function. Read it after the change.
- **Verification**, transient, under `.devpro-temp/A11/`:
  1. **Freeze the stores.** The profiler stores (`.devpro-temp/.profiler-claude/` and
     `.devpro-temp/.profiler-opencode/`, named by `devpro/profiler/values.py:26-27`) are live:
     every running session, this one included, appends to them. `tree` reads every session in them
     (`read.list_sessions`, `read.py:307-324`), and the html page's dispatcher and hues read
     `dispatches` and `dispatch_hues` over all of them. So, before the first capture, make
     `.devpro-temp/A11/proj/` holding an empty `.git` directory and copies of both store
     directories at `proj/.devpro-temp/`. Every capture below, before and after, reads that copy.
     - The `.git` entry stops `git_root` there (`devpro/profiler/values.py:172-178`).
     - `tree` takes its project from `CLAUDE_PROJECT_DIR` up to the git root (`values.py:203-215`),
       so each `tree` capture runs as `CLAUDE_PROJECT_DIR=$PWD/.devpro-temp/A11/proj just
       dev-devpro profiler tree …`.
     - The dashboard serves the directory it is given up to its git root
       (`dashboard/server.py:125-130`, `dashboard_root`).
  2. **Sessions.** The dispatch brief names the session ids; the session ran Kickoff evidence item
     5 against them. Each must have these properties in the frozen copy:
     - **a finished claude session** with at least one `PreCompact` record and one record with a
       `child_agent_id`. Check with `command grep -c PreCompact <store file>` and `command grep -c
       '"child_agent_id"' <store file>`. At drafting the brief's session gave 9 and 135;
     - **a finished opencode session whose page names a dispatcher**: its id appears as another
       opencode session's `child_agent_id`. List the candidates with `command cat
       proj/.devpro-temp/.profiler-opencode/*.jsonl | jq -r 'select(.child_agent_id != null and
       .harness=="opencode") | "\(.session) \(.child_agent_id)"'`;
     - **a branch holding at least two sessions**, for the html refusal. List them with `command cat
       proj/.devpro-temp/.profiler-*/*.jsonl | jq -r 'select(.branch != null) |
       "\(.branch)\t\(.session)"' | sort -u | cut -f1 | uniq -c`. At drafting, over the live stores,
       this gave `develop` 15 sessions and `main` 4. Use `develop`: the running sessions record
       `main`.

     A session still being written is never used.
  3. **CLI captures**, before the first edit:
     - `… tree <claude session>`, `… tree --verbose <claude session>` and `… tree --format html
       <opencode session>`;
     - the refusals `… tree zzz` (no match), `… tree --branch zzz-none` and `… tree --format html
       --branch develop`.

     Captures through a pipe carry no color (`profiler/cli.py:114`, `color = sys.stdout.isatty()
     and not os.environ.get("NO_COLOR")`). So a probe also writes `tree([<claude session>],
     <frozen proj>, color=True)`, which reaches `format_line`'s colored `new context` path.
  4. **The page route**, before the first edit. Run `just dev-devpro dashboard .devpro-temp/A11/proj
     --port 0` in the background. Read its URL from that project's address file, fetch
     `/page/<opencode session>` and `/page/<claude session>`, and stop the server you started. Serve
     the same copy after the change.
  5. **Compare.** After the change, every capture is byte-identical. The fix cannot show in them,
     because the stores hold no self-naming record. Over the frozen copy:
     - `command ls proj/.devpro-temp/.profiler-opencode/*.jsonl | command wc -l`. At drafting, over
       the live store, this gave `406`;
     - `command cat proj/.devpro-temp/.profiler-opencode/*.jsonl | jq -c 'select(.child_agent_id !=
       null) | .session' | command wc -l`. At drafting this gave `406`;
     - `command cat proj/.devpro-temp/.profiler-opencode/*.jsonl | jq -c 'select(.child_agent_id !=
       null and (.child_agent_id|tostring) == .session)' | command wc -l`. At drafting this gave
       `0`.

     The report records the three counts its own copy gives. A nonzero self-naming count means
     the fix shows in a capture; the report names that line, and no other line may differ.
  6. Defect probe. It gives `session_data` a session holding a self-naming opencode record and a
     non-self-naming one. It asserts the first's `childPage` is `None` and the second's is
     `/page/<child id>`. It fails before the change, on the self-naming record's
     `/page/<own session>`, and passes after.
- **Done**: `just lint`, once at the package's end. Its strict mypy checks `contexts_of`'s new
  return type against `dispatcher_of`'s annotation. The step 5 comparison is empty, and the step 6
  probe fails before and passes after.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/profiler/pages/session.py`,
  `devpro/profiler/read.py`, `devpro/dashboard/server.py`.

### A12 — Post-plan review of A1–A11

- **Reviewers**: the post-plan reviewers for what A1–A11 changed substantively:
  - `devpro:python-coder`, for the Python;
  - `devpro:architect`, for the structure and for ARCHITECTURE.md's claims about the code;
  - `devpro:prompt-engineer`, for the project documents A1 and A3 changed.

  No README or human-facing guide changes, so no `devpro:tech-writer` seat. Each reviewer gets the
  project documents and the design, not this plan. Each writes their own review in
  `.devpro-temp/`, and the session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: the changes A1–A11 landed, judged against the project documents and fitness for
  purpose. Dispatched once A1–A11 are all `landed`.
- **Done**:
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis, and the review's row is `landed` in the commit
    that adds it.
  - `just dev-check-links` passes once the review document is written. Its `check-links
    PROJECT_DOCS *.md` reaches the root `ACTIVE_PLAN_REVIEW.md`.
  - `git status --porcelain -- . ':!.devpro-temp'` is taken before the reviewers are dispatched
    and again when they return, and the two outputs match.
- **Lifetime**: persistent. **Rating**: expert.

### A14 — Patch version bump, 0.19.0 to 0.19.1

- **Scope**: `devpro/__init__.py:72`, `__version__ = "0.19.0"`. This is a release choice, not a
  design entry. It is made as `e9f2e55e` made the last bump: one commit changing that line alone
  (`git show --stat e9f2e55e` → `devpro/__init__.py | 2 +-`). The plan carries no `Release:` line,
  so this is not a formal release.
- **Precondition**: every burndown item A13 drafts is `landed`.
- **Edit**: run `just bump-version p`. Its script (`devtools/scripts/bump-version.sh`) rewrites the
  line and prints `version bumped: 0.19.0 -> 0.19.1`.
- **Done**: no done-line, by the user's direction: the recipe is deterministic, and running it is
  the package.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/__init__.py`.

## Post-plan burndown

A13 drafts this section's items from the post-plan review. Its lifetime is persistent and its
rating expert. Its work is a `devpro:architect` drafting dispatch, one `devpro:prompt-engineer`
usability review over the drafted items together, the revision applied, and each item's row set
by its state.

### A13 — Post-plan burndown: draft A12's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
