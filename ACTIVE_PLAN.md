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

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the post-plan review PR1 landed.

## PB1 Post-plan burndown: draft the items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
