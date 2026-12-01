# T3 Shared expensive setup and joined tests

Lifetime: persistent. Rating: expert.

Implements the [Repo Layout](../ACTIVE_DESIGN.md#repo-layout-1) Code entry's second and third
changes.

Scope: this package's dispatch waits on T2's landing and quotes T2's report. The scope is the
files that report's `just test-durations` answer names, together with any further file the
package's reading finds rebuilding a setup that one of them builds, and their conftests. At the
plan's base the over-line files are T2's list. The repeated setups they show are install runs in
`tests/install/test_dry_run.py` (39 tests) and `tests/install/test_selection.py`, and the
contract-runner spawns in `tests/profiler/test_capture.py`. T1 and T2 change those, so the list
is taken after them, not now.

Facts:

- Tests that each rebuild one expensive setup take it from one fixture of the widest scope its
  state allows.
- A session- or module-scoped fixture that runs `devpro install` or the CLI points `HOME` at its
  own scratch first
  ([Scratch for tests and recipes](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/scratch-for-tests-and-recipes.md#scratch-for-tests-and-recipes)).
- Tests making the same or nearly the same call become one test with the joined checks, as long
  as no defect one of them catches goes uncaught.

Tests pinning it: those joined. Each join names its survivors. No test is added.

Done-line: `just test-durations` (about 120s at base; the before and after figures go in the
report); the three re-measuring `just test` runs and the limit left (T0; about 126s each at base);
`just lint` (2.3s).

