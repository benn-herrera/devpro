# The opencode bridge

The dashboard's agents column and the board's agents-to-cards dot association work under opencode
as they do under claude: an opencode session reports its running dispatches to the board panel,
the per-package dots and the Design/Drafted header dots read those reports, and the fields each
agent carries — name, model, target — are the ones the harness's own account names. Operators
reading the board see an opencode dispatch show once the session's next turn ends after its
launch, leave at the next turn end that drops it, and color its dot for the dispatch's life; the
claude bridge and its failure paths stand unchanged.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [the agents column](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column) — how an opencode session reports, and the target it reports

**As it stands:**

```
Under claude a session reports as each of its turns ends, a dispatched agent's
turn included, so the column is as fresh as the session's last turn end: a dispatch shows once a
turn ends after its launch; a dispatch that stopped or was cancelled leaves at the next turn end; an
agent between its turns, waiting on background work of its own, is not in its session's account and
does not show; and after the dashboard starts, the column fills as each session's next turn ends.
The column shows only the dispatches of harnesses whose sessions report: an opencode session
reports nothing, and no opencode dispatch shows on the board.
```

**Becomes:**

```
Under claude a session reports as each of its turns ends, a dispatched agent's
turn included, so the column is as fresh as the session's last turn end: a dispatch shows once a
turn ends after its launch; a dispatch that stopped or was cancelled leaves at the next turn end; an
agent between its turns, waiting on background work of its own, is not in its session's account and
does not show; and after the dashboard starts, the column fills as each session's next turn ends.
Under opencode a session reports as each of its turns ends — the idle its host marks — a dispatched
agent's idle included, the account being the background work the host still listed: a dispatch
shows once the idle after its launch carries it; a dispatch that stopped or was cancelled leaves at
the next idle that does not; a parent whose account still lists a child that died keeps the child
until its own next idle; an idle that names no background work reports nothing and the column shows
the last report that did; and after the dashboard starts, the column fills as each session's next
idle is reported. The column shows only the dispatches of harnesses whose sessions report.
```

**As it stands:**

```
Under claude the target is the bracketed one the dispatch's description opens with, which the
dispatch gate holds equal to its brief's header line; it stands for the dispatch's life, a
follow-up that resumes the dispatch leaving it as launched, and work needing another target is a new
dispatch.
```

**Becomes:**

```
Under claude the target is the bracketed one the dispatch's description opens with, which the
dispatch gate holds equal to its brief's header line; under opencode it is the one the dispatched
brief's header line names, the line the dispatch gate holds valid. The target stands for the
dispatch's life, a follow-up that resumes the dispatch leaving it as launched, and work needing
another target is a new dispatch.
```

## ARCHITECTURE delta

### [the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column) — a bridge beside the claude bridge (new section)

The following section is added after *The claude bridge*:

```
**The opencode bridge.** `bridge.ts` beside the opencode capture's `profiler.ts` in the plugin —
`devpro/harnesses/resources/opencode/bridge.ts`, copied wherever the capture is copied, running
where it runs and at no other level — reports from the hooks the capture already registers: it adds
no hook registration of its own. The capture's `execute.after` hands it each dispatch's pairing —
the reporting session, the child's id as `childSessionOf` read it, and the target the brief's
header line names, the one read the note write already makes — and the capture's
`experimental.idle` hook calls its report beside its own reconciliation. The bridge holds the
pairings and the reports it makes in process only, reading nothing of any store or transcript: the
capture-only-appends contract binds it as it binds the capture's hooks
([wiring](wiring.md#wiring)).

At each idle the capture reports for it, the bridge posts one snapshot of that session's running
set, stamped `taken_at` the moment the hook read the account. Its `agents` are the idle's
`background` entries of `kind` `subagent`, each the child the entry names: its `id` the entry's
`childSessionID`; its `name` the entry's `agent` with the plugin's namespace dropped, `devpro-` or
`devpro:`, once, as `rendered_name` drops it; its `target` the pairing the bridge holds for that
child under the reporting session, a follow-up's read leaving the held target where its own line
names none. The account's parent is the reporting session itself, so an opencode agent carries no
`parent`, and an entry whose `agent` names nothing reports no `name`. The model: the bridge reads
the capture's one accumulation of `model.request` — the map keyed by session that the capture
keeps, shared, not duplicated, and no second registration of the hook added — taking the child's
model where the map names one and the model it last reported for that agent where the map no longer
holds one, the memory clearing when the agent leaves a reported set. Where the host offered no
`model.request` hook, that registration fails as the capture's does, the map stays empty and every
agent reports no model, which the snapshot shape allows. An idle whose `background` array is
present but empty posts `agents` empty, and the panel holds the session as running none; an idle
that carries no array posts nothing, changing nothing held. A parent whose child died keeps the
child in its own next idle's account and so in the column until then — the freshness the SPEC leaf
states. `source` is the idling session, its harness `opencode`; `source.pid` is `process.pid`,
which inside a hook is the opencode host's pid — the capture runs in the host's process — so the
panel's dead-pid sweep drops the whole session's snapshot when opencode exits. `project` is the
project root the capture resolved, `ctx.location.project.directory`, under which the bridge reads
the address file; a host whose root the dashboard does not serve — a worktree's — has its snapshot
answered `409`, and the bridge drops it as any refused report.

At each report the bridge reads the dashboard's URL from the address file under the project root it
resolved, refuses one that is not the loopback form the dashboard prints, and posts once with a
one-second timeout, fired without awaiting — the host's idle admission awaits the hook, and a
report held open must not hold the session's continuation. A missing file, a refused address and an
unanswered or refused post are named on stderr by the plugin's own log and dropped, never retried
or queued; the bridge raises nothing out of the hook, puts nothing on stdout, and reads no
transcript, registry file or socket. The address file's name, the loopback form and the snapshot
path have one home in Python — `devpro/profiler/address.py`, which the dashboard's server and the
claude bridge both import — and the TypeScript bridge states the same three as its own constants,
each naming the other; the plan's tests hold the two languages to one file name, one URL form and
one path, as the capture's masking tests hold its two implementations to one sample list.
```

### [the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column) — the opening's bridge definition, and the address one-home rule

**As it stands:**

```
The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), read from the snapshots the harness
bridges report — a bridge is a hook-run command, one per harness, that posts one session's running
set (*The claude bridge*, below) — and from nothing else: the panel reads no store, runs no
subprocess and watches no clock.
```

**Becomes:**

```
The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), read from the snapshots the harness
bridges report — a bridge is one per harness, the hook-run command the claude bridge is and the
in-process hook module the opencode bridge is, each posting one session's running set (*The claude
bridge*, below, and *The opencode bridge*) — and from nothing else: the panel reads no store, runs
no subprocess and watches no clock.
```

**As it stands:**

```
The address file's name
and its URL form have one home, which the dashboard's server and the bridge both import and which
loads neither the server nor the board.
```

**Becomes:**

```
The address file's name
and its URL form have one home in Python, which the dashboard's server and the bridge both import
and which loads neither the server nor the board; the opencode bridge states the same two beside
its own, one text across the two languages through the tests
([the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

### [the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column) — the endpoint and the held unit name what they carry: `agent-state` (the rename, the design's last piece)

The owner's ruling, recorded with its sequencing: the rename lands **after the opencode bridge
works** — the plan written from this design sequences it as the last work package, so the bridge
is proven against the interface as it stands before the interface changes name.

What is renamed is not a snapshot of harness state and never was: the payload's only content is
one session's running dispatches; its `source`, `taken_at` and `project` fields are routing and
bookkeeping. The name stops implying the generality the payload does not have: the endpoint is
`POST /api/agent-state`, and the held unit — the thing the panel checks, holds, replaces by
`taken_at` and drops by dead pid — is **the session's agent state**.

Reach, each fact with the search that answers it:

- `git grep -c snapshot -- devpro/kanban/server.py` → 17: the route, the boundary checks and the
  hold's docstrings, all read and written under the new name.
- `git grep -c snapshot -- devpro/profiler/report.py` → 7, `-- devpro/profiler/address.py` → 1,
  `-- devpro/dashboard/server.py` → 1: the claude bridge's snapshot builder, the address file's
  path constant and the dashboard's route handoff.
- `git grep -n snapshot -- devpro/harnesses/resources` → no match: the opencode side carries none
  of the name today; the bridge's entries above quote "the snapshot path" — under this entry every
  such quotation reads "the agent-state path", the two constants and the one path the one-home
  rule holds to.
- SPEC needs no change: its agents-column leaf already says *report* — the act of posting — and
  names no wire term; the rename leaves SPEC's sentences standing.

This entry and the [serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#serving)
entry that follows are one rename stated twice, once per target leaf; they land as one work
package, the plan's last. The rename is also a later change to leaves the bridge entries above
edit: where a bridge entry quotes a sentence carrying "snapshot", its quoted "Becomes" text reads
the renamed word — the applying package edits each site once, to the bridge entry's sentence
carrying `agent state`/`agent-state` in place.

### [serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#serving) — the endpoint names what it carries: `agent-state` (the rename, the design's last piece)

The rename's second target, the same package as the agents-column entry above. The leaf's
`git grep -n snapshot -- PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md` → 2: every
occurrence reads "snapshot"/"snapshots" as the posted body or the held unit, and becomes "agent
state" in the same grammatical position — the endpoint is `POST /api/agent-state`, and the panel
holds one session's agent state per source.
