# The agents column

The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), read from the snapshots the harness
bridges report — a bridge is a hook-run command, one per harness, that posts one session's running
set (*The claude bridge*, below) — and from nothing else: the panel reads no store, runs no
subprocess and watches no clock.

**The snapshot.** A bridge reports one session's running set as one JSON object, posted to the
board panel's `POST /api/snapshot` at the dashboard's address, of the shape
`{"project", "source": {"harness", "session", "pid"}, "taken_at", "agents": [{"id", "name", "model", "parent", "target"}]}`:
`project` the project root the bridge resolved; `source` the reporting session — its harness, its
id, and the pid of the harness process it runs in; `taken_at` the ISO 8601 moment the bridge read
the harness's account; `agents` the running dispatches, each with its id, its agent's name without
the plugin's namespace and, where the harness's account names them, its model, its parent and its
target. A field the account does not name is absent. The shape is harness-neutral: the panel reads
no field any one harness alone defines.

**The panel's hold.** The panel checks each body at the boundary: one not of the snapshot's shape
is answered `400` naming the field, and one whose `project`, resolved to its real path, is not the
panel's root resolved the same way is answered `409`; a refused body changes nothing held. An
accepted snapshot replaces the one held for its `source` harness and session, unless the one held
carries the later `taken_at`, when the arrival is dropped; an empty `agents` list holds the session
as running none. Snapshots are held in memory alone, and nothing is persisted. At each pass of the
panel's poll thread, the loop that watches the board's files, the panel drops every held snapshot whose `source.pid` names no live process — `os.kill(pid, 0)`
raising `ProcessLookupError`. A change to what is held moves the payload's version, and the long
poll wakes the open pages.

**The column.** `agents` is the held snapshots' agents, keyed by harness and id, in the order each
first appeared. An agent's hue is assigned at its first appearance — the lowest palette hue, 1 to
`read.DISPATCH_HUES`, that no held agent wears, else one plus the number of agents that appeared
before it since the dashboard started, modulo the palette's size — and kept while the agent stays
in a held snapshot; it is forgotten when the agent leaves, and a restarted dashboard assigns
afresh. Each card carries the agent's id, name, model where reported, the reporting session, its
hue and its target; the board links the card to `/page/<session>`, the session URI-encoded. A package card in the plan
columns carries in `dispatch_colors` the hue and name of each agent whose target is the package's
ID, and the Design and Drafted column headers a dot for each agent whose target is `design` or
`plan`; no dot reads the row's `Dispatch` cell.

**The claude bridge.** `profiler report claude` (`devpro/profiler/report.py`), the hook entry on
`Stop` and `SubagentStop` ([wiring](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)),
reads the payload bounded to `PAYLOAD_LIMIT` bytes and reports only where the payload carries a
`background_tasks` list: the entries whose `type` is `subagent`, less, on `SubagentStop`, the entry
whose `id` is the payload's own `agent_id`. Each entry is an agent: its `id`; its `agent_type`, the
plugin's namespace dropped, as `name`; and as `target` the text the `description`'s opening
bracket holds — `[P2] fix the parser` reports `P2` — passed on unjudged, a description with no
opening bracket reporting none. Claude's account names no model and no parent, so a claude agent
carries neither. `source.session` is the payload's `session_id`. `source.pid` is the claude
process's pid, which the process claude spawns for the hook sees as its parent: the hook entry's
command passes that process's `$PPID` down to the bridge as an argument
([wiring](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)), through the wrapper, and
the bridge takes the pid from that argument alone, never from its own parent, and reports nothing
where the argument is not a pid. `project` is the project root the payload's `cwd` resolves to, as the capture
resolves it. At each report the bridge reads the dashboard's URL from `.devpro-temp/.dashboard.url`
under that root, refuses one that is not the loopback form the dashboard prints, and posts once
with a one-second timeout; a missing file, a refused address and an unanswered or refused post are
dropped and named on stderr, never retried or queued. It reads no transcript, registry file or
socket, writes nothing, puts nothing on stdout and exits 0 on every path. The address file's name
and its URL form have one home, which the dashboard's server and the bridge both import and which
loads neither the server nor the board.

**The pages.** The profiler's pages read none of this: a page marks no dispatch running and reads
no snapshot. Its dispatch hues are `read.dispatch_hues`'
([the page template and its presentation](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md#the-page-template-and-its-presentation)).
A dispatch whose records hold no end of its run — no `SubagentStop` naming the child under
claude, no idle of the child's ending an episode under opencode — ends on its page at the child's
last recorded tool call: under claude the last record whose `agent_id` is the child's, under
opencode the last call record in the child's store; where the child recorded none, the launch
record stands as the capture wrote it. A claude dispatch whose child started and whose `Agent` call
never recorded its return shows on the page as a call row read from its `SubagentStart` record.

The board's mode is the status table's: planning while no row of the active plan's status table is
`in progress` or `landed`, execution otherwise — the status table read from the plan's status
document where one exists, the plan itself where not; a project with no active plan is in planning
mode.
