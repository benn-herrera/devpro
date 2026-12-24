# The a0lite capture

`devpro profiler dispatch a0lite start|end` is the a0lite capture: the a0lite plugin entry runs it
through the installation's wrapper at each dispatch's launch and end
([a0lite entry](../install/a0lite-entry.md#a0lite-entry)). It records a dispatch; the entry records the rest of an a0lite session through the claude capture
(*The session's other records*, below). Its subcommand line is parsed in `devpro/profiler/cli.py`, and its records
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
a dispatch, as it takes a claude `Agent` record. An a0lite dispatch id is its child's session id
([a0lite entry](../install/a0lite-entry.md#a0lite-entry), *The child's id*), so
`read.dispatch_child` takes an a0lite launch record's `child_agent_id` as a child session, as it
takes an opencode acknowledgment's: `read.dispatches` places the child under its dispatcher on the
index, and the launch row links the child's page. The join of a child's end into its dispatch row
(`read.joined_session`) stays opencode's alone: an a0lite dispatch row ends at the `SubagentStop`
its dispatching session's store holds (`pages/session.py`'s `with_stop`), and nothing read from the
child's store moves it. The
index's harness controls carry an `a0lite` box, and its dot wears `--harness-a0lite`, `#b4befe`,
a0lite's own `highlight` color (`core/ui.py`'s `COLORS`).

**The session's other records.** `devpro profiler capture a0lite` builds a payload's record as it
builds claude's (`capture.build_record`, `capture.build_event_record`) and appends it to the a0lite
store, the harness the record carries naming the store (`capture.session_file`). A `SessionStart`
record takes the operational-context stamp as claude's does
([the operational-context stamp](the-operational-context-stamp.md#the-operational-context-stamp)).
a0lite's command tool, `terminal`, is named and given as claude's `Bash` is, its `name` the
command's first line and its `args` the command, the two tools being `values.COMMAND_TOOLS`. A
payload carries no `tool_use_id`, `agent_id` or `agent_type`: every a0lite call stands in its
session's own context, a dispatched agent being a session of its own. A compaction's record carries
no `trigger`, since `/compact` and a0lite's own limit call one compaction function alike.
