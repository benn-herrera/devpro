# The zombie resolver's home is the host: the plugin resolves, the board reads

From the accepted design `ACTIVE_DESIGN.md`: the change is one atom — the plugin's resolver and the
board server's revert land in one commit, so the stores never hold a second writer — and one
package carries it.

## Status

| Package | State | Rating | Lifetime | Done-line |
| --- | --- | --- | --- | --- |
| B5 | landed: `1e098045` | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| R1 | in progress: three review seats running — synthesis into `ACTIVE_PLAN_REVIEW.md` after | expert | persistent | `just dev-check-links` |
| R2 | drafted | expert | persistent | `just dev-check-plan` |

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

The items are drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands: work packages
under this section, one per root-cause group, each with its own ID, status-table row, rating and
one-commit close; the plan lands once the last item's row is `landed`.

### R2 Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.

The work, in the rule's order: a `devpro-architect` dispatch drafting the section's items from
`ACTIVE_PLAN_REVIEW.md` — work packages under this section, one per root-cause group, each with its
own ID, status-table row, rating and one-commit close — then one `devpro-prompt-engineer` usability
review over the drafted items together, the revision applied, and each item's row set by its state.

Rating: expert. Lifetime: persistent.
