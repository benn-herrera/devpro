# Wiring

`harnesses/claude.py`'s `_registration_hooks` carries the profiler's eleven hook entries
beside the guardrail's and the reminder's, each running a subcommand of
`"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler` (`install_base.WRAPPER`). Eight run
`capture claude`, `matcher "*"`, `async: true` and `timeout: 5`: `PostToolUse`,
`PostToolUseFailure`, `PreCompact`, `PostCompact`, `SessionStart`, `Stop`, `SubagentStart` and
`SubagentStop`. Two run `report claude --pid "$PPID"`, the claude bridge
([the agents column](the-agents-column.md#the-agents-column)),
`matcher "*"`, `async: true` and `timeout: 5`, on `Stop` and `SubagentStop`: `$PPID` is expanded by
the process claude spawns for the hook command, whose parent is the claude process, and reaches the
bridge through the wrapper as an argument. The eleventh runs `gate claude`, the dispatch gate
([the dispatch gate](the-dispatch-gate.md#the-dispatch-gate)),
a `PreToolUse` matcher group of its own beside the guardrail's, `matcher "Agent"`, synchronous —
no `async` — so every `Agent` call, at every depth, waits on it, and `timeout: 30`, well above the
gate's run time: the hook reference states that a timed-out `PreToolUse` command hook does not
block the tool call, and a gate past its timeout is the one call it leaves unjudged. The wiring is data in the harness module, not a new mechanism, and no
entry is gated on the install-time probe. A capture appends one line to the project's
`.devpro-temp/.profiler-claude/<session-id>.jsonl` — one of the per-harness stores under
`.devpro-temp/`, the project's scratch directory, which a project install of a nested plugin prepares
and gitignores (a mage or user-level install prepares neither; The scratch directory, Renders and
copies). A capture hook runs on every tool call of every session and every dispatched agent, so its
cost is paid at the harness's busiest rate and must not grow with the session. A capture hook only appends: claude's and opencode's alike write each record as one `write()` on the
store opened for append and read nothing of its content — no head, no tail, no repair — save the stat
the opencode capture runs before the append, which reads the store's size alone
([the opencode capture](the-opencode-capture.md#the-opencode-capture)), and none opens a transcript.
The readers only read: they parse a store line by line and skip a line that does not parse, so a
write a killed process left torn costs that line, and a record appended onto it, and nothing more.
No hook mends a store. No reader opens a transcript either: `tree` and the profiler's
pages render from the stores' records alone, so no token count — a context's spend, a dispatched
child's, or a call's `context_tokens` — is recorded, computed or shown. A claude session's model is
the `model` its `SessionStart` payload names, kept on that event record where Claude Code sends one —
the one claude hook payload that carries a model — so a claude call record names no model. Two limits
are accepted: a dispatched claude agent, which gets no `SessionStart` of its own, has no model
recorded, and a model switched to mid-session is not recorded, a switch firing no `SessionStart`. The
wrapper's `capture` and `report` subcommands
own the never-block contract: `cli.run` reads the hook payload bounded to `PAYLOAD_LIMIT` bytes,
points stdout at the null device for the run's duration so no child line reaches the hook's
stdout, and returns 0 on every path. The `gate` subcommand reads the payload under the same bound,
writes nothing to stdout, and returns 2 on a refusal or a failure of its own and 0 on a pass.
