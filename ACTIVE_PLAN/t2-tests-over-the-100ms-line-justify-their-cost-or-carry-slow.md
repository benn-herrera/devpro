# T2 Tests over the 100ms line justify their cost or carry `slow`

Lifetime: persistent. Rating: expert.

Implements the [Repo Layout](../ACTIVE_DESIGN.md#repo-layout-1) Code entry's first change, using the
`just test-durations` recipe T0 adds. It lowers the limit as T0 states.

Scope:

- `devtools/scripts/test.sh:44`: the `slow` surface reads `slow) dirs=(devtools/tests) ;;`, and
  every other surface excludes the `slow` marker (:104-108). So a test under `tests/` marked
  `slow` would run nowhere. The line becomes `slow) dirs=(tests devtools/tests) ;;`, and the
  comments above `test` in the justfile and at the top of `test.sh` that call `slow` "the
  screenshot suite" name what it now holds.
- The tests over 100ms, by file. The answer below comes from `just test "" --durations=0`
  (2026-11-30, at the plan's base: `1940 passed, 1 skipped, 41 deselected in 119.61s`), with each
  test's setup, call and teardown summed. 174 tests are over the line, 91.7s together:
  - `tests/dashboard/test_board_panel.py`: 17 tests, 56.1s. Two of them take 25.5s and 25.0s:
    `test_an_unreadable_store_keeps_the_last_good_board_and_is_named` and
    `test_the_board_reads_the_discovery_close_and_writes_none`.
  - `tests/install/test_dry_run.py`: 39 tests, 12.0s.
  - `tests/profiler/test_capture.py`: 32 tests, 5.1s.
  - `tests/test_opencode_entry.py`: 15 tests, 2.7s.
  - `tests/install/test_global_agents.py`: 9 tests, 1.6s.
  - `tests/install/test_runner_file.py`: 5 tests, 1.5s.
  - `tests/install/test_selection.py`: 8 tests, 1.5s.
  - `tests/profiler/test_served.py`: 5 tests, 1.5s.
  - `tests/profiler/test_init.py`: 6 tests, 1.4s.
  - `tests/test_devpro_floor_check.py`: 4 tests, 1.3s.
  - `tests/profiler/test_tree.py`: 5 tests, 1.0s.
  - 1.0s or less each: `tests/install/test_scratch.py` (5), `tests/test_install_target.py` (6),
    `tests/dashboard/test_server.py` (2), `tests/install/test_staging.py` (3),
    `tests/profiler/test_fill.py`, `tests/render/test_prose.py` (3),
    `tests/dicing/test_ticketedit.py`, `tests/render/test_families.py`,
    `tests/render/test_structural_rules.py` (2), `tests/profiler/test_page_data.py`,
    `tests/install/test_kbase.py`, `tests/profiler/test_claude_dispatch_note.py`,
    `tests/render/test_package_invariants.py` and `tests/profiler/test_dispatch_note.py` (one test
    each where no count is given).

  This package's scope is those files. Start with the two 25s board-panel tests, which are half the
  over-line time.

Facts:

- Each test `just test-durations` names is fixed structurally where the fix is structural; a
  process spawned per case is the first suspect. Otherwise it is marked `slow`, or kept with its
  justification stated in the package's report.

Tests pinning it: every test touched keeps its defect. A test merged or retired is named with the
surviving test that pins its defect. No test is added.

Done-line: `just test-durations` (about 120s at base); `just test slow` (runs the newly marked
tests); the three re-measuring `just test` runs and the limit left (T0; about 126s each at base);
`just lint` (2.3s).

