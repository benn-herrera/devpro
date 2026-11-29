# The record's closes without a map: the idle's own array and the host's held list

The board's agents column must show the dispatches an agent is working now and no ghost beside them.
The zombie resolution's two
mechanisms close without a live map: the idle reconciliation reads the idle event's own `background`
array — the parent's account of its outstanding children — and the resolver reads the host's held
list, running a first pass at startup and then on its cadence; the `discovery` field's two classes
name the two mechanisms' brackets. For the owner reading the board as the record of what is running,
and for every agent whose card must end when its work ends.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## ARCHITECTURE delta

### [the-opencode-capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md)

**As it stands:**

```
A child whose end signal never comes — killed — is not left without a close while the capture can
still ask the host. At the idle event — the host's `experimental.idle` payload, whose `background`
array lists the background work the session holds outstanding and which the capture stamps as the
idle record's count — the capture consults the host's session status for every child that array
names and no `ended` record yet closes, and where the status for a child is the `idle` one, the
`SessionStatus` whose `type` is `idle` — the session's loop finished — it writes an `ended` record
into the store that id names: an event whose name is `ended` and no tool, its `session` the child's
id and its `harness` the store's, as the idle record's are, its `at` the moment the host's status was
read — the render's duration join reads the child's idles alone. It drops the child from the array
it counts, the stamped count the array minus the children the host has ended. A child the capture
never writes again, whose store holds records and no close-set member — no `ended` record yet
closing it — does not run on the board forever: the zombie resolver — the plugin's second writing
mechanism beside the idle reconciliation — discovers it.
Driven by its own cadence inside the host — a timer in the plugin; the timer keeps the cadence as
the host keeps timers — a tick that fires late runs its pass whole, and the cadence is the bound on
how long a ghost survives on the board — the resolver reads
the host's active map as the reconciliation reads it, in-process on the plugin's own Context, and
takes its candidates from a scan of the opencode stores it owns — the children acknowledged without a close, the started-store guard read from records, the scan scoped to its own store root — and consults the active map for every open store each tick: the digests cache the scan's reads alone, adopted where the pass decided — a discovery written, or the store read as closed — and a store the map names stays unstamped, re-read and re-decided the next tick. The scan is
stateless across restarts: a zombie stays discoverable until the day a close reaches it, so
resolution heals after the fact. The
candidates the map omits are the zombie set, and where it is non-empty the resolver writes a
discovery event into each zombie child's store: a record whose `event` is `discovered`, an event
and no tool, its `session` the child's id and its `harness` the store's, its `at` the comparison's
own moment — an exclusive outer bound on the true termination time, which is not and cannot be
known; it records a discovery, not a termination, and is never conflated with real events. The
record names the bracket class it bounds, its `discovery`: `in-session` where the host still held
the child's session at the discovery, read from the host's own session list, and `post-hoc` where
the list held none — a restart or a session boundary between the end and the discovery — and a
list that cannot be read discovers nothing, as a map that cannot be read ends nothing. The true
termination lies in the bracket the child's last record's `at` opens and the discovery's `at`
closes — a cadence's width for an `in-session` discovery made while the host is live, as wide as
the zombie's unrecorded quiet for a `post-hoc` one the records reach late; honest at every width, the discovery event marked
and the joins never reading it as termination data. The started-store guard holds in the resolver as
in the capture: a child acknowledged but not yet
started stands in the candidate set and is no zombie, for only children whose stores hold records
are resolvable
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**Becomes:**

```
A child whose end signal never comes — killed — is not left without a close while the capture can
still ask the host. At the idle event — the host's `experimental.idle` payload, whose `background`
array lists the background work the session holds outstanding — the idle's own array is the
reconciliation's source, no live map consulted: the array is the parent's account of its outstanding
children, each item of it naming a session — a `subagent` item the child session it runs, the others
the session that owns it — and the close set is the idle's own session's acknowledged children, the
acknowledgment set the session's store carries, that the array does not name; a running grandchild,
a child of a child, is outside this close's reach. Every such child, no close-set member yet ending
it and its store holding records, is ended at that idle — an event whose name is `ended` and no
tool, its `session` the child's id and its `harness` the store's, as the idle record's are, its `at`
the idle's own moment — the render's duration join reads the child's idles alone; an empty array is
the case where every acknowledged child is ended, and an idle carrying no `background` array at all
closes nothing and stamps `null` — the array's absence is not the array's emptiness — and the
stamped count where an array stands is the array's own length, the parent's report of its
outstanding work. A child the capture never writes again, whose store holds
records and no close-set member — no `ended` record yet closing it — does not run on the board
forever: the zombie resolver — the plugin's second writing mechanism beside the idle reconciliation
— discovers it. Driven from the plugin's `setup` — a first pass at startup, before the timer's
registration — then on its cadence: a timer in the plugin; the timer keeps the cadence as the host keeps timers — a tick that fires late runs its
pass whole, and the cadence is the bound on how long a ghost survives on the board — the resolver
reads the host's held list, `ctx.session.list`, the sessions the host still holds, in-process on the
plugin's own Context, and takes its candidates from a scan of the opencode stores it owns — the
children acknowledged without a close, the started-store guard read from records, the scan scoped to
its own store root. The digests cache the scan's reads alone, adopted where the pass decided — a
discovery written, or the store read as closed — a store the list holds staying unstamped, re-read
and re-decided the next tick. The scan is stateless across restarts: a zombie stays discoverable until
the day a close reaches it, so resolution heals after the fact. The candidates the held list does
not hold are the zombie set, and where it is non-empty the resolver writes a discovery event into
each zombie child's store: a record whose `event` is `discovered`, an event and no tool, its
`session` the child's id and its `harness` the store's, its `at` the comparison's own moment — an
exclusive outer bound on the true termination time, which is not and cannot be known; it records a
discovery, not a termination, and is never conflated with real events. The record names the bracket
class it bounds, its `discovery`: `post-hoc` — the held list omitting the child is the post-hoc
condition itself — and the field's two classes map onto the two mechanisms, the idle reconciliation's
`ended` close bounding the `in-session` bracket, the resolver's `discovered` the `post-hoc` one; a
list that cannot be read discovers nothing. The true termination lies in the bracket the child's
last record's `at` opens and the discovery's `at` closes — as wide as the zombie's unrecorded quiet
for a `post-hoc` one the records reach late, a cadence's width for one the reconciliation writes
while the host is live; honest at every width, the discovery event marked and the joins never
reading it as termination data. The started-store guard holds in the resolver as in
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie,
for only children whose stores hold records are resolvable
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

### [the-agents-column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**As it stands:**

```
A **dispatch** is identified by the id the capture records for the dispatched child: the child
session's id under opencode, the child agent's id — `child_agent_id` — under claude. Under opencode
the dispatch record — the
acknowledgment `execute.after` observed ([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)) — opens it. Under claude the `Agent` tool-call record whose `child_agent_id` names the
child opens it. Under opencode a resume record — a follow-up's opening of the child's next run,
written to the store the child's id names — reopens the dispatch it names, and the run it opens ends
as the first run did. Its closes: the child's idle record with an empty `background` — the latest
one the child's store holds, converging to the true end as episodes close — or that idle standing as
the store's last record, the child that idled with work listed and never woke
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
the capture's `ended` record for the child
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
under claude the `SubagentStop` event record, its `agent_id` the child's id
the opening call named — the key the session page's stop join reads: each stop ends the dispatch it
names, and two dispatches of one session close at their own stops. Where the records close nothing under opencode —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes; the resolver writes the opencode stores alone, the
claude stores' closes the claude records' own
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
the close-set reads the synthetic type as a close member and the running set shrinks, so the
scan's candidates omit a discovered child thereafter — without the close the resolver would
re-discover the same zombie every cycle. The joins read no event data from it: duration, stamp and model read
the child's idles alone — the discovery event is a close, never an idle, never a termination time,
its `at` an outer bound on the end and not the end itself. Where two closes stand — the capture's
`ended` record and a discovery event — the close-set reads the earliest: the reconciliation's
window is one resolver cycle, the discovery its backstop. One resolver cycle is the interval
between two of the resolver's ticks: the reconciliation's close and the discovery's can stand no
closer together than one cycle, and the board's poll, re-deriving the running set every poll, sees a
discovery's write within one. The board re-derives the running set on
every poll the panel runs and caches no derivation
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the host-side resolution. A
dispatch with no close is running.
```

**Becomes:**

```
A **dispatch** is identified by the id the capture records for the dispatched child: the child
session's id under opencode, the child agent's id — `child_agent_id` — under claude. Under opencode
the dispatch record — the
acknowledgment `execute.after` observed ([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)) — opens it. Under claude the `Agent` tool-call record whose `child_agent_id` names the
child opens it. Under opencode a resume record — a follow-up's opening of the child's next run,
written to the store the child's id names — reopens the dispatch it names, and the run it opens ends
as the first run did. Its closes: the child's idle record with an empty `background` — the latest
one the child's store holds, converging to the true end as episodes close — or that idle standing as
the store's last record, the child that idled with work listed and never woke
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
the capture's `ended` record for the child
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
under claude the `SubagentStop` event record, its `agent_id` the child's id
the opening call named — the key the session page's stop join reads: each stop ends the dispatch it
names, and two dispatches of one session close at their own stops. Where the records close nothing under opencode —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes; the resolver writes the opencode stores alone, the
claude stores' closes the claude records' own
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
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
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the host-side resolution. A
dispatch with no close is running.
```

## Code delta

### [the-opencode-capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md)

The map read is deleted: `sessionsEnded` — the `active` narrowing the live host's `ctx.session` never
satisfies, the runtime object exposing no `active` among the keys the debug sink captured — is gone
from `profiler.ts` whole, no line address left to cite, and `sessionsHeld` (`profiler.ts:285-306`)
stands, the
`session.list` read the declarations carry (`client.d.ts:246`, `SessionDomain` picking `"list"` at
`session.d.ts:214`) and the runtime object answering. The idle reconciliation reads no map: the idle's own `background` array decides which of the idle's
own session's acknowledged children are ended at that idle, the `dispatched` state its input as it
has been, the `ended`'s `at` the idle's own moment, and the stamped count the array's own length.
`resolveDiscovered`'s pass reads `sessionsHeld` alone: a candidate the held set does not hold is
discovered, `discovery: "post-hoc"`; a held candidate is skipped for the reconciliation. The startup
pass: `setup` runs the pass once before the timer's registration (`profiler.ts:939`'s interval
continuing at `RESOLVE_MS`, `:694`), fired without being awaited — the host's startup must not block
on a scan — and the overlap is safe: the startup pass's stamps make its discoveries no candidate for
the timer's first tick, and a store either pass has closed is skipped by the digest and never
rewritten. The debug sink stays (`profiler.ts:71`) — `.devpro-temp/resolver-debug.jsonl`, outside the scanned store
directory; the deleted read's probes leave with it. The record
shape is unchanged and the schema stays 5: the `discovery` field's two classes map onto the two
mechanisms, the reconciliation's `ended` the `in-session` bracket, the resolver's `discovered` the
`post-hoc` one.

### [the-agents-column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

The reader's side takes no code change: the close-set's membership, `child_episodes`' exclusion and
the earliest-close rule stand; no record's shape changes, the schema staying 5.
