# [The dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

A fix: the claude capture writes records and notes that serve the record-derived column, where the
leaf, as this design's ARCHITECTURE delta leaves it, writes the note at the launch alone. Deleted from `devpro/profiler/capture.py`:
`build_dispatch_start_record`, `started_target`, `subagent_metadata`, the `PreToolUse` path in
`capture`, `_resumed_child`, the `resumes` and `plan_target` record fields, and the
`SubagentStart` record's `plan_target`; from `devpro/profiler/values.py` and
`devpro/profiler/hooks.py`, `DISPATCH_START_EVENT` and the capture entry it shapes. The note write
reads `tool_response.status`, `agentId` and `tool_input.prompt` at the `Agent` call's
`PostToolUse`. Tests deleted: in `tests/profiler/test_claude_dispatch_note.py`
`test_the_note_is_written_as_the_child_starts`,
`test_a_resume_s_header_line_targets_its_record_and_writes_its_note` and
`test_a_resumed_start_carries_no_target`; in `tests/profiler/test_capture.py`
`test_a_send_message_records_the_child_it_resumes`,
`test_an_agent_calls_pre_tool_use_records_its_target_and_opens_nothing`,
`test_a_subagent_start_opens_the_child_with_its_calls_target`,
`test_a_subagent_start_whose_lookup_misses_stands_without_a_target` and
`test_a_pre_tool_use_record_writes_no_note_and_raises_nothing`.

