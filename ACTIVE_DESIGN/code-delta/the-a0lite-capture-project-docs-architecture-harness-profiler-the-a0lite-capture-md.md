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
   `test_a0lite_entry.py`'s tests 1, 2 and 4 of [a0lite entry](a0lite-entry.md). They run the verb through the
   installed wrapper, which is its delivered surface.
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
   (CONVENTIONS, Browser tests run on request). The package's review checks them by
   `just screenshot /profiler/` over a project holding an a0lite store: the a0lite session's row
   stands with its box checked.
5. `tests/install/test_install.py` and `tests/profiler/test_profiler.py`, which name
   `.profiler-claude`, are expected to stand unchanged.

