# The zombie resolver's home is the host: the plugin resolves, the board reads

From the accepted design `ACTIVE_DESIGN.md`: the change is one atom — the plugin's resolver and the
board server's revert land in one commit, so the stores never hold a second writer — and one
package carries it.

## Status

| Package | State | Rating | Lifetime | Done-line |
| --- | --- | --- | --- | --- |
| B5 | landed: `1e098045` | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| R1 | landed: synthesis in `ACTIVE_PLAN_REVIEW.md` from three seats' reviews | expert | persistent | `just dev-check-links` |
| R2 | in progress: B6 dispatched; B7–B9 dispatchable in the section's serial order | expert | persistent | `just dev-check-plan` |
| B6 | landed: `8851f481` | mechanical | persistent | `just dev-check-design-deltas-applied`, `just dev-check-links` |
| B7 | landed: `96267257` | expert | shipped | `just test profiler`, `just lint`, `just lint-runner-typescript`, `just dev-check-links` |
| B8 | landed: `8d837e31` | mechanical | shipped | `just test profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| B9 | in progress: dispatch running on its own model | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-design-deltas-applied`, `just dev-check-links` |

### B5 The resolver's home is the host: the plugin resolves, the board reads

Takes the two ARCHITECTURE delta entries' pairs —
[the-opencode-capture](ACTIVE_DESIGN.md#the-opencode-capture) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column) — and is held to the leaves by
[the-opencode-capture](ACTIVE_DESIGN.md#the-opencode-capture-1) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column-1) (Code delta, pairless). One package: the
entries share `devpro/harnesses/resources/opencode/profiler.ts`, the board server and the two
leaves, and one commit closes them together. The deltas-applied run taken before the package reads
the two ARCHITECTURE pairs `pending`; taken at its end, both `landed`.

Scope, in files and symbols:

- `devpro/harnesses/resources/opencode/profiler.ts` — the resolver beside the reconciliation: a
  timer the plugin's `setup` sets, the cadence a named constant of the file's — its value the
  executor's call, nothing pinning it: the tests call the resolver directly, and the leaf states
  the cadence's role, not a numeral — and the timer unref'd, the plugin holding no host process
  open. The tick runs the resolver, exported beside the default plugin export so the runner's
  direct call is the tick observed — one pass, one discovery per omission. Its candidates come
  from a scan of the stores under its own store root, `.profiler-opencode/`: acknowledgments
  without closes, the started-store guard read from records (`open()`, `profiler.ts:949-954`),
  stateless across restarts — a zombie stays discoverable until the day a close reaches it, so
  resolution heals after the fact — the scan's cost bounded by the digest trick `_snapshot`
  (`server.py:66`) already uses, mtime digests, only changed stores rescanned; the `dispatched`
  state the idle reconciliation computes (`profiler.ts:878-880`) is that reconciliation's input,
  not the resolver's. Its active-map read is
  `sessionsEnded`'s (`profiler.ts:247-270`), reused: `ctx.session.active.call()` on the plugin's
  own Context. The discovery event goes into each candidate the map omits: the record the leaf
  states, `v` at the file's `SCHEMA_VERSION` (`profiler.ts:68`), `harness`, `session`, `at` the
  comparison's moment — no tool, no model, no agent type, no duration. A failed read discovers
  nothing.
- `devpro/kanban/server.py` — the revert to a pure reader: the `resolver` import (`server.py:44`),
  the `_resolve_or_report` call in `_poll` (`:228`) and `_resolve_or_report()` itself (`:236-248`)
  with its write-triggered re-read leave; the store watch surfaces the plugin's write and the
  panel's next read sees it — no second read in the poll.
- `devpro/profiler/resolver.py` — removed whole: `resolve`, `host_active` and `HOST_URL` die with
  the board wiring. `read.py`'s reader side stands as landed — `DISCOVERED` in `CLOSES`
  (`read.py:163`), `child_episodes` (`read.py:56-84`) filling from no discovery event, the earliest
  close the read takes — and the one comment naming the dying module is re-pointed (`read.py:52`,
  "`resolver.py`'s `DISCOVERED`" naming the plugin's mechanism).
- The tests reshaped to the host-side form:
  - `tests/profiler/test_stores.py` — the two resolver unit tests,
    `test_the_resolver_discovers_the_running_child_the_host_omits` (`:265`) and
    `test_the_resolver_excludes_a_child_whose_store_holds_no_record` (`:301`), move to the contract
    runner's TS side, where the plugin's logic is tested; the module's `resolver` import (`:10`)
    leaves with them. Their defect is the landed form's own: the host read polls the loopback URL
    `HOST_URL` (`resolver.py:27`) names, a port the host no longer serves, so no discovery is ever
    written and the ghost stands while the host holds no such session. The excluded-store case's
    shape changes with the side: the TS side's `open()` admits an idle-only store, so the moved case
    asserts `c1` — no store — is no candidate, and `c2` — an idle-only store — is one, the map
    omitting it and the discovery written. The reader-side tests stand unchanged:
    `test_a_discovery_event_closes_a_dispatch_the_records_close_nothing` (`:205`) and
    `test_the_earliest_close_is_the_one_the_read_takes` (`:235`) — B1's landed loop closure.
  - `tests/profiler/profiler_contract_runner.ts`, driven by `tests/profiler/test_capture.py` — the
    runner calls the plugin's resolver directly with a stand-in active map and clock: the omitted
    candidate gains the discovery record; the named one and the failed read gain none.
  - `tests/dashboard/test_board_panel.py:487` — `test_the_resolver_closes_the_ghost_the_board_reads`
    re-points to the reader's close: the discovery record written into the child's store the way
    `test_stores.py:223-230` writes it, one board-poll iteration, the column drawing no card — and
    asserts the poll wrote no discovery record, only read one: the revert's observable, the plugin
    the stores' writer.
  - `tests/profiler/test_tree.py:193, 198` — the two docstrings naming "the resolver" as the
    discovery's writer re-point to the plugin's mechanism; the board-side reading they describe
    leaves with `resolver.py`.

The tests that must fail before the fix, named by case:

- `test_the_plugin_resolver_discovers_the_child_the_active_map_omits`
  (`tests/profiler/test_capture.py`, the file's `clauses.TEST_PRECONDITION` style naming the defect
  the test fails on — the plugin exports no resolver, so the call raises and no `discovered` record
  is written): the contract runner imports the shipped `profiler.ts`, writes an opener store for
  `c1`, calls the plugin's resolver with the stub context whose `session.active` answers a map
  omitting `c1` and a fixed clock, and reads the store back — the discovery record of the accepted
  shape, its `at` the clock's, one discovery for the one omission.
- `test_the_plugin_resolver_discovers_nothing_for_a_named_child_or_a_failed_read` (beside it, one
  runner run, the same precondition — the absent export): the child the map names and the failed
  read each gain no discovery event. The empty-store branch is the moved excluded-store case's, not
  this test's.

Facts, each with the command run and its answer, or the quoted line:

- `curl -s -m 2 http://127.0.0.1:4096/session/active` → connection refused, exit 7; a server
  answers on `http://127.0.0.1:49374/session/active`, exit 0 — the hardcoded `HOST_URL`
  (`devpro/profiler/resolver.py:27`) polls a port the host no longer serves, so `host_active` has
  failed on every poll and the resolver's safe path — a failed read discovers nothing — has made it
  a permanent no-op.
- Quoted, `profiler.ts:260-264` — the reconciliation's in-process read:
  `(ctx.session as unknown as { active?: () => Promise<unknown> }).active` then
  `reply = await active.call(ctx.session)` — no HTTP and no URL. The declarations are the narrower
  surface the file already documents (its lines 250-252), and `just lint`'s `bunx tsc` over the
  shipped resources is the bar the resolver's TypeScript passes.
- `grep -n "TRACE_HARNESSES" devpro/profiler/values.py` → `:25`,
  `TRACE_HARNESSES = ("claude", "opencode")`, and the landed resolver's disjoint compares the
  running set — claude dispatches included — against the opencode host's map alone, writing into
  the store `_trace` computes (`resolver.py:79-82`, `.profiler-claude/<id>.jsonl` for a claude
  dispatch): every running claude dispatch a zombie, the claude capture's live store written into.
  The plugin's scan is scoped to its own store root, `.profiler-opencode/`, so the host-side form
  cannot reach a claude store — the scoping the design's opening states.
- Quoted, `server.py:68-71` — "A watched directory — an activity capture's store — is digested from
  its entry listing's stat data alone, each `.jsonl` entry's name, modification time and size, never
  a record's bytes ... and the poll pays one listing per store, whatever the sessions' count" — the
  digest trick the scan rides, so only changed stores rescan.
- `git grep -n "resolver" devpro/kanban/server.py` → `:44` (the import), `:228` (the call in
  `_poll`), `:236-248` (`_resolve_or_report`) — the wiring that leaves.
- `git grep -ln "resolver" -- devpro tests` → `devpro/kanban/server.py`,
  `devpro/profiler/read.py`, `devpro/profiler/resolver.py`, `tests/dashboard/test_board_panel.py`,
  `tests/profiler/test_stores.py`, `tests/profiler/test_tree.py` — the removal's reference search;
  `test_tree.py`'s two hits are docstring mentions of the discovery event, no symbol import, and
  they are re-pointed in scope; `tests/test_install_target.py`'s "resolver" is the install-target
  resolver, unrelated.
- The plugin's record construction carries the shape the discovery needs — `SCHEMA_VERSION`
  (`profiler.ts:68`) and `eventRecord`'s `v`/`harness`/`session`/`at` fields, `at` ISO-8601 — the
  resolver's record the executor's construction to the leaf's shape, `eventRecord` reused or a
  narrower writer, either serving the leaf's "an event and no tool".
- The board caches no derivation and the stores are watched as directories
  (`the-agents-column.md`'s "the two store directories watched as directories, not their records
  one by one"), so the plugin's write surfaces within the panel's poll without the write-triggered
  re-read.

Rating: expert — the resolver's move is one mechanism's semantics beside the capture's
reconciliation. Lifetime: shipped. One commit closes the package — the plugin's resolver, the
server's revert, the module's removal, the tests and the pairs' application together, committing
only its own paths.


### R1 Post-plan review

The plan holds a shipped package (B5), so the post-plan review runs. Reviewers, one per domain the
plan changed substantively: the project's coder agent (the TypeScript and Python changes),
`devpro-architect` (the two ARCHITECTURE leaves and the resolver's structure changed), and
`devpro-prompt-engineer` (the project documents changed). No README or human-facing guide changes,
so no `devpro-tech-writer` seat. The reviewers are given the project documents and
`ACTIVE_DESIGN.md`, not this plan; each writes their own review in the scratch directory,
independently, and the session synthesizes them into `ACTIVE_PLAN_REVIEW.md` — de-duplicated and
reconciled, no approval waited for between the last report and the write-up. The review document is
never diced, and is deleted in the commit that lands the plan.

Rating: expert. Lifetime: persistent.

## Post-plan burndown

The items are drafted from `ACTIVE_PLAN_REVIEW.md`, the synthesis of the three seats' reviews of B5
(`1e098045`): work packages under this section, one per root-cause group, each with its own ID,
status-table row, rating and one-commit close; the plan lands once the last item's row is `landed`.
All four items follow the expedited fix pass's commit, landed as `48e235ef` — the code half of C-1
ran as that pass under the finding, B6 states that hash as the code half's evidence, and B7, B8 and
B9 edit the function, the comments and the line ranges it moved. Each item is one commit, its
lifetime the status row's, and they dispatch in this section's order: B6, then B7, then B8, then
B9. B5's scope citations are dated at `1e098045` — `open()` at `profiler.ts:949-954`, `dispatched`
at `:878-880`, and the scan's cost stated as only-changed-stores — and this section's items are
what correct them: B6 the ranges and the rule, B8 the coinage. `dev-check-design` reads the two
ARCHITECTURE pairs' historical froms `from not found` — the applied pairs' documented state, no
item's to fix.

Nothing drafts from the host-observation questions — the `session.active()` drop timing, the
restart discover-everything question and the interval value's behavioural probe (N-7) — they need a
host observation or the owner's word. Held with them, the standing owner items: the record coinages,
the SPEC second-writer clause, the capture leaf's trigger sentence — as `ACTIVE_PLAN_REVIEW.md`'s
closing section records them.

### R2 Post-plan burndown

The items B6–B9 are drafted above from `ACTIVE_PLAN_REVIEW.md`; the placeholder's condition is met,
the review having landed. The ticket's remaining work: one `devpro-prompt-engineer` usability review
over the drafted items together, the revision applied, and each item's row set by its state.

Rating: expert. Lifetime: persistent.

### B6 The digest skip's leaf and design-fact half (C-1)

The finding: the scan's digest skip gated the map comparison on store changes — a child the map
named at its last tick, or killed more than one `RESOLVE_MS` after its last store write, was never
re-consulted, the ghost surviving until a host restart against the leaf's cadence bound
(`the-opencode-capture.md:72-74`) and its own discoverability statement (`:77-79`). The coder seat
probed it (tick 1 named, tick 2 omitted, tick 3 no discovery); the owner confirmed it live — the
zombie card persisted across a reinstall and a fresh server.

The code half ran as an expedited fix pass under the finding, landed as `48e235ef`; the tree
carries it, with the line ranges this item corrects below. The commit is the code half's evidence,
and this item's leaf and design half applies after it — the leaf never describing code that is not
there.

Scope, in files:

- `ACTIVE_DESIGN.md` — the `the-opencode-capture` ARCHITECTURE pair's Becomes-block: the scan
  sentences replaced with the adoption rule, verbatim: "takes its candidates from a scan of the
  opencode stores it owns — the children acknowledged without a close, the started-store guard read
  from records, the scan scoped to its own store root — and consults the active map for every open
  store each tick: the digests cache the scan's reads alone, adopted where the pass decided — a
  discovery written, or the store read as closed — and a store the map names stays unstamped,
  re-read and re-decided the next tick." The design's Code body's mitigation fact
  (`ACTIVE_DESIGN.md:174-175`) corrected to the same rule: the digests cache the scan's reads alone
  and never gate the map comparison — and the body's stale `profiler.ts` line ranges corrected to
  the tree the commit leaves: `open()`'s `:949-954` → `:1036-1041`, `dispatched`'s `:878-880` →
  `:965-967`.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md` — the corrected Becomes
  applied over `:75-77` as it stands; the statelessness sentence following stands.

Facts, each with the command run and its answer, or the quoted line:

- The defect, `ACTIVE_PLAN_REVIEW.md:17-19`: the digest skip gated the map comparison on store
  changes — a child the map named at its last tick, or killed more than one `RESOLVE_MS` after its
  last store write, was never re-consulted.
- Quoted, `profiler.ts:716-720` as `48e235ef` leaves it — `scanned.clear()`, then
  `for (const file of candidates) { if (ended.has(basename(file, ".jsonl")) || !open(file))
  scanned.set(file, digest.get(file)!) }` — a digest adopted where the pass decided: a discovery
  written, whose append re-stats the file, or a store read as closed; a file the map named, and one
  omitted but no candidate, left out, so the next tick re-reads and re-decides it.

No failing-before test of this item's own: its edits are the leaf's and the design's; the code
half's reshaped runner cases pin the tick sequence.

Rating: mechanical — the replacement sentence is stated verbatim and every edit enumerated.
Lifetime: persistent — the leaf and the design are tracked documents.

### B7 The scan's candidacy: the reader's close-set and the children acknowledged (W-1, W-2)

One mechanism serves both findings: the scan's candidacy rule. The direction, settled for this
item: the plugin consults the reader's close rules. The warrant: the record medium carries one
close-set and the leaves state the reader's — the agents column's closes paragraph and the
resolver's own "one already closed writes no second close" — while the review left the call to the
owner; this item takes the consult-the-reader form, and the owner may reverse it, which re-shapes
the item to a pinned divergence. The two-scanners architecture's drift guard is the suites, not a
second definition of closed.

Scope, in files and symbols:

- `devpro/harnesses/resources/opencode/profiler.ts` — `isClose` (`:1044-1046`) widened to the
  reader's close rules: `ENDED` and `DISCOVERED` as `read.py:163`'s `CLOSES` carries them, the
  latest empty-background idle, and the last-record rule — a store whose last record is an idle is
  closed whatever the idle listed (`read.py:56-84`'s rules, re-derived from records). The widened
  `isClose` is the file's — `open()` gates both the resolver's candidacy (`:693`) and the idle
  reconciliation's (`:968`) — so the reconciliation's candidacy narrows with it, and the runner
  pins the narrower set on the reconciliation side: an idle-only store the idle listing names gains
  no second `ended`. `open()`'s candidacy (`:1036-1041`) scoped to the children acknowledged — a
  store is a candidate only where an acknowledgment record names its id, a dispatching session's
  own store no candidate.
- `tests/profiler/profiler_contract_runner.ts`, driven by `tests/profiler/test_capture.py` — the
  idle-only case re-pinned and the parent-store case pinned, as the failing-before tests below
  state them.
- No leaf change: the leaves already state both halves — "the children acknowledged without a
  close" (`the-opencode-capture.md:75-76`) and the close-set the reader reads
  (`the-agents-column.md:14-22`); the code moves to the leaves, and the leaf and the code agree
  after.

The tests that must fail before the fix, named by case:

- the re-pinned idle-only case (`tests/profiler/test_capture.py`, the file's
  `clauses.TEST_PRECONDITION` style naming the defect — the plugin's `isClose` counts `ENDED` and
  `DISCOVERED` alone, so a store the reader's last-record rule closes stands open to the scan and
  receives a false `discovered` record): an idle-only store, the map omitting the child — the
  resolver writes none. Fails today: the landed suite pins the discovery the move flipped.
- the parent-store case (the same run, the same style — the defect: the scan's candidates are every
  open store in the root, the leaf's "children acknowledged" read wider than written): the parent
  store's records, named — an acknowledgment record, `tool: "Agent"` and `child_agent_id: "c1"`,
  the return's; one empty-background idle, `event: "experimental.idle"`, `background: 0`; no
  `ENDED` and no `discovered` — while the child store the acknowledgment names carries its own
  close, and the map omits the parent. The resolver writes no discovery keyed to the dispatcher's
  id. Fails today: the discovery is written, the parent's store standing open to the scan.

Facts, each with the command run and its answer, or the quoted line:

- Quoted, `read.py:56-84` — `child_episodes`' two rules the widening adopts: the latest
  empty-background idle is the episode's end (`record.get("event") == IDLE and ... not
  record.get("background")`), and the last-record rule (`records[-1]` an idle ends the child
  whatever it listed).
- Quoted, `read.py:272-280` — the close-set's assembly: `closes` from the `CLOSES` events plus the
  episode map's ends, and `_reopened` keeping a close older than the latest resume from ending —
  the rules the plugin's guard re-derives from records alone.
- Quoted, `profiler_contract_runner.ts:282-294` — the runner's `s-parent` store today: six
  acknowledgment records, an empty-background idle, a `discovered` close — no case where a parent's
  store stands open and the map omits it, which is why the parent-store case is new.
- `grep -n "isClose(\|open(" devpro/harnesses/resources/opencode/profiler.ts` → `isClose` defined
  at `:1044`, called by `open()` at `:1038`; `open()` called at `:693` (the resolver's candidacy),
  `:720` (the adoption loop) and `:968` (the idle reconciliation's) — the widened rule's blast
  radius, both callers pinned.

Rating: expert — the close-set's re-derivation in TypeScript is one semantics beside the reader's.
Lifetime: shipped. Done-line: `just test profiler`, `just lint`, `just lint-runner-typescript`,
`just dev-check-links`.

### B8 The record's wording set (W-3, W-4, N-1–N-6)

One package of corrections, each the substitution stated. The leaf sentences ride the design pairs —
both ARCHITECTURE pairs' Becomes-blocks corrected in this commit and their corrected text applied:
the observable is the leaf carrying the corrected Becomes verbatim, `the-opencode-capture.md:70-79`
and `the-agents-column.md:22-33`, with the before-and-after greps the done-line states; the deltas
verb is the regression gate behind that, not this item's measure.

Scope, in files:

- `ACTIVE_DESIGN.md` and `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md` —
  pair 1's Becomes corrected and applied. N-1's sentence replaced whole: "the zombie resolver — the
  plugin's second writing mechanism beside the idle reconciliation — discovers it." (the leaf's own
  line-limits section, "The Python capture has no such repair", and `capture.py` name the Python
  capture as a store writer). N-3's guarantee matched to the mechanism: "the timer keeps the cadence
  as the host keeps timers — a tick that fires late runs its pass whole, and the cadence is the
  bound on how long a ghost survives on the board" replacing "a missed tick is caught on the next".
  The bracket sentence added beside the sentence it refines — the one ending "an exclusive outer
  bound on the true termination time, which is not and cannot be known" — the owner's observation
  this session, recorded in the burndown dispatch as the sentence's words' source: "The true
  termination lies in the bracket the child's last record's `at` opens and the discovery's `at`
  closes — a cadence's width for a discovery made while the host is live, as wide as the zombie's
  unrecorded quiet for one the records reach late; honest at every width, the discovery event marked
  and the joins never reading it as termination data." The `at`'s spelling read "the comparison's
  own moment" wherever the stamping is named (N-5).
- `ACTIVE_DESIGN.md` and `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — pair 2's
  Becomes corrected and applied: the discovery-close sentence scoped (`:22-25`) — "Where the records
  close nothing under opencode — a store written under no reconciliation, or one no further record
  reaches — the dispatch ends at the discovery event the zombie resolver writes; the resolver writes
  the opencode stores alone, the claude stores' closes the claude records' own" (W-3); the
  candidate-set attribution moved to the scan (`:27`) — the reader computes no candidates, the
  resolver's scan does (W-4); "one resolver cycle" defined at first use (`:32`) — one resolver cycle
  is the interval between two of the resolver's ticks: the reconciliation's close and the
  discovery's can stand no closer together than one cycle, and the board's poll, re-deriving the
  running set every poll, sees a discovery's write within one (N-4).
- `devpro/harnesses/resources/opencode/profiler.ts` — `sessionsEnded`'s comment (`:247-252`) states
  its two callers' distinct uses: the idle reconciliation reads the map to write `ended`, the
  resolver's tick to write `discovered` — one map, two closes; `isClose`'s `DISCOVERED` branch
  carries the reconciliation-suppression comment — why a closed store is no candidate (N-2).
- `devpro/profiler/read.py` — the zombie resolver named once (`:50`) and its other two mentions
  (`:162`, `:260`) referencing it (N-5).
- `tests/dashboard/test_board_panel.py:499` — the fixture carries `event: "discovered"` where it is
  defined, the shape stated once and `:508`'s splice gone; `tests/profiler/test_tree.py:192` and
  `tests/profiler/test_stores.py:204` — the docstrings distinguish the limbs they pin, the
  close-set's membership and the episode map's exclusion of one record (N-5).
- The before-and-after greps, the item's own observation: `grep -rn "only writer\|digest trick\|missed tick" PROJECT_DOCS/ARCHITECTURE/harness-profiler/` answers hits before and nothing after, and `grep -rn "comparison's" PROJECT_DOCS/ARCHITECTURE/harness-profiler/ ACTIVE_DESIGN.md` answers only "the comparison's own moment" after.

No failing-before test: the corrections state what the mechanisms and records already are, and the
fixture's shape is assertion-neutral.

Rating: mechanical — every edit is the substitution or the verbatim sentence stated. Lifetime:
shipped — the plugin's resource file carries the comment changes. Done-line: `just test profiler`,
`just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-links`.

### B9 The discovery record names its bracket class

The owner's decision from the review's host-observation questions: the synthetic `discovered` event
carries a field distinguishing discovered-in-session from discovered-post-hoc — the bracket's width
class on the record, not merely derivable from timing.

Semantics: in-session — the host held the child's session at the discovery, the bracket a cadence's
width; post-hoc — the host has no memory of the session, a restart or a session boundary sitting
between the child's end and the discovery, the bracket as wide as the zombie's unrecorded quiet.
The field names which bracket class the record carries — `in-session` or `post-hoc` — composing
with the bracket sentence B8 lands beside the outer-bound sentence.

Scope, in files and symbols:

- `devpro/harnesses/resources/opencode/profiler.ts` — the object `resolveDiscovered` builds at
  `:704` gains `discovery`, values `"in-session"` and `"post-hoc"`, the two values named beside
  `DISCOVERED` as `ENDED` is (`:634-646`). The discriminator: the resolver runs in the host, so the
  host's own session list decides — the child's session still held by the host at the discovery,
  in-session; otherwise post-hoc. The declared surface is `ctx.session.list()`
  (`client.d.ts:246`; `SessionDomain` picks `"list"`, `session.d.ts:214`), read through the same
  narrowing `sessionsEnded` uses — a cast to `{ list?: () => Promise<unknown> }` on `ctx.session`,
  called the way `sessionsEnded` calls `active` (`:257-262`) — and the executor's check is the
  returned shape, not the search for it. The active map is no discriminator — every discovered child
  is absent from it by the zombie condition — and a session list that cannot be read discovers
  nothing, as the active map's failure does: the file's failed-read rule (`:659-663`).
- The schema call: `SCHEMA_VERSION` bumps 4 → 5 in both homes moving together —
  `devpro/profiler/values.py:18` and `profiler.ts:68` — per the schema leaf's rule
  (`the-operational-context-stamp.md:41-43`). The reason: the durable stores hold schema-4
  `discovered` records without the field from B5's live run, and one numeral must not name two
  shapes of one event. The carriers, the search and its answer:
  `grep -rn '"v": 4\|v: 4\|\["v"\] == 4\|SCHEMA_VERSION = 4' tests devpro --include="*.py"
  --include="*.ts"` (no `__pycache__`) → 40 sites in nine files and the two constants —
  `test_stores.py` 20, `test_capture.py` 8, the two `conftest.py` files 4,
  `profiler_contract_runner.ts` 3, `test_tree.py` 2, `test_board_panel.py` 1, the two constants 2 —
  and every one moves: the numeral names the schema the records carry, the reader is inert to `v`,
  and one uniform substitution is the one an executor verifies by re-running the grep against 5.
- The reader side is inert: the close-read reads `event`, `session`, `harness` and `at` and stays;
  the joins never read the discovery event; no `read.py` change. The design's record-shape sentence
  — the Code body's "The record it writes is the leaf's, `v` at the file's `SCHEMA_VERSION`
  (`profiler.ts:68`)" — gains the field, and the `the-opencode-capture` pair's Becomes carries it
  into the leaf, the bracket sentence gaining the class's name.

The test that must fail before the fix, named by case:

- `test_the_discovery_record_names_its_bracket_class` (`tests/profiler/test_capture.py`, the file's
  `clauses.TEST_PRECONDITION` style naming the defect — the discovery write path carries no
  `discovery` field, so the record cannot say which bracket it bounds): the runner's discovered
  record carries `discovery` — the stub host holding the child's session answering in-session, a
  stub holding none answering post-hoc, and a host whose session list cannot be read writing no
  discovery at all, the file's failed-read rule (`profiler.ts:659-663`). Fails today on the write
  path: the object `resolveDiscovered` builds carries no `discovery` field and the numeral pins 4.

Rating: expert — the discriminator's host surface is the executor's to verify, and the schema call's
pins span both carriers. Lifetime: shipped. Done-line: `just test
profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`,
`just dev-check-design-deltas-applied`, `just dev-check-links`.
