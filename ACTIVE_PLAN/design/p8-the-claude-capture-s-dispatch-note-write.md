# P8 The claude capture's dispatch-note write

Lifetime: shipped. No entry left to apply — [the dispatch note
write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md) leaf landed with P3; this package
completes its claude paragraph.

Scope: `devpro/profiler/capture.py`, tests `tests/profiler/test_claude_dispatch_note.py`.

Facts it acts on:

- Precondition: P7's fixture and its observed shape; this package builds on that observation, never
  on the design's conditional account alone.
- At the launch `PostToolUse` of a background `Agent` call, the capture reads the brief's first
  non-blank line; a package target invokes `devpro edit-plan-ticket <package>
  --add-agent-id=<child's agentId>` once per record write, after the record is appended; a `design`
  or `plan` target is carried in the record's `plan_target` and no verb runs; a failure names its
  reason on stderr and raises nothing.
- A synchronous call's timing is the design leaf's own account, not this plan's assertion: a
  synchronous `Agent` call completes before its `PostToolUse` fires, so its note is written at the
  child's end and the dispatch's dot is post-hoc
  ([the dispatch note write](../../ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md), the
  harnesses' timing paragraph).

Tests: the write path's cases run against P7's fixture and fail on a capture that writes the note
before the record stands, that drops a verb failure silently, or that misses the header line's
blank-line tolerance.

Done-line: `just test profiler` passes (exit 0), with the write-path cases in
`tests/profiler/test_claude_dispatch_note.py` among the run.

