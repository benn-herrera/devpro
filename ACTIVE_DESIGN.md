# Test routing with one home, the resolver's withheld discovery, and the dashboard's live drive

For the maintainers who run the tests and the owner who watches the board. The test routing is
stated once, in the justfile's `TEST_SURFACE_MAP`, and the test runner derives its surface arms
from it, so a surface's tests and its routing can no longer drift apart. The zombie resolver's
in-process decided-marks can no longer withhold a discovery the held list omits: the store's own
close record is the one suppression, as the documents state it. The dashboard's board is confirmed
against the records the real capture writes, served and polled, and the owner's live pass confirms
a card's appearance and its end on this repository's own board. And the board's agents column
renders the agent the dispatch record names — a session's own records are not an agent — never the
session that dispatched it wearing a dispatch's identity.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## ARCHITECTURE delta

### [Repo Layout — the leaf paragraph](PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```
The suite earns its keep: a test exists only where a defect exists that it dies on while the source
```

**Becomes:**

```
The test routing has one home: the justfile's `TEST_SURFACE_MAP` (justfile, `test` and
`test-changed`). `devtools/scripts/test.sh` derives the pytest surfaces' run paths from the map
itself: it evaluates the map through `just --evaluate TEST_SURFACE_MAP` and runs pytest over every
row path naming the surface, pytest collecting nothing from the source paths among them. The empty
surface's run paths are `tests` and `devtools/tests`, as its full run names them. The case statement
keeps only the cases that are not path routing: the empty surface's full run, its own `bun`,
`cold-read`, `slow`, `docs` and `wheel`, and the `bun` surface — pytest collects nothing from a
source path and runs the same tests, but bun's filter semantics are not that permissive and a
filter matching no test file changes the run — so its one directory, `tests/profiler/`, stays a
case of its own beside the same map row that routes a change to it. A test file a pytest surface
runs is therefore mapped to it: a change to the map moves the surface's run paths with it.
`devtools/tests/test_changed_map.py` holds the map's rows most specific first and its surface
fields to the names the map's rows and the explicit cases define.

The suite earns its keep: a test exists only where a defect exists that it dies on while the source
```

## Code delta

### [Repo Layout — test.sh and test_changed_map.py](PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

Refactor. `devtools/scripts/test.sh`'s case statement carries the surface-to-directory arms by hand
(lines 42-77) and the justfile's `TEST_SURFACE_MAP` carries the change-path-to-surface routing by
hand (lines 337-366); nothing checks their agreement. The drift the two sources hold today: the `render` arm
runs `devtools/tests/test_render_diff.py` and `devtools/tests/test_clause_join_sites.py` (line 47),
which the map's first matching row routes to `dupe_sweep` alone (`devtools/ dupe_sweep`, line 363)
— a change to either file selects `dupe_sweep` and never `render`, the render surface's own tests
owned by a surface the map never names for them. Every other arm directory is a row path, and every
row's surface names an arm that runs it (`devtools/tests/test_changed_map.py` holds the latter).

The change: `test.sh` evaluates `TEST_SURFACE_MAP` through `just --evaluate TEST_SURFACE_MAP` — it
already receives `JUST` and `JUSTFILE` — and derives each pytest surface's run paths from the rows
naming it, passing every such path to pytest, which collects nothing from a source file and runs the
tests under every directory among them; an exact-file row is left out of the arguments (`justfile`
among them, which pytest would take as a root), and one naming a test file is passed beside them.
The case statement keeps the cases that are not path routing as they stand: the empty surface's
full run, `cold-read`, `slow`, `docs`, `wheel`, and `bun` over `tests/profiler/`, whose map row and
case spell the same directory twice today and keep doing so (the map's other bun rows name no test
file a filter can take; the residual is stated in the ARCHITECTURE delta's leaf-paragraph entry).
The empty
surface's pytest arguments are `tests` and `devtools/tests` as they stand, and its `bun`, link check
and wheel check follow one pytest run whatever the map names (`test.sh:126`). A path argument
narrowing a surface is refused outside the surface's derived paths, as it is refused outside its
directories today. The justfile gains two rows above `devtools/ dupe_sweep` —
`devtools/tests/test_render_diff.py render` and `devtools/tests/test_clause_join_sites.py render` —
so the render surface keeps running its two devtools tests and a change to them selects `render`.
`devtools/tests/test_changed_map.py`'s `_surfaces()` reads the surface names from the map's own rows
and `test.sh`'s explicit cases instead of parsing the case statement, and its two tests keep their
subject. The leaf stays true: each surface's descriptions in the test tree name the surface its
subject's tests run as.

### [The agents column — the resolver's suppression](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

Fix. The leaf states one suppression: "the scan's candidates omit a discovered child thereafter —
without the close the resolver would re-discover the same zombie every cycle"; the capture's own
leaf states the scan "stateless across restarts: a zombie stays discoverable until the day a close
reaches it" (`the-opencode-capture.md:89-90`); and the module's comment claims the stateless scan
in-process: "a zombie stays discoverable until a close reaches it, whichever process wrote the
record" (`profiler.ts:803-804`). The code keeps a second suppression beside the close — the
in-process `scanned` marks (`profiler.ts:769-772`), re-stamped on every decided zombie at the digest
its append left (`profiler.ts:912-916`), a swallowed append included, the re-stat taken regardless
of whether the write landed (`profiler.ts:887-896`). The sequence the code runs: a store-backed
child whose store runs and which the held list omits is a zombie; its discovery append throws — the
store file left unchanged (a full disk, a lost permission; `dropTornTail` first, which usually lets
the append land) — the swallowed error leaves the close unwritten, and the mark stands at
the unchanged digest; the next tick's `changed` reads it unchanged
(`profiler.ts:844-848`) and the child is no candidate, though no close stands in its store; the
child dead, its stat never moves again, and the discovery is withheld until the plugin restarts,
although the comment that succeeds the failed append claims what the failed write makes untrue — "a
file the pass decided is skipped while it reads unchanged, so a discovery stands across the ticks
that re-observe it: a discovery's store is stamped" (`profiler.ts:804-806`). The child's card stands
in the agents column past the resolver cycle the leaf states. The store-less child is safe:
`staleDispatches` consults only the stores' records and the session file's existence
(`profiler.ts:928-936`), never the marks, and a failed unstarted write is retried.

The change: the close record is the one suppression. The re-marking of decided zombies goes — with
it the `scanned` map and the digest comparisons it serves (`profiler.ts:812`, `844-848`, `853` and
`916`), the scan's per-file stat digest staying only where the read cache reads it — and the
candidates are the running, acknowledged stores each tick, the stateless scan the module and the
capture's leaf state: a discovered child drops out because its own close makes it not running
(`profiler.ts:1314`), a child whose append failed drops out of nothing and is retried. Its
store-less sibling's failed write is retried the same way, against the session file's absence. The
defect a new bun case fails on: a zombie whose store file is made read-only — the append fails once,
the mark stands — is never discovered; after the write's permission returns it is, on the tick
after. The bun suite's no-write cases hold without the marks — the marks were the only narrowing
the candidate set's sweep of every store file had, so each case's survival is its own filter's, and
the honest set is the six: "discovers a child on the tick after the list omits it"
(`opencode-capture.test.ts:517`) through the held child's store — never read-marked, its own close
keeping it out; "discovers a store-less child past the start grace" (:500) through
`staleDispatches`, which never consulted the marks; "leaves a dispatcher's own store undiscovered"
(:528) through the `acknowledged` filter — no record names the dispatcher's id, and the store the
sweep reads each tick leaves undiscovered; "writes no second close for an idle-only store" (:539)
through the close record; "reads only the stores that changed" (:572) on the read cache; "runs its
first pass at setup" (:592) through the close its first pass writes. The writes the cases pin are
the close records alone. The behavior the module's comment states today, "a file the pass decided is skipped
while it reads unchanged", stops being true, and the comment with it. The change alters no record
the capture writes — the marks are in-process state — and the regeneration an executor might reach
for after it, `just regenerate-profiler-fixtures`, rewrites `tests/fixtures/profiler-records/`
whole from `capture-scenario.ts`: regenerating before the change and after it writes the same bytes
(`capture/` runs no resolver pass, and `close-set/`'s single pass writes the same two discovery
records without the marks), so the diff to review is none of the change's, and the drive entry's
`close-set/` claims are the regenerated set's to confirm.

### [The agents column — the record fixtures' drive](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md)

Fix. The dashboard's tests derive the running set from stores their fixtures write by hand
(`tests/dashboard/conftest.py`'s `store`), and the record fixture set — the records the shipped
capture writes, held to it by the bun suite and read through `devpro/profiler/read.py`
(`tests/profiler/test_record_fixtures.py`) — reaches no dashboard test. The defect the new case
fails on: a record shape the real capture writes but the hand-built stores do not — an
acknowledgment's fields, an idle-only store, a discovery's record — stands in or drops from the
served board's `agents` against what the leaf states, and no dashboard test fails. The change: one
test module under `tests/dashboard/` whose stores are copies of the fixture set's files (`capture`
for the running dispatches, `close-set` for the closes), served by the dashboard the existing
fixtures serve, and read twice: the dispatches the set's opens name and no close ends stand in the
payload's `agents` while it serves, and the set's closes drop them at the next poll. Copying the set
whole brings `close-set/`'s two parents with it, each acknowledging the child its store closes; a
store-less child inside its `START_GRACE_MS` is no candidate, so neither parent is one. `read.py`
reads the set at its own age: `a-child` runs again, its resume (00:01:22) standing past its
discovery (00:01:19), while `b-child` is ended — its store holds the resolver's discovery
(00:01:19) and then, in file order, the reconciliation's `ended` at the newer moment (00:01:20);
both are close members, no resume follows either, and the discovery alone closes it, the newer
`ended` changing nothing. The served board derives the same set every poll — the derivation reads
the records alone, the poll's clock reading nothing — so the assertion is the ids the set expects,
stable across the polls. The payload is what the
board page's script draws its cards from; the page's own rendering is the live half. The live half
is a pass over this repository's own dashboard (`just dev-dashboard`), its polls the first half,
the owner's judgment the second: a dispatched agent's card appears while the agent runs, and is gone
once the card's own record ends it — a killed child's, its store's discovery, within a resolver
cycle of that discovery. The leaf stays true: the drive confirms it and changes nothing it states.

### [The agents column — the card's identity](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md)

Fix. The leaf's rule is the card's identity: one card per dispatch of an agent that is working now,
the card showing the agent's name, the child's model, the session that dispatched it and the link —
and a session's own records are not an agent: the agent card belongs to the child the dispatch
record names. During this plan's run the board rendered the dispatching session as a running agent
card: the card whose name and model were the last dispatch's (shell-dsl-coder, DeepSeek) carried
the dispatching session's own id (`ses_dd5e5cb0…`) as its identity line, and the store behind that
id is the main session's, its records the session's own tool calls. The mechanism the record shapes
permit, both halves of the join: the card renders the dispatching session's id as an identity line
(`board.js`'s `dispatchCard` prints `dispatch.session` bare, under the name), and the derivation
opens a dispatch from any record carrying `child_agent_id` (`read.py`'s `_dispatched`, the
identity joined through `_children` and `child_episodes`), whose child id the opencode capture
takes from the dispatching call's result's top-level `sessionID` (`childSessionOf`,
`profiler.ts:272-284`) without checking it differs from the dispatching session's — so a
self-naming acknowledgment opens a dispatch whose child is the dispatcher itself, running while the
dispatcher's own run is open: its idles with background work listed end no episode, and the
resolver never discovers it, the host's list holding the session. The card the board drew was the
dispatching session wearing its last dispatch's identity.

The fix, on both sides of the join. The card's identity line is the dispatch's own identifier — the
child the dispatch record names — and the dispatching session, which the leaf keeps on the card, is
named as the dispatching session, never as the identity line. And the record cannot carry the
mis-join, at every site that joins identity by child id — the sites are separate reads, so the rule
is stated at each, not once: the capture's child read treats the dispatching session's own id as a
miss, recording `child_agent_id: null` and naming the miss on stderr as `childSessionOf`'s no-id
probe names one today (`profiler.ts:278-284`); `_dispatched` opens no dispatch whose
`child_agent_id` names the record's own `session` (`read.py:294-336`); the session page's child
join, `dispatch_child` as `_child_page` and `depth_children` read it (`read.py:615-670`), renders
no self-naming record's child — the same mis-join the board shows, on the session page
(`read.py:669`); and `dispatcher_of`'s hue read, keyed by the child's session id off the
dispatcher's records (`read.py:706-716`), reads no hue for a self-naming key — so the board's card,
the session page's renderer and the hue join close together, one rule at its sites. The leaf stays
true: the fix makes the code hold it.
