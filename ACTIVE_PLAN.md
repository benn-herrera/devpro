# Plan: test routing with one home, the resolver's close-record suppression, and the dashboard's live drive

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Each package cites the entries it implements by link
to the design's root, the delta the entry sits under naming it where entries share a title. It
applies every `**As it stands:**`/`**Becomes:**` pair of its SPEC and ARCHITECTURE entries
verbatim, rebasing only relative links: a link in a Becomes is written relative to the design at
the repository root, and the applier rewrites it relative to the target leaf. The design carries 1
pair, in the ARCHITECTURE delta; its Code delta entries apply nothing. P1 applies the one pair;
after P1 lands, `just dev-check-design-deltas-applied` reports `landed: 1`.

**Run order.** Landed: P1, P2. Remaining, linear: P4, P3, then the owner's live pass, then PR1,
then the burndown. **No two packages run concurrently.** Every package edits the `devpro` package
or the tests and scripts `just test` builds and runs, so all share one build. P4 before P3 because
the drive tests the board the fix corrects: P3's dispatch waits on P4's landing. Each package
closes in one commit carrying its work.

**The owner's live pass.** After P3 lands, the owner runs the live half of the drive entry
([ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), SPEC delta, The agents column): `just dev-dashboard` in one
terminal, an agent dispatched from a session of this repository, the card appearing while it runs
and gone once the card's own record ends it — a killed child's, its store's discovery, within a
resolver cycle of that discovery. It is not a package: no status-table row, no rating, no
dispatch. Its acceptance is the owner's judgment — the design states "its polls the first half,
the owner's judgment the second".

**Gates.** The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)): `just test`,
then `just lint`, then `just sweep-python`. The landing rule there governs the final gate run.

**Every package below:**

- **Verification is proportionate.** Reading the edited file is the default. A test runs only
  where an edit's correctness is genuinely in doubt, and it is the smallest test that could fail.
  The done-line runs once, at the package's end. Its measured cost is stated beside it; where this
  draft names no figure, the executor reports it beside the run.
- **A package that applies pairs** ends with `just dev-check-design-deltas-applied`
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)).
  P1 is the plan's only pair-applying package. The run exits 0 for it and for every later package
  once P1 has landed. It is followed by the search for the replaced wording
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)),
  and each stale hit is reported, not edited.
- **A failing test** on behavior the package does not state it changes is an interrupt, never
  edited to pass
  ([A failing test is an interrupt](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-failing-test-is-an-interrupt.md#a-failing-test-is-an-interrupt)).
- **No agent edits the status table.** Scratch goes under `.devpro-temp/` only.

**Measured costs.** The test surfaces' figures predate this plan's base commit and P1's routing
change rewrites the selection, so every surface figure below reads "cost unmeasured at draft; the
executor reports it". The checks this draft measured at the base commit: `just dev-check-design`
and its `--deltas-applied` form, under 1s each; `just check-links`, under 1s.

## P1 The test routing derives its surface arms from the map

Lifetime: persistent. Rating: expert.

Applies the ARCHITECTURE delta's
[Repo Layout — the leaf paragraph](ACTIVE_DESIGN.md#repo-layout--the-leaf-paragraph): the one pair.
After this package lands, the deltas-applied run reports `landed: 1`.

Scope:

- `devtools/scripts/test.sh`: the case statement over the surface (:42-78). The pytest surfaces'
  arms become a derivation; the cases that are not path routing stay as they stand: the empty
  surface's full run (its pytest arguments `tests devtools/tests` unchanged), `cold-read`, `slow`,
  `docs`, `wheel`, and `bun` over `tests/profiler/`.
- `justfile`: `TEST_SURFACE_MAP` (:337-366), two rows added above `devtools/ dupe_sweep` (:359):
  `devtools/tests/test_render_diff.py render` and `devtools/tests/test_clause_join_sites.py render`.
- `devtools/tests/test_changed_map.py`: `_surfaces()` (:17-25).

Facts:

- The arms today, quoted (`sed -n '42,78p' devtools/scripts/test.sh`): the case statement holds
  one arm per surface, each naming directories — `prof) dirs=(tests/profiler
  tests/dashboard/test_profiler_view.py) ;;` (:45), `render) dirs=(tests/render
  tests/test_clause_groups.py tests/test_cross_references.py devtools/tests/test_render_diff.py
  devtools/tests/test_clause_join_sites.py) ;;` (:47) and so on. `sed -n '337,366p' justfile`
  prints the map's 28 rows, one per line.
- The drift, with the command: `grep -n "test_render_diff" devtools/scripts/test.sh justfile`
  returns `test.sh:47` alone — the file is in the render arm and in no map row, and its first
  matching row is `devtools/ dupe_sweep` (:359). A change to it selects `dupe_sweep` and never
  `render`.
- The map's evaluation, with the answer: `just --evaluate TEST_SURFACE_MAP` prints the rows, one
  per line, a leading blank line from the map string's own first newline — the parser skips blank
  lines as `test-changed.sh:32` does (`[[ -n "${prefix}" ]] || continue`). The recipe already hands
  `test.sh` both variables: `JUST="{{just_executable()}}" JUSTFILE="{{justfile()}}"` (:210).
- The derivation: a row contributes its path to the surface it names when the row is reached —
  every matching path for a surface is its argument set — pytest over the set, which collects
  nothing from a source path and runs the tests under every directory among them
  (`command find devpro devtools -name "test_*.py" -o -name "*_test.py" | grep -v "devtools/tests/"`
  returns nothing, so no source path collects a test). An exact-file row whose path names no test
  is left out of the arguments (`justfile`, `pyproject.toml`, `package.json`, `bun.lock` — pytest
  takes `justfile` as a root and collects nothing, so the row is dropped rather than passed); one
  naming a test file is passed beside them. A prefix row's trailing `/` path is passed as the
  directory it names.
- The narrow check and the unknown-surface arm keep their jobs: a path argument is refused outside
  the surface's derived paths (the check at :97-108 over `dirs` becomes the same over the derived
  paths), and the `*)` arm (:74-78) names the valid values the explicit cases and the map define.
- `_surfaces()` today parses `test.sh`'s case block (`re.findall(r"^\s{4}([\w-]+)\)", ...)` at
  :23). It reads the map's own rows plus the explicit cases instead, so its two tests keep their
  subject: most-specific-first (:35) and every row's surfaces known (:46).

Reference search: `git grep -n "_surfaces" -- devtools tests devpro` returns
`devtools/tests/test_changed_map.py:17,47` alone (the `all_surfaces` hits in
`devtools/scripts/test-changed.sh:30,35,36,72,86` are a different symbol). `TEST_SURFACE_MAP`'s
references are the justfile (:320, :337, :372), `test-changed.sh` (:6, :13, :21, :27), the map
test's docstring and regex (`test_changed_map.py:1,30,31`) and
[the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)'s mention — the
change adds rows and touches none of the readers.

Tests pinning it: `devtools/tests/test_changed_map.py`'s two tests. No test is added: the owner
rejected a backstop test, and the design's answer closes the drift by construction — the arms
derive, so they cannot disagree with the map. `just test profiler`, `just test kanban` and
`just test render` against the derived paths are the package's proof the surfaces run what their
rows name.

Done-line: `just test` (the full run: devpro, dupe_sweep, bun, links, wheel — the empty surface's
own run among them); `just test profiler`; `just test kanban`; `just test render`; `just lint`
(shellcheck over the edited scripts); `just dev-check-design-deltas-applied` (`landed: 1`, under
1s); `just check-links` (under 1s). Surface figures unmeasured at draft; the executor reports.

## P2 The resolver's suppression is the close record alone

Lifetime: shipped. Rating: expert.

Implements the ARCHITECTURE delta's
[The agents column — the resolver's suppression](ACTIVE_DESIGN.md#the-agents-column--the-resolvers-suppression)
(the fix entry; it applies no pair). The
behavior reaches a consumer: `profiler.ts` is a harness resource the install copies into the
plugin's directory as it stands
([Harness resources are copied verbatim](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/harness-resources-are-copied-verbatim.md#harness-resources-are-copied-verbatim)),
so this is the plan's shipped package.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts`: the `scanned` map and its digest comparisons
  go — the declaration and its comment (:769-772), the seeding at :812, `changed` and the
  candidate filter it feeds (:844-848), the nothing-to-decide clear (:851-855), the post-append
  re-stat and the clear-and-re-mark pair (:890-896, :912-916) — keeping the per-file stat digest
  only where the read cache reads it (:837-842, `storeReads`). The module comment that states the
  mark behavior, "a file the pass decided is skipped while it reads unchanged, so a discovery
  stands across the ticks that re-observe it: a discovery's store is stamped" (:804-806), goes
  with the behavior. The candidates become the running, acknowledged stores each tick; a
  discovered child drops out because its own close makes it not running (`isClose` at :1333-1338).
- `tests/profiler/opencode-capture.test.ts`: one new case (below). No existing case is edited —
  the design states the cross-tick cases hold as they stand.

Facts:

- The defect, with the sequence from the design: a zombie whose discovery append throws silently
  (`silently` at :1123-1127, `append` at :1074-1081) leaves its store file without the close while
  the re-mark at :916 stamps the unchanged digest the re-stat at :891-896 reads back; the next
  tick's `changed` (:844) sees no change and the child is no candidate — its card stands past the
  resolver cycle
  ([the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column))
  states, until the plugin restarts.
- The removal's read sites, with the search: `git grep -n "scanned" -- devpro tests` returns the
  declaration and its five read sites in
  `devpro/harnesses/resources/opencode/profiler.ts` (:90 a comment, :772, :812, :844, :853, :912,
  :916) and no test outside that file — `scanned` is module-private, the TypeScript tests cannot
  import it, and the bun suite pins the behavior the design names, not the marks.
- The candidates without the marks: `[...digest.keys()]` (:845) becomes the stores this tick read,
  each filtered by `running === true` (:846-847) — a discovered store's own close record
  (`DISCOVERED` is a close member, :1338) keeps it out, and a child whose append failed is a
  candidate again. `staleDispatches` (:928-936) never consulted the marks.
- The fixture set: `just regenerate-profiler-fixtures` rewrites `tests/fixtures/profiler-records/`
  whole from `capture-scenario.ts` (`regenerate-capture-fixtures.ts` replaces `capture/` and
  `close-set/`, each set whole). Regenerating before the change and after it writes the same bytes:
  `capture/` runs no resolver pass (`captureRun` never calls `resolveDiscovered`; setup's first
  pass starts before the run's first dispatch, over empty stores, writes nothing and is not
  awaited), and `close-set/`'s single pass writes the same two discovery records without the marks.
  The diff to review is none of the change's, and P3's
  `close-set/` claims are the regenerated set's to confirm.
- The scenario's stderr carries one line the diff does not: `devpro: plugin opencode: cannot
  write the note for P3 ses_plan_a: … tools/devpro.sh: No such file or directory` — the capture's
  dispatch-note write reaching for the runner wrapper the scenario's scratch root never had.
  Expected noise of the scenario, not a failure; an executor does not chase it.

Reference search: the one above — no referencing file outside the module, no test double, no
document naming `scanned` (`git grep -n scanned -- PROJECT_DOCS` returns nothing).

Tests pinning it: the bun suite's cross-tick cases in `opencode-capture.test.ts` — "discovers a
child on the tick after the list omits it" (:517), "discovers a store-less child past the start
grace" (:500), "leaves a dispatcher's own store undiscovered" (:528), "writes no second close for
an idle-only store" (:539), "reads only the stores that changed" (:572), "runs its first pass at
setup" (:592). The design states each holds without the marks; none is edited.

Test added: a case beside them whose store file is made read-only — the append fails once, the
close never lands — asserting the child is discovered on the tick after the write's permission
returns. The defect it fails on: the mark stands at the unchanged digest, the child is never a
candidate again, and the discovery is withheld until restart. Run against HEAD's marks first to
show it fails.

Done-line: `just regenerate-profiler-fixtures` (the package states its diff is none of the
change's); `just test` (the full run carries the `bun` surface, the resolver's own suite, the
`profiler` and `devpro` surfaces — the shipped resource's capture is the `profiler` surface's
subject); `just lint` (the shipped TypeScript is checked against the host's declarations,
`_lint-typescript`); `just dev-check-design-deltas-applied` (`landed: 1`, P1's pair, under 1s).

## P4 The agents card belongs to the child the dispatch record names

Lifetime: shipped. Rating: expert.

Implements the Code delta's
[The agents column — the card's identity](ACTIVE_DESIGN.md#the-agents-column--the-cards-identity)
(the fix entry; it applies no pair). The behavior reaches a consumer: the resource, the reader and
the board's assets are installed product.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts`: `childSessionOf` (:272-284) treats the
  dispatching session's own id as a miss — the acknowledgment records `child_agent_id: null`, and
  the miss is named on stderr through the existing `no-id` probe, as an id-less result is today.
- `devpro/profiler/read.py`: the self-naming refusal at every site that joins identity by child id
  — `_dispatched` (:294-336) opens no dispatch whose `child_agent_id` names the record's own
  `session`; `dispatch_child`, the predicate `_child_page` and `depth_children` read (:615-670),
  renders no self-naming record's child; `dispatcher_of`'s hue read (:706-716) reads no hue for a
  self-naming key.
- `devpro/kanban/assets/board.js`: `dispatchCard` (:366-379) presents the child the record names
  as the card's identity line — the id and the link the dispatch's own — and keeps the dispatching
  session, named as the dispatching session.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`: the stop-join sentence (:50)
  — "each stop ends the dispatch it names, and two dispatches of one session close at their own
  stops" — gains the rule the fix states: the id the opening call named is the child's, never the
  dispatching session's own. The leaf is hand-written source — `git grep -n "close at their own
  stops"` returns it alone and the leaf carries no generated banner — so the edit lands in the
  leaf.

Facts:

- The live defect, from the entry: the card whose name and model were the last dispatch's
  (shell-dsl-coder, DeepSeek) carried the dispatching session's own id (`ses_dd5e5cb0…`) as its
  identity line, and the store behind that id is the main session's, its records the session's own
  tool calls.
- The capture's unchecked child read, quoted: "`childSessionOf` is the session a subagent call
  dispatched: the result's top-level `sessionID`, read" (`profiler.ts:272`) — no check against the
  call's own `sessionID`, which the hook's pairing key already carries (`call.sessionID`).
- The board's identity line, quoted: `e.append(el("div", "meta", dispatch.session));`
  (`board.js:377`) — the dispatching session's id printed bare under the agent's name.
- The reader's join, quoted: `_dispatched`'s `id=str(child)` (`read.py:327`) and the docstring's
  "the hue is read off the dispatcher's records: they are the ones `contexts_of` draws the
  dispatcher's page from, so the child's record is the context whose id is the child's session id"
  (`read.py:711-713`) — the key the self-naming record poisons.

Reference search: `git grep -n "dispatch_child" -- devpro tests` returns `read.py`'s own sites
(:609, :615, :643, :662, :667, :669) and no test; `git grep -n "childSessionOf" -- devpro tests`
returns `profiler.ts`'s internal sites (:272-284, :326-332, :415, :948) — module-private, no test
imports it; `git grep -n "dispatchCard" -- devpro tests` returns `board.js` and
`tests/dashboard/test_board_payload.py:111`, whose
`test_every_list_the_script_appends_cards_to_is_a_column_it_draws` reads the script's card-appending
lists — the edit keeps every list appending, so the pin holds.

Tests pinning it: `test_board_payload.py`'s agents assertions (the payload's `agents` fields) and
the :111 script probe named above; the bun suite's acknowledgment cases. The payload's field set is
unchanged — the presentation and the derivation change, not the wire.

Tests added:

- A case in `tests/dashboard/test_board_panel.py`: a store whose acknowledgment record carries
  `child_agent_id` naming its own session; the served payload's `agents` holds no card for it. The
  defect: the running set renders the dispatching session as an agent card.
- A case in `tests/profiler/opencode-capture.test.ts`: a subagent call whose result's top-level
  `sessionID` is the dispatching session's own; the acknowledgment record carries
  `child_agent_id: null` and the miss is named. The defect: the self-naming acknowledgment is
  written, and the dispatcher itself becomes a dispatch.

Done-line: `just test kanban` (the board's agents derivation and the new case); `just test` (the
full run: the `bun` surface — the capture's own suite — and the `profiler` and `devpro` surfaces);
`just lint` (the shipped TypeScript against the host's declarations, and the Python); `just
check-links` (under 1s, for the leaf edit). Surface figures unmeasured; the executor reports.

## P3 The board reads the capture's record fixtures, served and polled

Lifetime: persistent. Rating: expert.

Implements the SPEC delta's
[The agents column — the record fixtures' drive](ACTIVE_DESIGN.md#the-agents-column--the-record-fixtures-drive)
(the fix entry; it applies no pair).

Scope:

- `tests/dashboard/test_board_records.py`, new: the drive module. Its stores are copies of the
  fixture set's files, served by the dashboard the existing fixtures serve, and read twice.
- No other file: the module uses `tests/dashboard/conftest.py`'s fixtures as they stand and
  changes no signature — no reference search applies.

Facts:

- The fixture sets, with the commands and answers: `command ls tests/fixtures/profiler-records/`
  returns `capture close-set`. `capture/` holds the stores the capture writes
  (`ses_*.jsonl`, 14 files), `close-set/` holds the closes and resumes
  (`a-child.jsonl a-parent.jsonl b-child.jsonl b-parent.jsonl`).
- The running set each set yields, with the command (read through `devpro/profiler/read.py`, the
  board's own derivation): copying `capture/` to
  `<root>/.devpro-temp/.profiler-opencode/` and running `running_dispatches(root)` answers
  `['ses_background', 'ses_plan_a', 'ses_plan_b', 'ses_plan_c', 'ses_plan_d', 'ses_plan_e',
  'ses_unstarted', 'ses_grandchild']`; copying `close-set/` answers `['a-child']` — `a-child` runs
  again, its resume (00:01:22) standing past its discovery (00:01:19); `b-child` is ended — its
  store holds the resolver's discovery (00:01:19) and then a newer `ended` (00:01:20), no resume
  following either, so the discovery alone closes it, and the derivation reads the records alone:
  the served board answers `['a-child']` at every poll.
- The serving shape: `serve` is a fixture yielding `start(root) -> Client` (`conftest.py:123-124`),
  and the payload is `json.loads(serve(root).get("api/board")[2])`, `payload["agents"]` the
  running set the board page's script draws its cards from
  (`test_board_payload.py:63` reads it that way). The store directory is the one
  `test_record_fixtures.py`'s `_root` copies the set into (:16-19).
- The module's assertion, from the design: the `capture/` ids stand in `agents` while served, and
  the `close-set/` poll's second read drops `b-child` and holds `a-child` — the ids the set
  expects, no poll's read moving them. The board page's rendering is not asserted by pytest: the
  page's own rendering is the drive's live half (the owner's pass, the plan's opening).

Reference search: none — the package adds a module and changes no signature
(`git grep -n "test_board_records" -- tests` returns nothing: the name is new).

Tests pinning it: none — the module is the pin. The defect it fails on: a record shape the real
capture writes but the hand-built stores do not (`tests/dashboard/conftest.py`'s `store`) — an
acknowledgment's fields, an idle-only store, a discovery's record — stands in or drops from the
served board's `agents` against the leaf, and no dashboard test fails. Run once against the hand
stores' world before the module exists to show the gap: no dashboard test reads the fixture set
(`grep -rn "profiler-records" tests/dashboard/` returns nothing at HEAD).

Done-line: `just test devpro` (the drive module is in the `devpro` surface's `tests/` tree);
`just lint` (mypy and the format checks over the new module); `just check-links` (under 1s).

## PR1 Post-plan review

Lifetime: persistent. Rating: expert.

The post-plan review of this plan's changes and their tests, under
[post-plan-review.md](.opencode/plugins/devpro/skills/development/references/post-plan-review.md).
The reviewers are the post-plan reviewers for the domains changed:

- `devpro:python-coder` (the routing scripts and the drive module — Python and bash throughout);
- `devpro:typescript-coder` (`profiler.ts`, the new bun case);
- `devpro:architect` (the routing's structure, or the project documents' claims about the code);
- `devpro:prompt-engineer` (the repo-layout pair P1 applies to a PROJECT_DOCS leaf, and the drive
  module's `TEST_PRECONDITION` comments — model-facing text).

**Dispatchable once P2 has landed**: the review's `git diff` base is the commit before the
plan's first landing — the maintenance plan's own landing, `01adad00` — and its head is the
last landing the plan ships.

Each reviewer is given the project documents and the design, not the plan, and writes their own
review into `.devpro-temp/`. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
This package lands in the commit that adds that document.

Done-line: `just check-links` (under 1s); `just dev-check-plan` (under 1s).

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the post-plan review PR1 landed
(`3c007e4a`) — one item per root-cause group the review names, merged or split where the causes
genuinely differ. The parked gate work (`ROADMAP_DESIGNS/DISPATCH_GATE_DESIGN.md`, the two
Features tickets) is deferred work with its own record; it is no item here.

**Every package below:**

- **Run order:** linear, BD1 through BD7, after PB1. **No concurrency:** each edits the scripts,
  the shipped resources or the test tree one shared build runs.
- **Commits:** each item closes in one commit carrying its work.
- **Doc corrections:** a correction to a SPEC or ARCHITECTURE leaf is made in the leaf directly,
  by the sentence the item names; the design's pairs have all landed, and these are corrections,
  not deltas.
- **After a leaf edit:** `just check-links` and `just dev-check-design-deltas-applied` run, an
  `ACTIVE_DESIGN.md` pair the edit drifts or turns pending is amended in the same change, and the
  search for the replaced wording applies
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)).
- **Gates and discipline:** the checkpoint gate and the verification discipline are the plan's
  (entry point).
- **Costs:** the test surfaces' figures are unmeasured at draft; the executor reports each beside
  its done-line. `just check-links` and the deltas-applied form: under 1s each.

## PB1 Post-plan burndown: draft the items

Landed with this section: the seven items below.

## BD1 The routing's contract is stated once, and one answer is read everywhere

Lifetime: persistent. Rating: expert.

Closes B-A1, B-A2, R-A3, R-A4, R-A5, M-A6, M-A7, python M2, python M7, prompt R1 and prompt R2.

Scope:

- `devtools/scripts/test.sh`: a `--list` branch through `derived_dirs` (:69-83) printing the
  surface-to-path listing the derivation already computes, one `<surface> <path...>` line per
  surface; the derivation's rules stay stated in the file's header (:14-24).
- `devtools/tests/test_changed_map.py`: `_surfaces()` (:17-38) and its tests read the listing
  instead of re-deriving the runner's rule; the docstring's ALL claim and the code agree.
- `devtools/scripts/test-changed.sh`: the surface list `all_surfaces` builds (:30-38) reads the
  listing's names.
- `devtools/scripts/test-durations.sh`: its comment describing `test.sh`'s surfaces is brought in
  line with the derivation (its own header's description), its case arms as the reference gone.
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`: the routing paragraph — the prose paragraph below
  the code-block listing (:49-62), opening "The test routing has one home: the justfile's
  `TEST_SURFACE_MAP`", and not the listing's `tests/`-tree lines (:43-47) — keeps the statement it
  owns, the routing's one home is the map with the pointer to `test.sh`, and drops the restatement
  that contradicts the runner (`test.sh`'s header rules, :15-24).

Boundary: BD1 rewrites `test.sh`'s header and the leaf's routing paragraph; BD3's edits to both
apply to BD1's result, and BD3 runs after BD1.

Facts:

- **B-A1, the demonstration.** `_surfaces()` re-derives the runner's rule as a union
  (`sed -n '17,38p' devtools/tests/test_changed_map.py`) while the runner resolves first-match and
  `test-changed.sh` walks the map first-match: a `.py` row standing under a broader row routes
  only through the runner's prefix and its surface never sees it, with the suite green. The
  reviewer's mutant map demonstrated it (`.devpro-temp/pr1-verify/mutant_map.py`: the suite
  `2 passed` against a routing the runner refuses). The fix: one answer, printed once — `test.sh
  --list` — and read everywhere: `_surfaces()`, the map test and `test-changed.sh`'s surface list.
- **B-A2, the three contradictions.** The leaf's restatement disagrees with `test.sh` on which
  surfaces derive ("the pytest surfaces" against the five named), on what a row contributes
  ("every row path" against directories and `.py` test files only), and on why the `bun` case
  stays (the filter-semantics clause where `test.sh`'s header states not-pytest as the reason and
  the spelling-beside-the-rows as the separate one, :24-28). A model trusting the leaf deletes the
  `bun)` arm and `just test bun` breaks twice over. The leaf keeps the one-home statement and the
  pointer; the header carries the rules.
- **R-A5, the resolution: restore `| {"ALL"}`.** The docstring's claim — the map's `ALL` keyword
  is a known surface — is the contract; the code dropped it and the test passes only because the
  `devtools/scripts/ ALL` row's trailing slash smuggles the name through the derived set
  (`sed -n '28,36p' devtools/tests/test_changed_map.py`). Restoring the union entry makes the
  docstring true without the accident.
- **R-A4, two assertions, one each way.** Today nothing dies on the `explicit_surfaces` line's
  content: dropping a name leaves it known through a row's trailing slash, and keeping a name
  whose case arm is gone prints it in every unknown-surface error. The assertions: every name the
  line names opens a case arm in `test.sh`; every surface the map's rows name is derived or
  explicit.
- **R-A3, the held property — resolved to the routing's own semantics.** The map's stated design
  is first-match with shadowing (the justfile header's "a broader row below a specific one is
  shadowed"; the broader row is the fallback for files no specific row names), so the strong
  property — every surface that runs a file is named on its row — contradicts the economy the
  specificity exists for and is not held. The assertion holds what the routing promises: every
  test-named file in the tree routes by first-match to at least one surface, and that surface's
  derived paths include the file — no file is unrouted, and none routes to a surface that would
  not run it. The defect it dies on: a file whose only routing is a surface that never runs it.
  The leaf's sentence states the shadowing design — a specific row's surface runs the change; the
  broader rows catch what no specific row names — instead of the over-broad property.
- **M-A6 subsumed:** the parse-twice and the twice-spelled row-path filter are the listing's to
  delete; the "mapped to it" invariant lives in the assertion above and the map's header comment
  gains the sentence.
- **python M2:** `derived_dirs` takes a parameter its one call site already holds — the parameter
  goes.
- **python M7:** the bun rationale is written twice in shipped text (`test.sh`'s header :24-28 and
  the leaf) — the leaf points, the header carries it
  ([A sentence two resources carry is one text](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md#a-sentence-two-resources-carry-is-one-text)).
- **prompt R1:** "the empty surface" is named once at first use in the leaf — "the full run — no
  surface, `just test`" — before the short form is used.
- **prompt R2:** the leaf's last sentence restating `test_changed_map.py`'s docstring becomes a
  pointer.

Tests pinning it: `devtools/tests/test_changed_map.py`'s two tests, reading the listing now.
Tests added: R-A4's two assertions and R-A3's listing assertion, each with its defect named above;
the mutant-map demonstration rerun before the fix shows B-A1's defect alive.

Done-line: `just test` (the full run); `just test profiler`; `just test kanban`; `just test
render`; `just lint` (shellcheck over the edited scripts); `just check-links` (under 1s).

## BD2 The cold-read and slow surfaces keep their run paths

Lifetime: persistent. Rating: mechanical.

Closes B-B1.

Scope:

- `devtools/scripts/test.sh`: the derivation runs only where the case statement set no paths —
  the `cold-read` and `slow` arms' directories (:60-61) stand, and a path argument narrows them
  again; the header comment (:29-30) and the arms say which.
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`: the paragraph's "stay explicit cases" sentence says
  the derivation runs only where the case statement set no paths.

Facts:

- The defect, quoted: the case arms set `dirs` for `cold-read` and `slow` (`sed -n '60,61p'
  devtools/scripts/test.sh`), and the derivation overwrites it unconditionally for every non-full
  run (`if [[ "${full_run}" -eq 0 ]]; then ... derived_dirs "${surface}"`, :84-86) — no map row
  names either surface, so `dirs` is emptied: every path argument is refused, the default run
  collects from the project root (today's identical test set preserved only by where the
  `slow`/`cold_read` marker carriers happen to live), and the arms are dead text.
- The resolution the evidence supports: the leaf's own statement — the non-path cases stay —
  makes the arms the contract; the derivation yields to them. The header comment and the leaf say
  which surfaces derive and which keep their arms.

Tests pinning it: none — the battery never ran `test.sh`'s explicit cases through a narrowed
argument, which is why the defect survived a green battery. Tests added: a data-driven check is
not added (the owner rejected a backstop test for the routing); the done-line's narrowed
`cold-read` run is the proof. At HEAD that run does not narrow: `test.sh:128` and `:160` read
`dirs[@]` under `set -u` after the derivation emptied it, and the run fails
`dirs[@]: unbound variable` (exit 1) — so the fix's observation is that the same two commands then
narrow and refuse as stated.

Done-line: `just test` (the full run), then `just test cold-read tests/test_cold_read_tools.py`
(narrows — and at HEAD fails `unbound variable` before the fix, the observation above; the
executor reports its cost); `just test cold-read devtools` (refused, exit 1); `just lint`; `just
check-links` (under 1s).

## BD3 The pytest targets take only directories and test files

Lifetime: persistent. Rating: mechanical.

Closes R-C1.

Scope:

- `devtools/scripts/test.sh`: the derivation contributes only directories and test-named `.py`
  files to the pytest targets — a row naming any other path keeps its routing and passes no
  argument; the header comment's "collects nothing from a source path" (:16-18) reworded to the
  mechanism.
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`: the routing paragraph's two sentences carrying the
  same claim (:52, "pytest collecting nothing from the source paths among them"; :55-56, "pytest
  collects nothing from a source path") reworded to the mechanism.

Facts:

- The misstatement, quoted: "it collects / nothing from a source path and runs the tests under
  every directory among them" (`test.sh`'s header :16-18) and the leaf's "pytest collecting
  nothing from the source paths among them" (:52) are false in mechanism — pytest collects an
  explicitly-passed `.py` file regardless of `python_files`, so `devpro/clauses.py`,
  `devtools/render_diff.py` and `devtools/clause_join_sites.py` are imported on every
  `render`/`dupe_sweep` run. The rows stand in the map (:340, :357, :358), and the derivation
  passes their paths: `sed -n '94,101p' devtools/scripts/test.sh` shows a `*.py` row accepted.
- The exposure, with the command: `PYTHONPATH=. .venv/bin/python -m pytest devpro/clauses.py
  --collect-only -q` answers `no tests collected` and exits 5 — the import ran. Its import-time
  cost and any import-time side effect are on every run of the surfaces the rows route to;
  harmless today, but the sentence is the guarantee a future change leans on.
- The fix: rows keep routing — a change to `devtools/render_diff.py` still selects `render` — and
  the pytest targets take only directories and test-named `.py` files (a basename matching
  `test_*.py` or `*_test.py`), so the source files are imported by no run; the header comment and
  the leaf's two sentences state the mechanism. The sentences stand in the tree as quoted above;
  this item rewords them.

Boundary: this item's edits to `test.sh`'s header and the leaf's routing paragraph apply to BD1's
result — BD3 runs after BD1.

Tests pinning it: none — no test pins what pytest collects from the arguments. Tests added: none —
the done-line's `--collect-only` run against the changed derivation is the proof (the surface's
test set unchanged; the source files imported by no run, shown by `--collect-only -q` naming no
source module).

Done-line: `just test render`; `just test dupe_sweep`; `just test` (the full run); `just lint`;
`just check-links` (under 1s).

## BD4 The resolver's comments state the close record's safety

Lifetime: shipped. Rating: mechanical.

Closes R-D1 and R-D2.

Scope: `devpro/harnesses/resources/opencode/profiler.ts` — two comments, no code.

Facts:

- **R-D1.** Setup's overlap comment — "this pass's stamps make its discoveries no candidate for
  the first tick, and a store either pass has closed is skipped by the digest" (:1120-1122) —
  describes the `scanned` map's safety (:1126-1129); the map is gone (P2) and the safety is the
  close record.
  The comment restates it: a discovered store's own close keeps it out of the candidates.
- **R-D2.** The resolver overview's "a store is read once per stat digest" (:806-807) overstates:
  a store closed at the same digest is re-read, and `open()`/`isClose` is what keeps it from
  mattering. The claim is named as the close record's, wherever the sentence survives.

Tests pinning it: none — comments. No test added.

Done-line: `just test` (the `bun` surface runs the resource's suite); `just lint` (the resource
type-checks against the host's declarations).

## BD5 The child-id read covers the ladder the documents state

Lifetime: shipped. Rating: expert.

Closes B-E1.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts`: `childSessionOf` (:272-284) gains the two
  homes the documents state — `metadata.sessionID`, then `output.sessionID`, then the top-level
  field, then the prose id — each step a miss-naming the way the `no-id` probe names one.
- `tests/profiler/opencode-capture.test.ts`: a case per added home.
- The contract comment above the function names the whole ladder it now reads.

Facts:

- The gap, quoted: [the convention](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md#a-harness-resources-version-claims-testing)
  and the capture leaf state the floor's child-id read as `metadata.sessionID` →
  `output.sessionID` → top-level `sessionID`, plus the prose id; `childSessionOf` reads the
  top-level field and the prose alone (`sed -n '272,284p'
  devpro/harnesses/resources/opencode/profiler.ts`). The gap predates the plan; the plan rewrote
  the function's contract comment and left it narrower than the documents.
- The resolution the evidence supports: the documents' ladder is the contract, stated in two
  places, and the host's result shapes are why the ladder exists — the code meets it. Narrowing
  the convention and the leaf to the code's two homes would weaken a stated contract to match a
  lazier read, the wrong direction.

Reference search: `git grep -n "childSessionOf" -- devpro tests` returns the function's own sites
in `profiler.ts` (:272-284, :326-332, :415, :948) — module-private; no test imports it; the bun
suite pins the behavior.

Tests pinning it: the bun suite's `childSessionOf`-shaped cases through the acknowledgment
records. Tests added: one case per added home — a result whose metadata carries the child's
session id, and one whose output carries it, each recorded with the child's id. The defect each
dies on: the read misses a home the documents state, and the dispatch records no child.

Done-line: `just test` (the `bun` surface runs the resource's suite); `just lint` (the resource
type-checks).

## BD6 The drive module's defect comments name the seam it alone reaches

Lifetime: persistent. Rating: mechanical.

Closes B-F1, B-F2, R-F3, python M4, python M5, python M6, prompt m2 and prompt m3.

Scope: `tests/dashboard/test_board_records.py` — the two tests' precondition comments and the
module's literals; no production file.

Facts:

- **B-F1, the resolution.** The module's unique reach is the fixture set through the served
  payload: `test_board_payload.py` reads hand-built stores, so a panel or server change that
  filters, caps, re-keys the served array, or a second poll that re-derives only on change —
  anything that mishandles the served seam — is visible only here, where the records are the real
  capture's. The comments state that seam as the defect, not the ids another test also asserts.
- **B-F2.** The self-naming bun case's defect comment leads with a wrong board mechanism (a name
  swap in `board.js`); the card's name comes from the dispatch record's `name`, and the mis-join's
  symptom came from the dispatcher's store opening a dispatch of its own. The comment states the
  defect at the record, the card as the consequence.
- **R-F3.** `clauses.TEST_PRECONDITION` is spelled as a Python identifier where the clause's
  rendered lead is "Test precondition"; the spelling is corrected and the module's docstrings that
  omit the marker gain it. The gap a mechanical check would close is reported to the session, not
  built here.
- **M4.** "fourteen stores" — `capture/` holds 15 (`command ls tests/fixtures/profiler-records/capture | wc -l`).
- **M5.** `CAPTURE_RUNNING` (:24) hand-copies the running set `test_record_fixtures.py` also hand-
  copies; the module derives its ids from `test_record_fixtures.py`'s, so one hand-copy remains.
- **M6.** The bare `assert status == 200` names the request on failure.
- **m2, m3.** The excluded `ses_output` id is named in the docstring; the store directory is named
  by its own name, not the resource's `TRACE_DIR` spelling.

Tests pinning it: the module's two tests are the pin. The comments are the work; the assertions
stand.

Done-line: `just test devpro` (the drive module is in the `devpro` surface's tree); `just lint`.

## BD7 The new tests cover the paths the plan's fixes opened

Lifetime: shipped. Rating: expert.

Closes R-G1, M-G2, M-G3 and M-G4.

Scope:

- `tests/profiler/opencode-capture.test.ts`: the resumed path's self-naming case (R-G1); the
  prose-rescue observability case (M-G2); the faulty-write case's mode restore and sink-line
  assertion (M-G3).
- `devpro/harnesses/resources/opencode/profiler.ts`: the prose rescue writes the sink line with
  its own reason (M-G2) — a code change in the resource, not a comment edit, so the observability
  case has something to pass on.
- `devpro/profiler/read.py`: the two self-naming guards' predicates unified (M-G4).

Facts:

- **R-G1.** The resumed path's self-naming behavior — a follow-up whose `to` names the dispatching
  session writes no resume — is untested; the record-level case catches it only by omission. A
  case dispatches, resumes with the self-id, and asserts no resume record stands.
- **M-G2, the resolution.** A self-naming top-level id plus prose naming a real child returns the
  child and writes no sink line — the mis-naming is unobservable. It should be observable: the
  rescue is the host's shape surprise, the capture's forensics exist for exactly that, so the
  prose rescue writes the sink line with its own reason, and the comment says so.
- **M-G3.** The faulty-write case restores `0o644` rather than the created `0o600`, and asserts
  nothing of the failed append's sink line; it restores the created mode and asserts the line.
- **M-G4.** The two self-naming guards use different predicates — `_dispatched` gates on
  `harness == "opencode"`, `dispatcher_of` asks nothing (`read.py:294-336`, :706-716) — so a claude
  record carrying `child_agent_id == session` finds the sites disagree. One predicate, harness-
  agnostic, both sites read.

Reference search: `git grep -n "_dispatched\|dispatcher_of" -- devpro tests` returns the two
definitions and their callers in `read.py` and the pages' read boundary; the unification changes
no signature, so no caller moves.

Tests pinning it: the bun suite's resolver cases; the reader's tests. Tests added: R-G1's and
M-G2's cases, with the defects named above; M-G3's assertions join the existing case.

Done-line: `just test` (the `bun` and `profiler` surfaces run the capture's suite and the reader's);
`just lint`.

