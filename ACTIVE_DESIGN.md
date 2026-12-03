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

At each idle the capture reports for it, the bridge posts one agent state of that session's running
set, stamped `taken_at` the moment the hook read the account. Its `agents` are the idle's
`background` entries of `kind` `subagent`, each the child the entry names: its `id` the entry's
`childSessionID`; its `name` the entry's `agent` — the host's field is `agent: Schema.String` —
the agent's bare name, the plugin's `devpro-` prefix dropped when present, as `rendered_name` drops
it at the render; its `target` the pairing the bridge holds for that child under the reporting
session, a follow-up's read leaving the held target where its own line names none. The account's
parent is the reporting session itself, so an opencode agent carries no `parent`, and an entry
whose `agent` names nothing reports no `name`. The model: the bridge reads the capture's one
accumulation of `model.request` — the map keyed by session that the capture keeps, shared, not
duplicated, and no second registration of the hook added — taking the child's model where the map
names one and the model it last reported for that agent where the map no longer holds one, the
memory clearing when the agent leaves a reported set. Where the host offered no `model.request`
hook, that registration fails as the capture's does, the map stays empty and every agent reports no
model, which the agent-state shape allows. An idle whose `background` array is present but empty
posts `agents` empty, and the panel holds the session as running none; an idle that carries no
array posts nothing, changing nothing held. A parent whose child died keeps the child in its own
next idle's account and so in the column until then — the freshness the SPEC leaf states. `source`
is the idling session, its harness `opencode`; `source.pid` is `process.pid`, which inside a hook
is the opencode host's pid — the capture runs in the host's process — so the panel's dead-pid sweep
drops the whole session's agent state when opencode exits. `project` is the project root the
capture resolved, `ctx.location.project.directory`, under which the bridge reads the address file;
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
`devpro/profiler/address.py`, which the dashboard's server and the claude bridge both import — and
the TypeScript bridge states the same three as its own, each naming the other; the two languages'
agreement is verified at the wiring package's landing and re-run at the rename package's landing,
so the one path both sides post to is proven to have moved together, by a throwaway probe under
`.devpro-temp/` — each run reading `devpro/profiler/address.py` and `bridge.ts` as the copy rule
ships it, asserting the two sides agree on one address-file name, one loopback URL form and one
`SNAPSHOT_PATH` value, and reporting the evidence — and the one-home rule otherwise holds by
review, with no tracked test.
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
(SPEC.md, Dicing and Checks, Kanban, the agents column), read from the agent states the harness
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
The address file's name (`ADDRESS_FILE`), its URL form (`loopback(url)`) and the path the bridges
post to (`SNAPSHOT_PATH`) have one home in Python, which the dashboard's server and the bridge both
import and which loads neither the server nor the board; the opencode bridge states the same three
beside its own, one text across the two languages.
```

### [the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column) — the endpoint and the held unit name what they carry: `agent-state` (the rename, the design's last piece)

The owner's ruling, recorded with its sequencing: the rename lands **after the opencode bridge
works** — the plan written from this design sequences it as the last work package, so the bridge
is proven against the interface as it stands before the interface changes name.

The endpoint is `POST /api/agent-state`, and the held unit — the thing the panel checks, holds,
replaces by `taken_at` and drops by dead pid — is **the session's agent state**. The leaf's
occurrences of the name, quoted as they stand and as they become:

**As it stands:**

```
**The snapshot.** A bridge reports one session's running set as one JSON object, posted to the
board panel's `POST /api/snapshot` at the dashboard's address, of the shape
```

**Becomes:**

```
**The agent state.** A bridge reports one session's running set as one JSON object, posted to the
board panel's `POST /api/agent-state` at the dashboard's address, of the shape
```

**As it stands:**

```
**The panel's hold.** The panel checks each body at the boundary: one not of the snapshot's shape
```

**Becomes:**

```
**The panel's hold.** The panel checks each body at the boundary: one not of the agent state's shape
```

**As it stands:**

```
panel's root resolved the same way is answered `409`; a refused body changes nothing held. An
accepted snapshot replaces the one held for its `source` harness and session, unless the one held
```

**Becomes:**

```
panel's root resolved the same way is answered `409`; a refused body changes nothing held. An
accepted agent state replaces the one held for its `source` harness and session, unless the one held
```

**As it stands:**

```
carries the later `taken_at`, when the arrival is dropped; an empty `agents` list holds the session
as running none. Snapshots are held in memory alone, and nothing is persisted. At each pass of the
panel's poll thread, the loop that watches the board's files, the panel drops every held snapshot whose `source.pid` names no live process — `os.kill(pid, 0)`
```

**Becomes:**

```
carries the later `taken_at`, when the arrival is dropped; an empty `agents` list holds the session
as running none. Agent states are held in memory alone, and nothing is persisted. At each pass of the
panel's poll thread, the loop that watches the board's files, the panel drops every held agent state whose `source.pid` names no live process — `os.kill(pid, 0)`
```

**As it stands:**

```
**The column.** `agents` is the held snapshots' agents, keyed by harness and id, in the order each
```

**Becomes:**

```
**The column.** `agents` is the held agent states' agents, keyed by harness and id, in the order each
```

**As it stands:**

```
in a held snapshot; it is forgotten when the agent leaves, and a restarted dashboard assigns
```

**Becomes:**

```
in a held agent state; it is forgotten when the agent leaves, and a restarted dashboard assigns
```

**As it stands:**

```
**The pages.** The profiler's pages read none of this: a page marks no dispatch running and reads
no snapshot.
```

**Becomes:**

```
**The pages.** The profiler's pages read none of this: a page marks no dispatch running and reads
no agent state.
```

Reach, each fact with the search that answers it:

- `git grep -c snapshot -- devpro/kanban/server.py` → 17: the route, the boundary checks and the
  hold's docstrings, all read and written under the new name.
- `git grep -c snapshot -- devpro/profiler/report.py` → 7, `-- devpro/profiler/address.py` → 1,
  `-- devpro/dashboard/server.py` → 1: the claude bridge's snapshot builder, the address file's
  path constant `SNAPSHOT_PATH` and the dashboard's route handoff.
- `git grep -n snapshot -- devpro/harnesses/resources` → no match: the opencode side carries none
  of the name today.
- SPEC needs no change: its agents-column leaf already says *report* — the act of posting — and
  names no wire term; the rename leaves SPEC's sentences standing.

This entry and the [serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#serving) entry
that follows are one rename stated twice, once per target leaf; they land as one work package, the
plan's last.

### [serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#serving) — the endpoint names what it carries: `agent-state` (the rename, the design's last piece)

The rename's second target, the same package as the agents-column entry above; the rule is that
entry's — the endpoint is `POST /api/agent-state`, and the panel holds one session's agent state
per source. The leaf's two occurrences, quoted as they stand and as they become:

**As it stands:**

```
An earlier server that ignored
the stop receives no further snapshot, the bridges following the file.
```

**Becomes:**

```
An earlier server that ignored
the stop receives no further agent state, the bridges following the file.
```

**As it stands:**

```
The panel serves the project's kanban board at
`/board/` and, at the board's own root paths, its payload, its moves, its stop and, at
`/api/snapshot`, the bridges' snapshots of the sessions' running sets
```

**Becomes:**

```
The panel serves the project's kanban board at
`/board/` and, at the board's own root paths, its payload, its moves, its stop and, at
`/api/agent-state`, the bridges' agent states of the sessions' running sets
```

## Code delta

### [The capture and the hook surface](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-capture-and-the-hook-surface) — the capture hands the bridge each dispatch's pairing, and its idle hook calls the bridge's report

The wiring the agents column's new bridge section describes — the capture imports the `bridge.ts`
beside it and, from its existing hooks, hands off each dispatch's pairing and calls each idle's
report — lands in the capture's two registration sites, quoted as they stand:

```ts
    await ctx.tool.hook("execute.after", async (call) => {
      let note: Note | undefined
      try {
        note = recordFinished(root, call)
      } catch {}
      if (note !== undefined) await writeNote(root, note)
    })
```

```ts
    await ctx.session.hook("experimental.idle", (idle) => {
      silently(() => {
        void reconcileIdle(ctx, root, idle)
      })
    })
```

and become, the handoff added — at the dispatch's return the capture hands the bridge the pairing
the note write already makes, the reporting session `call.sessionID` and the `Note`
`recordFinished` answered, its `child` the id `childSessionOf` read and its `target` the one the
brief's header line names; at the idle it fires the bridge's report beside its own reconciliation
and without awaiting it, as the bridge section's report rule requires:

```ts
    await ctx.tool.hook("execute.after", async (call) => {
      let note: Note | undefined
      try {
        note = recordFinished(root, call)
      } catch {}
      if (note !== undefined) {
        await writeNote(root, note)
        silently(() => {
          void bridge.pairing(root, call.sessionID, note)
        })
      }
    })
```

```ts
    await ctx.session.hook("experimental.idle", (idle) => {
      silently(() => {
        void reconcileIdle(ctx, root, idle)
        void bridge.report(root, idle)
      })
    })
```

The leaf stays true: the capture's hooks remain `execute.before`, `execute.after`,
`model.request` and `experimental.idle`, and the handoff adds no hook registration of its own.
