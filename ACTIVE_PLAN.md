# The record's closes without a map: the idle's own array and the host's held list

From the accepted design `ACTIVE_DESIGN.md`: the dead map read — `sessionsEnded`'s — leaves the
plugin, the idle's own `background` array and the host's held list close in its place, and the
resolver's first pass runs at startup; one mechanism change, and one package carries it, the two
leaves and the plugin's file moving together.

## Status

| Package | State | Rating | Lifetime | Done-line |
| --- | --- | --- | --- | --- |
| B10 | landed (in the commit naming it): the map read leaves, the idle's array and the held list close in its place, the startup pass runs; the runner fixture settled | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| R1 | drafted | expert | persistent | `just dev-check-links` |
| R2 | drafted | expert | persistent | `just dev-check-plan` |

### B10 The map read leaves: the idle's own array, the host's held list, the first pass at startup

Applies [the-opencode-capture](ACTIVE_DESIGN.md#the-opencode-capture) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column) (ARCHITECTURE delta), held to the leaves by
[the-opencode-capture](ACTIVE_DESIGN.md#the-opencode-capture-1) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column-1) (Code delta, pairless). One package: the
map-read replacement and the startup pass touch one function, one timer and one suite, and the
startup pass's evidence needs the held-list discovery working — sequencing them apart buys nothing.
The startup pass is what clears the post-hoc backlog at boot — the board clean within seconds of the
host starting. The deltas-applied run taken before the package reads the two ARCHITECTURE pairs
`pending`; taken at its end, both `landed` — the done-line's deltas-applied run is the one taken
after the application.

Scope, in files and symbols:

- `devpro/harnesses/resources/opencode/profiler.ts`:
  - `sessionsEnded` (`:274-296`) deleted whole — the `active` narrowing and its probes leaving with
    it; the live host's `ctx.session` exposes no `active`, as the debug sink's captured keys state.
  - The reconciliation (`reconcile`, `:1046`): no map read — the `sessionsEnded` call (`:1061`)
    leaves, and the `closed` set becomes the candidates the idle's own `background` array does not
    name, the failed-read arm leaving with the read while the local the write loop reads stays; the
    close set's scope is the idle's own session's acknowledged children, the acknowledgment set the
    session's store carries — a running grandchild, a child of a child, is outside this close's
    reach; what an array item names is `backgroundSession`'s (`:1097`) shape, a `subagent` item the
    child session it runs, the others the owning session; an idle carrying no `background` array
    closes nothing and stamps `null`; the started-store guard stands in `open()`'s filter; the
    `ended`'s `at` the idle's own moment; the idle record's stamped count the array's own length, the
    parent's report of its outstanding work, no subtraction. The comment block above (`:1027-1039`)
    rewritten to the array's rule.
  - `resolveDiscovered` (`:738`): the `sessionsEnded` call and its `map-unread` no-pass leave;
    `sessionsHeld`'s answer decides — a candidate the held set does not hold is discovered,
    `discovery: "post-hoc"`; a held candidate is skipped, staying for the idle reconciliation; the
    failed-list no-pass stands.
  - The startup pass: `setup` (`:943`) runs the pass once before the timer's registration (`:950`),
    the interval continuing at `RESOLVE_MS` (`:715`); the pass's failure drops as a tick's does.
  - The debug sink stays: `DEBUG_FILE` (`:70`), `debugSink` set at setup (`:946`) — the mechanism's
    testimony, every silent path keeping its voice; the deleted read's probes leave with
    `sessionsEnded`, and `sessionsHeld`'s success path gains its voice — the sink's post-change lines
    show `pass` or `list-unread`, never `map-unread`; the sink's live record is 15 resolutions, every
    one `no-active-on-ctx` then `map-unread`, zero `sessionsHeld` lines — the read the resolver now
    depends on has never been observed to answer, and the post-change sink is its first witness.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md` and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — the pairs' application. On the
  agents-column leaf the pair's Becomes explicitly replaces the superseded map-read sentence — "the
  reconciliation's window is one resolver cycle, the discovery its backstop" (`:32-36` as it stands):
  under the array rule both closes can be written by the same parent, and the replacement states the
  order the mechanisms actually keep — the earliest rule reading whichever fires first, the bracket
  the discovery's record names.
- The record: unchanged shape, the schema staying 5 at both homes; the `discovery` field's classes
  map onto the two mechanisms — stated in the design and carried by the leaf.
- The tests reshaped: the runner's `active` stand-in retires (its comment and variable at
  `profiler_contract_runner.ts:41-50` with it), the stub's `list` the held-list input, and the
  reconciliation cases fire idles whose arrays decide; the suite's one reconciliation case,
  `test_the_capture_closes_the_child_the_hosts_active_map_omits` (`test_capture.py:816`), is retired
  by the reshape — named here so the new cases do not stand beside a dead one;
  `test_an_opencode_dispatch_ends_at_the_captures_ended_record` (`test_stores.py:279-297`) is out of
  scope — it pins the reader's `ended` close and does not move; and the map-based defect statements
  in `tests/profiler/test_capture.py:591-597`, `:647-657` and `:750-768` are rewritten to the array
  and held-list form their cases now pin.
- `devpro/profiler/read.py` — the comments describing the map-based `ended` rule rewritten to the
  array rule, the close-set's code unchanged: the `ENDED` constant's comment (`:46-48`), the
  `DISCOVERED` comment's map clause (`:50-53`) and the `_ended` docstring's (`:258-262`).

The tests that must fail before the fix, named by case:

- `test_the_reconciliation_closes_the_child_the_idles_own_array_ends`
  (`tests/profiler/test_capture.py`, the file's `clauses.TEST_PRECONDITION` style naming the defect —
  the reconciliation's close consulted a map the live host's context never exposed, so every idle's
  close has been silently dead; the sink's reconciliation-only `no-active-on-ctx` lines, carrying no
  `map-unread` sibling, are the field's witness): the fixture's stub carries no `active` at all — the
  live sink's captured keys — and fires the idle whose `background` array is empty, the idle's count
  0; the parent's store holds an acknowledgment naming `c1`, `c1`'s store a call and no close: the
  child's store gains the `ended` record. Fails today: the reconciliation consults `sessionsEnded`,
  whose narrowing answers null on this fixture — the stub carrying no `active` — and on the live host
  alike, and closes nothing.
- `test_the_resolver_discovers_the_child_the_host_does_not_hold` (beside it, the same style — the
  defect: the resolver's pass gated on the same dead map read, exiting before any bracket could be
  read): the fixture drops the `active` stand-in entirely — the map cannot discriminate what cannot
  be read — and the held list's answer is the case: the stub's `list` omitting an acknowledged open
  child, the discovery written, `discovery: "post-hoc"`; the stub's `list` holding a second
  acknowledged open child, none written — it stays for the idle reconciliation. Fails today on the
  first half: the pass exits `map-unread` before the held list decides.
- `test_the_resolvers_first_pass_runs_at_setup` (the same style — the defect: the plugin's setup
  registered the timer and ran no pass, so the post-hoc backlog waited one `RESOLVE_MS` at best):
  the same active-less fixture — the stub's `session.active` absent, the live sink's captured keys,
  and its `list` omitting an acknowledged open child — setup's own run writes the discovery, no tick
  fired, no interval awaited; the test settles the fired pass the way it settles the reconciliation.
  Fails today on the absent pass: setup registers the timer and runs no pass, and no pass today could
  write it — the stub carries no `active` for a map read to gate on.

Facts, each with the command run and its answer, or the quoted line:

- Quoted, the debug sink's captured keys — the `no-active-on-ctx` line's payload carries `keys`:
  `hook, list, create, get, remove, switchAgent, switchModel, prompt, generate, command, compact,
  synthetic, interrupt, update, move, wait, context, instructions` — no `active`: the read the
  narrowing waits for is not on the object the live host hands the plugin.
- `git grep -n "sessionsEnded\|sessionsHeld" devpro/harnesses/resources/opencode/profiler.ts` →
  `sessionsEnded` defined `:274`, called `:763` (the resolver's pass) and `:1061` (the
  reconciliation); `sessionsHeld` defined `:306`, called `:773` — the deletion's sites and the read
  that stands.
- `RESOLVE_MS = 30_000` (`profiler.ts:715`); the interval registered in `setup` at `:950`,
  `debugSink` set at `:946` — the startup pass runs beside them, before the interval's first fire.
- The declared surface: `client.d.ts:246` declares `list`; `SessionDomain` picks it
  (`session.d.ts:214`); the runtime object carries it (the captured keys) — the held list is declared
  and present, unlike `active`.
- The schema: `SCHEMA_VERSION = 5` at both homes (`devpro/profiler/values.py:18`,
  `profiler.ts:68`) and it stays — the record shape is unchanged; the `discovery` field's classes map
  onto the two mechanisms, stated in the design and carried by the leaf.

Rating: expert — one mechanism's decision sources move, and the reconciliation's array rule and the
held-list filter are one semantics beside the reader's close-set. Lifetime: shipped.

### R1 Post-plan review

The plan holds a shipped package (B10), so the post-plan review runs. Reviewers, one per domain the
plan changed substantively: the project's coder agent (the TypeScript changes), `devpro-architect`
(the two ARCHITECTURE leaves and the resolver's structure changed), and `devpro-prompt-engineer`
(the project documents changed). No README or human-facing guide changes, so no `devpro-tech-writer`
seat. The reviewers are given the project documents and `ACTIVE_DESIGN.md`, not this plan; each
writes their own review in the scratch directory, independently, and the session synthesizes them
into `ACTIVE_PLAN_REVIEW.md` — de-duplicated and reconciled, no approval waited for between the last
report and the write-up. The review document is never diced, and is deleted in the commit that lands
the plan.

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
