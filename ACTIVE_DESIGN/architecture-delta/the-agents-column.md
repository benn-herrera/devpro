# [The agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**As it stands:**

```
The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), derived from the activity capture's
stores, `.devpro-temp/.profiler-claude/` and `.devpro-temp/.profiler-opencode/`, the directories
[the stores' rename](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md#the-stores-and-their-rename) fixed. The derivation reads records only; it runs no subprocess and watches no clock.
Each entry carries the dispatch's `plan_target`: the target its latest record carrying one names,
by the rule [the dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write)
states; the board derives the column header dots from the entries' targets.

A **dispatch** is identified by the id the capture records for the dispatched child: the child
session's id under opencode, the child agent's id — `child_agent_id` — under claude. Under opencode
the dispatch record — the
acknowledgment `execute.after` observed ([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)) — opens it. Under claude the child's `SubagentStart` event record opens it, and so does the `Agent` tool-call
record whose `child_agent_id` names the child; the collapse joins the two as one dispatch, ranked
at the earlier. The
`SubagentStart` record is the host's report that the child began, written before the dispatching
call returns, so a dispatch whose dispatcher waits on it opens as it starts, as one launched in the
background does. The capture copies the payload's `agent_id`, the child's id, into the record's
`child_agent_id`. When the child starts, the brief is in neither its own transcript nor the
parent's, so the target comes from the dispatching call: a synchronous `PreToolUse` capture on the
`Agent` tool writes a `PreToolUse` event record holding the call's `tool_use_id` and, where the
brief's header line names one, its `plan_target` — a record that opens nothing, carrying no `tool`
and no `child_agent_id`. At `SubagentStart` the capture reads `toolUseId` from the child's metadata
file, `<session>/subagents/agent-<id>.meta.json`, finds the `PreToolUse` record of the session's
store whose `tool_use_id` it is, and copies that record's `plan_target` onto the `SubagentStart`
record, on the child's first start only. A resumed start, a `SubagentStart` for a child whose
`SubagentStart` the store already holds, carries no target. Its metadata file still names the
launching call, whose target the resume may have replaced. Where the metadata file, its `toolUseId` or the matching record is missing, the
`SubagentStart` record carries no target, the capture names on stderr which it met, and the record
leaves the target the dispatch's other records name standing. The dispatch note follows the
`SubagentStart` record as it follows the `Agent` record, the verb's idempotence making the second
write no second note. A `SendMessage` call that resumes a child carries, in its `PostToolUse`
record beside `resumes`, the `plan_target` its `message`'s header line names, read by the rule an
`Agent` call's brief is read by. The resumed child's dispatch note is written as
[the dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write) states. A resume reopens the dispatch it names, and the run it opens ends
as the first run did: under opencode the resume record — a follow-up's opening of the child's next run, written to
the store the child's id names; under claude either of two records, each reopening on its own: a
`SubagentStart` record for a child a close already ended — the host's report that the resumed child
began again — and the `SendMessage` tool-call record whose `resumes` field names the child — the
call's `to`, which the capture copies into the field at the call's `PostToolUse`, a failed call
resuming nothing. Its closes: the child's idle record with an empty `background` — the latest
one the child's store holds, converging to the true end as episodes close — or that idle standing as
the store's last record, the child that idled with work listed and never woke
([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
the capture's `ended` record for the child
([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
under claude the `SubagentStop` event record, its `agent_id` the child's id
the opening call named — the key the session page's stop join reads: the id the opening call named is
the child's, never the dispatching session's own, so each stop ends the dispatch it
names, and two dispatches of one session close at their own stops; and under claude the dispatching
session's `Stop` event record whose `background_agents` omits a child that session opened before
it — the run that ended with no `SubagentStop` of its own, as a run an API error ends does. Where the records close nothing under opencode —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes; the resolver writes the opencode stores alone, the
claude stores' closes the claude records' own
([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
the close-set reads the synthetic type as a close member and the running set shrinks, so the
scan's candidates omit a discovered child thereafter — without the close the resolver would
re-discover the same zombie every cycle. The joins read no event data from it: duration, stamp and model read
the child's idles alone — the discovery event is a close, never an idle, never a termination time,
its `at` an outer bound on the end and not the end itself. Where two closes stand — the capture's `ended` record and a discovery event — both stand as closes,
and each is tested against resumes alone: a close ends where no resume of the same dispatch follows
it, and the closes accumulate — a discovery followed by a newer `ended` still ends from the
discovery, the elementwise rule — with the bracket the discovery's record names `post-hoc`. One resolver cycle is the
interval between two of the resolver's ticks, and the board's poll, re-deriving the running set
every poll, sees a discovery's write within one. The board re-derives the running set on
every poll the panel runs and caches no derivation
([the board panel](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the host-side resolution.
A dispatch with no close is running. Every close under either harness ends the dispatch only where
no resume of it follows the close. The capture copies a `Stop` record's `background_agents` from
the payload's `background_tasks`, which the hook reference states lists the session's in-flight
tasks: the `id` of each entry whose `type` is `subagent`, the agent id the launch returned. A
`Stop` payload carrying no `background_tasks` records no `background_agents` and closes nothing.
The reconciliation reads the parent's `Stop` alone, never a `SubagentStop`'s copy of the list: at
its own `Stop` the parent is between turns, launching nothing the list could not yet name. The
list names backgrounded tasks alone, so a child dispatched in the foreground from inside a
subagent, still at work at the parent's `Stop`, is closed there. The session page holds no close
rule of its own: `joined_session`, the read boundary that already reads every store, marks
running each dispatching record whose dispatch the running set holds, by the same derivation the
running set reads, so the page marks running exactly the dispatches the agents column shows,
under either harness. A claude dispatch whose child has started and whose `Agent` call has not yet
returned shows on the page as a call row read from its `SubagentStart` record, until the call's
own record stands. A run closed with no `SubagentStop` keeps the launch record's duration as the
capture wrote it.

The panel derives the running set over the records the stores hold and orders it by the opening
record's `at` — the dispatch's first opening, a resume under either harness reopening the dispatch without
re-ranking it. The acknowledgments the collapse joins rank at the opening — the earliest where both
`at`s read as moments, the first-read one otherwise — and a joined acknowledgment opens no rank of
its own, so the dispatch's place in the running set holds however many acknowledgments the capture
adds. Each dispatch's color is read from a fixed palette of sixteen hues, alternating in value, by its
open-order rank over every dispatch the stores' records open, closed ones included, modulo the
palette's size: the same color at every read and stable while the dispatch runs, distinct among the
concurrently running dispatches up to the palette's size and shared beyond it. The derivation is the
dispatch color's one home — the board's dots and the pages' dispatch hues read it alike, the
dispatch's color one hue on every surface it shows. A dispatch card's fields are the records': the agent's
name as `read.rendered_name` renders it, on the card and the dots' titles
alike ([serving](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#serving) states the rule) — the child's model where the records name one — the child's own calls' under opencode, and none
where no record names it, a claude child's records living in no store — the dispatching session, and
the dispatch's identifier, which the card links to `/page/<id>` where that identifier is a session id
— under claude the card links the dispatching session's page, the store holding the child's records.

The board's mode is the status table's: planning while no row of the active plan's status table is
`in progress` or `landed`, execution otherwise — the status table read from the plan's status
document where one exists, the plan itself where not; a project with no active plan is in planning
mode. The watched set gains the stores — the two store
directories watched as directories, not their records one by one, so the poll's cost does not grow
with the sessions' count — and the panel's poll thread, the one loop the board panel already runs
([the board panel](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)), sees a new record within its poll interval, and the long poll wakes the
open pages. A store that cannot be read is named on stderr as [live following](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following) names an
unreadable watched file, and the board keeps its last good state until it reads again.
```

**Becomes:**

```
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
`Stop` and `SubagentStop` ([wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)),
reads the payload bounded to `PAYLOAD_LIMIT` bytes and reports only where the payload carries a
`background_tasks` list: the entries whose `type` is `subagent`, less, on `SubagentStop`, the entry
whose `id` is the payload's own `agent_id`. Each entry is an agent: its `id`; its `agent_type`, the
plugin's namespace dropped, as `name`; and as `target` the text the `description`'s opening
bracket holds — `[P2] fix the parser` reports `P2` — passed on unjudged, a description with no
opening bracket reporting none. Claude's account names no model and no parent, so a claude agent
carries neither. `source.session` is the payload's `session_id`. `source.pid` is the claude
process's pid, which the process claude spawns for the hook sees as its parent: the hook entry's
command passes that process's `$PPID` down to the bridge as an argument
([wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)), through the wrapper, and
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
([the page template and its presentation](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md#the-page-template-and-its-presentation)).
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
```

