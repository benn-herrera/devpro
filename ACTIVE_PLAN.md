# Agent tracking refactor — plan

It cites its design as [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), at the repository root. Its
8 SPEC delta, 1 Code delta and 5 ARCHITECTURE delta entries are cited by link in each package's
*Applies* line below, never carried; each package that implements an entry
applies it to its target verbatim except its relative links, which are rebased to the destination
file, and `just dev-check-design-deltas-applied` verifies the application.

The plan moves the plan status table into a status document the activity capture writes the dispatch
notes of, adds the `edit-plan-ticket` verb the capture writes those notes through, and makes one
dispatch color the same on every surface it shows. The `## Status` table moves into the new
`ACTIVE_PLAN_STATUS.md` only after P1's reader change has landed: P1's reader accepts the table in
either place, but the readers today read the plan alone, and a table moved ahead of them leaves them
finding none.

Out of scope, everywhere below: the in-flight plan and active design are another session's — no
package edits `ACTIVE_PLAN.md`, `ACTIVE_DESIGN/` or `ROADMAP.md`, and migrating the in-flight plan to
the status-document form is nobody's package here; that form change applies at next plan creation,
and the in-flight plan migrates at its merge or dies embedded at its landing.

Run order was linear, P1 through P9, and ran with the owner-directed insertions (P2a, P5a, Z1,
P9b) and P9 ahead of P7 — P7's live probe and P8's claude write path run from the **claude
session**, which takes the plan up from this document and the status document. P6b runs before
P7: the installed claude hook names no wrapper the install writes, so no claude session's store
gains a record until P6b lands and the install is re-run. PR1 and PB1 are held until P7 and P8 land. No concurrency is intended, and every package shares
the build tree. The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)); the
landing rule there governs the final gate run.

## Status

The status table lives in [ACTIVE_PLAN_STATUS.md](ACTIVE_PLAN_STATUS.md), which only the
`edit-plan-ticket` verb writes after its creation.

## Design

[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Five of its entries share
two headings and so two anchors — `index` (the kanban index, the deployed-surfaces index, the
harness-profiler index) and `the-agents-column` (the SPEC delta's, the ARCHITECTURE delta's) — so
each citation below names which delta's entry it applies.

### P1 Status document in the plan-form readers

Lifetime: shipped. Applies [check-plan](ACTIVE_DESIGN.md#check-plan) (all 3 pairs).

Scope: `devpro/doccheck/planform.py`, `devpro/doccheck/plancheck.py`, and their tests
`tests/dicing/test_planform.py`, `tests/dicing/test_plancheck.py`.

Facts it acts on:

- The status-table finder's own docstring, `devpro/doccheck/planform.py:316`: "The first table under
  a `## Status` heading whose headers include Package and State; None" — the reading the entry
  replaces with the status document first, the plan itself where the document is absent.
- The status document is `ACTIVE_PLAN_STATUS.md` at the repository root; where it exists the plan is
  read for its headings and its release line.
- Referencing files of the changed reading, from `git grep -ln planform -- devpro tests devtools`:
  `devpro/doccheck/plancheck.py`, `devpro/kanban/board.py`, `devpro/kanban/server.py`,
  `tests/dicing/test_board.py`, `tests/dicing/test_plancheck.py`, `tests/dicing/test_planform.py`.
  With no status document on disk the reading is unchanged, so the kanban files need no edit here;
  P4 works from the changed reader.

Tests: the added cases fail on a reader that still takes the plan's own table while a status
document exists (it would report the plan rowless), and on a `Dispatch` header refused where the
entry accepts it. `tests/dicing/test_planform.py` and `test_plancheck.py` pin the current reading
and are updated in scope.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the pairs this plan's later packages
apply — a pair no later package applies is a failure.

### P2 The edit-plan-ticket verb

Lifetime: shipped. Applies
[edit-plan-ticket](ACTIVE_DESIGN.md#edit-plan-ticket) (whole new leaf, no pairs)
and the deployed-surfaces [index](ACTIVE_DESIGN.md#index) entry (1 pair).

Scope: `devpro/doccheck/ticketedit.py` (new), registration in
`devpro/cli.py`, new tests, and the two document changes above.

Facts it acts on:

- No incumbent exists: `git grep -n edit-plan-ticket` returns nothing (ran in this session). Today
  the only writer of a status row is a session's hand edit; the verb is that writer's replacement,
  and the design's entry is its whole contract — options, lockfile, messages, exit codes.
- Verb registration pattern: `devpro/cli.py:146` `add_dashboard_verbs(verbs)` shows a subcommand
  module's `add_verbs` joining the parser; the verb joins the same way.
- Dispatch-identifier validation reads the activity capture's stores; the store readers live in
  `devpro/profiler/read.py` (`git grep -n "def dispatch_notes\|def running_dispatches" --
  devpro/profiler/read.py` names them). Respect the one-way module split CONVENTIONS states
  ([a module split runs one way](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-module-split-runs-one-way.md#a-module-split-runs-one-way))
  when choosing where the validation reads from.

Tests: each refusal row of the entry's condition table (`no such package`, `not a state`,
`no such dispatch`, the usage error, `no project root`, `cannot read`) gets the case that fails
without it; idempotence gets the second `--add-agent-id` of the same id leaving the cell unchanged.
Each test names the defect it fails on.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the later packages' pairs.

### P3 The dispatch note write, opencode capture

Lifetime: shipped. Applies [the opencode
capture](ACTIVE_DESIGN.md#the-opencode-capture) (1 pair), [the dispatch note
write](ACTIVE_DESIGN.md#the-dispatch-note-write) (whole new leaf, no pairs), and
the harness-profiler [index](ACTIVE_DESIGN.md#index) entry (1 pair).

Scope: `devpro/harnesses/resources/opencode/profiler.ts` and
`devpro/harnesses/resources/opencode/index.ts`; their TypeScript stand-in/tests; the ARCHITECTURE
document changes above.

Facts it acts on:

- The record write for a subagent or task call is the opencode plugin's `execute.after`:
  `git grep -ln "execute.after" -- devpro` returns `devpro/harnesses/resources/opencode/profiler.ts`,
  `devpro/harnesses/resources/opencode/index.ts`, `devpro/profiler/read.py` (ran; read.py's hit is
  the Python reader of the same records, not a writer).
- The header line the capture reads is the one the plan-status-form entry defines: the brief's first
  line holding a non-whitespace character; the capture reads nothing of the brief beyond it.
- The verb invocation is a subprocess of the hook, run once per record write after the append; its
  failure leaves the record standing, names the reason on stderr, and raises nothing.
- `git grep -n plan_target` returns nothing today (ran): the field is new.

Tests: the runner's stand-in gains the launch shape; the added case fails on a capture that writes
no `plan_target` for a `design`- or `plan`-naming brief, or that raises a verb failure out of the
hook.

Done-line: `just test devpro` passes (exit 0); `just lint-runner-typescript` exits 0 with no type
error; `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the later packages' pairs. The leaf's
claude paragraph describes behavior P8 completes; between this package and P8 the leaf is ahead of
the claude code, which the plan accounts for here.

The pairs' links arrive destination-relative and need no rebasing: the opencode-capture pair's text
links `the-dispatch-note-write.md` in its own directory and
`../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form` from
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/`, both read as written in the design
(ACTIVE_DESIGN.md:393-405); `just test docs` is the check that confirms it.

### P4 The board joins the Dispatch cell

Lifetime: shipped. Applies
[plan-status-form](ACTIVE_DESIGN.md#plan-status-form) (all 6 pairs), the kanban
[index](ACTIVE_DESIGN.md#index) entry (2 pairs), [the plan columns are
read-only](ACTIVE_DESIGN.md#the-plan-columns-are-read-only) (1 pair), and the
ARCHITECTURE delta's [the-agents-column](ACTIVE_DESIGN.md#the-agents-column) entry's
mode pair (the status table read from the status document where one exists).

Scope: `devpro/kanban/server.py`, `devpro/kanban/board.py`, `devpro/profiler/read.py`
(`dispatch_notes` and its call site), tests `tests/dicing/test_board.py`,
`tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`, and one justfile edit,
named as such: the `TEST_SURFACE_MAP` row `tests/dashboard/test_server.py kanban`, inserted between
the `tests/dashboard/test_board_panel.py kanban` row and the `tests/ devpro` row
(justfile:335-336). Without it the file falls to the `tests/ devpro` row and `just test kanban`
never runs the test this package's change pins. `devtools/tests/test_changed_map.py` refuses
out-of-order rows, which fixes the row's placement.

Facts it acts on:

- The join's source today, `devpro/kanban/server.py:206`:
  `replace(pkg, dispatch_colors=dispatch_notes([pkg.note], self._agents) if pkg.state in columns else [])`
  — the State cell's note is what the board reads dispatch notes from; the entry moves the source to
  the row's `Dispatch` cell.
- `devpro/profiler/read.py:303`: `def dispatch_notes(notes: list[str], running: list[Dispatch]) ->
  list[str]` — the helper keeps its shape; its caller passes the Dispatch cell's identifiers.
- The board's mode, `devpro/kanban/board.py:206`, reads the status table through `planform`, so the
  status-document rule P1 landed reaches it without a second implementation.
- Tests pinning the changed behavior: `tests/dashboard/test_server.py:430` (`test_a_running_dispatch_colors_its_packages_dots`)
  and its `dispatch_colors` assertions through line 462 — updating them in scope.

Tests: the moved join's cases fail on a board still reading the State cell's note.

Done-line: `just test kanban` passes (exit 0) — with the new map row it runs
`tests/dashboard/test_server.py`; `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly P5's and P6's pairs.

### P5 Sixteen hues, one color home

Lifetime: shipped. Applies the ARCHITECTURE delta's
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column) entry's palette pair (the
one-home derivation) and [the page template and its
presentation](ACTIVE_DESIGN.md#the-page-template-and-its-presentation) (1 pair),
and the SPEC delta's [the-agents-column](ACTIVE_DESIGN.md#the-agents-column)
entry's color pair (sixteen hues).

Scope: `devpro/profiler/read.py`, `devpro/kanban/assets/board.css`, `devpro/kanban/assets/board.js`,
`devpro/profiler/pages.py`, `devpro/profiler/view.html` (the page template the palette pair's
`--c0…--c15` text governs; without its `PALETTE` and hue mapping the pair cannot hold),
`devpro/dashboard/server.py` and `devpro/profiler/pages.py`'s `Depth` constructions
(`dashboard/server.py:190`, the page handler's; `pages.py:859`) — two sites, both of which must
thread the derivation's one spelling, so editing one and not the other fails the page-template
test — and the definitions color constants the palette's narrowing retires options from (the
search below names them). Tests as below.

Facts it acts on:

- `devpro/profiler/read.py:115`: `DISPATCH_HUES = 8` — the palette the entry widens to sixteen hues
  alternating in value, with the derivation read.py already owns named the one home: read.py:112-114
  already states "the board and the profiler's sequence diagram wear the same palette"; the entry
  adds the pages' dispatch hues to that claim, it does not move the home.
- `devpro/kanban/assets/board.css:10`: "The sequence diagram's palette is the layer's too —
  --c0…--c7" — the CSS carries the hues today; it carries `--c8`…`--c15` after.
- The page template's rule changes in `devpro/profiler/pages.py`: a context a dispatching call opens
  wears the dispatch's color from the derivation, not the page's sequence; the remaining contexts
  keep the sequence hues from 1 up, skipping the root's; hue 0 stays the accent.
- The fully unsaturated of the earlier eight leave the option set the definitions' colors choose
  among: `git grep -ln "hue" -- devpro/definitions` returned nothing (ran), so the chooser is a
  constant table elsewhere in the package — locate it with
  `git grep -n "c0\|--c\|#\h\h\h" -- devpro/profiler devpro/kanban` before editing, and name what
  you found in the report.
- Tests pinning the changed behavior: `tests/dashboard/test_board_panel.py:471-484` (the rank
  arithmetic) and `:535-543` (the pin that `board.js` maps exactly `DISPATCH_HUES` hues) — updating
  them in scope.

Tests: the palette-width and alternation cases fail on an eight-hue palette or on adjacent hues that
fail to hold apart; the page-template case fails on a dispatch-opening context still taking the
sequence hue.

Done-line: `just test profiler` passes (exit 0); `just test kanban` passes (exit 0); `just test
docs` reports `broken: 0` and no orphan; `just dev-check-design-deltas-applied` reports unlanded
exactly P6's pairs.

### P6 Column header dots and the plan_target payload

Lifetime: shipped. Applies
[columns-and-cards](ACTIVE_DESIGN.md#columns-and-cards) (2 pairs), the SPEC delta's
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column) entry's join pair, and the
ARCHITECTURE delta's [the-agents-column](ACTIVE_DESIGN.md#the-agents-column)
entry's payload pair. With this package's run, `just dev-check-design-deltas-applied` reports
nothing.

Scope: `devpro/profiler/read.py` (each agents entry carries the dispatch's `plan_target`),
`devpro/kanban/server.py` (the board panel's header-dot payload), `devpro/kanban/assets/board.js`
(the Design and Drafted column headers' dots; a card's dot never names a whole-document dispatch),
`devpro/kanban/assets/board.css` (the applied pair's text states the dots' right-justified
placement in the header cell, which `board.js` alone cannot exhibit),
tests `tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`.

Facts it acts on:

- `devpro/kanban/server.py:218`: `"agents": [_card(dispatch) for dispatch in self._agents]` — the
  payload the entries' targets extend with the dispatch's target.
- `git grep -n plan_target` returns hits only after P3 lands them (nothing today, ran); P6 threads
  the field from the stores' records through read.py's derivation to the panel payload.
- A dispatch whose brief's line names `design` or `plan` joins no row: its dot sits in the column
  header while it runs; a card's dot names a dispatch working under that one package only.

Tests: the header-dot and card-dot cases fail on a card carrying a whole-document dispatch's dot, or
on a header missing the dot of a running `plan`-targeted dispatch.

Done-line: `just test kanban` passes (exit 0); `just test profiler` passes (exit 0); `just test
docs` reports `broken: 0` and no orphan; `just dev-check-design-deltas-applied` reports
`pairs: 24, landed: 23, pending: 1, drifted: 0, conflicting: 0, problems: 0` — every pair landed but
the Code delta pair P9 applies.

### P7 Live-dispatch probe and the claude launch fixture

Lifetime: persistent — the committed deliverable is the fixture and its test in `tests/profiler/`;
the probe's dispatches and observations are scratch under `.devpro-temp/`.

Scope: `tests/profiler/claude-launch-fixture.json` and `tests/profiler/test_claude_dispatch_note.py`
(new); a live background dispatch made from the taking session; scratch under `.devpro-temp/`.

Facts it acts on:

- Precondition: P6b landed and `just agents` re-run after it, so the installed
  `.claude/skills/devpro/hooks/hooks.json` runs `"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler
  capture claude` and `.devpro-temp/.profiler-claude/` holds the taking session's records. Before
  that the hook names a wrapper the install does not write, and the probe has no record to read.
- The design's claude mechanism is conditional on the observed hook surface: the launch
  `PostToolUse` of a background `Agent` call carrying the brief and the child's `agentId`. The
  capture's existing dependence on `agentId` is `devpro/profiler/capture.py:327`:
  `child_id = response.get("agentId") if is_parent else None`; the claude hook runs the capture
  through the installation's wrapper (`devpro/profiler/capture.py:4`).
- The probe: dispatch one background subagent whose brief opens with the header line the
  plan-status-form entry defines (`devpro-dispatch: P7`), then read the claude store's records for
  that launch. The claude note write is not implemented yet — the probe observes the record, never
  the note.

The probe's report, either way the observation goes, records: the field names the launch record
carries, and whether the brief's text and the child's identifier are present among them. Where the
observation contradicts the design's account — no brief in the launch payload, or no `agentId` —
that recorded finding is the report's content and P8 does not run against a surface the probe
contradicted.

Tests: the committed fixture pins the observed launch shape; the test fails when the capture's
claude path reads that shape wrongly — the defect P8's write would otherwise commit against an
assumed shape.

Done-line: `just test profiler` passes (exit 0), with
`tests/profiler/test_claude_dispatch_note.py` — the fixture-pinned shape test — among the run; the
fixture `tests/profiler/claude-launch-fixture.json` is in the closing commit.

### P8 The claude capture's dispatch-note write

Lifetime: shipped. No entry left to apply — [the dispatch note
write](ACTIVE_DESIGN.md#the-dispatch-note-write) leaf landed with P3; this package
completes its claude paragraph.

Scope: `devpro/profiler/capture.py`, tests `tests/profiler/test_claude_dispatch_note.py`.

Facts it acts on:

- Precondition: P7's fixture and its observed shape; this package builds on that observation, never
  on the design's conditional account alone.
- At the launch `PostToolUse` of a background `Agent` call, the capture reads the brief's first
  non-blank line; a package target invokes `devpro edit-plan-ticket <package>
  --add-agent-id=<child's agentId>` once per record write, after the record is appended; a `design`
  or `plan` target is carried in the record's `plan_target` and no verb runs; a failure names its
  reason on stderr and raises nothing.
- A synchronous call's timing is the design leaf's own account, not this plan's assertion: a
  synchronous `Agent` call completes before its `PostToolUse` fires, so its note is written at the
  child's end and the dispatch's dot is post-hoc
  ([the dispatch note write](ACTIVE_DESIGN.md#the-dispatch-note-write), the
  harnesses' timing paragraph).

Tests: the write path's cases run against P7's fixture and fail on a capture that writes the note
before the record stands, that drops a verb failure silently, or that misses the header line's
blank-line tolerance.

Done-line: `just test profiler` passes (exit 0), with the write-path cases in
`tests/profiler/test_claude_dispatch_note.py` among the run.

### P9 Definitions and skill text

Lifetime: shipped. Applies the Code delta's [the development skill's *Plan status*
section](ACTIVE_DESIGN.md#the-development-skills-plan-status-section) entry — the
model-facing text is brought to the form the applied entries state.

Scope: `devpro/definitions/skills/development.py`,
`devpro/definitions/skills/guide.py` where it describes the board's agents column or the status
table.

Facts it acts on:

- `git grep -n "## Plan status" -- devpro/definitions/skills/development.py` returns
  `devpro/definitions/skills/development.py:245` — the section whose form the
  status document replaces: the table lives in `ACTIVE_PLAN_STATUS.md`, its headers gain
  `Dispatch`, and the dispatch note is written by the activity capture when it records the
  dispatch's opening, from the brief's header line, into that cell — no session edits it by hand.
- `git grep -n "writes its dispatch note into the row" -- devpro/definitions/skills/development.py`
  returns `devpro/definitions/skills/development.py:356` — the Dispatch section's return rule,
  "writes its dispatch note into the row: the capture's record of the dispatch is the identifier's
  source — never inferred", which loses its note-writing half to the capture and keeps the State
  cell's writing with the dispatching session.
- `git grep -n "Setting work aside moves every" -- devpro/definitions/skills/development.py`
  returns `devpro/definitions/skills/development.py:206` — the set-aside rule, which gains
  `ACTIVE_PLAN_STATUS.md` becoming `<topic>_PLAN_STATUS.md`.
- The brief-reminder text the Dispatch section carries gains the header line's requirement and the
  Dispatch cell's exclusivity alongside the Status table's.
- The lowercase search `git grep -ln "status table" -- devpro/definitions` returns only
  `devpro/definitions/skills/development.py`; `devpro/definitions/skills/guide.py` enters scope
  through the case variant — `git grep -ln "status table\|Status table" -- devpro/definitions`
  returns both (ran) — and its hit is `guide.py:485`: "**`ACTIVE_PLAN.md`:** its Status table.",
  whose location claim the status document replaces. guide.py is edited only where its description
  contradicts the landed form.

Done-line: `just test render` passes (exit 0);
`just dev-check-design-deltas-applied` reports `pairs: 25, landed: 25, pending: 0, drifted: 0,
conflicting: 0, problems: 0` — Z1 landed the started-store guard's pair after this line was first
written. The design gained that entry on the owner's decision while the plan runs.

The trim the owner approved alongside the re-land (F2, F4, F5, F3; F1 superseded — the step-down
default is a tuning hole, and a test forbids a hole sharing a paragraph with a list or table) and
the restructure P9b are landed: the rendered body is 424 lines, the cap test passes, and the named
breakage is resolved.

### P2a The verb writes the form's state word

Lifetime: shipped. No design entry to apply — the fix implements the edit-plan-ticket contract
`ACTIVE_DESIGN.md` already states, which P2's implementation writes through verbatim. The written
spelling's authority is the SPEC's: `in-progress` meaning the form's `in progress`
([edit-plan-ticket](PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md#edit-plan-ticket)),
and the state word the form defines is `in progress`
([Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) — the design's line
states the input spelling's meaning; the SPEC's terms pin what the cell carries.

Scope: `devpro/doccheck/ticketedit.py` (the state word's mapping to its written form),
`tests/dicing/test_ticketedit.py` — the case that fails without it, and the two cases the fix
makes fail, updated in scope: `test_the_state_word_matches_without_regard_to_case` asserts the
hyphenated `in-progress` today, and the note case before it asserts `in-progress dispatched`.

Facts it acts on:

- `ACTIVE_DESIGN.md:312-314`: "`--set-state=<word>`: `<word>` is one of `drafted`, `dispatchable`,
  `in-progress`, `landed`, matched without regard to case, `in-progress` meaning the form's
  `in progress`." The written cell carries the form's word, never the input spelling.
- Today's behavior, observed live in this session:
  `just dev-devpro edit-plan-ticket P9 --set-state=in-progress` wrote a cell reading
  `in-progress`, and `just dev-check-plan` refused it — "State cell opens with no state word:
  found ` in-progress `". The mapping's home is `devpro/doccheck/ticketedit.py:41`
  (`SET_STATE_WORDS = (*STATE_WORDS, "in-progress")`) feeding `_state`'s written word.
- Referencing files, from `git grep -ln SET_STATE_WORDS -- devpro tests`:
  `devpro/doccheck/ticketedit.py` only.

Tests: the added case fails on a verb that writes `in-progress` into the cell for a
`--set-state=in-progress` invocation — the cell reads `in progress`, the form's word; the
hyphenated spelling exists so the CLI value holds no space, not as a written form.

Done-line: `just test devpro` passes (exit 0); `just dev-check-plan` reports no problem.

### Z1 The resolver discovers the spawn that never ran

Lifetime: shipped. Applies [the started-store guard](ACTIVE_DESIGN.md#the-started-store-guard)
(1 pair).

Scope: `devpro/harnesses/resources/opencode/profiler.ts` (the resolver's candidate derivation and
its guard), `tests/profiler/test_capture.py`, `tests/profiler/profiler_contract_runner.ts` (the
stand-in and the cases that pin the resolver's decisions).

Facts it acts on:

- The live diagnosis, this session, per the stores: four ghost cards stood for hours. Each child is
  named by dispatch records in its dispatcher's store — `Agent` call records whose `child_agent_id`
  is the child and whose result text is the launch prose (`ok: true`, "working in the background"),
  the launch acknowledgment's shape: `ses_dd5bc7ad4…`, `ses_dd5badd93…`, `ses_dd5b95a59…` in this
  session's store (acked 02:23–02:26Z, each refused at capacity before its first record — this
  session's record), and `ses_dd71feae7…` in `ses_dda11144…`'s store (acked 19:55Z, resumed 20:07Z;
  the dispatching host is gone). No child store existed for any of the four until the stopgap wrote
  the discoveries at 04:36:40; `.devpro-temp/resolver-debug.jsonl` shows the resolver passing
  continuously with `zombies: []` throughout.
- The candidate derivation scans store files (`readdirSync` over the store root), so a store-less
  child never enters the pass; the started-store guard excludes it in the capture besides. The
  entry's rule is the fix on both: the dispatch records themselves become a candidate source — the
  same records `acknowledged(root, id)` already reads for `child_agent_id` — and a child named only
  by dispatch records, whose record's `at` (the launch moment the call's return stamps) stands more
  than five minutes behind the tick's `now()`, is discovered, the store created by the write. The
  grace lands as a named constant beside `RESOLVE_MS`.
- `git grep -n "acknowledged and never started" -- devpro` returns the guard's comment sites in
  `profiler.ts` and the Python reader's comments; no test pins the guard — the added cases name it.

Tests: the added case fails on a resolver that leaves a store-less acknowledged child undiscovered
past the grace. The runner's `s-unstarted` fixture (profiler_contract_runner.ts:262) is the
acknowledged-no-store shape; the grace is exercised through fixture data, not a clock stub — the
fixture's dispatch record carries an `at` minutes behind the tick's real `now()` — and the boundary
gets the case on each side (discovery past the grace, none inside it). The reader cases live beside
`test_capture.py`'s resolver cases.

Done-line: `just lint-runner-typescript` exits 0; `just test devpro` passes (exit 0);
`just dev-check-design-deltas-applied` reports `pairs: 25, landed: 25, pending: 0, drifted: 0,
conflicting: 0, problems: 0`.

### P5a The page-template hue pin follows the palette pair

Lifetime: persistent. No design entry to apply — the pin updates to the behavior P5's landed pairs
state.

Scope: `tests/dashboard/test_server.py`
(`test_a_child_pages_fresh_context_skips_the_roots_hue`, failing at HEAD: expects hue `1` for
`s-grand` where the derivation gives `3`), and `devtools/scripts/test.sh`'s kanban list (:40),
which gains the file — the kanban surface list predates P4's `TEST_SURFACE_MAP` row, so without
this line `just test kanban` collects nothing from the file and the done-line is not evidential.

Facts it acts on:

- The failure shows under `just test devpro` at HEAD (observed by the P2a review; confirmed by
  this package's isolated run) — the `devpro` catch-all collects `tests/dashboard/`; the plan's
  earlier claim that the `kanban` surface carried it was P4's latent routing drift, corrected by
  the scope's test.sh line.
- The page-template pair (landed) moves dispatch-opening contexts onto the derivation's hue; the
  remaining contexts keep the sequence hues from 1 up, skipping the root's, and no longer consume
  sequence numbers for the dispatch contexts they follow — the pin asserts the numbering as it was
  before that shift.
- The verification is reading the shifted expectation against the pair's rule as the derivation
  implements it, then updating the pin to the value the rule gives and naming the pair in the
  test's docstring.

Tests: the updated pin fails on the pre-P5 derivation — the numbering that lets a dispatch-opening
context consume a sequence number.

Done-line: `just test kanban` passes (exit 0).

### P9b The skill body carries directives; mechanism and rare procedures move to leaves

Lifetime: shipped. No design entry to apply — the restructure is the development skill's own body
and references, acting on the owner's directive-vs-mechanism decision. The skill renders into
consuming projects that carry no PROJECT_DOCS, so
mechanism in the body is kept, deleted, or leaf-moved — never cited; where the stripped mechanism's
full account already lives in SPEC (`edit-plan-ticket.md`, `plan-status-form.md`) and ARCHITECTURE
(`the-dispatch-note-write.md`), the body's directive survives and the machinery's restatement goes.

Scope: `devpro/definitions/skills/development.py` (the body strips, the two new reference leaves
with their Route rows, and the *Full review*'s Periodic-review pointer repointed to its leaf),
`devpro/definitions/skills/guide.py` (the stale line naming a removed plan-count target,
:295-297), `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` (the seven-sites sentence, the
"render whole" claim, and "one SKILL.md and seven supporting files" — all describe body sections
that thin or move).

Facts it acts on:

- The rendered body stands at 502 against the 500 cap; the cap test
  (`tests/render/test_prose.py::test_no_rendered_definition_exceeds_the_line_cap`) is the guard
  this package satisfies, and no new test is added — the cap is the check.
- Tier 1, mechanism strips in place (headings stay; ≈ −29): *Plan status*'s dispatch-note bullet
  keeps the term's name, the header-line format, "the capture's to write" and the ids-are-not-
  removed clause (that clause has no other home — the *Plan status* section keeps it), dropping the when-written
  and inference machinery (`edit-plan-ticket.md` and `the-dispatch-note-write.md` carry it);
  *Design*'s delta-application bullet keeps cite-by-link, apply-verbatim, rebase and the
  deltas-applied completion, dropping the whitespace/pair-matching semantics
  (`check-design.md` carries them); *Plans*'s set-aside bullet keeps the rename, citation rewrite,
  Release drop and return rule as the directive skeleton, dropping the per-file spelling examples and what SPEC's Plan Status
   Form restates (plan-status-form.md:16-24) — the prohibition's
  single-home rule holds: *Plan status* keeps the prohibition's definition, *Dispatch* keeps its
  directive lines and citation — no duplication.
- Tier 2, access-moment moves (≈ −82): *Periodic review* (−47) moves to a new
  `references/periodic-review.md` and *Post-plan review* (−35) to
  `references/post-plan-review.md`, each replaced by a stub that carries the section's TRIGGER —
  the count-plus-direction rule for the first, the shipped-package presence rule for the second —
  since a bare pointer never fires; each leaf gains its Route row. The by-name citations
  (guide.py and the architect definition for both; `references/project-documents.md`'s Full review
  for *Periodic review*) resolve because the stubs keep the section names.
- Constraint from the tuning-hole invariant
  (`tests/render/test_families.py::test_no_tuning_hole_shares_a_paragraph_with_a_list_or_table`):
  the step-down default's tuned literal cannot sit in or beside a table — the F1 form the owner
  first approved is unavailable, and the strip leaves that paragraph standing.

Tests: no case is added — the cap test is the guard this package satisfies, and it fails at the
current tree (502 > 500). The term-spelling and tuning-hole tests pin the restructure's edges.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-plan` reports no problem.

### P6b The claude profiler hook runs the wrapper the install writes

Lifetime: shipped. No design entry to apply. SPEC and ARCHITECTURE already put the wrapper at the
install directory's `tools/devpro.sh`. The hook command and two ARCHITECTURE leaves are wrong, and
this package corrects them. Rating: mechanical.

Scope: `devpro/harnesses/claude.py` (`INSTALL_WRAPPER` and its comment, `_PROFILER_COMMAND`, the
`_AGENTS_PATH_RULE` comment's reference to `INSTALL_WRAPPER`), `tests/install/conftest.py`
(`_PROFILER_COMMAND`), `tests/install/test_staging.py` (one added case),
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`,
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-install-renders-and-copies.md`,
`devpro/profiler/hooks.py` (the `PROJECT_WRAPPERS` comment, `:42-46`, only). The constants in
`hooks.py` are not edited. Its `INSTALL_WRAPPER` (`:41`, `".claude/skills/devpro/tools/devpro.sh"`)
is relative to the project, not the plugin root, and is correct as it stands.

Facts it acts on:

- The plugin root is `.claude/skills/devpro/`. `command ls .claude/skills/devpro/.claude-plugin/`
  returns `plugin.json`, and `command ls .claude/skills/devpro/tools/` returns `devpro`, `devpro.sh`
  and `runner-snippets`. So `${CLAUDE_PLUGIN_ROOT}` is that directory, and the wrapper is at
  `${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh`.
- The installed hook names a path that does not exist. In `.claude/skills/devpro/hooks/hooks.json`,
  every `matcher "*"` profiler entry has the command
  `"${CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh" profiler capture claude`.
  `command ls .claude/skills/devpro/skills/devpro/tools/devpro.sh` returns `No such file or directory`.
  `grep -c 'CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json`
  returns `6`, one for each of the six profiler events (`claude.py`'s `_PROFILER_EVENTS`), and
  `grep -c 'CLAUDE_PLUGIN_ROOT}/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json` returns `0`.
- The wrapper the install writes is an executable file: `command ls -l
  .claude/skills/devpro/tools/devpro.sh` returns `-rwxrwxr-x@ 1 agent-user  agent-group  801 Nov 29
  21:34 .claude/skills/devpro/tools/devpro.sh`. `devpro/install/install.py:622` writes it with
  `mode=0o777`.
- The wrong path comes from `devpro/harnesses/claude.py:80`, `INSTALL_WRAPPER =
  "skills/devpro/tools/devpro.sh"`. It is used at `:87` in `_PROFILER_COMMAND`. It was introduced by
  commit `6bffe754` (B11), whose message quotes the same command.
- The comment above `:80` (`:76-79`) says that "the claude harness profile's `project_wrapper` is the
  same path". That is false. `devpro/harness.py:298` builds `project_wrapper` as
  `project_harness_dir / plugin_dir / WRAPPER`, which is `.claude/skills/devpro/tools/devpro.sh`.
  `INSTALL_WRAPPER` is that path with its `.claude/` removed, so it is relative to the harness
  directory, while `CLAUDE_PLUGIN_ROOT` is the plugin directory. The comment also says the module is
  "a literal" to keep the profiler's modules off the install's import path. That reason does not
  cover the install's own constant: `devpro/install/install_base.py:34` defines
  `WRAPPER = f"{TOOLS_DIR}/devpro.sh"` (`tools/devpro.sh`, relative to the plugin root), and
  `devpro/harness.py:31` already imports it (`from devpro.install.install_base import WRAPPER`).
  claude.py imports `devpro.harness`, so importing `WRAPPER` adds nothing to its import path. The fix:
  delete `INSTALL_WRAPPER` and its comment, and build `_PROFILER_COMMAND` from `install_base.WRAPPER`.
  The `_AGENTS_PATH_RULE` comment (`:34-38`) cites "`INSTALL_WRAPPER` below" at `:37`. Drop that
  clause with the constant, and keep the comment's own claim.
- `devpro/profiler/hooks.py:44-46` ends its reason with "as `INSTALL_WRAPPER`'s comment says of the
  claude one", which cites the `claude.py:76-79` comment this package deletes. The reason is already
  stated in place, so drop the clause. The sentence becomes: "Literals, not derived:
  `Harness.project_wrapper` renders the same paths, but importing a profile here would put the
  definitions on the capture's import path."
- The record that settles the right path:
  - SPEC `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md:58` ("`tools/devpro.sh`, the
    wrapper") and `:175` ("that install directory's `tools/devpro.sh profiler capture claude`")
  - SPEC `PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md:43` ("the installation's wrapper sits
    in the install directory's `tools/`")
  - ARCHITECTURE `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:12` and `:68` (the wrapper
    `tools/devpro.sh`)
- Stale ARCHITECTURE text in scope:
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md:6-7` gives the command as
    `"${CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh" profiler capture claude`
    (`claude.INSTALL_WRAPPER`). It becomes `"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler capture
    claude`, and the citation becomes `install_base.WRAPPER`.
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-install-renders-and-copies.md:6` says "writes the
    wrapper at `skills/devpro/tools/devpro.sh`". That path is relative to the harness directory and
    is the same misreading the code made. Replace the clause "writes the wrapper at
    `skills/devpro/tools/devpro.sh`." with "writes the wrapper at the install directory's
    `tools/devpro.sh`."
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/one-path-to-the-capture.md:4-6` is accurate and is
    not edited.
- The reference search: `git grep -n 'INSTALL_WRAPPER\|skills/devpro/tools/devpro.sh\|project_wrapper'`
  (ran) returns these referencing files:
  - `devpro/harnesses/claude.py` (`:37`, `:78-80`, `:87`): in scope.
  - `tests/install/conftest.py:189` (`_PROFILER_COMMAND`, the old string): in scope. Its consumer is
    `tests/install/test_staging.py:35,105`.
  - `wiring.md:6-7` and `the-install-renders-and-copies.md:6`: in scope.
  - `one-path-to-the-capture.md:4-5` (`hooks.INSTALL_WRAPPER`, the project-relative path, correct):
    not edited.
  - `devpro/profiler/hooks.py:45`: the comment clause that cites `claude.py`'s comment. In scope,
    as the hooks.py fact above states.
  - `devpro/profiler/hooks.py:41,48,65`: hooks' own constant, correct, not edited.
  - `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md:41,43`, `devpro/harness.py:295`,
    `devpro/render.py:181`, `devpro/vocabulary.py:124,127`,
    `devpro/harnesses/resources/opencode/index.ts:50`,
    `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-stand-in-models-the-api-s-real-semantics.md:3`,
    `tests/render/test_render_refusals.py:158,163` and `tests/test_opencode_entry.py:574-575`: all of
    these are `project_wrapper`, which is project-relative and correct. Not edited.

  `git grep -ln 'CLAUDE_PLUGIN_ROOT'` (ran) also returns
  `PROJECT_DOCS/ARCHITECTURE/install/guardrail-hook.md` (the guardrail's script path, correct) and
  `ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md`. Neither names the wrapper. Under `devtools`,
  `git grep -n 'tools/devpro.sh' -- devtools` returns nothing.
- The effect: `command ls -la .devpro-temp/.profiler-claude/` returns only `s1.jsonl`, dated Nov 26.
  The live claude session made dozens of tool calls and wrote no record. The hook is `async`, and the
  comment at `claude.py:84-86` says why a missing wrapper blocks nothing, so the failure is silent.
- `.claude/` is untracked (`git check-ignore -v .claude/skills/devpro/hooks/hooks.json` returns
  `.gitignore:26:.claude/`). The reinstall step changes no tracked file, so the closing commit
  carries the source, the tests and the two leaves only.

Tests:

- Order: add the case first. `just test devpro tests/install/test_staging.py` must fail on it,
  naming `<plugin>/skills/devpro/tools/devpro.sh`. Only then apply the fix. (`test.sh` narrows the
  `devpro` surface to a path under `tests`, so this runs the case.)
- `tests/install/conftest.py:189` becomes
  `'"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler capture claude'`. The test that consumes it,
  `test_the_claude_registration_carries_the_profiler_on_every_event_it_captures`, keeps pinning the
  whole entry (`async`, `timeout`).
- The added case in `tests/install/test_staging.py` runs over a real `_definition_install` into
  `tmp_path`. For each of `_PROFILER_EVENTS`, it takes the profiler entry's command from the installed
  `hooks/hooks.json`, replaces `${CLAUDE_PLUGIN_ROOT}` with the installed plugin directory
  (`_claude_plugin(root)`), splits the command shell-wise, and asserts that its first word is an
  executable file in the installed tree.
- The defect the added case fails on: the profiler hook command, resolved against the plugin root,
  names a wrapper path the install does not write. At HEAD it fails on
  `<plugin>/skills/devpro/tools/devpro.sh`. It compares against the files the install wrote, not
  against a string.

Done-line:

- `just test devpro` passes (exit 0). Its `tests` directory holds `tests/install/` and
  `tests/profiler/`, and `devtools/scripts/test.sh` has no `install` surface.
- `just test docs` reports `broken: 0` and no orphan.

Reinstall step, after both runs pass: run `just agents`. Then
`grep -c 'CLAUDE_PLUGIN_ROOT}/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json` returns `6`,
and `grep -c 'CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json`
returns `0`. The report gives both counts. P7's precondition carries the observation of the live
store.

### PR1 Post-plan review

Lifetime: persistent. The reviewers are given the project documents and
[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), not this plan: the coder for
each changed language (Python; TypeScript — the opencode plugin resources), `devpro-architect`
(structure and the project documents' claims changed), and `devpro-prompt-engineer` (the
definitions' model-facing text and the project documents changed). Each reviewer writes their own
review in `.devpro-temp/`, independently; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`,
de-duplicating findings and reconciling them into one account, without waiting for an approval
between the last report and the write-up. The review document is never diced; this row is `landed`
in the commit that adds it; the review document is deleted in the commit that lands the plan, not
before.

Done-line: `just test docs` reports `broken: 0` and no orphan.

### PB1 Post-plan burndown drafting

Lifetime: persistent.

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.

Done-line: `just dev-check-plan` reports no problem.

## Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands. The drafting ticket: a
dispatch to `devpro-architect`, which drafts the section's items from the review document — work
packages under this section, one per root-cause group, each with its own ID, status-table row,
rating and one-commit close — then one `devpro-prompt-engineer` usability review over the drafted
items together, the revision applied, and each item's row set by its state. The main session drafts
the items itself only when the user asks the session itself to. Where the review finds nothing
needing a fix, this ticket lands having drafted no items and the plan ends.

The items move through the states individually, and the plan lands once the last item's row is
`landed`; this ticket stays `landed` throughout.
