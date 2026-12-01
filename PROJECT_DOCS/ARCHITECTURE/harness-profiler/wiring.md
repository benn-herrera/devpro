# Wiring

`harnesses/claude.py`'s `_registration_hooks` carries the profiler's nine hook entries
beside the guardrail's and the reminder's, each running
`"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler capture claude` (`install_base.WRAPPER`) with
`timeout: 5`. Eight are `matcher "*"` and `async: true`: `PostToolUse`, `PostToolUseFailure`,
`PreCompact`, `PostCompact`, `SessionStart`, `Stop`, `SubagentStart` and `SubagentStop`. The ninth
is a `PreToolUse` matcher group of its own beside the guardrail's, `matcher "Agent"` and
synchronous — no `async` — so the record it writes stands before the child's `SubagentStart` fires
([the agents column](the-agents-column.md#the-agents-column)). Every `Agent` call waits on it: its
cost is one capture's run, cut off at the timeout, and neither its failure nor its timeout blocks or
fails the call — the subcommand exits 0 on every path, and the hook reference states that a
timed-out `PreToolUse` command hook does not block the tool call. The wiring is data in the harness module, not a new mechanism, and no
entry is gated on the install-time probe. A capture appends one line to the project's
`.devpro-temp/.profiler-claude/<session-id>.jsonl` — one of the per-harness stores under
`.devpro-temp/`, the project's scratch directory, which a project install of a nested plugin prepares
and gitignores (a mage or user-level install prepares neither; The scratch directory, Renders and
copies). The
wrapper's `capture` subcommand
owns the never-block contract: `cli.run` reads the hook payload bounded to `PAYLOAD_LIMIT` bytes,
points stdout at the null device for the capture's duration so no child line reaches the hook's
stdout, and returns 0 on every path.
