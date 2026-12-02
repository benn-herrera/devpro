# [The agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

A fix: the code derives running state from the stores, where the leaf, as this design's
ARCHITECTURE delta leaves it, has the column read snapshots alone and the pages mark nothing
running. Every site of that derivation is deleted:

- `devpro/profiler/read.py`: `running_dispatches`, `_running`, `_ended`, `_stop_closes`,
  `_reopened`, `CLOSES`, `ENDED`, `DISCOVERED`, `RESUME`, `_plan_targets`, `plan_target`,
  `DispatchNote` and `dispatch_notes`; `joined_session`'s `running` mark and its build of the
  running set; and the `Dispatch` fields only the column reads (`name`, `model`, `session`, `page`,
  `plan_target`), `_history`, `_opened`, `_dispatched` and `_children` keeping what
  `dispatch_hues` ranks.
- `devpro/profiler/pages/session.py`: `RUNNING`, the `running` reads in `format_line`, the
  `running` key of the page data, and the docstrings naming the mark; `with_stop`'s no-stop path
  takes the known end the leaf states.
- `devpro/profiler/view.html`: every `c.running` branch.
- `devpro/profiler/capture.py`: `background_agents` on `Stop` records.
- `devpro/kanban/server.py`: the store-directory digest (`_store_digest`, `_snapshot`'s directory
  branch), `_read_stores`, the `running_dispatches` and `dispatch_notes` imports, and `_dots`' read
  of the `Dispatch` cell; `_card` gives way to the snapshot card.
- `devpro/kanban/board.py`: the store directories in `watched_files`, the `DispatchNote` import,
  and the cell join `PackageCard.dispatch_colors` names; the `dispatch_colors` key stays, filled
  from the snapshots' targets as the leaf states.
- Tests: `tests/dashboard/test_board_records.py` whole; in `tests/dashboard/test_board_panel.py`
  `test_a_change_to_the_stores_is_followed`,
  `test_the_board_reads_the_discovery_close_and_writes_none`,
  `test_an_opencode_card_names_the_model_the_childs_records_carry`,
  `test_a_claude_card_names_no_model_where_no_record_does`,
  `test_a_store_naming_itself_fills_no_card_of_the_agents_column` and
  `test_an_unreadable_store_keeps_the_last_good_board_and_is_named`, and the record setup of
  `test_a_running_dispatch_keeps_its_color_as_another_opens`,
  `test_closing_a_dispatch_leaves_the_later_hues_unchanged` and
  `test_more_running_dispatches_than_hues_share_a_color_rather_than_shift`, whose outcome SPEC
  keeps; in `tests/dashboard/test_board_payload.py` every case from
  `test_a_running_dispatch_colors_its_packages_dots` through
  `test_a_whole_document_dispatch_colors_no_card_s_dot`; in `tests/profiler/test_stores.py`
  `test_a_claude_dispatch_ends_at_its_stop`, `test_two_claude_dispatches_close_in_opening_order`,
  `test_a_resumed_claude_dispatch_runs_again`, `test_a_dead_claude_run_closes_at_its_sessions_stop`,
  `test_a_claude_dispatch_opens_as_its_child_starts`,
  `test_a_start_whose_lookup_missed_leaves_the_launchs_target`,
  `test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle`,
  `test_a_child_acknowledged_twice_opens_one_dispatch`,
  `test_a_discovery_event_closes_a_dispatch_the_records_close_nothing`,
  `test_the_earliest_close_is_the_one_the_read_takes`,
  `test_an_opencode_dispatch_ends_at_the_captures_ended_record` and
  `test_a_resumed_child_reopens_its_dispatch`; in `tests/profiler/test_tree.py`
  `test_a_dispatch_whose_child_never_ended_is_running`,
  `test_a_claude_background_launch_still_running_renders_running`,
  `test_a_stopped_claude_background_launch_ends_its_running_state`,
  `test_an_opencode_dispatch_no_close_reaches_is_running`,
  `test_the_page_marks_a_claude_launch_by_the_running_set`,
  `test_a_started_child_with_no_agent_record_is_a_running_call_row`,
  `test_the_join_reads_the_childs_idles_where_a_discovery_close_stands` and
  `test_the_join_reads_the_childs_idles_where_an_ended_close_stands`, and the `running` element of
  `test_a_dispatch_row_reads_the_childs_own_end_and_run`'s assertion; in
  `tests/profiler/test_record_fixtures.py`
  `test_the_close_set_tests_each_close_against_its_dispatch_s_resumes` and the running-set
  assertions of `test_the_reader_reads_the_fields_the_capture_writes`; in
  `tests/profiler/test_capture.py` `test_a_stop_records_the_subagents_its_background_tasks_name`;
  the `running` key in `tests/profiler/conftest.py`; and the `close-set` fixtures' `ended` and
  `discovered` lines with the readers' notes on them in `tests/fixtures/__init__.py`.

Kept, as no part of the running-state concern: `child_episodes` (the page join's end, model and
agent for an opencode child), `dispatch_hues` and `DISPATCH_HUES` (the pages' colors, and the
palette size the board's hues read), `self_naming`, and `started_call` with the `SubagentStart`
record's `child_agent_id` (the page row of a dispatch whose call never recorded its return).

