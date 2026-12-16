# Active plan — Archify burndown: each decision made once

This plan implements the accepted design in [`ACTIVE_DESIGN/`](ACTIVE_DESIGN/entry-point.md): two
ARCHITECTURE delta entries and fourteen Code delta entries, in eleven packages, then the post-plan
review and its burndown, then three packages for the structural decisions in *Mid-plan decision: one home
for devpro's identity*, which add five ARCHITECTURE delta entries
and pairs to the Repo Layout entry, then a patch version bump. Every command's output, every file written and every message printed stays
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

**A1 → A2 → A4 → A5 → A6 → A7 → A8 → A9 → A10 → A11 → A12 → A13 → A15 → A16 → A17 → A18 → A19 → A20 →
A21 → A22 → A23 → A24 → A14.**

A3 edits only `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`. It runs after A1 lands, so its done-line
can find all three design pairs landed. It may run concurrently with A2, because A2 edits neither
`devpro/dicing/` nor `devpro/doccheck/` (the code A3's done-line runs), and A3's inserted text holds
no link that A2's `check-links` run could find broken. A3 must land before A4 is dispatched, because
A5's done-line needs every pair landed. At most two packages run at once, under the cap of 4.

A22, A23 and A24 carry the mid-plan decisions. A22 runs after A21, A23 after A22 and A24
after A23: each one's done-line needs the earlier one's pairs landed, and A24 edits
`devpro/install/agents_file.py`, where A23 puts it. A14, the version bump, runs last, after A13's
burndown items, A22, A23 and A24 have all landed.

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
| A15 | check-tree: a root typed with trailing slashes checks as the bare root | shipped | mechanical | after A13 |
| A16 | Dashboard: SIGTERM and SIGHUP end the server as an interrupt does | shipped | expert | after A15 |
| A17 | Preflight: a renamed store's dry-run lines described as printed | shipped | mechanical | after A16 |
| A18 | Profiler session: the dispatch map is built once per page | shipped | mechanical | after A17 |
| A19 | Install: `install_for_harness` alone chooses the store-rename default | shipped | mechanical | after A18 |
| A20 | Install entry leaf: the step named, its handoff to `preflighted_install` | persistent | expert | after A19 |
| A21 | Repo Layout: the dependency paragraph states the import rule alone | persistent | expert | after A20 |
| A22 | Identity constants move to `devpro/identity.py` | shipped | mechanical | after A21 |
| A23 | The agents-file and runner-file modules move into `devpro/install/`; the import rule covers `devpro/` | shipped | mechanical | after A22 |
| A24 | The agents-file block's markers have one source | shipped | mechanical | after A23 |
| A14 | Patch version bump, 0.19.0 to 0.19.1 | shipped | mechanical | last, after every burndown item, A22, A23 and A24 land |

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
     both pending pairs the Repo Layout entry's `doccheck/` line pair and dependency-paragraph pair,
     and exits 1. That is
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
    problems: 0`. The three pending pairs were the Repo Layout entry's `doccheck/` line pair and its
    dependency-paragraph pair, and the Install entry's pair. This package lands the first two.
  - The As-stands passages are `repo-layout.md:18` (the `doccheck/` line) and
    `repo-layout.md:54-56` ("The package's modules depend one way: …").
  - At A3's drafting, the Repo Layout Becomes text stated import edges the code already had. Run from the repository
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

- **Scope**: `devpro/__init__.py`'s `__version__ = "0.19.0"` line (`:72` at `dd5e7609`). This is a release choice, not a
  design entry. It is made as `e9f2e55e` made the last bump: one commit changing that line alone
  (`git show --stat e9f2e55e` → `devpro/__init__.py | 2 +-`). The plan carries no `Release:` line,
  so this is not a formal release.
- **Precondition**: every burndown item A13 drafts is `landed`, and A22, A23 and A24 are `landed`.
- **Edit**: run `just bump-version p`. Its script (`devtools/scripts/bump-version.sh`) rewrites the
  line and prints `version bumped: 0.19.0 -> 0.19.1`.
- **Done**: no done-line, by the user's direction: the recipe is deterministic, and running it is
  the package.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/__init__.py`.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the synthesis of A12's reviews. Each
covers one of the review's root-cause groups, named on its **Covers** line. They run serially, in
the Order section's sequence, and A14 runs after the last of them.

- **Base.** Every `file:line` in this section is at `56e9fba1`. At drafting, `git status --porcelain
  -- devpro devtools PROJECT_DOCS justfile` returned nothing.
- **Kickoff rules.** The Kickoff's rules hold here as for A1–A11. Every test and probe is a one-off
  under `.devpro-temp/<ID>/`. A pin is taken before the package's first edit. `just test` is a smoke
  check. No package edits `ACTIVE_PLAN_STATUS.md`.
- **Expected first runs.** In A16 and A18, the before-edit result of the defect probe is what the
  code reading predicts; no run has confirmed it yet. That run is the package's first step. A
  different result goes to the session before any edit.

**Not carried.** Some of the review's items get no package:

- **R4's `unique_calls` item.** `session_data` runs `unique_calls` three times: at `session.py:571`,
  and through `contexts_of` (`:232`) and `markers_of` (`:307`). The design entry
  [Serving](ACTIVE_DESIGN/code-delta/serving.md), item 1, gives the marker derivation a function
  that takes the records. Running it once would change the parameters of `contexts_of`,
  `markers_of`, `build_forest` and the context derivation `read.dispatcher_of` is handed. That saves
  one linear pass per page, and no requirement states a page's render cost.
- **R8's `_base_difference` item.** Its docstring states the empty `reports` (`preflight.py:196-197`).
  A return type of its own would be a second home for five of `Difference`'s fields.
- **R8's `shift_back` item.** The review dismisses it for every tree `dice` writes.
- **R7's import-graph check.** A21 cuts the edge list to the rule instead.

R8's `contexts_of` docstring line is carried, in A18, which edits that file.

### A13 — Post-plan burndown: draft A12's items

- **Work**: a `devpro:architect` dispatch drafts this section's items, A15–A21. One
  `devpro:prompt-engineer` usability review then reads the drafted items together. The revision
  applies that review, and the session sets each item's row by its state.
- **Lifetime**: persistent. **Rating**: expert.

### A15 — check-tree: a root typed with trailing slashes checks as the bare root

- **Covers**: R1. **Agent**: `devpro:python-coder`.
- **Scope**: `devpro/dicing/treecheck.py`, `check_tree`.
- **Facts** (each from `devpro/dicing/treecheck.py`):
  - `:74-77` builds `entry` from `root` as typed. Where it is not a file, the check refuses, naming
    the root as typed.
  - `:78-79`: `files = markdown_files([root])` keeps the walk's spelling, and `real_path` is keyed by
    it. Under the root `x//`, a file is `x//a.md`.
  - `:86` and `:89-90`: `directory = os.path.dirname(f)` drops the separator run, so `own_head` is
    `x/entry-point.md`. `real_path` does not hold that key, and `real_path[own_head]` raises
    `KeyError`. The review reproduced the crash on `56e9fba1` and on `39ea0656`.
  - `:87` and `:105` read `real_path[entry]`, so `entry` must be spelled the way the walk spells the
    files.
  - Incumbent search: `git grep -n -E "rstrip\((os\.sep|\"/\"|'/')" -- devpro`. It returns nothing
    (exit 1): no code under `devpro/` strips trailing separators alone. The `normpath` calls
    elsewhere in `devpro/` also rewrite `./` and `..`, so none of them fits here.
  - Run by the session at `56e9fba1`, over a fixture `.devpro-temp/A15-evidence/tree/` whose
    `entry-point.md` lists `a.md`:

    | Command | Result |
    | --- | --- |
    | `just dev-devpro check-tree .devpro-temp/A15-evidence/tree` | exit 0, `documents checked: 2, problems: 0` |
    | the same with `tree/` | the same |
    | the same with `tree//` | a traceback ending `KeyError: '.devpro-temp/A15-evidence/tree/entry-point.md'`, recipe exit 1 |
- **Edit**: directly after the missing-entry refusal (`:75-77`), make two changes:
  - Rebind `root` to its spelling with the trailing separators removed. A root made only of
    separators stays `os.sep`.
  - Rebuild `entry` from the rebound `root`.

  Change nothing else. `os.path.normpath` would also rewrite `./` and `..`, and so would change the
  path every problem message prints.
- **Referencing files**: the signatures of `check_tree` and `check_trees` are unchanged. `git grep
  -n -w -E "check_tree|check_trees" -- devpro` returns `dicing/cli.py:143` (the import) and `:149`,
  beside `treecheck.py` itself.
- **Verification**, transient, under `.devpro-temp/A15/`:
  1. Before the first edit, build `.devpro-temp/A15/tree/`. It holds `entry-point.md`, which links
     `a.md` and `sub/index.md`; those two files; and an unlinked `b.md`, which gives one
     `not linked` problem and one `not reachable` problem.
  2. Take three captures, of stdout, stderr and the exit status: `just dev-devpro check-tree
     .devpro-temp/A15/tree`, the same with `tree/`, and the same with `tree//`. Take them before the
     first edit and again after the change.
  3. **Defect probe.** The `tree//` capture. Before the change, it ends in a `KeyError` traceback,
     as the session's run in Facts did. After the change, its three files are byte-identical to the
     `tree/` capture's.
  4. The `tree` and `tree/` captures are byte-identical before and after the change.
- **Done**: `just lint`, then `just dev-check-links`, once at the package's end. The
  `dev-check-links` recipe runs `check-tree PROJECT_DOCS`, which is the real-tree case.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/dicing/treecheck.py`.

### A16 — Dashboard: SIGTERM and SIGHUP end the server as an interrupt does

- **Covers**: R2. **Agent**: `devpro:python-coder`.
- **Scope**:
  - `devpro/dashboard/server.py`: `serve`.
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md:138`: one sentence.
- **Facts**:
  - `serve` (`server.py:391-403`) runs `serve_forever` in a `try` whose `except KeyboardInterrupt`
    passes and whose `finally` calls `server.server_close()`.
  - `server_close` (`:266-276`) withdraws the address file through `_withdraw` (`:249-258`) where
    the server published it.
  - No Python code handles a signal. `git grep -n -E "signal\.|SIGTERM|SIGHUP" -- devpro devtools`
    matches only definition prose and `harnesses/resources/opencode/profiler.ts`:
    - `clauses.py:198` and `:245`;
    - `definitions/agents/linux_app_expert.py:49` and `definitions/agents/typescript_coder.py:108`;
    - `definitions/skills/development/skill.py:395`.

    So SIGTERM or SIGHUP ends the process by its default action, the `finally` never runs, and
    `.devpro-temp/.dashboard.url` keeps naming a dead address.
  - The page's stop (`kanban/server.py:537-542`) calls `self.server.shutdown()` from a request
    thread. `shutdown` returns only once `serve_forever` has ended.
  - `serve` has one caller, `dashboard/cli.py:60`, on the main thread. `run` returns 0 after it
    (`:61`).
  - SPEC already states the outcome: `PROJECT_DOCS/SPEC/package-and-command.md:21-22`, "the
    `dashboard` verb exits 0 whenever it ends a server that was serving". No SPEC leaf changes.
- **Edits**:
  1. In `serve`, inside the `try` and before `server.start()` publishes the address, install a
     handler that raises `KeyboardInterrupt`. Install it for SIGTERM, and for SIGHUP where `signal`
     defines it. Native Windows does not define SIGHUP, and README.md:47 says the install runs
     there. Both signals then take the existing `except` and `finally`.
     - The handler never calls `server.shutdown()`. The handler runs on the thread `serve_forever`
       runs on, and `shutdown` waits for that loop to end, so the call would never return.
  2. In `serving.md:138`, replace "The server runs until interrupted (Ctrl-C) or stopped from the
     page; either exits 0." with "The server runs until interrupted — Ctrl-C, or SIGTERM, or SIGHUP
     where the platform defines it, each of which `serve` handles as it does Ctrl-C — or stopped
     from the page; each exits 0."
- **Referencing files**: `serve`'s signature is unchanged. `git grep -n -w serve --
  devpro/dashboard` returns `dashboard/cli.py:57` (the import) and `:60` (the call), beside
  docstrings.
- **Doc-set search**, after the change: `git grep -n -i -E "interrupted|on exit|SIGTERM|SIGHUP" --
  PROJECT_DOCS`. At drafting it returns `ARCHITECTURE/harness-profiler/serving.md:13` and `:138`,
  and `SPEC/dicing-and-checks/kanban/index.md:47`. Read each hit, and report to the session any
  statement the change left false.
- **Verification**, transient, under `.devpro-temp/A16/`. A bash probe, `.devpro-temp/A16/signal.sh`,
  runs once for `TERM` and once for `HUP`, before the first edit and again after the change. Each
  run:
  1. Makes `.devpro-temp/A16/proj/` afresh, holding an empty `.git` directory. `dashboard_root`
     (`server.py:116-121`) stops there, so the address file is
     `proj/.devpro-temp/.dashboard.url`.
  2. Starts `just dev-devpro dashboard .devpro-temp/A16/proj --port 0` in the background, with its
     stdout and its stderr each written to a file.
  3. Waits up to 10 seconds for the address file, then reads the port from the URL in it. It finds
     the server's pid with `command lsof -t -iTCP:<port> -sTCP:LISTEN`. That pid is the python
     process, not `just`.
  4. Sends the signal with `command kill -<SIG> <pid>`, waits for the background job, and records
     the job's exit status and whether the address file exists.

  The probe sends no SIGINT. A background job of a non-interactive shell starts with SIGINT
  ignored, and Python then installs no `KeyboardInterrupt` handler for it.

  **Defect probe.** The probe's first step is its run before the first edit, and that run is
  expected to leave the address file in place after each signal, with a nonzero exit status. A
  different result goes to the session before any edit. After the change, the file is gone and the
  status is 0.
- **Done**: `just lint`, then `just dev-check-links`, once at the package's end. The probe fails
  before the change and passes after it.
- **Lifetime**: shipped. **Rating**: expert. **Commit**: `devpro/dashboard/server.py`,
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md`.

### A17 — Preflight: a renamed store's dry-run lines described as printed

- **Covers**: R3. **Agent**: `devpro:python-coder`.
- **Scope**:
  - `devpro/preflight.py`: the comment at `:200-201`.
  - `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:159-160`.

  No code changes.
- **Facts** (each from `devpro/preflight.py`, `_base_difference`):
  - **The old directory is removed and its files are not.** `:211`'s `moved_away` holds each moved
    directory and every file under it. `:222` reads `removed_at = (prior - after - moved_away) |
    (prior_directories - after_directories)`.
  - **Every file of the new store is created, and the new directory never is.** `:224` makes
    `created` from `after - prior - set(moves.values()) | left_empty`, and `after` holds files.
    `left_empty` (`:217-221`) leaves out `moves.values()`.
  - **The comment as it stands.** `:200-201` reads "A directory the install moved reads as one path
    removed and one created, its files the same bytes under new names, rather than every file in it
    listed on both sides."
  - **The leaf as it stands.** `renders-and-copies.md:159-160` reads "and a store the install
    renamed reads as one path removed and the directory and file created in its place."
- **Edits**, verbatim:
  1. `preflight.py:200-201` becomes:

     ```
     # A directory the install moved reads as the old directory removed and each of its files created
     # under the new name, rather than each old file also listed as removed.
     ```
  2. In `renders-and-copies.md:159-160`, "a store the install renamed reads as one path removed and
     the directory and file created in its place." becomes "a store the install renamed reads as
     its old directory removed and each of its files created under the new name, the new directory
     named by its files alone." The new text holds no link.
- **Output the edits describe**, run by the session at `56e9fba1`:
  - The setup was a fresh `HOME` at `.devpro-temp/A17-evidence/home`, and a project
    `.devpro-temp/A17-evidence/proj` holding an empty `.git` and
    `.devpro-temp/claude-profiler/s.jsonl`.
  - The command was `HOME=$PWD/.devpro-temp/A17-evidence/home just dev-devpro install
    .devpro-temp/A17-evidence/proj --harness=claude --dry-run`, and it exits 0.
  - Under `created:` it lists `.devpro-temp/.profiler-claude/s.jsonl`. Under `removed:` it lists
    `.devpro-temp/claude-profiler/`. It prints no line for `.devpro-temp/.profiler-claude/` as a
    directory.

  The package changes no code, so it needs no capture of its own.
- **Done**: `just lint`, then `just dev-check-links`, once at the package's end.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/preflight.py`,
  `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`.

### A18 — Profiler session: the dispatch map is built once per page

- **Covers**: R4, its dispatch-map item; R8, its `contexts_of` docstring line.
  **Agent**: `devpro:python-coder`.
- **Scope**:
  - `devpro/profiler/read.py`: `dispatcher_of`.
  - `devpro/profiler/pages/session.py`: `dispatcher_and_depth`, and `contexts_of`'s docstring.
- **Facts**:
  - `session.py:711-725`: `dispatcher_and_depth`'s docstring says "the dispatch map, its hues and
    the fan-out verdicts are each built once". It builds `dispatched = dispatches(sessions)` at
    `:715`, then calls `dispatcher_of(session, sessions, contexts_of=contexts_of, hues=hues)` at
    `:718`.
  - `read.py:470`, `parents = dispatches(sessions)`, builds the map a second time inside
    `dispatcher_of`. `read.py:460-461` reads "one pass over `dispatches`' map the caller's sessions
    hold".
  - `session.py:225-227`: the docstring line "    keeps the id `main`," stands short between two
    full lines.
- **Edits**:
  1. `dispatcher_of` takes the map as a keyword parameter, `dispatched: dict[str, tuple[str, str,
     str | None]]`, which is the type `dispatches` returns (`read.py:344`).
     - `:470`'s build goes, and the function reads `dispatched` where it read `parents`.
     - In its docstring, "one pass over `dispatches`' map the caller's sessions hold" becomes "one
       pass over `dispatched`, `dispatches`' map, which the caller builds once".
  2. `dispatcher_and_depth` passes `dispatched=dispatched` at `:718`. Its docstring is true after
     the change and stays as it is.
  3. Reflow `session.py:225-227` so that no line stands short mid-paragraph. The words stay.
- **Referencing files**: `git grep -l -w dispatcher_of` returns these files:
  - `ACTIVE_DESIGN/code-delta/serving.md`, `ACTIVE_DESIGN/code-delta/shipped-files.md`,
    `ACTIVE_PLAN.md` and `ACTIVE_PLAN_REVIEW.md`. None of these is edited.
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md`. Its `:102-105` says the hue map "is its
    caller's, built once per read", which stays true. Read it after the change.
  - `devpro/profiler/pages/session.py`, whose `:718` is the one call.
  - `devpro/profiler/read.py`.
- **Verification**, transient, under `.devpro-temp/A18/`. A probe, `probe.py`, runs before the
  first edit and again after the change, under the venv interpreter with `PYTHONPATH=.` (Kickoff,
  *Probes*). It works over synthetic opencode sessions shaped as `read_sessions` returns them, in
  which `p` dispatches `c` and `c` dispatches `g`. Give the records the fields these functions
  read: `dispatches`, `dispatch_hues`, `review_fanouts` and `dispatcher_of` (`read.py`), and
  `contexts_of` (`session.py:214`). The probe:
  1. wraps both `devpro.profiler.read.dispatches` and `devpro.profiler.pages.session.dispatches` in
     one counter (`session.py:29` imports the name);
  2. calls `dispatcher_and_depth("g", sessions)`;
  3. writes the count and the result's `repr` to a file.

  **Defect probe.** The probe's first step is its run before the first edit, and that run is
  expected to count 2. A different count goes to the session before any edit. After the change the
  count is 1, and the `repr` lines are identical.
- **Done**: `just lint`, once at the package's end. Its strict mypy checks the new parameter at its
  one call. The defect probe gives 2 before the change and 1 after it.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/profiler/read.py`,
  `devpro/profiler/pages/session.py`.

### A19 — Install: `install_for_harness` alone chooses the store-rename default

- **Covers**: R6. **Agent**: `devpro:python-coder`.
- **Scope**: `devpro/install/install.py`: `preflighted_install` and `install_for_harness`.
- **Facts** (each from `devpro/install/install.py`):
  - **`preflighted_install` chooses a default.**
    - `:750` declares `store_migration: Callable[[Path], list[str]] | None = None`.
    - `:765` reads `migration = store_migration or _one_project_renamed_once(project)`, under the
      comment at `:764`.
    - `:779` passes `store_migration=migration`.
  - **`install_for_harness` chooses one too.** `:857-861` sets `migration` to `None` where
    `store_migrations is None`, and otherwise to `store_migrations.setdefault(resolved.project_root,
    _one_project_renamed_once(resolved.project_root))`. `:869` passes it.
  - **`install_for_harness` is the only caller.** `git grep -n -w preflighted_install -- devpro`
    returns `install.py:742` (the definition) and `:862` (the call).
  - **Either spelling of the root renames the same stores.**
    - `preflighted_install`'s `project` is `_lexical(project_root)` (`:795`).
    - `resolved.project_root` is already built from the lexical path (ARCHITECTURE
      `install/install-entry.md:9-13`).
    - `_one_project_renamed_once` compares `.resolve()`d paths (`:807`).
- **Edits**:
  1. At `:857-861`, `migration` is `_one_project_renamed_once(resolved.project_root)` where
     `store_migrations` is `None`. Otherwise it is the `setdefault` it is now.
  2. `preflighted_install`'s `store_migration` becomes required, as `Callable[[Path], list[str]]`
     with no default.
     - `:765` goes.
     - The lambda passes `store_migration=store_migration`.
     - The comment at `:764` moves to stand above that argument.
  3. In the docstring at `:757-759`, the clause "defaulting to the project's stores renamed once"
     goes. The docstring then reads "`store_migration` is `install`'s; a run installing for several
     harnesses passes one shared across them, so the real project is renamed by its first real run
     alone."
  4. `install_for_harness`'s docstring (`:853-854`) stays as it is. It now states the one default.
- **Referencing files**: `git grep -l preflighted_install` returns eight files.
  - Five are plan text, not references to update: `ACTIVE_DESIGN/architecture-delta/install-entry.md`,
    `ACTIVE_DESIGN/code-delta/install-entry.md`, `ACTIVE_DESIGN/code-delta/renders-and-copies.md`,
    `ACTIVE_PLAN.md` and `ACTIVE_PLAN_REVIEW.md`. None of them is edited.
  - `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md` and
    `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` name the function, not its default.
    A20 rewrites the sentences in both that name it.
  - `devpro/install/install.py`.
- **Verification**, transient, under `.devpro-temp/A19/`. This package changes no behavior, so it
  has no defect probe; the pins are its verification.
  - Before the first edit, take each capture below. Take it again after the change.
  - Each capture runs as `HOME=$PWD/.devpro-temp/A19/home-<run> just dev-devpro install …`, with a
    new, empty `HOME` for each run.
  - It installs into `.devpro-temp/A19/proj/`, built afresh for each run. The project holds an
    empty `.git` and `.devpro-temp/claude-profiler/s.jsonl`.
  - Each capture records three things:
    - stdout;
    - stderr;
    - the resulting tree, as `command find .devpro-temp/A19/proj -type f | sort`, kept as a copy of
      the project under `.devpro-temp/A19/tree-<run>-<capture>/`.

    The before and after trees are compared with `command diff -r`.

  The captures:
  - a `--harness=claude` install, which takes the default without a shared map;
  - `--config-file .devpro-temp/A19/devpro.toml`, which takes the shared map. The file holds
    exactly:

    ```toml
    [claude]
    install = "always"

    [opencode]
    install = "always"
    ```

  Each pair is identical except under the installed copy of `devpro/`:
  `proj/.claude/skills/devpro/tools/devpro/` and `proj/.opencode/plugins/devpro/tools/devpro/`. That
  subtree is the install's copy of the package source, so it carries this package's edit.
- **Done**: `just lint`, then `just test`, once at the package's end. The comparisons are empty
  outside the two installed `tools/devpro/` subtrees.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/install/install.py`.

### A20 — Install entry leaf: the step named, its handoff to `preflighted_install`

- **Covers**: R5. **Agent**: `devpro:prompt-engineer`, which writes the wording.
- **Runs after**: A17, which edits `renders-and-copies.md`, and A19, which leaves the store-rename
  default in the step.
- **Scope**:
  - `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md:27-39`, the passage on the per-harness step.
  - `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:107-108`, the Preflight paragraph's
    opening sentence.
- **The cited `install.py` lines.** They are at `56e9fba1`, before A19 edits the same file, so the
  line numbers have moved by the time A20 runs. Find each by the symbol and quoted text given here,
  or read the base with `git show 56e9fba1:devpro/install/install.py`.
- **Outcomes the text reaches.** Every other claim in both passages stays.
  1. **The step is named `install_for_harness`**: `def install_for_harness(` (`install.py:836`).
  2. **The step hands the harness directory to `preflighted_install`, not to `install`.**
     - **The handoff.** In `install_for_harness`, `preflighted_install(` takes
       `resolved.harness_dir,` as its first argument (`:862-863`).
     - **The scratch run.** In `preflighted_install`, `install=lambda bases: install(` runs
       `install` into the scratch copy, passing `real_harness_dir=harness_dir,` (`:770-776`).
     - **ROOT.** In `install`, `root = harness_dir / ctx.bound_harness.plugin_dir` (`:527`) builds
       ROOT from the directory written.
     - **User-level.** In `install`, `real_dir = harness_dir if real_harness_dir is None else
       real_harness_dir` and `_project_and_user_level(..., user_level_dir=real_dir)` (`:528-531`)
       decide user-level from the real harness directory.

     `install-entry.md:36-39` says instead that the step passes the harness directory to `install`.
  3. **The leaf drops its restatement of the step's parameters.** That is `install-entry.md:29-33`,
     from "The step is given" to "which `cli.py` holds." `install_for_harness`'s signature and
     docstring state those parameters. Keep why the render builder is the caller's: the render is
     tuned from the command's own arguments.
  4. **`renders-and-copies.md:107` names both routes.** It reads "The CLI reaches `install` through
     `install.preflighted_install`," and it comes to state that both routes, `install_selected`'s
     loop and the single-harness path, reach `preflighted_install` through `install_for_harness`.
- **Doc-set search**, after the edit: `git grep -n -E
  "install_for_harness|preflighted_install|passes the harness directory" -- PROJECT_DOCS`. At
  drafting it returns `install-entry.md:34`, `install-entry.md:36` and `renders-and-copies.md:107`.
  Read each hit, and report to the session any statement left false.
- **Defect probe**: three searches, each run before the edit and again after it.

  | Search | Before (at drafting) | After |
  | --- | --- | --- |
  | ``git grep -n -F '`install`, which computes' -- PROJECT_DOCS`` | `install-entry.md:37` | nothing, exit 1 |
  | ``git grep -n -F 'The CLI reaches `install` through' -- PROJECT_DOCS`` | `renders-and-copies.md:107` | nothing, exit 1 |
  | `git grep -l -w install_for_harness -- PROJECT_DOCS` | nothing, exit 1 | both leaves |
- **Done**: `just dev-check-links`, once at the package's end. The defect probe's after column
  holds.
- **Lifetime**: persistent. **Rating**: expert. **Commit**:
  `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`.

### A21 — Repo Layout: the dependency paragraph states the import rule alone

- **Covers**: R7. **Agent**: `devpro:prompt-engineer`, which writes the wording.
- **Scope**: `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`:
  - `:54-58`, the dependency paragraph;
  - `:15`'s clause on `address.py`, "which the harness bridges and the dashboard's server both
    import".
- **Outcomes the text reaches**:
  1. **`:54-58` states the rule once.** It states it as an import rule: no package under `devpro/`
     imports a package that imports it. It names no import edge, because no check holds an edge list
     to the code.
  2. **The paragraph keeps `:58`'s fact.** `profiler/` reads `kanban/`'s stylesheet as package data
     and imports none of `kanban/`'s modules. An import rule does not cover that dependency.
  3. **`:15` names no importer of `address.py`.** Its list today is incomplete:
     `git grep -n -E "address import|profiler\.address|from \.address" -- devpro` returns
     `dashboard/server.py:48`, `kanban/server.py:49` and `profiler/report.py:17`, and the clause
     omits `kanban/server.py`.
- **Facts**: the rule holds at `56e9fba1`. The cross-package imports among `dashboard/`, `kanban/`,
  `profiler/`, `doccheck/` and `dicing/` are:
  - `dashboard/` imports `profiler/` and `kanban/`;
  - `kanban/` imports `dicing/`, `doccheck/` and `profiler/`;
  - `profiler/` imports `doccheck/`;
  - `doccheck/` imports `dicing/`;
  - `dicing/` imports none of the others.

  No two packages import each other. Three queries settle it, each run from the repository root
  at `56e9fba1`:

  1. **Cross-package imports.** The query covers `from devpro.<pkg>`, a relative import of two
     or more dots (`from ..<pkg>`, `from ...<pkg>`) and `import devpro.<pkg>`. It returns 31 lines,
     and the list above is exactly their packages:

     ```
     command git grep -n -E "^[[:space:]]*(from[[:space:]]+(devpro\.|\.\.+)(profiler|kanban|doccheck|dicing|dashboard)[. ]|import[[:space:]]+devpro\.(profiler|kanban|doccheck|dicing|dashboard))" -- devpro/kanban devpro/profiler devpro/doccheck devpro/dicing devpro/dashboard | command grep -v -E "^devpro/([a-z_]+)/[^:]*:[0-9]+:[[:space:]]*(from|import)[[:space:]]+(devpro\.|\.\.)\1[. ]"
     ```
  2. **Imports of the package itself.**
     `command git grep -n -E "^[[:space:]]*from[[:space:]]+(devpro|\.+)[[:space:]]+import" -- devpro/kanban devpro/profiler devpro/doccheck devpro/dicing devpro/dashboard`
     returns two lines: `dashboard/server.py:47` and `kanban/server.py:46`. Both import
     `__version__` from `devpro` itself, and neither names one of the five packages.
  3. **Three-dot relative imports and `import devpro` forms anywhere.** These two searches each
     return nothing (exit 1):
     - `command git grep -n -E "^[[:space:]]*from[[:space:]]+\.\.\." -- devpro`
     - `command git grep -n -E "^[[:space:]]*import[[:space:]]+devpro" -- devpro`
- **Doc-set search**, after the edit: ``git grep -n -E "imports? \`?(devpro/)?(doccheck|dicing|profiler|kanban|dashboard)/" -- PROJECT_DOCS``.
  At drafting it returns only `repo-layout.md:54`, `:55` and `:56`, the paragraph this package
  rewrites. After the edit it returns nothing. Report any hit to the session.
- **Done**: `just dev-check-links`, once at the package's end.
- **Lifetime**: persistent. **Rating**: expert. **Commit**: `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`.

## Mid-plan decision: one home for devpro's identity

**Decisions.** First, the constants that say where the running package and its checkout sit, the
installed wrapper's path, and the marks a file is read as devpro's by move out of
`devpro/install/install_base.py` into one top-level module that imports nothing from the package.
The install-only names stay in `install_base.py`: `KBASE_SKILL_DIR`, `KB_TOOLS_DIR` and the text
helpers `untranslated_text`, `utf8_text` and `report_left_alone`. The import rule in `PROJECT_DOCS/ARCHITECTURE/repo-layout.md` covers
every module and package directly under `devpro/`, and a mutual import that would remain after the
move is a defect the plan removes before A14, not a reason to narrow the rule. Second, both
`agents_file.py` and `runner_file.py` move into `devpro/install/`: `agents_file.py` manages the block
in a target file and holds none of its text, which is `definitions/harness_agents_file.py`'s. The
scope the rendered block is titled with is decided in `render.py`, beside `render_agents_file`,
because `cli.py:231`'s render-only path reads it with no install. Third, the agents-file block's
marker text is defined once, as constants, and the definition's marker lines are formatted from them,
as the recognizer reads them. The design records them in the ARCHITECTURE delta entries [Repo Layout](ACTIVE_DESIGN/architecture-delta/repo-layout.md),
[Wiring](ACTIVE_DESIGN/architecture-delta/wiring.md),
[Packaging](ACTIVE_DESIGN/architecture-delta/packaging.md),
[Banner](ACTIVE_DESIGN/architecture-delta/banner.md),
[Agents File](ACTIVE_DESIGN/architecture-delta/agents-file.md) and
[Subsystem Map](ACTIVE_DESIGN/architecture-delta/subsystem-map.md).

- **Base.** Every `file:line` in this section is at `b17506ec`. At drafting, `git status --porcelain
  -- devpro devtools PROJECT_DOCS justfile` returned nothing.
- **Kickoff rules.** The Kickoff's rules hold here.
- **Unit.** A unit is a module or a package directly under `devpro/`: `render.py` is the unit
  `render`, and every module under `devpro/install/` belongs to the unit `install/`. A function-level
  import counts (CONVENTIONS.md, A module split runs one way).
- **The cycle probe.** A22, A23 and A24 run this script from the repository root, as
  `.devpro-temp/<ID>/cycles.py`, under the venv interpreter with `PYTHONPATH=.` (Kickoff, *Probes*).
  It prints each unit-level import edge that lies on a cycle, and prints nothing where the units
  import one another one way.

  ```python
  import ast
  import pathlib

  ROOT = pathlib.Path("devpro")


  def unit(parts):
      return parts[0] + "/" if (ROOT / parts[0]).is_dir() else parts[0].removesuffix(".py")


  edges = set()
  for path in ROOT.rglob("*.py"):
      rel = path.relative_to(ROOT).parts
      src, here = unit(rel), ["devpro", *rel[:-1]]
      for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
          if isinstance(node, ast.Import):
              names = [a.name for a in node.names]
          elif isinstance(node, ast.ImportFrom):
              base = here[: len(here) - node.level + 1] if node.level else []
              module = [*base, *(node.module or "").split(".")] if node.module else base
              names = [".".join([*module, a.name]) for a in node.names] if module == ["devpro"] else [".".join(module)]
          else:
              continue
          for name in names:
              parts = name.split(".")
              if parts[0] == "devpro" and len(parts) > 1 and unit(parts[1:]) not in (src, "__init__"):
                  edges.add((src, unit(parts[1:])))

  graph = {}
  for a, b in edges:
      graph.setdefault(a, set()).add(b)


  def reach(start):
      seen, todo = set(), [start]
      while todo:
          for b in graph.get(todo.pop(), ()):
              if b not in seen:
                  seen.add(b)
                  todo.append(b)
      return seen


  for a, b in sorted(edges):
      if a in reach(b):
          print(f"{a} -> {b} closes a cycle")
  ```

  At `b17506ec` it prints 20 lines. Every one lies inside one cycle through the units
  `agents_file`, `context`, `harness`, `install/`, `profiler/`, `render` and `runner_file`.
- **The mutual imports at the base.** Five unit pairs import each other. Each line below is the
  import as it stands:

  | Pair | One way | The other way | Removed by |
  | --- | --- | --- | --- |
  | `install/` and `profiler/` | `install/install.py:59-61` imports `profiler.stores` and `profiler.values` | `profiler/directives.py:15` imports `GENERATED_MARK, HARNESS_OWNERSHIP_MARKERS, INSTALLED_BANNER` from `install_base`; `profiler/hooks.py:29` imports `PACKAGE_ROOT` | A22 |
  | `install/` and `harness` | `install/install.py:57`, `install/install_target.py:25` | `harness.py:31` imports `WRAPPER` from `install_base` | A22 |
  | `install/` and `render` | `install/install.py:62` | `render.py:22` imports `GENERATED_MARK` from `install_base` | A22 |
  | `install/` and `agents_file` | `install/install.py:46`, `from devpro.agents_file import (` | `agents_file.py:38` imports `untranslated_text` from `install_base`; `:39` imports `user_dir_harnesses` from `install_target` | A23 |
  | `install/` and `runner_file` | `install/install.py:70`, `from devpro.runner_file import (` | `runner_file.py:13` imports `report_left_alone, utf8_text` from `install_base` | A23 |

  `harnesses/claude.py:20` also imports `WRAPPER` from `install_base`; it is no mutual pair, and A22
  re-points it. The query that lists every import of the `install/` unit from outside it:
  `git grep -n -E "^[[:space:]]*(from|import)[[:space:]]+(devpro\.install|\.\.install)" -- devpro devtools`
  returns `agents_file.py:38`, `:39`, `cli.py:186`, `:219`, `:220`, `harness.py:31`,
  `harnesses/claude.py:20`, `profiler/directives.py:15`, `profiler/hooks.py:29`, `render.py:22` and
  `runner_file.py:13`. The `cli.py` imports are one way: nothing imports `cli`.
- **Why the last two take a second package.** The text helpers `untranslated_text`, `utf8_text` and
  `report_left_alone` stay in `install_base.py`, and `agents_file.py:39` reads `install_target`,
  which is install-only. So A22's move leaves both pairs. A23 removes them by moving
  `agents_file.py` and `runner_file.py` into `devpro/install/`, beside the modules
  `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:137-146` already counts as the install machinery with
  them. `preflight.py` stays where it is: it imports `devpro.errors` alone (`preflight.py:19`).
- **`profiler.ts`.** `devpro/harnesses/resources/opencode/profiler.ts` keeps its TypeScript copies
  of the patterns. Only its comments change, as `e5854f78`'s did: `:470` and `:476-477` in A22, `:480`
  in A23.

### A22 — Identity constants move to `devpro/identity.py`

- **Implements**: [ARCHITECTURE delta, Repo Layout](ACTIVE_DESIGN/architecture-delta/repo-layout.md),
  its first pair (`components.py` and the new `identity.py` line);
  [ARCHITECTURE delta, Wiring](ACTIVE_DESIGN/architecture-delta/wiring.md);
  [ARCHITECTURE delta, Packaging](ACTIVE_DESIGN/architecture-delta/packaging.md);
  [ARCHITECTURE delta, Banner](ACTIVE_DESIGN/architecture-delta/banner.md);
  [ARCHITECTURE delta, Subsystem Map](ACTIVE_DESIGN/architecture-delta/subsystem-map.md). Each
  Becomes block replaces its As-it-stands passage verbatim, in the commit that carries the code. No
  Becomes block holds a relative link.
- **Agent**: `devpro:python-coder`. **Decided**: as this section's *Decisions* state.
- **Scope**:
  - New `devpro/identity.py`, holding `checkout_root`, `PACKAGE_ROOT`, `REPO_ROOT`, `TOOLS_DIR`,
    `WRAPPER`, `INSTALLED_MARK`, `INSTALLED_BANNER`, `GENERATED_MARK` and `HARNESS_OWNERSHIP_MARKERS`,
    each with the docstring or comment it has in `install_base.py`, and a module docstring.
  - `devpro/install/install_base.py`: those names, their comments, and `import re` go; the module
    docstring at `:1-5` is narrowed to what stays. `KBASE_SKILL_DIR`, `KB_TOOLS_DIR`,
    `untranslated_text`, `utf8_text` and `report_left_alone` stay.
  - Importers re-pointed to `devpro.identity`: `install/install.py:79-87`,
    `install/install_target.py:27` and its docstring at `:14`, `harness.py:31`,
    `harnesses/claude.py:20`, `render.py:22`, `profiler/directives.py:15`, and `profiler/hooks.py:29`
    with its docstring at `:20-21`.
  - `devpro/__init__.py`: the module map at `:10-38` gains an `identity.py` row.
  - `devpro/harnesses/resources/opencode/profiler.ts`, comments only:
    - `:470` and `:476`: the path `devpro/install/install_base.py` becomes `devpro/identity.py`.
    - `:476-477`: the clause "and `profiler_digest_runner.ts` fails when the two diverge" goes, so
      the comment ends "is the list." No tracked file has that name:
      `git grep -l profiler_digest_runner -- devpro devtools tests` returns `profiler.ts` alone, and
      `git log --diff-filter=D --format=%h -- '*profiler_digest_runner*'` returns `cfacc9d1`, the
      test-suite reset that deleted `tests/profiler/profiler_digest_runner.ts`.
  - The five ARCHITECTURE leaves the Implements line names.
- **Edits that are not a copy**:
  1. `PACKAGE_ROOT` is `Path(__file__).resolve().parent.parent` at `install_base.py:22`, two levels up
     from `devpro/install/`. In `devpro/identity.py` it is `Path(__file__).resolve().parent`, so it
     names the same `devpro/` directory.
  2. `install/install.py:79-87` imports `INSTALLED_MARK`, `KB_TOOLS_DIR`, `PACKAGE_ROOT`,
     `REPO_ROOT`, `TOOLS_DIR`, `WRAPPER` and `report_left_alone` from `.install_base`. Afterward it
     imports `KB_TOOLS_DIR` and `report_left_alone` from `.install_base` and the other five from
     `devpro.identity`.
  3. A comment or docstring that moves and names a function by its bare name names it qualified in
     `identity.py`. There are two: `stamped` (`install_base.py:35`) is
     `devpro.install.install.stamped`, and `require_outside_package_source` (`:23`, `PACKAGE_ROOT`'s
     docstring) is `devpro.install.install_target.require_outside_package_source`.
     `git grep -n "def require_outside_package_source\|def stamped" -- devpro` returns
     `install/install_target.py:88` and `install/install.py:289`.
  4. `identity.py` imports only the standard library: `re` and `pathlib.Path`.
- **Facts**:
  - The reference search, `git grep -l -w <name> -- devpro devtools`, per name:

    | Name | Files |
    | --- | --- |
    | `PACKAGE_ROOT` | `install/install.py`, `install/install_base.py`, `install/install_target.py`, `profiler/hooks.py` |
    | `checkout_root` | `install/install_base.py` |
    | `REPO_ROOT` | `install/install.py`, `install/install_base.py`, `devtools/dupe_sweep/corpus.py` |
    | `GENERATED_MARK` | `install/install_base.py`, `profiler/directives.py`, `render.py` |
    | `INSTALLED_MARK` | `install/install.py`, `install/install_base.py` |
    | `INSTALLED_BANNER` | `harnesses/resources/opencode/profiler.ts`, `install/install_base.py`, `profiler/directives.py`, `devtools/render_diff.py` |
    | `HARNESS_OWNERSHIP_MARKERS` | `harnesses/resources/opencode/profiler.ts`, `install/install_base.py`, `profiler/directives.py` |
    | `WRAPPER` | `clauses.py`, `definitions/skills/docdicer.py`, `harness.py`, `harnesses/claude.py`, `harnesses/resources/opencode/profiler.ts`, `install/install.py`, `install/install_base.py` |
    | `TOOLS_DIR` | `install/install.py`, `install/install_base.py` |

  - Hits that are not readers, and stay as they are:
    - `devtools/dupe_sweep/corpus.py:13` defines its own `REPO_ROOT = Path(__file__).resolve().parents[2]`.
    - `devtools/render_diff.py:40` defines its own `INSTALLED_BANNER: tuple[bytes, ...] = (b"# !INSTALLED! from ",)`.
      `render_diff.py` never imports the generator (`repo-layout.md:26`).
    - `clauses.py:394` defines `clauses.WRAPPER`, a sentence, which `definitions/skills/docdicer.py:84`
      reads.
    - `profiler.ts:471` and `:478` hold the TypeScript copies, and `:32` its own `WRAPPER`; they stay.
  - No test names a moved name: `git grep -n -E "install_base|identity" -- tests devtools/tests`
    returns nothing (exit 1).
  - Each import line outside `devpro/install/` that A22 re-points names only moved names, so the
    move removes the unit edges
    `harness -> install/`, `harnesses/ -> install/`, `render -> install/` and `profiler/ -> install/`.
  - The Subsystem Map pair's "nothing outside them reads" holds at this package's commit.
    `git grep -n -w install_base -- devpro` returns, beside `install_base.py` itself, the import
    sites `agents_file.py:38`, `harness.py:31`, `harnesses/claude.py:20`, `install/install.py:79`,
    `install/install_target.py:27`, `profiler/directives.py:15`, `profiler/hooks.py:29`, `render.py:22`
    and `runner_file.py:13`, and text at `__init__.py:24`, `install_target.py:14`, `hooks.py:21` and
    `profiler.ts:470`, `:476`. After A22 the importers left are `install/install.py`, `agents_file.py`
    and `runner_file.py`, each among the install modules that bullet names
    (`subsystem-map.md:137-146`).
- **Doc-set search**, after the change:
  `git grep -n -w -E "install_base|PACKAGE_ROOT|REPO_ROOT|checkout_root|GENERATED_MARK|INSTALLED_MARK|INSTALLED_BANNER|HARNESS_OWNERSHIP_MARKERS|WRAPPER|TOOLS_DIR" -- PROJECT_DOCS`.
  At drafting it returns `banner.md:4`, `harness-profiler/wiring.md:5`,
  `install/installing-this-repository.md:8`, `install/plugins.md:25`, `:69`,
  `install/renders-and-copies.md:66`, `packaging.md:15`, `:61-66`, `repo-layout.md:13`, and
  `subsystem-map.md:53`, `:138`, `:143-145`. Read each hit, and report to the session any statement
  left false.
- **Verification**, transient, under `.devpro-temp/A22/`:
  1. Before the first edit, run the cycle probe and `just render pre-a22`. After the change, run the
     probe again and `just render post-a22`.
  2. **The probe after the change** prints exactly these four lines:

     ```
     agents_file -> install/ closes a cycle
     install/ -> agents_file closes a cycle
     install/ -> runner_file closes a cycle
     runner_file -> install/ closes a cycle
     ```

     Any other line goes to the session.
  3. `devpro.identity.PACKAGE_ROOT` equals the `install_base.PACKAGE_ROOT` taken before the first
     edit. A probe prints each under the venv interpreter with `PYTHONPATH=.`.
- **Done**, run once at the package's end, in this order:
  1. `just lint`.
  2. `just test`, a smoke check. Its `check-wheel` installs the built wheel into a project.
  3. `just dev-check-links`.
  4. `just dev-check-design-deltas-applied`. It reports `pairs: 12, landed: 8, pending: 4` and exits
     1. The pending pairs are `ACTIVE_DESIGN/architecture-delta/repo-layout.md`'s import-rule pair,
     which A23 lands, and `ACTIVE_DESIGN/architecture-delta/agents-file.md`'s three: A23 lands the
     first two, A24 the third. That is the one breakage this package leaves.
  5. `just render-diff pre-a22 post-a22`. It lists no pair outside the installed `tools/devpro/`
     copy: `GENERATED_MARK` and `INSTALLED_BANNER` keep every rendered byte. A claude render carries
     `profiler.ts` only inside that copy.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/identity.py`,
  `devpro/install/install_base.py`, `devpro/install/install.py`, `devpro/install/install_target.py`,
  `devpro/harness.py`, `devpro/harnesses/claude.py`, `devpro/render.py`,
  `devpro/profiler/directives.py`, `devpro/profiler/hooks.py`, `devpro/__init__.py`,
  `devpro/harnesses/resources/opencode/profiler.ts`,
  `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`, `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`,
  `PROJECT_DOCS/ARCHITECTURE/packaging.md`, `PROJECT_DOCS/ARCHITECTURE/banner.md`,
  `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

### A23 — The agents-file and runner-file modules move into `devpro/install/`; the import rule covers `devpro/`

- **Implements**: [ARCHITECTURE delta, Repo Layout](ACTIVE_DESIGN/architecture-delta/repo-layout.md),
  its import-rule pair; [ARCHITECTURE delta, Agents File](ACTIVE_DESIGN/architecture-delta/agents-file.md),
  its first two pairs (the scope sentence and the module path). Each Becomes block replaces its
  As-it-stands passage verbatim, in the commit that carries the code. No Becomes block holds a
  relative link.
- **Agent**: `devpro:python-coder`. **Precondition**: A22 is `landed`.
- **Scope**:
  - Move `devpro/agents_file.py` to `devpro/install/agents_file.py` and `devpro/runner_file.py` to
    `devpro/install/runner_file.py` with `command mv`, contents unchanged except the imports below
    and the scope move.
  - **The scope move.** `GLOBAL_SCOPE` (`agents_file.py:46`), `_in_user_dir` (`:109-112`) and
    `scope_name` (`:115-117`) move to `devpro/render.py`, beside `render_agents_file`, with their
    docstrings. `_in_user_dir` becomes `in_user_dir`: `install/agents_file.py:254` reads it too, and a
    name two modules read is not private. `render.py` gains `import os` for `scope_name`'s
    `os.path.normpath`. `install/agents_file.py` imports `in_user_dir` and `scope_name` from
    `devpro.render`, which it already imports (`agents_file.py:41`). `cli.py:227`'s import of
    `scope_name` moves into `cli.py:228`'s `from devpro.render import`.
  - Inside `devpro/install/`, modules import one another relatively, as `install.py:79` and
    `install_target.py:27` do:
    - `agents_file.py:38-39` become `from .install_base import untranslated_text` and
      `from .install_target import user_dir_harnesses`;
    - `runner_file.py:13` becomes `from .install_base import report_left_alone, utf8_text`;
    - `install/install.py:46` and `:70` import from `.agents_file` and `.runner_file`.
  - Outside it, the import is absolute: `cli.py:218` imports from `devpro.install.agents_file`.
  - Text naming the old module path: `profiler/directives.py:38` (`devpro.agents_file.REDIRECT_PREFIX`)
    and `:67`, and `definitions/harness_agents_file.py:2`, each name `devpro.install.agents_file`.
    `harnesses/resources/opencode/profiler.ts:480`'s comment path `devpro/agents_file.py` becomes
    `devpro/install/agents_file.py`; nothing else in that file changes.
  - `devpro/__init__.py`: the `runner_file.py` and `agents_file.py` rows at `:27-28` leave the module
    map, and the `install/` row at `:24-25` names them. `devpro/install/__init__.py:1-2`'s docstring
    names the agents-file install and the runner include lines among the package's modules.
  - The two ARCHITECTURE leaves the Implements line names.
- **Facts**:
  - Every reference to the two modules by path:
    `git grep -n -E "devpro[./](agents_file|runner_file)" -- . ':!ACTIVE_*' ':!ACTIVE_DESIGN'`
    returns `PROJECT_DOCS/ARCHITECTURE/agents-file.md:17`, `cli.py:218`, `:227`,
    `definitions/harness_agents_file.py:2`, `harnesses/resources/opencode/profiler.ts:480`,
    `install/install.py:46`, `:70`, and `profiler/directives.py:38`, `:67`.
  - Every reference to the moved scope names:
    `git grep -n -w -E "scope_name|GLOBAL_SCOPE|_in_user_dir" -- devpro devtools tests PROJECT_DOCS`
    returns `agents-file.md:15` (the pair's target), `agents_file.py:46`, `:109`, `:115`, `:117`,
    `:254`, `:267`, `cli.py:227`, `:231`, and `vocabulary.py:111`. `vocabulary.py:111` is
    `SCOPE_NAME = "scope_name"`, the placeholder key, and stays.
  - The scope move adds no unit edge: `render.py:21` already imports `Harness` from `devpro.harness`,
    and the three names read only `Harness.user_dir`, `pathlib.Path` and `os`.
  - No test names either module: `git grep -n -E "agents_file|runner_file" -- tests devtools/tests`
    returns nothing (exit 1).
  - Leaves naming the modules bare stay true after the move, and are not edited:
    `subsystem-map.md:140`, `:143`, `:145`; `install/plugins.md:18`, `:50`, `:59`
    (`runner_file.SnippetSet`, `runner_file.install_include_lines`); and CONVENTIONS.md
    `runner-include-line-is-exact.md:4`.
  - Nothing that `install/` imports imports either module: their importers are `install/install.py`
    and `cli.py` alone, by the search above. So the move adds no edge into `install/`.
- **Doc-set search**, after the change:
  `git grep -n -E "agents_file\.py|runner_file\.py|devpro\.agents_file|devpro\.runner_file|scope_name|GLOBAL_SCOPE|import one another one way" -- PROJECT_DOCS`.
  At drafting it returns `ARCHITECTURE/agents-file.md:4`, `:15`, `:17`, `repo-layout.md:54`,
  `subsystem-map.md:140`, `:143`, `:145`, and CONVENTIONS `adding-definitions/what-it-is-called.md:8`,
  `code-definitions-and-install/agents-file-changes-explicitly.md:5` and
  `runner-include-line-is-exact.md:4`. `agents-file.md:4` and the first two CONVENTIONS hits name
  `harness_agents_file.py`, the definition module, and stay. Read each other hit, and report to the
  session any statement left false.
- **The agents-file renders.** `just render-agents-file <harness> <out>` writes the agents file one
  harness renders, titled with the name of `<out>`'s directory. For each of `claude`, `opencode` and
  `mage`, it writes `.devpro-temp/<ID>/<run>/proj/<harness>.md`, where `<run>` is `before` or `after`.
  `command cmp` of each before-and-after pair is silent. At drafting, at `b17506ec`, each harness
  exited 0. The claude and opencode files were byte-identical to each other and the mage file
  differed; the claude file opened with `# proj info and directives`.
- **Verification**, transient, under `.devpro-temp/A23/`:
  1. **Defect probe.** Before the first edit, run the cycle probe. It prints the four lines A22's
     verification step 2 names. After the change it prints nothing.
  2. Render `pre-a23` before the first edit and `post-a23` after the change, with `just render
     <slot>`.
  3. Run the agents-file renders before the first edit and after the change. They reach `scope_name`
     through `cli.py:227-231`.
  4. Before the first edit, and again after the change, capture `HOME=$PWD/.devpro-temp/A23/home-<run>
     just dev-devpro install-agents-file .devpro-temp/A23/proj --harness=claude --dry-run`, where
     `proj/` is built fresh for each run with an empty `.git` and an `AGENTS.md` holding `# rules`. It
     reaches the moved module through `cli.py:218`. The two captures are identical. At drafting, run
     at `b17506ec` over a scratch project built the same way, it exited 0 and listed `CLAUDE.md` and
     `backup.AGENTS.md` under `created:` and `AGENTS.md` under `changed:`.
- **Done**, run once at the package's end, in this order:
  1. `just lint`.
  2. `just test`, a smoke check.
  3. `just dev-check-links`.
  4. `just dev-check-design-deltas-applied`. It reports `pairs: 12, landed: 11, pending: 1` and exits
     1. The pending pair is `ACTIVE_DESIGN/architecture-delta/agents-file.md`'s marker pair. That is
     the one breakage this package leaves; A24 resolves it.
  5. `just render-diff pre-a23 post-a23`. It lists no pair outside the installed `tools/devpro/`
     copy.

  The defect probe prints nothing after the change, and the agents-file renders compare equal.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/install/agents_file.py`,
  `devpro/install/runner_file.py`, the removal of `devpro/agents_file.py` and `devpro/runner_file.py`,
  `devpro/install/install.py`, `devpro/install/__init__.py`, `devpro/render.py`, `devpro/cli.py`,
  `devpro/__init__.py`, `devpro/profiler/directives.py`, `devpro/definitions/harness_agents_file.py`,
  `devpro/harnesses/resources/opencode/profiler.ts`, `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`,
  `PROJECT_DOCS/ARCHITECTURE/agents-file.md`.

### A24 — The agents-file block's markers have one source

- **Implements**: [ARCHITECTURE delta, Agents File](ACTIVE_DESIGN/architecture-delta/agents-file.md),
  its third pair (the marker constants). Its Becomes block replaces its As-it-stands passage
  verbatim, in the commit that carries the code.
- **Agent**: `devpro:python-coder`. **Precondition**: A23 is `landed`.
- **Decided**: the markers are defined once, as constants in `devpro/identity.py`, and the
  definition's marker lines are formatted from them, in the definition body's f-string
  (`harness_agents_file.py:12`), not through a placeholder. CONVENTIONS.md, Definition modules hold
  only constants, allows a definition module imports and string constants; Cross-references are
  placeholders governs only the name of another definition.
- **Scope**:
  - `devpro/identity.py`: two constants, `AGENTS_FILE_BEGIN = ("<!-- vvv-devpro", "devpro-vvv -->")`
    and `AGENTS_FILE_END = ("<!-- ^^^-devpro", "devpro-^^^ -->")`. Each is a marker line's stripped
    opening and closing, as the recognizer's `BEGIN` and `END` are, with a comment saying the
    agents-file definition formats its marker lines from them and `install/agents_file.py` recognizes
    a marker line by them.
  - `devpro/install/agents_file.py`: `BEGIN` and `END` (`:43-44` at the base) go. Their reads, at
    `:58`, `:65`, `:66`, `:81` and `:338` at the base, read `AGENTS_FILE_BEGIN` and `AGENTS_FILE_END`,
    imported by name from `devpro.identity`. Import them by name: the module's local variable
    `identity` (`:251` at the base) would shadow the module name.
  - `devpro/definitions/harness_agents_file.py`: `from devpro import clauses` becomes
    `from devpro import clauses, identity`. The two marker lines become:

    ```
     {identity.AGENTS_FILE_BEGIN[0]} @!agf-version!@ do not edit at or between marker lines. {identity.AGENTS_FILE_BEGIN[1]}
    ```

    and

    ```
     {identity.AGENTS_FILE_END[0]} do not edit at or between marker lines. {identity.AGENTS_FILE_END[1]}
    ```

    Each keeps its leading space.
  - `PROJECT_DOCS/ARCHITECTURE/agents-file.md`, the third pair.
- **Facts**:
  - The marker text, `git grep -n -E "vvv-devpro|\^\^\^-devpro|devpro-vvv|devpro-\^\^\^" -- . ':!ACTIVE_*'`,
    returns:
    - `agents_file.py:43`, `:44`, and the docstring at `:95`;
    - `definitions/harness_agents_file.py:14`, ` <!-- vvv-devpro @!agf-version!@ do not edit at or
      between marker lines. devpro-vvv -->`, and `:193`, ` <!-- ^^^-devpro do not edit at or between
      marker lines. devpro-^^^ -->""",`;
    - `AGENTS.md:3` and `:185`, this repository's installed block, which stays;
    - `SPEC/agents-file.md:9`, `:10`, `:56`, `:57` and `ARCHITECTURE/agents-file.md:49`, `:51`, which
      state the marker's form and stay;
    - `definitions/skills/development/adopting.py:10`, prose naming the markers, which stays.
  - `agents_file.py:95`'s docstring names the marker `vvv-devpro <version>` as text and stays.
  - The pinned names, `git grep -n -w -E "BEGIN|END" -- devpro`, return `agents_file.py:43`, `:44`,
    `:58`, `:65`, `:66`, `:81` and `:338` alone.
  - `ARCHITECTURE/agents-file.md:18` names `agents_file.BEGIN` and `agents_file.END`; it is the
    pair's target. No other leaf states where the markers are defined:
    `git grep -n -E "BEGIN|END|marker lines are" -- PROJECT_DOCS` returns `ARCHITECTURE/agents-file.md:18`
    and `:68`, `ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md:42`,
    `ARCHITECTURE/repo-layout.md:9` and `SPEC/agents-file.md:30`. `agents-file.md:68` says the marker
    lines "are recognized by their fixed ends", which stays true; the other three match the pattern
    inside other words or name no definition site.
  - The definition module gains the unit edge `definitions/ -> identity`. `identity.py` imports
    nothing from the package, so the edge closes no cycle.
- **Doc-set search**, after the change:
  `git grep -n -E "agents_file\.(BEGIN|END)|AGENTS_FILE_(BEGIN|END)" -- PROJECT_DOCS`. Before the
  change it returns `agents-file.md:18`. Read each hit, and report to the session any statement left
  false.
- **Verification**, transient, under `.devpro-temp/A24/`. This package changes no output, so its pins
  are its verification:
  1. Before the first edit, run the agents-file renders (A23), `just render pre-a24` and the cycle
     probe. After the change, run them again, with `just render post-a24`.
  2. The cycle probe prints nothing, before and after.
- **Done**, run once at the package's end, in this order:
  1. `just lint`.
  2. `just test`, a smoke check.
  3. `just dev-check-links`.
  4. `just dev-check-design-deltas-applied`. It reports `pairs: 12, landed: 12` and exits 0.
  5. `just render-diff pre-a24 post-a24`. It lists no pair outside the installed `tools/devpro/`
     copy. The slot holds the claude agents file, so this covers it.

  The agents-file renders compare equal for all three harnesses.
- **Lifetime**: shipped. **Rating**: mechanical. **Commit**: `devpro/identity.py`,
  `devpro/install/agents_file.py`, `devpro/definitions/harness_agents_file.py`,
  `PROJECT_DOCS/ARCHITECTURE/agents-file.md`.
