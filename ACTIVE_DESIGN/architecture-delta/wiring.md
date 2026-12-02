# [Wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md)

**As it stands:**

```
`harnesses/claude.py`'s `_registration_hooks` carries the profiler's nine hook entries
beside the guardrail's and the reminder's, each running
`"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler capture claude` (`install_base.WRAPPER`) with
`timeout: 5`. Eight are `matcher "*"` and `async: true`: `PostToolUse`, `PostToolUseFailure`,
`PreCompact`, `PostCompact`, `SessionStart`, `Stop`, `SubagentStart` and `SubagentStop`. The ninth
is a `PreToolUse` matcher group of its own beside the guardrail's, `matcher "Agent"` and
synchronous — no `async` — so the record it writes stands before the child's `SubagentStart` fires
([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)). Every `Agent` call waits on it: its
cost is one capture's run, cut off at the timeout, and neither its failure nor its timeout blocks or
fails the call — the subcommand exits 0 on every path, and the hook reference states that a
timed-out `PreToolUse` command hook does not block the tool call.
```

**Becomes:**

```
`harnesses/claude.py`'s `_registration_hooks` carries the profiler's eleven hook entries
beside the guardrail's and the reminder's, each running a subcommand of
`"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler` (`install_base.WRAPPER`). Eight run
`capture claude`, `matcher "*"`, `async: true` and `timeout: 5`: `PostToolUse`,
`PostToolUseFailure`, `PreCompact`, `PostCompact`, `SessionStart`, `Stop`, `SubagentStart` and
`SubagentStop`. Two run `report claude --pid "$PPID"`, the claude bridge
([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)),
`matcher "*"`, `async: true` and `timeout: 5`, on `Stop` and `SubagentStop`: `$PPID` is expanded by
the process claude spawns for the hook command, whose parent is the claude process, and reaches the
bridge through the wrapper as an argument. The eleventh runs `gate claude`, the dispatch gate
([the dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write)),
a `PreToolUse` matcher group of its own beside the guardrail's, `matcher "Agent"`, synchronous —
no `async` — so every `Agent` call, at every depth, waits on it, and `timeout: 30`, well above the
gate's run time: the hook reference states that a timed-out `PreToolUse` command hook does not
block the tool call, and a gate past its timeout is the one call it leaves unjudged.
```

**As it stands:**

```
The
wrapper's `capture` subcommand
owns the never-block contract: `cli.run` reads the hook payload bounded to `PAYLOAD_LIMIT` bytes,
points stdout at the null device for the capture's duration so no child line reaches the hook's
stdout, and returns 0 on every path.
```

**Becomes:**

```
The
wrapper's `capture` and `report` subcommands
own the never-block contract: `cli.run` reads the hook payload bounded to `PAYLOAD_LIMIT` bytes,
points stdout at the null device for the run's duration so no child line reaches the hook's
stdout, and returns 0 on every path. The `gate` subcommand reads the payload under the same bound,
writes nothing to stdout, and returns 2 on a refusal or a failure of its own and 0 on a pass.
```

