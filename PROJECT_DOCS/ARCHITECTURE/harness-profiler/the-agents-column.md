# The agents column

The board panel's `GET /api/board` payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), read from the agent states the harness
bridges report — a bridge is one per harness, the hook-run command the claude bridge is, the
in-process hook module the opencode bridge is and the plugin entry's own reports the a0lite bridge
is, each posting one session's running set (*The claude bridge*, below, *The opencode bridge* and
*The a0lite bridge*) — and from nothing else: the panel reads no store, runs
no subprocess and watches no clock.
`agents` is the held cards in hue order, one per agent (`kanban/server.py`'s `_agents` and its
`_card`), not the agent-state's `agents`; `/api/state`'s answer carries no board — its shape is
`{"state": ...}`.

**The agent state.** A bridge reports one session's running set as one JSON object, posted to the
board panel's `POST /api/agent-state` at the dashboard's address, of the shape
`{"project", "source": {"harness", "session", "pid"}, "taken_at", "agents": [{"id", "name", "model", "target"}]}`:
`project` the project root the bridge resolved; `source` the reporting session — its harness, its
id, and the pid of the harness process it runs in; `taken_at` the ISO 8601 moment the bridge read
the harness's account; `agents` the running dispatches, each with its id, its agent's name without
the plugin's namespace and, where the harness's account names them, its model and its
target. A field the account does not name is absent. The shape is harness-neutral: the panel reads
no field any one harness alone defines.

**The panel's hold.** The panel checks each body at the boundary: one not of the agent state's shape
is answered `400` naming the field, and one whose `project`, resolved to its real path, is not the
panel's root resolved the same way is answered `409`; a refused body changes nothing held. An
accepted agent state replaces the one held for its `source` harness and session, unless the one held
carries the later `taken_at`, when the arrival is dropped; an empty `agents` list holds the session
as running none. Agent states are held in memory alone, and nothing is persisted. At each pass of the
panel's poll thread, the loop that watches the board's files, the panel drops every held agent state whose `source.pid` names no live process — `os.kill(pid, 0)`
raising `ProcessLookupError`. A change to what is held moves the payload's version, and the long
poll wakes the open pages.

**The column.** `agents` is the held agent states' agents, keyed by harness and id, in the order each
first appeared. An agent's hue is assigned at its first appearance — the lowest palette hue, 1 to
`read.DISPATCH_HUES`, that no held agent wears, else one plus the number of agents that appeared
before it since the dashboard started, modulo the palette's size — and kept while the agent stays
in a held agent state; it is forgotten when the agent leaves, and a restarted dashboard assigns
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
opening bracket reporting none. Claude's account names no model, so a claude agent
carries none. `source.session` is the payload's `session_id`. `source.pid` is the claude
process's pid, which the process claude spawns for the hook sees as its parent: the hook entry's
command passes that process's `$PPID` down to the bridge as an argument
([wiring](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)), through the wrapper, and
the bridge takes the pid from that argument alone, never from its own parent, and reports nothing
where the argument is not a pid. `project` is the project root the payload's `cwd` resolves to, as the capture
resolves it. At each report the bridge reads the dashboard's URL from `.devpro-temp/.dashboard.url`
under that root, refuses one that is not the loopback form the dashboard prints, and posts once
with a one-second timeout; a missing file, a refused address and an unanswered or refused post are
dropped and named on stderr, never retried or queued. It reads no transcript, registry file or
socket, writes nothing, puts nothing on stdout and exits 0 on every path.
The address file's name (`ADDRESS_FILE`), the loopback form (`loopback(url)`) and the path the
bridges post to (`SNAPSHOT_PATH`) have one home in Python — `devpro/profiler/address.py`, which the
dashboard's server, the claude bridge and the a0lite bridge import and which loads neither the
server nor the board. Its `post_agent_state(root, body)` is the Python bridges' one read of the
address file, refusal of a URL not of the loopback form, and post: the claude and a0lite bridges
both call it, and it raises an `OSError` naming the reason, `FileNotFoundError` where the address
file does not stand. The opencode bridge states the same three beside its own, each naming the other.

**The opencode bridge.** `bridge.ts` beside the opencode capture's `profiler.ts` in the plugin —
`devpro/harnesses/resources/opencode/bridge.ts`, copied wherever the capture is copied, running
where it runs and at no other level — reports from the hooks the capture already registers: it adds
no hook registration of its own. The capture's `execute.after` hands it each dispatch's pairing whose child `childSessionOf` read —
the reporting session, the child's id, and the target the brief's
header line names, the one read the note write already makes — and the capture's
`experimental.idle` hook calls its report beside its own reconciliation. The bridge holds the
pairings and the reports it makes in process only, reading nothing of any store or transcript: the
capture-only-appends contract binds it as it binds the capture's hooks
([wiring](wiring.md#wiring)). A held pairing is dropped when its reporting session's next idle omits
the child, not when the child idles under its own id.

At each idle the capture reports for it, the bridge posts one agent state of that session's running
set, stamped `taken_at` the moment the report is made. Its `agents` are the idle's
`background` entries of `kind` `subagent`, each the child the entry names: its `id` the entry's
`childSessionID`; its `name` the entry's `agent` — the host's field is `agent: Schema.String` —
the agent's bare name, the plugin's namespace dropped; its `target` the pairing the bridge holds for that child under the reporting
session, a follow-up's read leaving the held target where its own line names none. The account's
parent is the reporting session itself, and an entry whose `agent` names nothing reports no `name`.

The model: the bridge reads the capture's one
accumulation of `model.request` — the `models` map of `devpro/harnesses/resources/opencode/profiler.ts`, shared, not
duplicated, and no second registration of the hook added — taking the child's model where the map
names one and the model the bridge's own last report for that agent carried where the map no longer holds one, the
memory clearing when the agent leaves a reported set. Where the host offered no `model.request`
hook, that registration fails as the capture's does, the map stays empty and every agent reports no
model, which the agent-state shape allows. An idle whose `background` array is present but empty
posts `agents` empty, and the panel holds the session as running none; an idle that carries no
array posts nothing, changing nothing held. A parent whose child died keeps the child in the
reporting session's next idle's account and so in the column until then — the freshness the SPEC
leaf states.

`source`
is the idling session, its harness `opencode`; `source.pid` is `process.pid`, which inside a hook
is the opencode host's pid — the capture runs in the host's process — so the panel's dead-pid sweep
drops the whole session's agent state when opencode exits. `project` is the root the bridge resolves from `ctx.location.project.directory`, as the
panel resolves its own, under which the bridge reads the address file;
a host whose root the dashboard does not serve — a worktree's — has its agent state answered `409`,
and the bridge drops it as any refused report.

At each report the bridge reads the dashboard's URL from the address file under the project root it
resolved, refuses one that is not the loopback form the dashboard prints, and posts once with a
one-second timeout, fired without awaiting — the host's idle admission awaits the hook, and a
report held open must not hold the session's continuation. A missing file, a refused address and an
unanswered or refused post are named on stderr by the plugin's own log and dropped, never retried
or queued; the bridge raises nothing out of the hook, puts nothing on stdout, and reads no
transcript, registry file or socket. The address file's name (`ADDRESS_FILE`), the loopback form
(`loopback(url)`) and the path the bridges post to (`SNAPSHOT_PATH`) have one home in Python —
`devpro/profiler/address.py` — and
the TypeScript bridge states the same three as its own, each naming the other; no tracked test asserts the two sides' agreement; it holds by review.

**The a0lite bridge.** The a0lite plugin entry ([a0lite entry](../install/a0lite-entry.md#a0lite-entry))
reports from its own `dispatch` tool, and from one hook, on `extensions.chat.end`, which reports an
empty running set where a dispatch's end was still pending (*The end of a dispatch*, there). It holds the session's running set in
process: the dispatches the tool started whose child still runs, each with its `id`, the dispatch id
the tool generated; its `name`, the agent's bare name, the plugin's prefix dropped; its `model`, the
`<provider>/<model id>` the call named, absent where it named none; and its `target`, the one the
brief's header line names. After each launch and each end it posts that set as one agent state,
stamped `taken_at` as the body is built. `source` is the harness `a0lite`, the session's id as
`A0LITE_SESSION` holds it in a0lite's own process, set when the session starts serving, before its
first turn (`extensions/session.py`'s `serve`), and `os.getpid()`, a0lite's own process, so the panel's
dead-pid sweep drops the session's state when a0lite exits. `project` is the root
`values.project_dir` resolves from the working directory. It posts through
`address.post_agent_state` in a worker thread (`asyncio.to_thread`), so a0lite's event loop never
waits on the post; the hook, where no event loop runs, posts directly. Where the address file does not stand it posts nothing and names nothing: a
dashboard not running is the common case, and the session's screen is the user's. A refused address
and an unanswered or refused post are named through `core.ui.write(..., error=True)` and dropped,
never retried or queued. It reads no store or transcript.

**The pages.** The profiler's pages read none of this: a page marks no dispatch running and reads
no agent state. Its dispatch hues are `read.dispatch_hues`'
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
