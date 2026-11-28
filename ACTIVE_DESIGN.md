# ACTIVE DESIGN

## Drafts

### The install tests' stray-file probe races parallel workers

`tests/install/test_checkout.py` plants a probe file (`zz_probe_stray.txt`) in the real `devpro/`
tree and unlinks it in a `finally`; under parallel pytest workers another test's preflight walk
(`tests/install/test_dry_run.py`) can see the file mid-flight and fail. Observed 2026-11-27: a
docs-change run of `just test-changed` failed `test_dry_run.py[opencode]` with
`FileNotFoundError: devpro/zz_probe_stray.txt`, passed in isolation, and passed on re-run. The
defect is the probe's shared-tree placement, not either test: the probe belongs in an isolated
tree, or the walk reads only the tree it owns. `just test-changed` compounds it under concurrency:
it selects surfaces from *all* uncommitted paths, so co-dispatched packages run each other's
surfaces — a package's "only its own changes" coverage holds only serially.

### test-changed's granularity is the directory, not the test

`TEST_SURFACE_MAP` maps changed files to whole surfaces: any edit under `devpro/` selects the
devpro surface — all ~1700 of the suite's tests — so a one-line text edit in one definition module
pays the full suite, and the dispatch discipline that runs many small packages pays it per
package. The correspondence the target promises (changed files → the tests that exercise the
functions they touch and their outputs) stops at the surface boundary. The concrete case: a
definition-module edit selects the dashboard's 25-second board-panel test, which cannot observe
a definition's text — selection is by directory prefix, and both files share it. The repair:
within-surface selection — map the changed module to the test files that exercise it; the test
tree's layout already names the seams (`tests/render/`, `tests/install/`, `tests/dicing/`,
`tests/profiler/`, the dashboard's board panel against `devpro/kanban/`), and the surface whole
remains the fallback where no finer mapping exists. Iteration speed is the design constraint:
selection granularity is iteration speed, and one directory is no granularity.

### A resumed dispatch's store ends in its earlier close

A follow-up to an idle child continues the same session id, and the opencode capture writes no
record of the reopened run: the child's store ends in the `experimental.idle` that closed the
earlier run, and `running_dispatches` (`devpro/profiler/read.py`) reads a dispatch whose store's
tail is a closing idle as closed. Observed 2026-11-27: a devpro-architect follow-up dispatched
from the main session — the dispatch-start record with the child's id present in the main store —
never appeared in the board's agents column, because the child's store had gone silent at its
first run's close. The fix is the killed-child rule's dual: a resumed run writes an opening record
to the child's store (or opens a store of its own), so the running set tracks it. The activity-dots
ticket reads the same running set, so this blocks its whole-document case as well.

The flip side, same root cause, observed 2026-11-27: when the child's store *does* hold records —
a follow-up to a live child — the main store's second `Agent` record opens a second `Dispatch`
with the same id, and `running_dispatches` returns both, so the board draws **two cards for one
live agent** (measured: `duplicated ids: {ses_…: 2}` while one agent ran). The repair is one
mechanism for both faces: the capture models a *run*, not a session — a resumed run opens the
dispatch it resumes (or the reader collapses a history holding one id twice to its last opening,
keeping one running dispatch and its rank in the palette).

### The install sources move under devpro/install/

`devpro/install.py`, `devpro/install_base.py` and `devpro/install_target.py` are the only command
sources sitting loose at the package root, and their tests already name the verb's home:
`tests/install/`. Move the three under `devpro/install/` as a package — renaming nothing — and
re-point every importer (the reference search runs at execution). CONVENTIONS' one-way module
split governs the import layer the subsystem map's install entry states: `install_base` imports
no other install module, `preflight` imports `install_base`, `agents_file` imports `install_base`
and its dependents, `install` imports all of them. TEST_SURFACE_MAP needs no new row — the
`devpro/` fallback covers the subtree.
