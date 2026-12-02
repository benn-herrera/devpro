# The dispatch gate and the agents column's live truth

For the owner and the sessions that dispatch work under a plan. The Dispatch cell's binding no
longer rests on an agent's memory: while the plan under way exists, the capture validates the
header line at the dispatching call itself and refuses a malformed dispatch — naming what was
missing, the accepted form and the valid targets — so every dispatch that is not declared
unaffiliated is attributed by construction. Under opencode the gate is the before-hook's to
enforce; under claude the requirement is stated and the mechanism is the claude ticket's to
decide, the review's facts recorded beside it. And the agents column's liveness is the host's own,
polled — the records carry the analytical record, the poll carries now. The zombie resolver was
double-entry accounting verifying state: two independent ledgers of one fact — the capture's
records cross-checked against the host's held list — with disagreement meaning a zombie. The
pattern is sound; it failed because the two ledgers were never verified to hold the same
population: the held list omitted a running child, and the cross-check wrote `discovered` over it.
The requirement it served — close the book on agents that stopped without the expected event — is
now served by the poll directly: the host states the fact, no second ledger needed. The job
remains; the unreliable mechanism does not. The acceptance bar is dead reliable, and the
unacceptable failure is invisible truth — a running agent with no card — so the display path reads
the poll alone, every premise is probed live before anything builds on it, every failure has a
chosen visible consequence, and the join is statable in one sentence.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

The implementation's three literal homes, each a place the vocabulary's words stand and the work
must touch together: `devpro/definitions/skills/development/skill.py`'s dispatch-note bullet
(:259), `devpro/profiler/read.py`'s `WHOLE_DOCUMENTS` (:135) and the resource's
`WHOLE_DOCUMENTS` literal (`devpro/harnesses/resources/opencode/profiler.ts:704`) — the last two
held to one text by `tests/profiler/test_dispatch_note.py`. The gate's two probes — whether a
throwing opencode before-hook denies the call at runtime, and whether the `Agent` call's input at
`execute.before` carries its brief field — ran with the gate plan's second package. The liveness
work's probes are unmeasured and load-bearing: whether the host's `session.active` holds background
subagent sessions, and when a session enters that map — the card lifecycle stands on it; what
`session.list` and the host's session surface hold for background subagent sessions — population
and timing of registration — so the poll's consumer, and any future double-entry design, stands on
a verified API contract instead of an assumed one, the assumption the resolver's design made and
the false close disproved; and the server address the dashboard polls at — what the plugin can read
of its own server's address, or what the capture must record beside the stores. The claude
hook-ordering-and-denial-path probe stays the claude ticket's.

## SPEC delta

### [Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md)

**As it stands:**

```
the package's ID, `design` or `plan`. Any other brief or follow-up message carries no header line.
```

**Becomes:**

```
the package's ID, `design`, `plan` or `no-doc-or-ticket`. Any other brief or follow-up message
carries no header line.
```

**As it stands:**

```
The Dispatch cell is the capture's to write, and no session edits it by hand.
```

**Becomes:**

```
The Dispatch cell is the capture's to write, and no session edits it by hand.
- While the plan under way exists at the project root, the capture enforces the header line at the
  dispatch itself: a subagent dispatch whose brief carries no header line, or whose target names no
  row of the status table and is none of `design`, `plan` and `no-doc-or-ticket`, is refused at the
  dispatching call, the refusal naming what was missing, the accepted form and the valid targets,
  and the dispatcher corrects the brief and reissues; a resuming follow-up without its line is
  refused the same way. Where the plan under way does not exist, nothing is refused: a dispatch
  made then — one that writes the plan's or the design's first draft among them — carries no header
  line, and no note is written for it. `no-doc-or-ticket` is one of the header line's targets, and
  a dispatch the capture read as `no-doc-or-ticket` is the dispatcher's declaration: the dispatch is
  recorded, and no note is written, the Dispatch cell left empty. What remains visible beside the
  gate is what stderr already carries: a first line opening with the header word and not parsing as
  the form is named there, as it is today.
```

### [The agents column](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md)

**As it stands:**

```
The board's last column is the **agents column**, in both modes. It shows the project's running
dispatches: one card per dispatch of an agent that is working now.
```

**Becomes:**

```
The board's last column is the **agents column**, in both modes. It shows the project's dispatched
agents working now: one card per dispatched agent whose session the host's live state reports
running, joined to the identity the records hold — liveness from the poll, identity from the
records, neither alone able to hide the other.
```

**As it stands:**

```
Every surface that shows whether a dispatch runs — the agents column and the profiler's
session page alike — reads this one definition, so a session's page shows running exactly those of
its dispatches the agents column shows, under either harness and whether the dispatcher waits on
the child or not. Whether a dispatch runs is
the capture's events' answer, read from the same records the
profiler view reads ([Shipped files](../../../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md#shipped-files)), never a measurement of time and never a poll of any
harness: the board starts no observation of its own.
```

**Becomes:**

```
The profiler's session page reads the records' definition alone: its running marks are the
analytical record's post-hoc answer, and they may disagree with the column's live truth — the
records say what ran and what closed, the poll says what runs now; neither surface reads the
other's source for its own answer. Whether an agent runs now is the host's live state's answer,
polled: `session.active`, the host's own map of which sessions it reports running, the same truth
the host's interface polls. Liveness is the poll's and identity is the records'; a record's close —
resolver-written, reconciliation-written, or one the records held before either existed — does not
suppress a live card. A live session the records cannot identify shows **unattributed**, named as
such: the unacceptable failure is invisible truth — a running agent with no card — so no failure
maps to an empty column. A failed or timed-out poll shows an explicit stale or unavailable state,
named as such; the column does not go quiet on failure. A dispatch whose target is a whole document
— `design` or `plan` — renders as a card under the same poll rule, marked with its target, and does
not depend on a column's existence to be visible: the header dot may remain where a Design or
Drafted column exists, and visible is the safe direction — a live whole-document dispatch with no
column to hang on is the invisible-truth failure the bar forbids. Under opencode the host's live
state is the
client's `session.active` read; the claude side's liveness source is the claude ticket's to
establish. The poll is the board's one observation of its own: a read of the host's answer, never a
measurement of time and never an inference from records.
```

## ARCHITECTURE delta

### [The dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

**As it stands:**

```
A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a header line
is named on stderr as well, and its dispatch shows unjoined.
```

**Becomes:**

```
A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a header line
is named on stderr as well; while the gate applies, it is refused before the call runs, and where
it does not, its dispatch shows unjoined.

The gate. The gate's trigger is the one plan under way's existence, checked the way the tree's own
readers check it: `ACTIVE_PLAN.md` at the project root, else the `ACTIVE_PLAN/` tree's entry point
(`devpro/profiler/directives.py`'s `PLAN_FILES`, and the state-table reminder's file-or-directory
test). Where it does not exist, there is no header-line requirement: nothing to attribute to, and
no tax on a dispatch — and a dispatch made then, one that writes the plan's or the design's first
draft among them, is ungated. Where the plan under way exists, the capture validates the dispatch
act itself at the dispatching call. Under opencode the capture judges the call in its
`execute.before` hook: the hook receives the tool's name and the call's input, and its failure the
host reports as the call's own error — the call never runs and never reaches `execute.after`. Under
claude the capture's synchronous `PreToolUse` entry on `Agent` is the one hook the capture holds in
band, the call waiting on it, and today it denies nothing: its subcommand exits 0 on every path,
the event's handling returns before any append and writes no `PreToolUse` record, and a refusal
message through the hook as it stands reaches the user's permission flow, never the dispatching
agent. What claude can enforce today is post-hoc visibility alone; the requirement — a dispatch
without the header line, or with a target outside the vocabulary, must not pass silently, and the
dispatcher must learn of the refusal in a form it can act on — is stated, and the mechanism that
delivers it on claude is the claude ticket's to decide. The gate judges the dispatching call's
brief and the resuming follow-up's message: a missing header line is refused, and a target that is
neither a row of the status table nor one of the literals `design`, `plan` and `no-doc-or-ticket`
is refused, the refusal naming what was missing, the accepted form and the valid targets — the
draft, error check and revise loop the dispatcher already works — and nothing else is read of the
brief. A `SendMessage` call whose `to` names a session whose store file exists is a resuming
follow-up — the store's existence being the acknowledgement the pre-call gate can read, as
`resumed`'s own test reads it after the call — and its message is judged; one whose `to` names no
session a store holds is no resume, and no gate applies to it. `no-doc-or-ticket` is one of the
header line's targets: the dispatch records, and no note is written, the Dispatch cell left empty
and no card's dot naming it. A dispatch the capture read as `no-doc-or-ticket` is the dispatcher's
declaration — that is the residual the gate cannot close, and what remains visible beside it is
stderr's: the malformed first line the capture names today.
```

### [The agents column — the record-derived derivation retires from display](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**As it stands:**

```
Where the records close nothing under opencode —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes; the resolver writes the opencode stores alone, the
claude stores' closes the claude records' own
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
the close-set reads the synthetic type as a close member and the running set shrinks, so the
scan's candidates omit a discovered child thereafter — without the close the resolver would
re-discover the same zombie every cycle.
```

**Becomes:**

```
The zombie resolver retires. It was double-entry accounting verifying state: two independent
ledgers of one fact — the capture's records, saying a child was dispatched and its store active,
cross-checked against the host's held list, saying the host still holds the session — with
disagreement meaning a zombie. The pattern is sound; it failed because the two ledgers were never
verified to hold the same population: the design assumed the host's `session.list` includes running
background subagent sessions, and the held list omitted a running child — a `discovered` close
written twenty seconds into a child that worked eight minutes more, the cross-check writing dead
over a live run. An unverified API assumption at the design's base, and the mechanism worthless
once its base is false. And the population assumption was one of four independent ways the
record-derived stack was wrong: the held-list omission above — the false close; the start grace, a
clock's say-so hiding a store-less child; the self-naming record, the dispatcher's own store
opening a dispatch of its own; and the omission this design was drafted under — an acknowledged,
store-backed, actively-working child absent from the derived running set: the architect dispatch
running as these entries were written, its child store active and written within minutes, the
dispatching session's store holding no `Agent` acknowledgment record dated the dispatch's day
(`grep '"tool":"Agent"' <the dispatching session's store> | grep -c 2026-12-02` answers `0`) and no
record in the stores naming its whole-document target, and the derived running set answering empty
(`running_dispatches` → `[]`) while the dispatch ran. Four ways to be wrong, and no way to be sure;
the poll has none of them — the host's answer is read, not reconstructed. The requirement it
served — close the book on agents that stopped without the expected event — is served now by the
poll directly: the host states the fact, no second ledger needed. What retires: `resolveDiscovered`'s zombie pass,
`staleDispatches`, `START_GRACE_MS`, `RESOLVE_MS` (`profiler.ts:858` — the timer's interval; the
timer cannot retire without its constant), the store-less-candidate source, the held-list read and
the resolver's timer, and the synthetic `discovered` writes. The reader's comments naming the
retired machinery get comment-only edits that keep their historical reading: `read.py`'s
`DISCOVERED` comment (:53-55), the `CLOSES` comment (:226-228) and `_ended`'s docstring (:379)
name the resolver and its interval as what the historical records carry — no reader left silent
about a name the code no longer carries. The reconciliation retires with them —
no zombie resolver, no injected synthetic events: `reconcileIdle`'s `ended` writes are injected
synthetic events like the resolver's `discovered` writes, an inference from the dispatching
session's account of its background work written into the child's record, and they retire too. The
rule the retirement states: nothing injects synthetic state into the records — the records carry
what happened (calls, dispatches, activity), the host's live state carries what is happening now,
and a run's end post-hoc is established by the records' own activity content, never by a synthetic
closure. What remains of the reconciliation is the idle record's capture — the host's own event,
the analytical record's genuine data; the closed-children computation and its writes go. The
diagnostics split with it, named: the debug sink write and the setup probe line stay — the
capture's forensics; the resolver's own probe lines go with the machinery — `resolveDiscovered`'s
pass and no-pass lines and `sessionsHeld`'s (:332-348) — and `reconcileIdle`'s probe line goes with
the closed-children computation. The
record's contract, stated: the profiler records are accurate to the events the harness actually
reported — nothing more; the capture writes what the host reported and never fabricates, infers or
injects state. A gap is allowed to be a gap: an agent that stopped without an end event in the
record leaves no closure — the record does not fabricate one to look complete. Post-hoc analysis
handles gaps by derivation at read time, never by stored events: last known alive for an agent
with no recorded end is derived from the records' activity span — the last tool call's timestamp —
computed when the analysis runs, clearly a derived read. The line: reported facts are stored;
derived notions are computed; the two never mix into a synthetic stored event. The line's edge,
named: the idle record's `background?.length` sits on the stored side — a count the host reported,
stored as fact and never a synthetic state claim — which is why the idle record stays while the
inference drawn from it (the `ended` write) retires. The close-set keeps
reading the closes the records already hold: historical `discovered` and `ended`
records keep their reads (the reader's `CLOSES`), the elementwise rule stays the analytical
reader's, and the retirement stops new synthetic writes without changing what a record already
written means. The readers, verified and named, with the outcome each: the board's derivation
(`running_dispatches`, `kanban/server.py`) retires from display with the poll; the session page's
dispatch-row mark (`joined_session`, at the dashboard's read boundary, read by `pages/session.py`)
is the one named reader that keeps a record-derived open/closed notion — its need: the analytical
page answers, per dispatch, whether the records show the run open, the killed child's visible
trace — derived from the records' own content, the activity span and the closes that exist,
computed at read time, and claiming never "running now", which is the poll's; the reader's own tests
(`test_record_fixtures.py`, `test_stores.py`) read the close-set and stay. Post-hoc analysis
derives what it needs from the records' activity spans and the closes that actually exist — a
parallel running notion nothing reliably maintains is the dead machinery this retirement removes.
```

**As it stands:**

```
One resolver cycle is the
interval between two of the resolver's ticks, and the board's poll, re-deriving the running set
every poll, sees a discovery's write within one. The board re-derives the running set on
every poll the panel runs and caches no derivation
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the host-side resolution.
```

**Becomes:**

```
The board's card lifecycle is the poll's: a card appears when the host's live state reports the
session running and the records resolve its identity, and drops when the host stops reporting it.
No resolver cycle exists; no record's close suppresses a live card or summons a dead one. The
panel re-derives the join on every poll and caches nothing
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)):
the analytical surfaces that read the records' running set keep their derivation and may disagree
with the column, and that disagreement is the two views' honest shape.
```

**As it stands:**

```
The panel derives the running set over the records the stores hold and orders it by the opening
record's `at` — the dispatch's first opening, a resume under either harness reopening the dispatch without
re-ranking it.
```

**Becomes:**

```
The panel's agents derivation polls the host's live state and joins the poll's session ids to the
dispatch records for identity — the agent's name, the child's model, the dispatch's target and
color, as the records hold them; the record-derived running set retires from display. A
whole-document dispatch — target `design` or `plan` — is a first-class card: the join resolves its
identity as any dispatch's, the card renders under the same poll rule marked with its target, and
the header dot, where a column exists to carry it, is in addition to the card and never instead of
it. The session page's dispatch-row mark keeps the record-derived open/closed reading on the stated
need — the analytical page's per-dispatch "open as far as the records go" — and it is a derived
read, computed at read time from the records' activity span and the closes that exist, the
contract's last-known-alive shape; the board's list shape retires. The panel's poll reads the
host's answer at the server address the
capture records beside the stores; where the address cannot be discovered or the poll cannot be
read, the column keeps its last good state and the connection indicator's rules govern.

The display path's requirements. One source of truth, read directly: `session.active` is the
column's liveness, and nothing between it and the display reads record state — no closes, no
grace, no discovery, no reconciliation, no record-derived filter of any kind; any code that can
suppress a card based on record state is out of the display path. The card rule states in one
sentence: a session the poll reports running, whose identity the records resolve, renders — a rule
the implementation cannot state that simply has too many parts. The statability is the
requirement, not a complexity claim: the identity's fields come from records the reader loads, and
the no-record-state claim is the display-path sentence's alone, about suppression. No silent
swallowing in the display path: no
`silently`-wrapped throw, no optional filter, no catch-and-continue between the poll and the
render; every exception has the visible consequence the failure directions chose — unattributed
for a live session without identity, stale or unavailable for a failed poll, and never absence.
Probes are gates: no package of this design builds on an API contract a live probe has not
demonstrated — the `session.active` population question, background children present or not, is
the first — and a failed probe is an interrupt to the owner, never a workaround.
```

## Code delta

### [The agents column — the panel's liveness and the reader's boundary](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

Fix and refactor. `devpro/kanban/server.py`'s `_read_stores` (:259-263) sets the panel's agents by
`running_dispatches(self.root)` — the record-derived derivation the leaf retires from display, so
the board's agents answer what the records say, not what the host reports. The change: the panel's
poll thread reads the host's live state — the opencode client's `session.active`
(`node_modules/@opencode/client/dist/promise/client.d.ts:233-236`), answering
`{ [sessionID]: { type: "running" } }` (`SessionActive`, `generated/types.d.ts:107-109`) — at the
server address the capture records beside the stores at setup, and joins the poll's session ids to
the dispatch records for identity: the agent's name, the child's model, the dispatch's target and
hue, as `read.py` holds them; the record-close gate drops from the join. The board's list shape
(`running_dispatches`) retires; the session page's mark keeps its record-derived open/closed
reading on the stated need — the analytical page's per-dispatch "open as far as the records go",
derived from the activity span and the closes that exist; the board's list shape retires. The
mark's one home is `devpro/profiler/read.py`'s `joined_session`, read at the dashboard's boundary
(`devpro/dashboard/server.py:188`) and rendered by the session page; the reader's tests follow it.

The server address: the capture records the host's server address beside the stores at setup — a
well-known file in the store directory the panel already watches as a directory — from whatever
field or environment the host exposes to its plugin; which that is, the tree cannot answer, and it
is the probe the package runs (the setup probe's domain log names what the plugin can read; the
typings name none). Where the address is absent or the poll cannot be read, the column keeps its
last good state and the connection indicator's rules govern.

The tests, stated as behavior and failure direction — given X, the column renders Y — and never as
fixture bytes, record-file layout or output serialization, each naming its subject: the
identified-card test — given a poll id the records identify, the column renders its card — fails
when a card is dropped; the unattributed test — given a poll id the records cannot identify, the
column renders the card **unattributed**, named as such — fails when an unidentified live session
vanishes; the close-suppression test — given a record's close on an identified, live session, the
card stands — fails when a close suppresses a live card; the stale-state test — given a failed or
timed-out poll, the column renders the explicit stale state — fails when a poll failure renders an
empty column; the whole-document test — given a poll id whose dispatch record names `design` or
`plan`, the column renders the card marked with its target — fails when the card is absent or hung
on a column the view does not render. The fixture sets cannot drive a live poll, so the drive
module's assertions are the join's half, and its precondition comments name that seam — a test
names the defect it dies on; that, not a snapshot, is what pinned was ever meant to say. The
poll's half is **live-probed** — an environment-gated, skippable test that runs the panel against
the host's live `session.active` endpoint: the owner's pass over this repository's own dashboard,
and the scratch-session probe the package runs — a backgrounded child dispatched, `session.active`
read against it, the probe whose answer also settles whether the host's active map holds background
subagent sessions at all. The probes are gates: no code of this design builds on the active map's
population until a live probe demonstrates it, and a failed probe is an interrupt to the owner,
never a workaround. The bun suite's resolver cases — the discovery, grace, held-list,
self-naming-resolver and faulty-write cases — retire with the machinery they die on; the capture's
record cases, the gate's cases and the child-id ladder's cases remain. And the behavior list gains the case this run supplied its instance
for: given a poll id whose dispatch record names a whole document — `design` or `plan` — the column
renders the card, marked with its target, under the same poll rule and with no dependence on a
column's existence; the defect a test dies on is the card absent or hung on a column the current
view does not render, invisible truth again.
