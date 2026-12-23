# The a0lite capture (PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md)

```
# The a0lite capture

`devpro profiler dispatch a0lite start|end` is the a0lite capture: the a0lite plugin entry runs it
through the installation's wrapper at each dispatch's launch and end
([a0lite entry](../install/a0lite-entry.md#a0lite-entry)). It records a dispatch and nothing else
of an a0lite session. Its subcommand line is parsed in `devpro/profiler/cli.py`, and its records
are built in `devpro/profiler/capture.py` beside the claude capture's:

- `start --session <id> --id <dispatch id> --agent <plugin>-<name> --target <target> [--background]`
- `end --session <id> --id <dispatch id> --agent <plugin>-<name>`

Each run appends one record to `.devpro-temp/.profiler-a0lite/<session>.jsonl` under the root
`values.project_dir` resolves from its working directory: one write on the store opened for append,
read nothing of, with the schema version, mask, clip and line bound the claude capture's records
take (`serialize`). `capture.session_file` names the store by the record's harness, so a record
lands in the store named for the harness it carries.

`start`'s record is the launch: `tool` `Agent`, `name` and `child_agent_type` the agent,
`child_agent_id` the dispatch id, `args` the header line, `ok` true, `background` true, and the
`branch`; it carries no `agent_id`, standing in the dispatching session's own context. The launch
record is written before the child runs, whatever the tool's `background`, so it always precedes
the child's end, and the readers take the end from the end record, as for a claude dispatch
launched in the background. `end`'s record is the end: `event` `SubagentStop`, its `agent_id` the
dispatch id and its `agent_type` the agent — the event at which the session page ends a background
dispatch (`pages/session.py`'s `subagent_stops`). Neither carries a model or a result.

`start` run with `--background`, its target none of `design`, `plan` and `no-doc-or-ticket`, writes
the dispatch note after the record through `capture.write_dispatch_note`
([the dispatch note write](the-dispatch-note-write.md#the-dispatch-note-write)); run without it, it
writes none.

The subcommand keeps the capture's never-block contract: stdout points at the null device for the
run, any failure — an option line it cannot parse, a harness other than `a0lite`, a store it cannot
write — is named on stderr and records nothing, and it exits 0 on every path.

The readers read the store: `values.TRACE_HARNESSES` names `a0lite`, so `tree`, the profiler index
and the pages read it beside the other two, and `read._dispatched` takes an a0lite launch record as
a dispatch, as it takes a claude `Agent` record. An a0lite dispatch id names no session, so no a0lite
session is another's child on the index: `read.dispatches` reads opencode records alone. The
index's harness controls carry an `a0lite` box, and its dot wears `--harness-a0lite`, `#b4befe`,
a0lite's own `highlight` color (`core/ui.py`'s `COLORS`).
```

