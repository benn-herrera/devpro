# The record reads true: the documents' citations and the board's running set

Every test-file citation in the project documents reaches the test that holds the case today — the
ARCHITECTURE leaves here, the CONVENTIONS leaves riding the plan. The board's agents column draws
one card per dispatch and stops drawing runs that are over: the capture writes the close the host's
own session status states, the reader reads the closes that stand, and a run whose records can close
nothing ends at the zombie resolver's persisted discovery. For the owner and every agent
reading the documents or the board as the record of what is verified and what is running.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## ARCHITECTURE delta

### [why-there-is-no-verification-verb](PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md)

**As it stands:**

```
`tests/test_devpro.py` holds the package's properties: each kind's frontmatter against literal
lines, a skill's directory — its two fields and a comment-bannered supporting file — against
literal output, every definition under `agents/` extracting frontmatter-free, placeholder filling
and refusal, tuning-text resolution, the line cap on every rendered definition but a supporting
file, and the structural rules (Rendering). `tests/test_devpro_install.py` holds the install and
agents-file cases.
```

**Becomes:**

```
The package's properties live with the cases that hold them: each kind's frontmatter against literal
lines, a skill's directory — its two fields and a comment-bannered supporting file — against literal
output, and every definition under `agents/` extracting frontmatter-free, in
`tests/render/test_frontmatter.py`; placeholder filling in `tests/render/test_placeholders.py`;
refusal in `tests/render/test_render_refusals.py`; tuning-text resolution in
`tests/render/test_families.py`; the line cap on every rendered definition but a supporting file in
`tests/render/test_prose.py`; and the structural rules (Rendering) in
`tests/render/test_structural_rules.py`. The install and agents-file cases live in `tests/install/`,
`tests/install/test_agents_file.py` among them.
```

### [packaging](PROJECT_DOCS/ARCHITECTURE/packaging.md)

**As it stands:**

```
which are their only function-level imports and the module-level-import house rule's one exception,
the five modules `tests/test_devpro.py` exempts by name.
```

**Becomes:**

```
which are their only function-level imports and the module-level-import house rule's one exception,
the five modules `tests/render/test_structural_rules.py`'s `test_every_import_is_at_module_level`
exempts by name.
```

### [structural-rules](PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md)

**As it stands:**

```
`tests/test_devpro.py` renders every definition twice, once as written and once with each `clauses`
constant, function and private constant standing as a sentinel, and fails on a paragraph or list
item that survives both in two rendered definitions: it was written out rather than taken from a
constant.
```

**Becomes:**

```
`tests/render/test_prose.py` renders every definition twice, once as written and once with each
`clauses` constant, function and private constant standing as a sentinel, and fails on a paragraph
or list item that survives both in two rendered definitions: it was written out rather than taken
from a constant.
```

**As it stands:**

```
`tests/test_devpro.py` runs two checks over every prompt, and fails on either.
```

**Becomes:**

```
`tests/render/test_prose.py` runs two checks over every prompt, and fails on either.
```

### [the-operational-context-stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md)

**As it stands:**

```
and the tests pinning the schema and the record fields — `tests/test_devpro_profiler.py`'s among
them — move with them, the pinned expectation moving with its requirement.
```

**Becomes:**

```
and the tests pinning the schema and the record fields — `tests/profiler/test_capture.py`'s among
them — move with them, the pinned expectation moving with its requirement.
```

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
it counts, the stamped count the array minus the children the host has ended. A child whose store
holds no close-set member and gains no `ended` record — a session the capture never writes again —
reads as running, and the dispatching session's idle is what ends it
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**Becomes:**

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
closing it — does not run on the board forever: the zombie resolver, the stores' second writer
class beside the capture, discovers it. Driven by the server process's schedule — an event or a
polling cadence; a missed event is caught on the next tick, and the cadence is the bound on how
long a ghost survives on the board — the resolver queries the pure reader for the running set as
the stores view it, the reader queried and never writing, and reads the host's active map from the
server process, the `session.active()` surface the capture's plugin reads. The disjoint — running
in the stores, absent from the map — is the zombie set, and where it is non-empty the resolver
writes a discovery event into each zombie child's store: a record whose `event` is `discovered`,
an event and no tool, its `session` the child's id and its `harness` the store's, its `at` the
comparison's own moment — an exclusive outer bound on the true termination time, which is not and
cannot be known; it records a discovery, not a termination, and is never conflated with real
events. The started-store guard holds in the resolver as in the capture: a child acknowledged but
not yet started stands in the running set and is no zombie, for only children whose stores hold
records are resolvable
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
names, and two dispatches of one session close at their own stops. Where the records close nothing —
a store written under no reconciliation, or one no further record reaches — the dispatching
session's idle whose `background` count is empty ends the dispatch: the capture listed no
outstanding background work of the session's there, so the run is over however it ended. A dispatch
with no close is running.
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
names, and two dispatches of one session close at their own stops. Where the records close nothing —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
the close-set reads the synthetic type as a close member and the running set shrinks, so the
disjoint the resolver compares against empties — without the close the resolver would re-discover
the same zombie every cycle. The joins read no event data from it: duration, stamp and model read
the child's idles alone — the discovery event is a close, never an idle, never a termination time,
its `at` an outer bound on the end and not the end itself. Where two closes stand — the capture's
`ended` record and a discovery event — the close-set reads the earliest: the reconciliation's
window is one resolver cycle, the discovery its backstop. The board re-derives the running set on
every poll the panel runs and caches no derivation
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the discovery event's write. A
dispatch with no close is running.
```

## Code delta

### [the-agents-column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

The code opens one `Dispatch` per record naming a `child_agent_id` — `_opened`
(`devpro/profiler/read.py`) appends a dispatch for every acknowledgment and builds the hue rank from
that history — against the leaf's statements that a dispatch is identified by the id the capture
records for the dispatched child and that the ordering reads the dispatch's first opening: a child
the capture acknowledged twice, a follow-up's second acknowledgment standing in a store written
before the resume-record capture, derives two running cards for one dispatch, identical in name,
session, model and hue. The fix collapses a child's acknowledgments to the one dispatch its id
names: keyed on the harness and the child id, as the derivation's existing episode maps are; the
earliest acknowledgment's `at` is the opening, ties kept in the read's order; the collapsed
dispatch's fields are the earliest acknowledgment's; and the hue rank counts dispatches, not
acknowledgments.

### [the-opencode-capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md)

The board's zombie resolution is a persisted discovery. The zombie
resolver is the stores' second writer class beside the capture, running in the server process,
driven by an event or a polling schedule — the poll self-heals, a missed event caught on the next
tick, and the cadence is the bound on how long a ghost survives on the board. It queries the pure
reader for the running set as the stores view it — the reader stays pure, queried and never
writing — and takes the latest live running info from the host, the active map queried from the
server process through the same `session.active()` surface the capture's plugin reads. The disjoint
— running in the stores, absent live — is the zombie set, and where it is non-empty the resolver
writes synthetic discovery events into the child stores exactly at discovery time. The discovery
event is clearly identified as such — a record whose `event` is `discovered`, an event and no tool
beside the real records', never conflated with them — and its `at` is an exclusive outer bound on
the true termination time, which is not and cannot be known: it records a discovery, not a
termination. The started-store guard carries into the resolver: a child acknowledged but not yet
started stands in the reader's running set, and only children whose stores hold records are
resolvable — the child whose store holds only an idle record is started, and the reader's
last-record rule already closes it, so it stands in no running set the resolver queries. The ARCH
delta's two pairs move with this entry — their As-blocks hold the passages as they stand and their
Becomes-blocks the supersession this entry's pairs carry at their tails — and the applying package
lands all pairs the deltas-applied verb reads.

**As it stands:**

```
A child whose store
holds no close-set member and gains no `ended` record — a session the capture never writes again —
reads as running, and the dispatching session's idle is what ends it
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**Becomes:**

```
A child the capture never writes again, whose store holds records and no close-set member — no
`ended` record yet closing it — does not run on the board forever: the zombie resolver, the stores'
second writer class beside the capture, discovers it. Driven by the server process's schedule — an
event or a polling cadence; a missed event is caught on the next tick, and the cadence is the bound
on how long a ghost survives on the board — the resolver queries the pure reader for the running
set as the stores view it, the reader queried and never writing, and reads the host's active map
from the server process, the `session.active()` surface the capture's plugin reads. The disjoint —
running in the stores, absent from the map — is the zombie set, and where it is non-empty the
resolver writes a discovery event into each zombie child's store: a record whose `event` is
`discovered`, an event and no tool, its `session` the child's id and its `harness` the store's, its
`at` the comparison's own moment — an exclusive outer bound on the true termination time, which is
not and cannot be known; it records a discovery, not a termination, and is never conflated with
real events. The started-store guard holds in the resolver as in the capture: a child acknowledged
but not yet started stands in the running set and is no zombie, for only children whose stores hold
records are resolvable
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

### [the-agents-column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

The discovery closes the loop through the reader: the close-set reads the synthetic type as a close
member, so the running set shrinks and the disjoint the resolver compares against empties — without
the close the resolver would re-discover the same zombie every cycle. The joins never read the
discovery event as real event data: `child_episodes` (`devpro/profiler/read.py:52-86`), the map the
joins read, fills from no discovery event — duration, stamp and model read the child's idles alone,
and the event is a close, never an idle, never a termination time. Where two closes stand — the
capture's `ended` record and a discovery event — the earliest is the one the read takes, the read's
rule over close-set members: the reconciliation's window is one resolver cycle, the discovery its
backstop. The board re-derives the running set on every poll and caches no derivation, so the ghost
vanishes within one resolver cycle of the write.

**As it stands:**

```
Where the records close nothing —
a store written under no reconciliation, or one no further record reaches — the dispatching
session's idle whose `background` count is empty ends the dispatch: the capture listed no
outstanding background work of the session's there, so the run is over however it ended.
```

**Becomes:**

```
Where the records close nothing —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
the close-set reads the synthetic type as a close member and the running set shrinks, so the
disjoint the resolver compares against empties — without the close the resolver would re-discover
the same zombie every cycle. The joins read no event data from it: duration, stamp and model read
the child's idles alone — the discovery event is a close, never an idle, never a termination time,
its `at` an outer bound on the end and not the end itself. Where two closes stand — the capture's
`ended` record and a discovery event — the close-set reads the earliest: the reconciliation's
window is one resolver cycle, the discovery its backstop. The board re-derives the running set on
every poll the panel runs and caches no derivation
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the discovery event's write.
```
