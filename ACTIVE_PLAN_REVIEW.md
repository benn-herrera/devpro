# Post-plan review — Archify burndown, A1–A11

Synthesis of three independent reviews of `39ea0656..d5dbb007`: Python (`devpro:python-coder`),
structure and ARCHITECTURE claims (`devpro:architect`), and the changed project documents
(`devpro:prompt-engineer`). The reviewers had the project documents and the accepted design, not
the plan.

The refactors behave as the code they replaced, apart from the intended self-link fix; no reviewer
found a regression in A1–A11. Every import edge the new `repo-layout.md` paragraph names was
confirmed against the code. Findings are grouped by root cause, most severe first; each names where
it was introduced.

## R1 — `check-tree` crashes on a root with a doubled trailing slash

Critical. Pre-existing; A7 moved the failing line. `devpro check-tree x//` raises `KeyError`
(`devpro/dicing/treecheck.py:90`; before A7 at `links[parent]`): the directory walk keeps the root as
typed (`x//a.md`) while the parent lookup reads `x/entry-point.md`, which no map holds. `x` and `x/`
pass. Reproduced on the current tree and on `39ea0656`.
Fix: normalize the root's trailing slashes once in `check_tree`, after the missing-entry check.

## R2 — a dashboard ended by a signal leaves its address file behind

Warning. Pre-existing (the claim and the code landed together in `8525bcb4`). ARCHITECTURE
`harness-profiler/serving.md:13` says the server removes `.devpro-temp/.dashboard.url` on exit; the
removal runs only in `serve`'s `finally` (`devpro/dashboard/server.py:391-403`) and no signal handler
is installed, so SIGTERM or SIGHUP leaves the file and the bridges keep posting to a dead address.
Fix: a SIGTERM/SIGHUP handler in `serve` routing into the existing interrupt path.

## R3 — a renamed store's dry-run lines are described wrongly

Warning. Pre-existing; A2 carried the comment over. ARCHITECTURE `install/renders-and-copies.md:159-160`
says a renamed store reads as "one path removed and the directory and file created"; the dry run
prints the old directory removed and each of the store's files created under its new name, never
the new directory. The comment at `devpro/preflight.py:200` ("one created") is wrong the same way.
Fix: correct the leaf and the comment to the output as it stands.

## R4 — the session page recomputes what `dispatcher_and_depth` already holds

Warning. Introduced in A11. `dispatcher_and_depth`'s docstring (`devpro/profiler/pages/session.py:711-726`)
says the dispatch map is built once, but `dispatcher_of` builds it again (`devpro/profiler/read.py:470`),
so every page builds it twice. In the same render, `unique_calls` now runs three times per page where
it ran twice.
Fix: pass the dispatch map `dispatcher_and_depth` holds into `dispatcher_of`, and compute
`unique_calls` once per render.

## R5 — the install-entry leaf misnames the step's handoff, and its neighbor disagrees

Note. Introduced in A1, from the design's text.
- `ARCHITECTURE/install/install-entry.md:36` says the step passes the harness directory to `install`;
  it passes it to `preflighted_install`.
- The leaf names every function but the step: name it `install_for_harness`.
- It restates the render builder's parameter list, which the code states.
- `ARCHITECTURE/install/renders-and-copies.md:107` still reads "The CLI reaches `install` through
  `install.preflighted_install`", which beside the new text suggests the settings-file route skips
  the preflight; both routes reach it through the step.

## R6 — the store-rename default is chosen in two places

Note. Introduced in A1. `install_for_harness` and `preflighted_install` each choose the rename-once
default; `install_for_harness` is now `preflighted_install`'s only caller. Fix: one of them decides.

## R7 — `repo-layout.md`'s dependency paragraph

Note. Introduced in A3, from the design's text; every edge it names is true today.
- Its list of import edges is a derived view no check holds to the code, and it has already drifted
  once (A3 exists to add two missing edges). Either cut it to the rule alone, or add a check of the
  import graph (a coder's to write).
- It states the rule twice at two strengths: "depend one way" opening, an "imports" rule closing;
  under "depend", `kanban/` and `profiler/` depend on each other through the stylesheet. "Import one
  way" states what holds.
- "its server" sits beside the dashboard's server: write `kanban/server.py`. "plan model" and
  "dispatch hues" are defined elsewhere: name `planform.py` and `read.py`.
- Unsettled: whether the leaf's `profiler/` entry and "`dashboard/` imports the panels it serves" still
  name every importer (`kanban/server.py` also imports `address.py`; `dashboard/server.py` imports
  `profiler.pages`).

## R8 — local tidiness

Notes.
- `contexts_of`'s docstring (`devpro/profiler/pages/session.py`) carries a stray short line mid-paragraph
  from A11.
- `_base_difference` (`devpro/preflight.py`, A2) returns the whole run's `Difference` type with an
  empty `reports` placeholder.
- `shift_back` (`devpro/dicing/reassemble.py`, A9) reads fences over canonicalized lines. Dismissed for
  any tree `dice` writes — the link targets canonicalization drops are built from slugs, which strip
  backticks — reachable only from a hand-edited leaf naming its source by a backtick path. Optional:
  pass the fence flags in so one reading of fences serves both steps.
