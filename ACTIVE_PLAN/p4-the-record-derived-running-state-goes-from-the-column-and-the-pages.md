# P4 The record-derived running state goes from the column and the pages

Lifetime: shipped. Rating: expert.

Precondition: P1's report quotes the pass of `tests/dashboard/test_board_snapshot.py`'s
claude-payload case from its done-line run, with its log `.devpro-temp/P1-test-kanban.log`. That
run is the snapshot path doing the column's job while the record derivation is still in the tree.
The session dispatching P4 checks the quote, or reads the log, before it dispatches.

Implements, from the design:

- [the ARCHITECTURE agents-column entry](../ACTIVE_DESIGN/architecture-delta/the-agents-column.md),
  one pair;
- [the page template and its presentation](../ACTIVE_DESIGN/architecture-delta/the-page-template-and-its-presentation.md),
  one pair;
- [shipped files](../ACTIVE_DESIGN/spec-delta/shipped-files.md), its second pair, the pages;
- the rest of the [agents-column code entry](../ACTIVE_DESIGN/code-delta/the-agents-column.md).

It applies 3 pairs: deltas-applied reads `landed: 28`.

Scope:

- **`devpro/profiler/read.py`**:
  - Deleted: `running_dispatches` (:167-194), `_running` (:197-202), `_ended` (:379-418),
    `_stop_closes` (:421-442), `_reopened` (:445-462), `CLOSES` (:233), `ENDED` (:52),
    `DISCOVERED` (:58), `RESUME` (:47), `_plan_targets` (:357-376), `plan_target` (:155-164),
    `DispatchNote` and `dispatch_notes` (:465-486).
  - Deleted: `joined_session`'s `running` mark and its running-set build (:106-123).
  - Deleted: the `Dispatch` fields only the column read (`name`, `model`, `session`, `page`,
    `plan_target`).
  - `_history`, `_opened`, `_dispatched` and `_children` are cut to what `dispatch_hues` reads;
    `dispatch_hues`' output is unchanged.
  - `joined_session`'s opencode join (:95-125) takes the child's last call record as its end where
    no episode stands.
  - Kept: `child_episodes`, `dispatch_hues`, `DISPATCH_HUES`, `self_naming`, `WHOLE_DOCUMENTS`.
- **`devpro/profiler/pages/session.py`**:
  - Deleted: `RUNNING` (:418), the `running` reads in `format_line` (:493, :499), the page data's
    `running` key (:643), and the docstrings naming the mark (:114-117, :134, :146-150).
  - `with_stop` (:108-128) takes the known end for a dispatch with no stop: the last record whose
    `agent_id` is the child's.
  - `started_call` and the `SubagentStart` row stay.
- **`devpro/profiler/view.html`**: every `c.running` branch (:71, :157, :353, :388, :433).
- **`devpro/profiler/capture.py`**:
  - Deleted: `background_agents` (:514-520).
  - Deleted: the `plan_target` import (:20).
  - `header_target` (:330-342) returns the matched target as it stands. `DISPATCH_HEADER`'s
    `(\S+)` (:321) already admits only a non-empty token with no whitespace, which is everything
    `read.plan_target` checked of a string, so the check lives in the pattern. `header_target` stays
    the one header read P2's note write and gate call.
- **Tests**:
  - in `tests/profiler/test_stamp.py`, `test_the_resume_event_name_is_one_text_both_sides_carry`
    (:33) and its module-level `RESUME` import (:14) are deleted;
  - in `tests/profiler/test_dispatch_note.py`,
    `test_the_whole_document_targets_are_one_text_profiler_ts_and_read_carry`'s docstring (:16-19)
    says `read.py`'s `WHOLE_DOCUMENTS` "decides which ones the board reads from the record". After
    this package, the board reads no record, and the list's readers are `capture.py`'s note write
    and the gate. The docstring's defect is restated to those readers; the assertion is unchanged;
  - in `tests/profiler/test_stores.py`, these are deleted: `test_a_claude_dispatch_ends_at_its_stop`,
    `test_two_claude_dispatches_close_in_opening_order`, `test_a_resumed_claude_dispatch_runs_again`,
    `test_a_dead_claude_run_closes_at_its_sessions_stop`,
    `test_a_claude_dispatch_opens_as_its_child_starts`,
    `test_a_start_whose_lookup_missed_leaves_the_launchs_target`,
    `test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle`,
    `test_a_child_acknowledged_twice_opens_one_dispatch`,
    `test_a_discovery_event_closes_a_dispatch_the_records_close_nothing`,
    `test_the_earliest_close_is_the_one_the_read_takes`,
    `test_an_opencode_dispatch_ends_at_the_captures_ended_record` and
    `test_a_resumed_child_reopens_its_dispatch`;
  - in `tests/profiler/test_tree.py`, these are deleted:
    `test_a_dispatch_whose_child_never_ended_is_running`,
    `test_a_claude_background_launch_still_running_renders_running`,
    `test_a_stopped_claude_background_launch_ends_its_running_state`,
    `test_an_opencode_dispatch_no_close_reaches_is_running`,
    `test_the_page_marks_a_claude_launch_by_the_running_set`,
    `test_a_started_child_with_no_agent_record_is_a_running_call_row`,
    `test_the_join_reads_the_childs_idles_where_a_discovery_close_stands` and
    `test_the_join_reads_the_childs_idles_where_an_ended_close_stands`;
  - in the same file, the `running` element goes from
    `test_a_dispatch_row_reads_the_childs_own_end_and_run`'s assertion;
  - in `tests/profiler/test_record_fixtures.py`,
    `test_the_close_set_tests_each_close_against_its_dispatch_s_resumes` is deleted, and the
    running-set assertions go from `test_the_reader_reads_the_fields_the_capture_writes`;
  - in `tests/profiler/test_capture.py`,
    `test_a_stop_records_the_subagents_its_background_tasks_name` is deleted;
  - the `running` key in `tests/profiler/conftest.py` (:60) goes;
  - the readers' notes on the close-set in `tests/fixtures/__init__.py` (:12) go.
- **The leaves the pairs name.**

Facts:

- Reference searches, run at `95aaf93c`:
  - `git grep -n -w -E 'running_dispatches|_running|_ended|joined_session|dispatch_notes|DispatchNote|background_agents|_reopened|RESUME'`
    lists the sites above. It also hits `devpro/__init__.py:68-69` (`_running`, the Python-version
    message), which is not about this concern and stays. `RESUME`'s hits include
    `tests/profiler/test_stamp.py:14`, a module-level import, so that case goes in this package
    for its collection not to fail.
  - `git grep -n -w 'plan_target' -- 'devpro/*.py'`, function uses only (the `"plan_target"`
    string key excluded): `devpro/profiler/capture.py:20, 342`, `devpro/profiler/read.py:152, 155,
    353, 485`, and a docstring at `devpro/kanban/server.py:272`, which P1 rewrites. After this
    package, the function has no caller.
  - `git grep -n 'joined_session'`: `devpro/dashboard/server.py:55, 188`,
    `devpro/profiler/pages/session.py:31, 761, 772, 775`. Its signature stays.
  - `git grep -n 'dispatch_hues'`: `devpro/dashboard/server.py`, `devpro/profiler/pages/session.py`,
    `devpro/profiler/read.py`, `tests/profiler/test_page_data.py`. These stay.
- Kept, as not about running state: `child_episodes` (the opencode page join), `dispatch_hues` (the
  page hues), `self_naming`, and `started_call` (the page row of a call that never returned), as
  the code entry states.

Tests pinning changed behavior: the cases listed above. Tests added, in
`tests/profiler/test_tree.py`, each failing before the change on the same defect: an unstopped
dispatch's row keeps the launch cost as its duration.

- **claude**: a background launch with no `SubagentStop` and a later call by the child; its row
  ends at that call.
- **opencode**: an acknowledgment whose child's store holds a call and no idle; its row ends at
  that call.

Done-line:

- `just test profiler` (about 9s) and `just test kanban` (about 8s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 28`, under 1s);
- `just check-links` (under 1s).

