# [Repo Layout](../../PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```
`opencode/index.ts` (the plugin entry), `opencode/guardrail.ts`, `opencode/profiler.ts` (the activity capture, Harness profiler) and `opencode/bridge.ts` (the opencode bridge, the agents column), and `claude/hooks/guardrail.pl` and `claude/hooks/state-table-reminder.sh`, and
```

**Becomes:**

```
`opencode/index.ts` (the plugin entry), `opencode/profiler.ts` (the activity capture, Harness profiler) and `opencode/bridge.ts` (the opencode bridge, the agents column), and `claude/hooks/state-table-reminder.sh`, and
```

