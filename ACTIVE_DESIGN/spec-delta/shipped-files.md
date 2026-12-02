# [Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```
Nine hook entries, one per
event (`PreToolUse` for the `Agent` tool alone, `PostToolUse`, `PostToolUseFailure`, `PreCompact`,
`PostCompact`, `SessionStart`, `Stop`, `SubagentStart`, `SubagentStop`), are written into
`hooks/hooks.json` on every claude project install; each runs the
install directory's `tools/devpro.sh profiler capture claude`, appends one line to the project's
`.devpro-temp/.profiler-claude/<session-id>.jsonl`, and a capture that fails exits 0 with nothing on
the hook's stdout, the failure named on stderr.
```

**Becomes:**

```
Eleven hook entries are written into `hooks/hooks.json` on every claude project install. Eight,
one per event (`PostToolUse`, `PostToolUseFailure`, `PreCompact`, `PostCompact`, `SessionStart`,
`Stop`, `SubagentStart`, `SubagentStop`), each run the install directory's
`tools/devpro.sh profiler capture claude`, append one line to the project's
`.devpro-temp/.profiler-claude/<session-id>.jsonl`, and a capture that fails exits 0 with nothing on
the hook's stdout, the failure named on stderr. One, on `PreToolUse` for the `Agent` tool alone,
runs the dispatch gate ([Plan Status Form](../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)),
which refuses through the hook a dispatch out of form and any call its own failure leaves
unjudged, and lets every other call through. Two, on
`Stop` and `SubagentStop`, report the session's running work to the project's dashboard
([the agents column](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column))
and exit 0 on every path, with nothing on the hook's stdout.
```

**As it stands:**

```
The color a dispatched page's own context wears is stated
by the accent's rule, below.
```

**Becomes:**

```
The color a dispatched page's own context wears is stated
by the accent's rule, below. The pages are a post-hoc view of the records: no page marks a dispatch
running, and a dispatch whose records hold no end of its run ends, on its page, at its last
recorded tool call.
```

