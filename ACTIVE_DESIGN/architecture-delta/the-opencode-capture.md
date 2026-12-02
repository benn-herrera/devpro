# [The opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md)

**As it stands:**

```
A follow-up to a dispatched child — the parent's next
`subagent` or `task` call resuming it — is recorded at its return as the same dispatch's reopen,
not a second dispatch: where the child's id already names records in the stores, the capture
writes a resume record — the opening record of the child's next run, an event and no tool, its
`session` the child's id, as the idle record is — into the store that id names, and no second
dispatch record stands beside the first. The child's own signals then stand beside it, recorded
by the capture's declared session hooks, the child's `model.request` and `experimental.idle`, the
dispatch record never rewritten, and the
render joins them to the dispatch at read, keyed by the session id both name — a join across two
stores, the dispatch record's and the child's, the pattern of the claude records' stop join and the
reason its degrade exists: the session page marks a dispatching call running exactly where the
agents column's running set holds its dispatch, a call that never stopped included.
```

**Becomes:**

```
A follow-up to a dispatched child — the parent's next
`subagent` or `task` call resuming it — is recorded at its return as the call it is, its
acknowledgment naming the child. The child's own signals stand beside the dispatch record,
recorded by the capture's declared session hooks, the child's `model.request` and
`experimental.idle`, the dispatch record never rewritten, and the render joins them to the dispatch
at read, keyed by the session id both name — a join across two stores, the dispatch record's and
the child's, as the claude session page joins a child's `SubagentStop` to its dispatching call by
the child's `agent_id`.
```

**As it stands:**

```
One exception, the killed child's: a session whose last
record is an idle has ended, the background it listed never woke — the idle that stands last ends the
child whatever it listed, and no record follows to wake it; a resume record is the one record that
does. The
idle record is an event and no tool, its `session` the child's id, appended to the store that id
names — the child's own `.devpro-temp/.profiler-opencode/<session-id>.jsonl`, which the render
reads beside the dispatch's. A child whose end signal never comes — killed — is not left without a close while the capture can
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
its own store root. Each store is read once per stat digest — its modification time and size — and
read again only once that digest moves; an unchanged store is re-decided from its cached read. The
pass stamps only the stores it discovered, a store the list holds staying unstamped and re-decided
the next tick, and a tick with no candidate to decide reads no held list. The scan is stateless across restarts: a zombie stays discoverable until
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
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie
while it may still be starting, a store's first record being seconds to minutes behind the launch.
The guard's protection ends there, not at the store: a child acknowledged whose store holds no
record once the dispatch record's `at` — the launch moment the call's return stamps — stands more
than five minutes behind the tick's `now()`, is the
resolver's zombie like any other — the spawn that never ran writes no record for any close to ride
on, and without the discovery its card stands on the board forever. The resolver's candidates are
the scan's stores and, beside them, the dispatch records the stores hold, each `Agent` call
record's `child_agent_id` naming a child: a
child the dispatch records name and no store file holds enters the pass through the records, and
its discovery is the resolver's usual `post-hoc` record, written into the store that child's id
names, creating it
([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**Becomes:**

```
One exception, the killed child's: a session whose last
record is an idle has ended, the background it listed never woke — the idle that stands last ends
the child whatever it listed. The idle record is an event and no tool, its `session` the child's
id, appended to the store that id names — the child's own
`.devpro-temp/.profiler-opencode/<session-id>.jsonl`, which the render reads beside the
dispatch's. It stamps the length of the idle's `background` array, the host's report of the
session's outstanding work, and `null` where the idle carries no array. The capture writes into a
session's store only the records of that session's own events and calls, and infers no close: a
child that never idles has no recorded end, and its page ends it at its last recorded tool call
([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
A store may hold `ended`, `discovered` and `resume` records; no reader reads them.
```

**As it stands:**

```
In the same `execute.after` that appends a `subagent` or `task` call's record — the launch
acknowledgment, or a resume's reopening — the capture writes the dispatch note right after the
append,
```

**Becomes:**

```
In the same `execute.after` that appends a `subagent` or `task` call's record — the launch
acknowledgment, or a follow-up's — the capture writes the dispatch note right after the
append,
```

**As it stands:**

```
the verb's own idempotence makes a resume's second invocation no
second note.
```

**Becomes:**

```
the verb's own idempotence makes a follow-up's second invocation no
second note.
```

**As it stands:**

```
Where the target is `design` or `plan`, the record carries it in a `plan_target` field and no
verb runs: the board reads the target from the record at derivation. A brief whose first non-blank
line is no header line records no `plan_target` and writes no note, and the dispatch shows
unjoined.
```

**Becomes:**

```
Where the target is `design`, `plan` or `no-doc-or-ticket`, no verb runs. A brief whose first
non-blank line is no header line writes no note.
```

