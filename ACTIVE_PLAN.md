# The record's closes without a map: the idle's own array and the host's held list

From the accepted design `ACTIVE_DESIGN.md`: the dead map read — `sessionsEnded`'s — leaves the
plugin, the idle's own `background` array and the host's held list close in its place, and the
resolver's first pass runs at startup; one mechanism change, and one package carries it, the two
leaves and the plugin's file moving together.

## Status

| Package | State | Rating | Lifetime | Done-line |
| --- | --- | --- | --- | --- |
| B10 | landed: `9f87c849` | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just lint-runner-typescript`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| R1 | landed: synthesis in `ACTIVE_PLAN_REVIEW.md` from three seats' reviews | expert | persistent | `just dev-check-links` |
| R2 | landed: B11–B17 drafted from the review, the usability round applied, the items dispatched | expert | persistent | `just dev-check-plan` |
| B11 | landed: the sink's `pass` line and the ghost's discovery record on disk — the receipt the live fix produced | expert | shipped | `just test profiler`, `just lint`, `just lint-runner-typescript`, `just dev-check-links` |
| B12 | landed: `534e503d` | mechanical | persistent | `just test profiler`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| B13 | landed: `20205f6a` | mechanical | persistent | `just dev-check-links` |
| B14 | landed: `5f00924b` + the sink wiring settled at `9328fed6` | mechanical | shipped | `just test profiler`, `just lint`, `just lint-runner-typescript`, `just dev-check-links` |
| B15 | landed: `ceb15cfe` | mechanical | shipped | `just lint`, `just dev-check-links` |
| B16 | landed: `844a370d` | mechanical | persistent | `just test profiler`, `just lint-runner-typescript` |
| B17 | landed: `f37d4569` — the run-level ended assertion settled with `ses_runner` | mechanical | shipped | `just test profiler`, `just lint`, `just lint-runner-typescript`, `just dev-check-links` |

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
  - The startup pass: `setup` (`:914`) runs the pass once before the timer's registration (`:939`),
    the interval continuing at `RESOLVE_MS` (`:694`); the pass's failure drops as a tick's does.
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
- `RESOLVE_MS = 30_000` (`profiler.ts:694`); the interval registered in `setup` at `:939`,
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

The items are drafted from `ACTIVE_PLAN_REVIEW.md`, the synthesis of the three seats' reviews of B10
(`9f87c849`): the burndown items one per root-cause group, each with its own ID, status-table row,
rating and one-commit close; the plan lands once the last item's row is `landed`. Each item is one
commit, its lifetime the status row's, and they dispatch in this section's order — B11's proof is the
exception its own item states, taken last, after B17. `dev-check-design` reads the two ARCHITECTURE
pairs' historical froms `from not found` — the applied pairs' documented state, no item's to fix.

Held out, one line each. H-1's class semantics — what `in-session`/`post-hoc` mean once the map read
is gone, the two applied leaves, the design summary and the commit carrying diverging readings, the
`c8`/`c6` fixture case where they diverge — the owner decides, and the leaves and code then state one
reading. The descendant-work question — whether a parent's idle array names a still-running child
whose own subagent work is the item the array surfaces, the declaration's "listed for information
only" clause — the host's answer releases it, and B16's runner case pins the fixture's shape
meanwhile. The standing owner items — the record coinages, the SPEC second-writer clause, the capture
leaf's trigger sentence — as `ACTIVE_PLAN_REVIEW.md`'s closing section records them: future items or
owner decisions, not work this plan folds in.

### R2 Post-plan burndown

The items B11–B17 are drafted above from `ACTIVE_PLAN_REVIEW.md`; the placeholder's condition is met,
the review having landed. The ticket's remaining work: one `devpro-prompt-engineer` usability review
over the drafted items together, the revision applied, and each item's row set by its state.

Rating: expert. Lifetime: persistent.

### B11 The silent-dead proof: the install refresh and the sink's reading (C-1, W-3)

The finding: the live sink holds two probes and nothing else — at the review, 177 lines: 95
`sessionsEnded`/`no-active-on-ctx` and 82 `resolveDiscovered`/`no-pass`; 209 at this drafting
(112 + 97) — while the captured keys show `list` present on the runtime object. Those probe strings
are ones the stale installs write too, so the counts are a dated snapshot of a live file and no fixed
count is durable; the shape is the fact: no `sessionsHeld`, no `pass`, no `tick` line. The landed code
voices `sessionsHeld`'s three null exits and its success exit both — the `ok` line at
`profiler.ts:288`, `debug({ probe: "sessionsHeld", result: "ok", held: held.size })` — so a loaded
copy running the landed file cannot produce this sink. The resolution: the host's loaded copy is
stale — the git-ignored installs carry the pre-amendment resolver, whose `sessionsEnded` still
defines the read and whose pass exits before `sessionsHeld` is ever reached; the sink's 95+82 shape
is theirs. The stale install is the confirmed live cause, and the `ok` line's existence means no code
change is needed for the voice.

Scope: none in tracked files — the package is the settlement and the proof, not a diff.

- The install refresh: the owner's operational step — reinstalling this checkout's set so the host's
  loaded copy is the landed one.
- The proof, the post-install sink reading, taken in order: `sessionsHeld`'s lines first — `ok` or
  null, naming which and what the host's list held; then a `pass` line naming the ids it decided;
  then a discovery in the stores those ids name. On a quiet host the healthy reading is the
  alternative: `ok` lines, zero candidates, and no `pass` line — the reading states which host state
  was observed, and neither reading alone proves the mechanism without the stores' discovery.
- The receipt: the refresh's fact and the reading taken after it, recorded in this item's row note
  when the proof is taken — the row's `landed` is that record.

No failing-before test, stated plainly: an operational step has no failing-before test — the package
changes no code path, and the code paths the proof exercises are the landed ones, whose exits the
sink's lines name.

Facts, each with the command run and its answer, or the quoted line:

- Quoted, `profiler.ts:288` — `debug({ probe: "sessionsHeld", result: "ok", held: held.size })` — the
  success exit speaks in the landed file; the fact that turns the three-way contradiction into the
  stale-install conclusion.
- The sink's counts, the ambiguity-honest form: 177 lines at the review (95 `sessionsEnded`/
  `no-active-on-ctx` + 82 `resolveDiscovered`/`no-pass`), 201 at this drafting (108 + 93) — the file
  grows about two lines every 30 s while the stale copy runs, so the counts are a dated snapshot and
  no fixed count is durable; the shape, not the number, is the fact: two probes, no `sessionsHeld`,
  no `pass`, no `tick`.
- The stale installed copies, the W-3 fact: `.opencode/plugins/devpro/tools/devpro/…/profiler.ts` and
  `.claude/skills/devpro/tools/devpro/…/profiler.ts` still define `sessionsEnded` — git-ignored
  installs last written by an install predating B10, and the sink's lines are theirs.

Rating: expert — the rating covers the settlement's form, reading the sink against the loaded copies
and stating the proof, not a diff; the package's diff is empty. Lifetime: persistent — the package's
product is the recorded reading, a tracked claim. Done-line: no runner target checks an observation —
the package changes no tracked file — its check is the receipt and the sink reading recorded in the
row's note.

### B12 The close-set's rule stated as the reader computes it (H-2)

The locator verifies and the tree argues the cheaper direction: `read.py`'s `_ended` compares no
close against another — each close is tested against resumes alone, and no end time is read from any
close. The timing makes two phrasings one rule: the resolver fires exactly when the parent's
`background` has been non-empty throughout the child's run, so on this record set "no resume follows
the close" and "the close is the latest" coincide — the leaf's "reads the earliest" names no
distinction the reader makes or could make. Nothing is deleted: the leaf's sentence is re-worded to
the computed rule, the code unchanged, and the design's matching sentence corrected with it.

Scope, in files:

- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — the two-closes sentence
  replaced, verbatim: "Where two closes stand — the capture's `ended` record and a discovery event —
  both stand as closes, and each is tested against resumes alone: a close ends where no resume of the
  same dispatch follows it, and the closes accumulate — a discovery followed by a newer `ended` still
  ends from the discovery, the elementwise rule — with the bracket the discovery's record names
  `post-hoc`."
- `ACTIVE_DESIGN.md` — the pair's Becomes' matching sentences corrected to the same text and applied;
  the pair's application this item's own.
- `tests/profiler/profiler_contract_runner.ts`, driven by `tests/profiler/test_capture.py` — the
  pinning cases: (a) a child's store holding a `discovered` close and a later resume — the dispatch
  runs again, the synthetic close not surviving the resume; (b) a `discovered` close followed by a
  newer `ended` — the dispatch stays ended, the closes accumulating elementwise. The cases' docstrings
  name the precedence reading they guard against.
- The tooling gap this item's done-line closes: no recipe type-checks the runner —
  `tests/tsconfig.json` includes only `opencode_entry_runner.ts` — so the include gains
  `profiler_contract_runner.ts` and `just lint-runner-typescript`'s claim, here and in B14, B16 and
  B17, becomes true for the file; the recipe itself unchanged.

No failing-before test: the reader already computes the stated rule — the cases pin the newly stated
leaf against regressing to a precedence reading. The settled question the sentence now answers: a
discovery followed by a newer `ended` does still end the dispatch — that is the reader's elementwise
rule, stated as it computes it; whether it should be is the owner's, and the leaf follows the reader.

Rating: mechanical — the replacement sentence is stated verbatim and the pins' fixtures and assertions
named. Lifetime: persistent.

### B13 The version-claims clause re-earns the floor on reads that exist (H-3)

`a-harness-resource-s-version-claims-testing.md:14` earns `profiler.ts`'s 2.4.2 floor on "the session
status the capture's reconciliation reads" — the read B10 deleted; the contract leaf a mechanism
change invalidated and did not update. The clause's own form — the host serves the shape the capture
reads — supports the two reads that exist: the idle payload's `background` array
(`SessionIdle`, `session.d.ts:193`) the reconciliation reads, and `session.list`
(`client.d.ts:246`, `SessionDomain` picking it) the resolver's tick reads.

Scope, in files:

- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md` —
  the earning sentence replaced, verbatim: "profiler.ts's floor is 2.4.2, and the floor holds on the
  reads that exist: the host's idle payload carries the `background` array the capture's
  reconciliation reads, and the host serves `session.list`, whose held set the resolver's tick reads;
  the child's session id is read at the result's top level, and the resources' observations stand on
  hosts of the 2.4 line, latest 2.4.2." The sentence keeps the floor as the contract word it is ("is",
  the floor holds) with the reads ordered after it as the observations earning it; the id-homes tail is
  the clause's own statement and stands as written — whether the leaf's three-homes sentence at `:9-11`
or the file's top-level read is the settled form is not this item's and nothing here changes it.

Facts: the deleted read named at `:14` (quoted above); the two reads' declarations cited —
`session.d.ts:193` and `:214`, `client.d.ts:246`.

No failing-before test: a document substitution. Rating: mechanical. Lifetime: persistent. Done-line:
`just dev-check-links`.

### B14 The reconciliation's sink voice (W-1)

`reconcileIdle`'s catch (`:1043`) swallows silently and `reconcile` writes no sink line — the one
mechanism in the file whose passes leave no testimony, against the plan's own "every silent path
keeping its voice". Silent paths now unwitnessed: a `readStore` failure closing nothing, a malformed
array item silently omitting a running child from the close set, any raise out of the hook's start.

Scope, in files:

- `devpro/harnesses/resources/opencode/profiler.ts` — one debug line per reconciliation pass (the
  children considered, the closes written, whether the array stood) and a debug line in
  `reconcileIdle`'s catch carrying the error — the resolver's pattern, one mechanism over.

The test that must fail before the fix, named by case:

- `test_the_reconciliations_pass_and_catch_leave_sink_lines`
  (`tests/profiler/test_capture.py`, the style naming the defect — the reconciliation's passes append
  nothing, so a close written or swallowed leaves no testimony): two assertions, both named. The
  pass's line: the runner fires an idle over the stub whose array decides, and the sink's line carries
  the payload the scope states — the children considered, the closes written, whether the array stood.
  The catch's line: a second run whose reconciliation step raises, and the sink's line carries the
  error. Fails today on both: no reconciliation line exists in the file's write set — an
  implementation writing only the catch's line fails the pass's assertion, and one writing only the
  pass's fails the catch's.

Rating: mechanical. Lifetime: shipped. Done-line: `just test profiler`, `just lint`,
`just lint-runner-typescript`, `just dev-check-links`.

### B15 The overlap-safety sentence stated in `open()`'s sense (W-2)

The design's overlap sentence states the inverse of what `open()` returns: `open()` answers false for
a closed store and the passes' candidate filters take the true answer, so a store a pass discovered is
a candidate of neither pass — safe because the passes skip it, not because a check excludes it.

Scope, in files:

- `ACTIVE_DESIGN.md` (the Code body, `:199-201` as the tree holds it) and the sentence's copy in
  `setup`'s comment (`profiler.ts:930-937` — the debug-sink assignment moved it from the `:905-908`
  the draft cited) — both replaced, verbatim: "the overlap is safe: the startup pass's stamps
  make its discoveries no candidate for the timer's first tick, and a store either pass has closed is
  skipped by the digest and never rewritten." The sentence states the digest as the guard because the
  digest is what the code runs: `open()` answers false for a closed store, but the pass's candidate
  filter takes the true answer, so the digest's stamp is what keeps a decided store out of the next
  pass's candidates. The claim re-verified against the current `open()`/digest code — `changed()`'s
  mtime-and-size digest, the adoption loop stamping decided stores only — and the mechanism's shape
  is what the sentence states; the correction is the polarity, not the mechanism.

No failing-before test: a design sentence and its comment copy; no behavior change.

**Scope note — the re-verification.** The sentence was re-checked against the current code and holds.
`open()` (`profiler.ts:1122`) answers `acknowledged && records.length > 0 && (last === -1 || resumed
> last)` — false for a store a `DISCOVERED` record has closed — while the candidate filter (`:739`)
takes `changed(file) && open(...)`, and `changed` (`:737`) is the concern of the `scanned` map's
`mtimeMs\0size` stamp (`:732`, `:779`). So a discovered store is kept out of the next tick's
candidates by its stamp, not by `open()`, which guards the second close. A discovered store carries
the digest its own append left (`:766-779`), so "the digest is what prevents the double write" names
the mechanism the code runs — the correction is the polarity, not the mechanism.

Rating: mechanical. Lifetime: shipped — the resource file carries the comment's copy. Done-line: `just lint`,
`just dev-check-links`.

### B16 The nested-array case pinned (W-4)

No fixture covers a parent idle whose array names only a grandchild while the child runs — the
declaration's informational-listing clause (`session.d.ts:185-189`: work a descendant owns "is listed
for information only") leaves the array's nested naming unobserved, and the leaf's grandchild
sentence covers the close's reach, not the parent's protection.

Scope, in files:

- `tests/profiler/profiler_contract_runner.ts`, driven by `tests/profiler/test_capture.py` — the
  runner case, in the reconciliation fixture's current section (`:216-320`: the per-child
  acknowledgment stores — `ses_reconciler`, `ses_ended`, `ses_unstarted`, `ses_running`,
  `ses_idleonly`, `ses_nameless` — and the sink wired at `:375-386`): the parent's idle whose array
  carries one nested `subagent` item (`sessionID` the
  child, `childSessionID` the grandchild) while the child holds an open dispatch. The case pins the
  code's actual rule, stated with the lines it rests on so the executor can arbitrate it:
  `backgroundSession` (`:1089-1093`) returns `childSessionID` first, so the nested item is listed as
  the grandchild and the child is not named by the array; `closed` (`:1058`) keeps the
  candidates the array does not name, so the child's store gains the `ended` record and the
  grandchild's store gains nothing. The case's docstring names the regression it guards (a
  store-wide acknowledgment set closing a grandchild's store — the array rule collapsing to name
  nothing) and the unsettled live question — whether the host's array surfaces descendant work this
  way, and whether the reconciliation's naming should follow the item's `childSessionID` or its
  `sessionID` — which stays with the host observation and the owner.

No failing-before test: the case pins the landed rule's consequence, and no red run is claimed.
Rating: mechanical. Lifetime: persistent. Done-line: `just test profiler`,
`just lint-runner-typescript`.

### B17 The record's wording set (N-1, N-2, N-3)

One package of corrections, each the substitution stated, its sites re-verified against the tree B14
and the extraction fix moved:

- The sink's comment (`profiler.ts:72-76`) narrowed to what the sink is — per observation, "one line
  per decision" dropped — and the narrowing now covers the full write set the instrumentation and B14
  added: `sessionsHeld`'s four lines (`:288`, `:295`, `:299`, the `ok` at `:304`), the pass's
  `no-pass`/`pass` pair (`:745`, `:750`), the tick's catch lines (`:938`, `:940`), the
  reconciliation's pass and catch lines (`:1086`, `:1039`), and the extraction's failure lines with
  keys and head (`:267-272`) — and the pass's success line carries the ids it decided beside the
  counts: a count of zombies and a count of discoveries are not the same fact when an append throws
  silently, and the ids are the content a post-install reading reads. The judgment this draft carries:
  the sink's content changes, not only the comment — the counts alone hid which children, and the ids
  are what made the silent-dead findable (N-3). The change is a behavior change, and its assertion is
  named: the failing-before test below pins the ids' presence, so the rating stays mechanical on an
  enumerated change with its test named.
- The plan's witness sentence, this section's B10, corrected to what the sink holds, in the
  ambiguity-honest form: 177 lines at the review — 95 `sessionsEnded`/`no-active-on-ctx` + 82
  `resolveDiscovered`/`no-pass` — 209 at this drafting (112 + 97) — counted by strings the stale
  installs also write, so the counts are a dated snapshot of a live file and no fixed count is
  presented as durable; the shape is the fact: two probes, no `sessionsHeld`, no `pass`, no `tick`.
  The twelve-line-surplus arithmetic is dropped — an executor cannot check it, and the pairing the
  counts would need is not in the record (N-1).
- `ACTIVE_DESIGN.md`'s Code-delta line cites are pre-B10-commit numbers, stale again after B14 and
  the extraction fix — corrected to the current tree: `sessionsHeld`'s `:306-326` → `:285-306`, the
  interval's `:950` → `:939`, `RESOLVE_MS`'s `:715` → `:694`, `reconcile`'s `:1046` → `:1043`,
  `DEBUG_FILE`'s `:70` → `:71`, and the deleted `sessionsEnded`'s `:274-296` read as the deletion it
  is (N-2).
- The wording set's remaining site, each a substitution: the duplicated words and the two fixture
  comments naming a list the fixture never set no longer verify — B14's fixture reshaping rewrote the
  comments (`profiler_contract_runner.ts:303-315` now describes the per-child stores) and the doubled
  words are gone from the leaves and the runner — dropped. What the tree still holds: the greppable
  name that lies — `test_the_plugin_resolver_discovers_the_child_the_active_map_omits`
  (`test_capture.py:598`) keeps the deleted map mechanism's name over a docstring stating the
  held-list form — renamed to the held-list form its docstring states (N-1).

The test that must fail before the fix, named by case:

- `test_the_pass_line_names_the_ids_it_decided` (`tests/profiler/test_capture.py`, the file's
  `clauses.TEST_PRECONDITION` style naming the defect — the pass's success line carries counts alone,
  so a silent append failure is invisible to the sink and the ids a discovery names reach no reader of
  the sink): the runner drives one pass whose candidates include an omitted child, and the sink's
  `pass` line carries the ids beside the counts. Fails today: the `pass` line at `profiler.ts:749-751`
  writes `candidates` and `zombies` counts and no ids.

Rating: mechanical — the change is enumerated and its failing-before test named; the behavior change
is the ids' addition alone. Lifetime: shipped — the resource file carries the sink's change. Done-line:
`just test profiler`, `just lint`, `just lint-runner-typescript`, `just dev-check-links`.
