# Selection by the map, resumed runs recorded, the install sources grouped, verification by execution

The development loop's verification and records catch up with how the work actually runs. The
tests a change pays are the ones its paths select, from a surface map that is the one home of the
surface names. The activity capture records a resumed run's opening at the moment it happens, so
the board's agents column shows every dispatch actually running — a resumed child included — and
the reader of the stores stays a pure read: reads carry no side effects, and the state that
answers a read is written by the events that produce it. The install's command modules sit grouped
under `devpro/install/`, renaming nothing. The wheel is verified by execution — `check-wheel`'s
real-run probes — and the pytest that re-derived its file parity is retired: a check that
re-derives an answer proves the derivation, not the artifact, and no test plants files in the
regular source tree.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [The agents column](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)

**As it stands:**

```
A **running dispatch** is one the activity capture has recorded the start of and not the completion
of. Whether a dispatch runs is the capture's events' answer, read from the same records the
profiler view reads
```

**Becomes:**

```
A **running dispatch** is one the activity capture has recorded the start of and not the completion
of, start and completion being a run's: a dispatch runs while its latest recorded run has started
and not completed, and a follow-up that resumes a dispatched child records the child's next run's
start — the reopen of the dispatch, not a second dispatch. Whether a dispatch runs is the capture's
events' answer, read from the same records the profiler view reads
```

The color rule stands as written: a dispatch's rank is its place in the order the capture opened
the dispatches, and a reopen opens a run of the dispatch, not a new dispatch.

## ARCHITECTURE delta

### [The opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)

**As it stands:**

```
The dispatch record is written at the call's return, the launch acknowledgment:
its `at` is the dispatch moment, and its `duration_ms` the window the acknowledgment's `execute.after`
observed — the cost of firing the dispatch.
```

**Becomes:**

```
The dispatch record is written at the call's return, the launch acknowledgment:
its `at` is the dispatch moment, and its `duration_ms` the window the acknowledgment's `execute.after`
observed — the cost of firing the dispatch. A follow-up to a dispatched child — the parent's next
`subagent` or `task` call resuming it — is recorded at its return as the same dispatch's reopen,
not a second dispatch: where the child's id already names records in the stores, the capture
writes an opening record of the child's next run into the store that id names, and no second
dispatch record stands beside the first.
```

**As it stands:**

```
One exception, the killed child's: a session whose last
record is an idle has ended, the background it listed never woke — the idle that stands last ends the
child whatever it listed, and no record follows to wake it.
```

**Becomes:**

```
One exception, the killed child's: a session whose last
record is an idle has ended, the background it listed never woke — the idle that stands last ends the
child whatever it listed, and no record follows to wake it; the follow-up that resumes the child
writes the one record that does, its opening record in the child's store opening the child's next
run, which ends at the next idle as any run does.
```

### [The agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)

**As it stands:**

```
Under opencode
the dispatch record — the
acknowledgment `execute.after` observed ([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)) — opens it, and the child's idle record with an empty
`background` closes it — as does, for the child that idled with work listed and never woke, its
store's last record being that idle.
```

**Becomes:**

```
Under opencode
the dispatch record — the
acknowledgment `execute.after` observed ([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)) — opens it, and the child's idle record with an empty
`background` closes it — as does, for the child that idled with work listed and never woke, its
store's last record being that idle. A resume record — a follow-up's opening of the child's next
run, written to the store the child's id names — reopens the dispatch it names.
```

**As it stands:**

```
A dispatch whose closing record
is absent is running; one with both is done.
```

**Becomes:**

```
A dispatch whose closing record
is absent is running; one with both is done, until a resume record opens its next run.
```

**As it stands:**

```
The panel derives the running set over the records the stores hold and orders it by the opening
record's `at`.
```

**Becomes:**

```
The panel derives the running set over the records the stores hold and orders it by the opening
record's `at` — the dispatch's first opening, a resume reopening the dispatch without re-ranking
it.
```

### [Repo Layout](PROJECT_DOCS/ARCHITECTURE/repo-layout.md#repo-layout)

**As it stands:**

```
(KB_TOOLS_DIR, devpro/install_base.py)
```

**Becomes:**

```
(KB_TOOLS_DIR, devpro/install/install_base.py)
```

**As it stands:**

```
its stores and the install migration devpro/install.py calls
```

**Becomes:**

```
its stores and the install migration devpro/install/install.py calls
```

**As it stands:**

```
(the `SHIPPED_PACKAGES` row, devpro/install.py)
```

**Becomes:**

```
(the `SHIPPED_PACKAGES` row, devpro/install/install.py)
```

**As it stands:**

```
(DEVELOPMENT_SCRIPTS_PACKAGE, devpro/install.py)
```

**Becomes:**

```
(DEVELOPMENT_SCRIPTS_PACKAGE, devpro/install/install.py)
```

**As it stands:**

```
(HARNESS_RESOURCES_SOURCE, devpro/install.py)
```

**Becomes:**

```
(HARNESS_RESOURCES_SOURCE, devpro/install/install.py)
```

### [Install entry](PROJECT_DOCS/ARCHITECTURE/install/install-entry.md#install-entry)

**As it stands:**

```
`devpro/install_target.py` resolves the target, writing nothing: `resolve_install_target`
```

**Becomes:**

```
`devpro/install/install_target.py` resolves the target, writing nothing: `resolve_install_target`
```

### [Plugins](PROJECT_DOCS/ARCHITECTURE/install/plugins.md#plugins)

**As it stands:**

```
Each package is a row of `SHIPPED_PACKAGES`
(`devpro/install.py`), a `ShippedPackage` of source, destination, owner (or none) and `snippets` (a
```

**Becomes:**

```
Each package is a row of `SHIPPED_PACKAGES`
(`devpro/install/install.py`), a `ShippedPackage` of source, destination, owner (or none) and `snippets` (a
```

## Code delta

### [Packaging](PROJECT_DOCS/ARCHITECTURE/packaging.md#packaging)

Two code changes, and the leaf stays true through both.

The wheel's file-parity pytest is retired: `tests/install/test_checkout.py`'s
`test_the_wheel_checks_tree_side_and_a_checkout_install_agree_on_a_stray_under_the_package`, with
its `_tree_side` and `_ignored` helpers, is deleted — `_plant_file` stays, its remaining uses
planting into fixture roots. The Package-data bullet's equality stays held, by `check-wheel.sh`
alone: its wheel-versus-tree comparison runs against the real built wheel on every wheel build,
and its verification of the wheel is execution — the wheel installed into a throwaway venv walled
off from the checkout, imported, `--help` run, a real `install --components=kbase` staged into
scratch projects, installed-vs-unpacked diffed. The deleted test duplicated that equality as a
re-derivation (its own `.py` filter over git's own view) and planted its probe files in the
regular source tree, where parallel workers' walks read them mid-flight; no test plants files in
the regular source tree.

`devtools/scripts/test-changed.sh`'s `all_surfaces` array — the surface names' third hand-kept
copy — derives from the `TEST_SURFACE_MAP` the recipe already hands the script: the surface names
the map's rows name, deduplicated, in the rows' order. The map is the one home of the surface
names, and the Check bullet's statement of what `just test-changed` selects stays true.

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md#subsystem-map)

The install's command modules move from the package root into `devpro/install/` as a package —
`install.py`, `install_base.py` and `install_target.py`, renamed nothing, their imports of one
another relative — so the Install machinery bullet's imports-layer statement stays true and every
module name in it keeps its file name. The re-pointing reaches the importers the reference search
names, `git grep -l -E 'install_base|install_target'`: eight package sources, eleven test files
including the structural rule's `tests/_structure.py`, the three ARCHITECTURE leaves the
ARCHITECTURE delta re-points, and `devpro/harnesses/resources/opencode/profiler.ts`, a shipped
resource whose reference is read and judged rather than mechanically re-pointed.
`TEST_SURFACE_MAP` needs no new row: the `devpro/` fallback row covers the subtree.
