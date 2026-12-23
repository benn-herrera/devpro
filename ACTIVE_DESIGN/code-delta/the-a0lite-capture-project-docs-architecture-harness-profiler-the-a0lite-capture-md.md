# The a0lite capture (PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md)

**CODE:** `devpro/profiler/cli.py` gains the `dispatch` subcommand, which parses its own options and
keeps the never-block contract as `capture` does; the verb's help line names it. `capture.py` gains
the two records' builders, `dispatch_launch_record` and `dispatch_end_record`, and the run that
appends one and, for a background `start`, writes the note through `write_dispatch_note`. `session_file` takes the record's harness and names
`.devpro-temp/.profiler-<harness>/`; the claude capture passes `claude`, so its store is unchanged.
`values.TRACE_HARNESSES` gains `a0lite`. `read._dispatched` takes a record whose `harness` is
`a0lite` and whose `tool` is `Agent` as a dispatch. `devpro/profiler/pages/index.py` adds `a0lite` to
the script's `HARNESSES`, a checked `harness-a0lite` box, and a `.harness.a0lite` dot rule naming
`--harness-a0lite`. `devpro/kanban/assets/board.css` declares `--harness-a0lite: #b4befe` beside the
other two harness marks.

**TEST:**
1. The store, the records, the note and the dashboard's read of the store are shown by
   `test_a0lite_entry.py`'s tests 1 and 2 of [a0lite entry](a0lite-entry.md), and by its test 4
   when `just test-slow` runs it. They run the verb through the installed wrapper, which is its
   delivered surface.
2. New, unit, in `tests/profiler/test_profiler.py`: `test_an_a0lite_launch_record_is_a_dispatch`.
   It shows ARCHITECTURE the a0lite capture (`read._dispatched` takes an a0lite launch record as a
   dispatch). It is a unit test because `read.dispatch_hues` is the interface the pages read a
   dispatch's hue from, and no integration oracle reaches a hue without parsing page markup.

   Setup: two in-memory sessions of the shape `read._history` reads, a dict holding `records`: one
   holding a record `capture.dispatch_launch_record` builds, the other a claude `Agent` record with
   a `child_agent_id`; nothing is faked. Oracle, the leaf's statement: both dispatch ids get a hue,
   ranked by `at`. It fails on `_dispatched` left as claude-and-opencode only, and on a launch
   builder writing another `tool` or no `child_agent_id`.
3. New, parametrized, beside `test_failed_capture_is_named_on_stderr` in the same file:
   `test_a_dispatch_run_it_cannot_make_records_nothing`, over `profiler dispatch a0lite start` with
   its options missing and `profiler dispatch opencode start` with them whole. It shows the leaf's
   never-block contract. It is a unit-tier test of the verb's interface, through `run_verb` in a
   scratch project, as the incumbent runs `capture`; it is a sibling rather than a case of the
   incumbent because the incumbent fakes `capture` to raise, and these cases fake nothing. The
   error each logs is declared to the `logged` fixture as the incumbent declares its own. Oracles:
   exit 0, stderr naming the failure, and no `.profiler-*` store in the project. It fails on
   argparse's own `SystemExit(2)` escaping, or a record written for another harness.
4. The index's `a0lite` box and dot are page script and style, which no tracked test reaches
   (CONVENTIONS, Slow tests run on request; Browser tests run on request until the plan's C1). The package's review checks them by
   `just screenshot /profiler/` over a project holding an a0lite store: the a0lite session's row
   stands with its box checked.
5. `tests/install/test_install.py` and `tests/profiler/test_profiler.py`, which name
   `.profiler-claude`, are expected to stand unchanged.
6. New, parametrized over the target `P9` (no such row) and `design`, beside test 3 in the same
   file: `test_a_background_start_for_no_package_row_writes_no_note`. It shows SPEC Plan Status
   Form (a target is not judged against the status table; a whole document takes no note) and the
   leaf's note, keyed on `--background` and skipped for `values.WHOLE_DOCUMENTS`. It is a unit-tier
   test of the verb's interface through `run_verb` in a scratch project, as test 3 is: an
   in-process call, with no a0lite process, of the argv the plugin entry runs.

   Setup: a scratch project, as test 3's, whose `ACTIVE_PLAN.md` is `STATUS_PLAN`, a constant new
   in `tests/conftest.py` that `test_a0lite_entry.py`'s fixture also writes: a `## Status` table in
   the shape `tests/dicing/test_edit_plan_ticket.py`'s `PLAN` takes, rows `P1` and `P2`, `Dispatch`
   cells empty. The run is `profiler dispatch a0lite start` with every option, `--session`, `--id`, `--agent`
   and `--target <target>`, plus `--background`, as P2's acceptance check runs it.
   For `P9`, the note's failure is declared to the `logged` fixture as test 3 declares its own.
   Oracles: exit 0; the store holds the launch record; `ACTIVE_PLAN.md` is unchanged; for `P9`,
   stderr names `P9`; for `design`, stderr is empty, and no error is logged, so a note write
   attempted for it fails the test at the `logged` fixture's teardown. It fails on a run that
   records nothing where the table lacks the target, a failed note that escapes as a non-zero exit
   or passes unnamed, and a note write attempted for a whole document.

