# [Serving](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md)

**As it stands:**

```
`--port` pins one, 0 (its default) asking the system for a free one — and prints the served URL on
stdout for cmd-clicking.
```

**Becomes:**

```
`--port` pins one, 0 (its default) asking for the port the takeover below names where it is free,
else the system's free one — and prints the served URL on stdout for cmd-clicking. **The
takeover.** Before it binds, the verb reads `.devpro-temp/.dashboard.url` under the project root;
where it names a loopback URL, the verb posts `/api/stop` there with a one-second timeout, ignoring the
outcome, copies nothing from that server and ends no process. Once listening it writes its own URL
to the file, creating `.devpro-temp/` where it is absent: the file is the bridges' one source for
the dashboard's address
([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
On exit it removes the file where the file still names its own URL. An earlier server that ignored
the stop receives no further snapshot, the bridges following the file.
```

**As it stands:**

```
The panel serves the project's kanban board at
`/board/` and, at the board's own root paths, its payload, its moves and its stop (SPEC.md, Dicing
and Checks, Kanban):
```

**Becomes:**

```
The panel serves the project's kanban board at
`/board/` and, at the board's own root paths, its payload, its moves, its stop and, at
`/api/snapshot`, the bridges' snapshots of the sessions' running sets (SPEC.md, Dicing and Checks,
Kanban; [the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)):
```

