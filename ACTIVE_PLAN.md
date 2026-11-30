# Agent tracking refactor — plan

It cites its design, diced at the repository root, through
[ACTIVE_DESIGN/entry-point.md](ACTIVE_DESIGN/entry-point.md). Its 10 SPEC delta, 7 ARCHITECTURE
delta and 1 Code delta entries are each cited by a link to its leaf in each package's *Applies*
line below, never carried; each package that implements an entry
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

[ACTIVE_DESIGN/entry-point.md](ACTIVE_DESIGN/entry-point.md). Two of its entries share the name
`the-agents-column`, one leaf under each delta (`spec-delta/`, `architecture-delta/`), so each
citation of it below names which delta's entry it applies.

### P1 Status document in the plan-form readers

Lifetime: shipped. Applies [check-plan](ACTIVE_DESIGN/spec-delta/check-plan.md) (all 3 pairs).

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
the design's edit-plan-ticket entry (whole new leaf, no pairs; its text is now [the moved
leaf's](ACTIVE_DESIGN/spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md), which BD2 applies),
and lists the leaf in `PROJECT_DOCS/SPEC/deployed-surfaces/index.md`. BD2 moves the leaf to
`dicing-and-checks/` with the entry's revised text, and removes that index line.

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
capture](ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md) (1 pair), [the dispatch note
write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md) (whole new leaf, no pairs), and
the [harness-profiler/index](ACTIVE_DESIGN/architecture-delta/harness-profiler-index.md) entry (1 pair).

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
(`ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md`); `just test docs` is the check that
confirms it.

### P4 The board joins the Dispatch cell

Lifetime: shipped. Applies
[plan-status-form](ACTIVE_DESIGN/spec-delta/plan-status-form.md) (all 6 pairs), the
[kanban/index](ACTIVE_DESIGN/spec-delta/kanban-index.md) entry (2 pairs), [the plan columns are
read-only](ACTIVE_DESIGN/spec-delta/the-plan-columns-are-read-only.md) (1 pair), and the
ARCHITECTURE delta's [the-agents-column](ACTIVE_DESIGN/architecture-delta/the-agents-column.md) entry's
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
[the-agents-column](ACTIVE_DESIGN/architecture-delta/the-agents-column.md) entry's palette pair (the
one-home derivation) and [the page template and its
presentation](ACTIVE_DESIGN/architecture-delta/the-page-template-and-its-presentation.md) (1 pair),
and the SPEC delta's [the-agents-column](ACTIVE_DESIGN/spec-delta/the-agents-column.md)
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
[columns-and-cards](ACTIVE_DESIGN/spec-delta/columns-and-cards.md) (2 pairs), the SPEC delta's
[the-agents-column](ACTIVE_DESIGN/spec-delta/the-agents-column.md) entry's join pair, and the
ARCHITECTURE delta's [the-agents-column](ACTIVE_DESIGN/architecture-delta/the-agents-column.md)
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
write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md) leaf landed with P3; this package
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
  ([the dispatch note write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md), the
  harnesses' timing paragraph).

Tests: the write path's cases run against P7's fixture and fail on a capture that writes the note
before the record stands, that drops a verb failure silently, or that misses the header line's
blank-line tolerance.

Done-line: `just test profiler` passes (exit 0), with the write-path cases in
`tests/profiler/test_claude_dispatch_note.py` among the run.

### P9 Definitions and skill text

Lifetime: shipped. Applies the Code delta's [the development skill's *Plan status*
section](ACTIVE_DESIGN/code-delta/the-development-skill-s-plan-status-section.md) entry — the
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
the design already states, which P2's implementation writes through verbatim. The written
spelling's authority is the SPEC's: `in-progress` meaning the form's `in progress` (SPEC's
edit-plan-ticket leaf),
and the state word the form defines is `in progress`
([Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) — the design's line
states the input spelling's meaning; the SPEC's terms pin what the cell carries.

Scope: `devpro/doccheck/ticketedit.py` (the state word's mapping to its written form),
`tests/dicing/test_ticketedit.py` — the case that fails without it, and the two cases the fix
makes fail, updated in scope: `test_the_state_word_matches_without_regard_to_case` asserts the
hyphenated `in-progress` today, and the note case before it asserts `in-progress dispatched`.

Facts it acts on:

- `ACTIVE_DESIGN/spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md`, its
  `--set-state` bullet: "`--set-state=<word>`: `<word>` is one of `drafted`, `dispatchable`,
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

Lifetime: shipped. Applies [the started-store guard](ACTIVE_DESIGN/architecture-delta/the-started-store-guard.md)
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
[ACTIVE_DESIGN/entry-point.md](ACTIVE_DESIGN/entry-point.md), not this plan: the coder for
each changed language (Python; TypeScript — the opencode plugin resources), `devpro-architect`
(structure and the project documents' claims changed), and `devpro-prompt-engineer` (the
definitions' model-facing text and the project documents changed). Each reviewer writes their own
review in `.devpro-temp/`, independently; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`,
de-duplicating findings and reconciling them into one account, without waiting for an approval
between the last report and the write-up. The review document is never diced; this row is `landed`
in the commit that adds it; the review document is deleted in the commit that lands the plan, not
before.

Done-line: `just test docs` reports `broken: 0` and no orphan.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md` — its findings, and its *Owner decisions*,
which govern where a finding's suggested fix differs. Each finding ID below (A1, B2, …) is the
review's. The items move through the states individually, and the plan lands once the last item's
row is `landed`; PB1 stays `landed` throughout.

Run order, serial: BD1, BD0, BD2, BD3, BD4, BD5, BD6, BD7, BD8, BD9. Every item shares the build
tree, so none runs concurrently with another. BD0 runs before BD2 because BD2's done-line onward
reads the diced design through `check-design`. BD2 builds on BD1's table access and BD3 describes BD2's
verb; BD5 builds on BD1's edit and BD4's opencode half; BD6 follows BD4 in `profiler.ts`; BD8
follows BD7 in `tests/dashboard/`.

Each item closes in one commit carrying its work and its status row.

Contract changes these items make are entries in the design,
[ACTIVE_DESIGN/entry-point.md](ACTIVE_DESIGN/entry-point.md). Every
*Becomes* block and every fenced whole text is applied to its target byte for byte: its links are
already written relative to the target file. Only links outside fences would be rebased, and the
entries these items apply carry none. Until BD0 lands, the applied-delta baseline is read from the
monolith: `just dev-devpro check-design --deltas-applied ACTIVE_DESIGN.md` stands at `pairs: 40,
landed: 15, pending: 25` before BD1 (the no-argument `just dev-check-design-deltas-applied` exits
2 while both forms exist, `both forms of the active design exist`). Each item that applies an entry
names in its done-line the count it leaves.

Every brief carries: no dispatched agent edits `ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md`,
`ACTIVE_DESIGN/`, `ACTIVE_DESIGN.md`, `ACTIVE_PLAN_REVIEW.md` or `ROADMAP.md`.

One review finding takes no change: D's first note, on the capture's module-scope `ticketedit`
import, is settled by the structural import rule (`test_every_import_is_at_module_level`).

### PB1 Post-plan burndown drafting

Lifetime: persistent. The items below are this ticket's draft; one `devpro-prompt-engineer`
usability review over them together, the `devpro-architect` revision, and each item's row set by
its state, complete it.

Done-line: `just dev-check-plan` reports no problem.

### BD1 The edit-plan-ticket verb reads and writes the table as the plan-form reader does

Lifetime: shipped. Rating: expert — the lock's retry, the public planform surface and the cell-span
rewrite are designed here. No design entry: the fix keeps SPEC's edit-plan-ticket leaf as it
stands; BD2 changes that leaf.

Covers A1, A2, A3, A5; the A notes (architect N3, N4; Python W11, N4, N5, N6, N7); the A tests to
cut; and D's note on architect N5's other half (the note write re-reading every store).

Scope: `devpro/doccheck/ticketedit.py`, `devpro/doccheck/planform.py`, `devpro/doccheck/cli.py`,
`devpro/profiler/read.py` (`_NOTE_TOKENS` and its one use only), `tests/dicing/test_ticketedit.py`,
`tests/dicing/test_planform.py`. `devpro/profiler/capture.py` is not edited: its call
`apply_edit(root, package, Edit(agent_id=agent_id))` (`capture.py:329`) already passes by keyword,
and with the check moved into `run` it simply no longer re-reads the stores. `apply_edit`'s
signature stays `(root, package, edit)`.

Facts it acts on:

- A1, the lock. `ticketedit.py:183-199` `_locked` opens `path + ".lock"`, `flock`s it, and
  `os.remove`s it on exit. A run blocked on the old inode then holds a lock no new run sees. The fix
  keeps SPEC's "removed as the verb exits, so overlapping invocations serialize": after `flock`,
  compare `os.fstat(fd).st_ino` with `os.stat(lock).st_ino`; where they differ or the path is gone,
  close and retry. On exit, remove the lockfile only while it is still this run's inode.
- A2, columns and row shape. `ticketedit.py:160`:
  `if found is None or not found or found[0] != package:` refuses any table whose Package column is
  not first. `ticketedit.py:273-283` `_row_line` re-splits with its own `_PIPE` (`:48`) and writes
  `parts[1 + k]`, assuming a leading `|`; `planform._cells` (`planform.py:281-287`) strips a leading
  `|` only where present. So on a row with no leading pipe, `--set-state` overwrites the Rating
  cell. The fix:
  - locate each cell by its span on the row line, through planform's own splitter;
  - index the cells by the header's columns through one header-to-column function in planform,
    which `planform._packages` (`:462-465`, the `header.index(...)` lines) and the verb share;
  - delete `_PIPE` and `_column`.
- A3, a diced plan with no status document. `ticketedit.py:145-160` locks and re-reads `held`, the
  plan's `entry-point.md`; a table in a leaf fails `table.path != held` (`:157`) and is refused as
  `no such package`. The fix: lock and rewrite `row.path` (`WorkPackage.path`, `planform.py:122`,
  "the file holding the package's status row").
- Architect N3: `apply_edit` reads the plan outside the lock (`:150`), then re-reads inside it
  (`:155`), matching rows by line number (`:159`). Read once, inside the lock.
- A5: `ticketedit.py:24-36` imports planform's private `_STATE`, `_opening_word` and
  `_status_table`. Give planform a public surface for what the verb needs: the status table's file,
  its rows, each row's cell spans, and the state-cell split. Reference search
  `git grep -n '_status_table\|_opening_word\|[^A-Z_]_STATE\b\|_cells(' -- devpro tests` (ran)
  returns `planform.py:281,304,306,319,417,445,487,499` and `ticketedit.py:25,28,29,156,255`.
- Architect N4: the Dispatch-cell id splitter, `ticketedit.py:267` (`cell.split()`), differs from
  the board's `read.py:375` `_NOTE_TOKENS = re.compile(r"[\s,;]+")`, used at `read.py:371`. One
  splitter, in planform beside the Dispatch column it reads, used by both.
- Python W11: `Edit` (`ticketedit.py:54-61`) takes three fields of one type positionally; make it
  `kw_only`. Reference search `git grep -n 'Edit(' -- devpro tests` (ran) returns
  `ticketedit.py:121` and `capture.py:329` (`Edit(agent_id=agent_id)`, already by keyword).
- Architect N5, its other half. `apply_edit` calls `_refuse_unknown_dispatch` (`:143-144`), which
  reads every store through `read_sessions`, although `capture.py`'s caller has just appended the
  record that check looks for. Move the check from `apply_edit` into the verb's `run`, so the CLI
  path still refuses an unknown id as SPEC states, and the capture's in-process call does not
  re-read the stores. `git grep -n 'apply_edit(' -- devpro tests` (ran) returns
  `ticketedit.py:106,135` and `capture.py:329`. A test that expects `apply_edit` itself to refuse an
  unknown id moves to the verb's `run`.
- Python N5: `EDIT_PLAN_TICKET = "edit-plan-ticket"` is in both `cli.py:20` and `ticketedit.py:38`.
  The stream reconfigure in `ticketedit.py:96-97` duplicates the setup `cli.py`'s `run` already does
  for the other verbs. Keep one of each, in `cli.py`.
- Python N6: `_edit` (`:117-121`) and `_word` (`:124-132`) each have one caller; inline them.
  Python N7: the quoted annotation `"list[dict[str, object]]"` at `:210` needs no quotes.
- Python N4: `planform.py:445`
  `table = _status_table(status or files, [h for f in status for h in file_headings(f)] or headings)`.
  Where the status document holds no headings, the `or headings` fallback passes the plan's
  headings, which `_status_table` filters to `h.path == f.path` (`:324`), so it can never find a
  table. Drop the fallback.

Tests:

- A1: with the fix, a third run waits. Run one, holding the lock, exits. A second run, which was
  blocked on it, now holds the lock. A third run that starts at that point must not obtain the lock
  until the second exits. Drive the three runs with threads and events around `_locked`. The test
  fails on today's lock, where the third run creates a new inode and locks it at once. This replaces
  the review's N ≥ 4 concurrent-runs case, which detects the race only when the timing happens to
  hit it.
- A2: a status table whose Package column is not first is edited (it fails on the `found[0]`
  refusal today). A row with no leading `|`, edited with `--set-state`, leaves its Rating cell as
  it stands (it fails today on the overwritten Rating cell).
- A3: a diced plan with no status document, its status table in a leaf, takes an
  `--add-agent-id` into the leaf (it fails today on `no such package`).
- Cut, naming the survivor:
  - `test_the_set_state_spelling_writes_the_form_word` (`test_ticketedit.py:83`) re-proves the
    spelling P2a's case pins;
  - `test_the_parsed_verb_takes_its_package_and_options` (`:210`) asserts argparse's own mapping.

Done-line: `just test devpro` passes (exit 0).

### BD0 check-design reads a diced design as it reads the monolith

Lifetime: shipped. Rating: expert — the cause is established before any fix. No design entry is
expected: the fix is expected to bring the code to what SPEC's `check-design` leaf already states, a
design being "a monolith or a diced tree given by its `entry-point.md`"
(`PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md:12-13`). That expectation rests on a premise
SPEC may not carry. SPEC defines a delta heading as "a level-2 heading" (`check-design.md:26-28`),
and has every diced file but a document's own head hold its section's top heading at level 1
(`the-diced-tree/file-content.md:6-13`). Neither leaf states how a reader maps a diced file's
heading levels back to the source's. Where the fix needs SPEC to state that mapping, stop and report
it, with the SPEC sentence the fix would need. `PROJECT_DOCS/` is out of scope.

Scope: `devpro/doccheck/planform.py` and/or `devpro/doccheck/plancheck.py`, and their tests in
`tests/dicing/` (`test_planform.py`, `test_plancheck.py`, and fixtures under `tests/dicing/data/`).
`devpro/dicing/` is out of scope: where the cause is the dicer's output rather than the reader, stop
and report it, since the tree's form is SPEC's `the-diced-tree/file-content.md`. Where the fix
changes `read_layout`, `design_files` or `design_from_files`, these are their referencing files:
`git grep -n 'read_layout(\|design_files(\|design_from_files(' -- devpro tests` (ran, 12 hits)
returns `devpro/doccheck/planform.py:228,571,632,749,752,757`, `devpro/kanban/board.py:368,376`,
and `tests/dicing/test_planform.py:590,723,784,804`. `devpro/kanban/board.py` is in scope only
for a caller-side change those signatures force; its behavior is not this package's to change.

`ACTIVE_DESIGN.md` stays beside `ACTIVE_DESIGN/` until BD0 lands, because `check-design` cannot read
the tree until then. That departs from the skill's rule that a diced design keeps no monolith beside
its tree, and only for this window.

The defect, observed at `1937ad19` and again after BD1 at `1e548d36`, unchanged. BD1's
`planform.py` hunks (`git diff 1937ad19 1e548d36 -- devpro/doccheck/planform.py | grep '^@@'`)
start at old lines 63, 278, 308, 329, 423, 442, 453 and 484. None reaches `design_files`,
`read_layout` or the design readers, and BD1 changed neither `plancheck.py` nor `ACTIVE_DESIGN/`
(`git diff 1937ad19 1e548d36 --stat`):

- `just dev-devpro check-design ACTIVE_DESIGN/entry-point.md` reports
  `ACTIVE_DESIGN/entry-point.md:1: design has no delta` and
  `design checked: ACTIVE_DESIGN/entry-point.md, entries: 0, problems: 1`.
- With `--deltas-applied` it reports
  `design checked: ACTIVE_DESIGN/entry-point.md, pairs: 0, landed: 0, pending: 0, drifted: 0,
  conflicting: 0, problems: 1`.
- The same design as the monolith gives
  `design checked: ACTIVE_DESIGN.md, entries: 18, problems: 12`. Each of the 12 problems is a
  `from not found` (`just dev-devpro check-design ACTIVE_DESIGN.md 2>&1 | grep -c 'from not found'`
  returns `12`). With `--deltas-applied`, it gives
  `design checked: ACTIVE_DESIGN.md, pairs: 40, landed: 15, pending: 25, drifted: 0, conflicting:
  0, problems: 0`. Both monolith runs exit 1.
- `read_design` (`planform.py:745`) states it reads "a monolith or a diced tree's entry point",
  through `design_from_files` (`:752`) and `read_layout(files, cut=...)` (`:571`, called at `:757`).

The first act is establishing the cause, and the report states it with the commands that showed it.
These are the candidates and the facts that bear on them:

- **Candidate 1: the status-table breakout.** `95a4eaec` (2026-11-29, "P1: the plan-form
  readers take the status table from the status document") changed `planform.py` (43 lines) and
  `plancheck.py` (24 lines), per `git show 95a4eaec --stat`. Check whether it touched
  `design_files`, `read_layout` or `design_from_files`: run
  `git show 95a4eaec -- devpro/doccheck/planform.py devpro/doccheck/plancheck.py`, and
  `git log -L '/^def design_from_files/,+30:devpro/doccheck/planform.py'`, and the same `-L` form
  for `design_files` (`:228`) and `read_layout`. The `planform.py` history
  (`git log --oneline -- devpro/doccheck/planform.py`) runs `1e548d36` (BD1, 67 lines of
  `planform.py` per `git show 1e548d36 --stat`), `c5c4d089`, `95a4eaec`, `0b922ced`, `e667853e`,
  `278d229b`, `04d6121d`.
- **Candidate 2: the dicer's heading re-base.** `9b0f8df4` (2026-11-25, "P1: the dicer
  writes a section's heading ladder re-based to an H1 top") made each diced file's top heading
  level 1 (SPEC `the-diced-tree/file-content.md:6-13`). In `ACTIVE_DESIGN/`,
  `head -1 ACTIVE_DESIGN/spec-delta/index.md` returns `# SPEC delta`, and
  `head -1 ACTIVE_DESIGN/spec-delta/plan-status-form.md` returns `# [plan-status-form](…)`. Yet
  `check-design` recognizes a delta only at a level-2 heading (SPEC `check-design.md:26-28`).
- **Whether a diced design was ever read correctly.** The search
  `git grep -ln 'entry-point.md' -- tests/dicing` (ran) names the fixture
  `tests/dicing/data/check-design-conforming-diced/`, driven by `tests/dicing/test_dicer.py` over
  `TESTDATA` (`:31`, `:47`). The search
  `git grep -n 'def test.*diced.*design\|def test.*design.*diced' -- tests` (ran) names
  `tests/dicing/test_planform.py:693` (`test_design_parts_of_a_diced_design`) and `:709`
  (`test_delta_content_in_a_later_file_of_a_diced_design`), `tests/dicing/test_board.py:862`,
  `:975`, `:1081`, `:1089` and `:1100`, and `tests/dashboard/test_board_panel.py:296` and `:711`.
  Every one of these feeds hand-written trees at source levels:
  - the fixture's `expected/tree/design/spec-delta/index.md` opens `## SPEC delta`, and its leaves
    `### …`;
  - `test_planform.py:693` writes `"## SPEC delta"` and `"### a"`;
  - `test_board.py`'s diced trees hold `## Goals` and `## Drafts` heads, and the board's move into
    a diced design is expected to write its leaf at source level (`test_board.py:883`,
    `"drafts/2-fast.md": "### 2 Fast\n\nquick\n"`).

  So no test feeds the reader a tree as the dicer writes it today. The fixture's history
  (`git log --oneline -- tests/dicing/data/check-design-conforming-diced/`) is one commit,
  `a8c5004c` (2026-11-20, "P2: docdicer absorbed …"), before `9b0f8df4`. Confirm or refute this,
  and say whether a diced design was ever read correctly after `9b0f8df4`.

Fix: once the cause is established, the reader reads a tree as the dicer writes it, giving the
entries, pairs and breaches the monolith gives. Its lines and files stay the tree's own, so a breach
is still reported at its leaf's line. `planform.py:23` already imports
`from ..dicing.reassemble import own_end` from the dicer's reassembly. Where a hand-written
source-level tree, as in the existing tests, is still valid input, it keeps reading as it does now.
Where it is not, say so: those tests are updated in scope only if the cause shows their form is no
longer one the dicer produces or SPEC admits. The board's source-level writes into a diced design
(`test_board.py:883`) are not this package's to change; where the fix stops the reader taking
them, stop and report it.

Tests: a fixture monolith with `## SPEC delta` and `## ARCHITECTURE delta` entries, each holding
`**As it stands:**` / `**Becomes:**` pairs, diced at `--split-level 3` with the repository's own
dicer. Build it in the test through the dicer's function, or commit its output as a fixture
generated by `just dice`. `check-design` over the tree's `entry-point.md` reports the same entries
and pairs, and with `--deltas-applied` the same states, as over the monolith. It fails today, on
`design has no delta` and `entries: 0`.

Done-line:

- `just test devpro` passes (exit 0), and `just lint` exits 0.
- `just dev-devpro check-design ACTIVE_DESIGN/entry-point.md` ends with
  `design checked: ACTIVE_DESIGN/entry-point.md, entries: 18, problems: 12`, every problem a
  `from not found`, the same 12 the monolith gives for the pairs already landed, and exits 1.
- `just dev-devpro check-design --deltas-applied ACTIVE_DESIGN/entry-point.md` ends with
  `design checked: ACTIVE_DESIGN/entry-point.md, pairs: 40, landed: 15, pending: 25, drifted: 0,
  conflicting: 0, problems: 0`, the counts the monolith gives before BD2, and exits 1.

Exit 1 from both `check-design` runs is expected, and not a breakage: the monolith gives the same
exit for the same output today, as *The defect* above records.

The session deletes `ACTIVE_DESIGN.md` in BD0's closing commit, after the done-line passes, and the
tree is the design. From then on, BD2 onward's no-argument `just dev-check-design` and
`just dev-check-design-deltas-applied` read the tree through `ACTIVE_DESIGN/entry-point.md`. While
both forms exist those recipes refuse with `both forms of the active design exist` (exit 2), which
is why BD0's done-line names the tree explicitly.

### BD2 The status table's Notes column, row add and delete, and each plan's own status document

Lifetime: shipped. Rating: expert. Applies:

- [plan-status-form](ACTIVE_DESIGN/spec-delta/plan-status-form.md): its six pending pairs;
- [check-plan](ACTIVE_DESIGN/spec-delta/check-plan.md): its eight pending pairs;
- [PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md](ACTIVE_DESIGN/spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md):
  the fenced whole text, written byte for byte as the new leaf, its `# edit-plan-ticket` title
  included;
- [PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md](ACTIVE_DESIGN/spec-delta/project-docs-spec-deployed-surfaces-edit-plan-ticket-md.md):
  removes the old leaf;
- the [dicing-and-checks/index](ACTIVE_DESIGN/spec-delta/dicing-and-checks-index.md) entry (1 pair);
- the [SPEC](ACTIVE_DESIGN/spec-delta/spec.md) entry-point entry (1 pair).

Covers owner decisions 1 (the verb half), 4, 5 (its SPEC half: plan-status-form's header-line
bullet) and 6; A4; Python N8 (a write failure reported as `cannot read`); H1; H5's first and third
items (the status document used before it is defined, and the leaf filed under Deployed Surfaces).

Scope: `devpro/doccheck/ticketedit.py`, `devpro/doccheck/planform.py`,
`devpro/doccheck/plancheck.py`, `devpro/doccheck/cli.py` (the verb's options);
`tests/dicing/test_ticketedit.py`, `tests/dicing/test_planform.py`,
`tests/dicing/test_plancheck.py`, the fixtures under `tests/dicing/data/` that carry a State-cell
note, and any test in `tests/dicing/test_board.py` or `tests/dashboard/test_server.py` that asserts a
State cell's note as read. Six SPEC leaves:

- `PROJECT_DOCS/SPEC/plan-status-form.md`;
- `PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md`;
- `PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md` (new);
- `PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md` (removed);
- `PROJECT_DOCS/SPEC/dicing-and-checks/index.md`;
- `PROJECT_DOCS/SPEC/entry-point.md`.

Beside them, one line is removed from `PROJECT_DOCS/SPEC/deployed-surfaces/index.md`:
`- [Edit-plan-ticket](edit-plan-ticket.md)`, which no pair carries.

Facts it acts on:

- Decision 6. A State cell holds its word alone, a Rating cell its word alone, and a row's note is
  its `Notes` cell. `WorkPackage.note` (`planform.py:117`, "the State cell after its state word")
  becomes the Notes cell's text. `rating_note` (`:120`) goes: `git grep -n 'rating_note' -- devpro
  tests` (ran) returns `planform.py:120,497,499,520` and `tests/dicing/test_planform.py:219` only.
  `git grep -n '\.note\b' -- devpro tests` (ran) returns `devpro/doccheck/ticketedit.py:98,121,225,258,259`,
  `tests/dicing/test_planform.py:152` and `tests/dicing/test_ticketedit.py:213`: no board or server
  use. So the board's cards are unchanged: a State cell holding text after its word still opens
  with that word.
- The new check-plan breaches report a cell holding text after its word. Fixtures and tests that
  carry such text: `git grep -ln 'in progress: \|landed: ' -- tests` (ran) returns
  `tests/dashboard/test_server.py`, `tests/dicing/data/check-plan-conforming-monolith/expected/tree/plan.md`,
  `tests/dicing/data/check-plan-conforming-monolith/input/plan.md`, `tests/dicing/test_board.py`,
  `tests/dicing/test_plancheck.py` and `tests/dicing/test_planform.py`. A conforming fixture moves
  its note to a `Notes` column. A board test whose State-cell text is incidental is left alone.
- Decision 4. `plancheck.py:310-315` `_read_plan_with` looks for a named plan's status document in
  `os.path.dirname(path)`, through `active_plan_status` (`planform.py:810-818`). That lookup misses
  the root's `ACTIVE_PLAN_STATUS.md` for `ACTIVE_PLAN/entry-point.md`, and misses
  `<topic>_PLAN_STATUS.md` for `<topic>_PLAN.md`. The entry's rule is the plan's name with
  `_STATUS.md` appended, beside the monolith or the tree's directory. That is one planform function
  of the plan's path. `active_plan_status` and `_read_plan_with` both use it. Reference search
  `git grep -n 'active_plan_status' -- devpro tests` (ran) returns `plancheck.py:24,315,330`,
  `ticketedit.py:31,146`, `kanban/board.py:45,178`, `tests/dicing/test_board.py:12,159` and
  `tests/dicing/test_planform.py:17,271,281`.
- Decision 1, the verb half. The entry adds `--rating`, `--lifetime`, `--add-row` and
  `--delete-row`. The verb gains `--rating` because a row added without a rating word breaches
  check-plan. It gains `--lifetime` because this plan's table carries a `Lifetime` column, which the
  board shows. `--set-state` and `--note` stay, `--note` now writing the Notes cell.
- A4. `ticketedit.py:256-257` returns a State cell with no state word unchanged, and the run exits
  0 and prints `edited`. Under the entry, `--set-state` writes the whole cell, so the edit is real
  and names its before and after. The silent no-op is gone without a refusal. The entry's exit table
  adds the two refusals the review found missing. One is the no-column refusal at `:229`. The other,
  `:279`'s "row is not the table's own", has no condition left once BD1 reads the row once, inside
  the lock: delete it.
- Python N8. `ticketedit.py:167-170` reports a `replace_lines` failure as `_Unreadable`, which
  prints `cannot read`. It becomes the entry's `cannot write: <file>`.
- No real status table carries a note today: every State cell in `ACTIVE_PLAN_STATUS.md` is a bare
  state word (read this session). The session adds the `Notes` header, its delimiter cell and an
  empty cell in each row to `ACTIVE_PLAN_STATUS.md`, in BD2's closing commit. That is a one-time
  migration of the table's shape, which the verb cannot perform. Once BD2 lands, every row write
  goes through the verb.
- Links: `git grep -n 'edit-plan-ticket.md' -- PROJECT_DOCS` (ran) returns only
  `deployed-surfaces/index.md:10`.

Tests:

- each new refusal in the entry's exit table, each case failing without its refusal: `no status
  table`, `package exists`, `package ID holds a space`, `not a rating`, the no-column refusal,
  `cannot write`, and the usage errors for `--add-row` without both `--set-state` and `--rating` and
  for `--delete-row` with another option;
- `--add-row` appends a row after the last that `check-plan` reads with no breach (fails on a verb
  with no row add);
- `--delete-row` leaves every other line of the file unchanged (fails on a verb with no row delete);
- `--note` writes the Notes cell and leaves the State cell alone (fails on today's State-cell note);
- `check-plan <topic>_PLAN.md` reads `<topic>_PLAN_STATUS.md` beside it, and `check-plan
  ACTIVE_PLAN/entry-point.md` reads the root's `ACTIVE_PLAN_STATUS.md` (each fails on today's
  directory lookup);
- the two new breaches, each a cell with text after its word (each fails on today's reader, which
  takes the text as a note).

The tests and fixtures that pin a State-cell note are updated in scope.

Done-line:

- `just test devpro` passes (exit 0).
- `just test docs` reports `broken: 0` and no orphan.
- `just dev-check-plan` reports no problem.
- `just dev-check-design-deltas-applied` reports `pairs: 40, landed: 31, pending: 9, drifted: 0,
  conflicting: 0, problems: 0`.
- `command ls PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md` prints the path, and
  `command ls PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md` reports
  `No such file or directory`.

Reinstall step, after those runs pass: run `just agents`. Then
`.claude/skills/devpro/tools/devpro.sh edit-plan-ticket --help | grep -c -- '--add-row'` returns `1`.
The report gives the count. `.claude/` is untracked, so the step changes no file the commit carries.

The breakage this item leaves: the development skill still describes a note after the state word,
and status-table writes made by hand, until BD3.

### BD3 The development skill directs status-table writes through the verb

Lifetime: shipped. Rating: expert — model-facing text written to the stated rules. Applies:

- the Code delta [The development skill's *Plan status*
  section](ACTIVE_DESIGN/code-delta/the-development-skill-s-plan-status-section.md) entry, its one pair now
  carrying the final dispatch-note bullet and dropping the status-document bullet;
- [subsystem-map](ACTIVE_DESIGN/architecture-delta/subsystem-map.md) (2 pairs).

Covers decision 1 (the skill half), decision 5, decision 6 (the skill half), G1–G5, and H5's
fourth item (the hand-counted skill files).

Scope: `devpro/definitions/skills/development.py`, `devpro/definitions/skills/guide.py`,
`devpro/definitions/skills/docdicer.py` (its verbs paragraph), `devpro/definitions/agents/architect.py`
(its *Seats* list), `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

Facts it acts on. Each line number below is from `git grep -n` run this session; re-derive each
with the quoted text.

- Decision 1. *Plan status* (`development.py:244` onward) describes the verb and directs every
  status-table write a session makes through it: `--set-state`, `--rating`, `--lifetime`, `--note`,
  `--add-row` and `--delete-row`. No row is edited freehand. The *Terms* row of `devpro:docdicer`
  verbs (rendered `SKILL.md:37`) gains `edit-plan-ticket`. `docdicer.py:86-88` ("Dice, undice and
  check through the dicing verbs …") names it beside the check verbs. The skill states that the
  dispatching session creates the status document, its `## Status` heading and the table's header
  row, `| Package | State | Rating | Lifetime | Dispatch | Notes |`, with its delimiter row. That is
  creation, not a row write. Every row is then added through `--add-row`, and every later write goes
  through the verb.
- Decision 6. `development.py:254-255`, "anything after the word is a note (`landed: inventory
  49`)", and the Rating bullet's "anything after the word is a note" become "holds the word alone".
  The table's columns (`:249-250`) gain `Notes`. The bullet "A note states the condition…" stays and
  names the `Notes` cell.
- Decision 5. The Code delta's pair narrows the header line to plan work. *Dispatch*
  (`development.py:364`, "A dispatched brief opens with the header line that definition states")
  follows it: a brief opens with the header line only where the dispatch-note definition gives it
  one.
- G1. `development.py:353`: "At the dispatch's return, a dispatch of a plan package names the
  package and sets its `State` cell". Make it: in the turn the dispatch is made, through the verb.
- G2. The landing bullet (`development.py:201`, "On landing, the plan is replaced by the next plan,
  or deleted.") takes the status document with the plan. *Dispatch* names its creator: the
  dispatching session, when the plan's first draft returns. The guide's *Landing* bullet
  (`guide.py:395`) adds `ACTIVE_PLAN_STATUS.md`.
- G3. `git grep -n 'ACTIVE_PLAN_STATUS' -- devpro/definitions` (ran) returns `development.py:270`,
  `guide.py:328` and `guide.py:496`. The status document gets a `STATUS_DOCUMENT_TERM =
  "status document"` constant beside `REVIEW_DOCUMENT_TERM` (`development.py:23`), interpolated at
  every mention in `development.py`, and a *Terms* fixed-term row in the table's three columns:
  Term `{STATUS_DOCUMENT_TERM}`; Fixed as "`ACTIVE_PLAN_STATUS.md` at the repository root"; What it
  is "the {ACTIVE_PLAN_TERM}'s status table, under a `## Status` heading". The row replaces the
  Code delta's dropped status-document bullet. The fallback sentence (":271-272", "Where the status
  document is absent, …") is deleted: SPEC states reader behavior. `guide.py` imports no development
  term (`git grep -n '_TERM' -- devpro/definitions/skills/guide.py` returns nothing), so its two
  literals stay. `tests/render/test_structural_rules.py:294`
  (`test_development_bodies_spell_each_term_through_its_constant`) pins the interpolation.
- G4. The *Route* row `development.py:58` ("a plan holding a shipped package reaches its end")
  triggers when such a plan is written too. `architect.py:65-66` cites *Post-plan review* and
  *Periodic review*, which are now stubs. Point them at `references/post-plan-review.md` and
  `references/periodic-review.md`.
- G5, each to its site:
  - F8: the Dispatch cell's writer is stated once, in the dispatch-note bullet. The *Dispatch*
    bullet (`development.py:360-366`) cites it, and "by hand" goes.
  - F10: `development.py:132`, "the asymmetry is deliberate". Name it: the session may draft a
    design, but not a plan.
  - F11: `development.py:151`, "and on any entry added before the design lands", moves to the
    *Design* bullet on requirements found while the plan runs.
  - F12: `development.py:205`, "the files and citations it names", becomes the files the plan names
    and its citations of them. Restore "a plan cites a diced design through its `entry-point.md`",
    which SPEC's plan-status-form states.
  - F13: the periodic trigger is stated in the *Periodic review* stub and in
    `references/periodic-review.md`. Keep it in the stub, and have the leaf cite it.
  - F15: `references/post-plan-review.md`'s bullets go in execution order: reviewers, reviews,
    synthesis, the drafting ticket's body, drafting, items, deletion, user-flow audit.
  - F14: the guide's `references/using.md` (`guide.py:229` onward). Each *Section* pointer names a
    section the cited file holds. The `ACTIVE_PLAN.md` bullet (`guide.py:496`) stops listing the
    status document inside the plan, and the status document gets a bullet of its own.
- H5's fourth item. `development.py:6`, "every mention in the skill's nine files", drops the count,
  as the subsystem-map pairs do.

Tests: no case is added. The rendered body's line cap,
`tests/render/test_prose.py::test_no_rendered_definition_exceeds_the_line_cap` (500 lines;
`SKILL.md` is 430 today), and the term-spelling test above pin the edges.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 40, landed: 34, pending: 6, drifted: 0, conflicting: 0, problems: 0`.

Reinstall step, after those runs pass: run `just agents`. Then
`grep -c 'landed: inventory 49' .claude/skills/devpro/skills/development/SKILL.md` returns `0`, and
`grep -c 'edit-plan-ticket' .claude/skills/devpro/skills/development/SKILL.md` returns a count above
`0`. The report gives both counts.

### BD4 The opencode note write moves into the capture

Lifetime: shipped. Rating: expert. Applies [the opencode
capture](ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md) (1 pair). Under that pair, the leaf's section
heading becomes `## The note write under opencode`, which also settles H3's duplicate heading.

Covers B1–B6, the B notes, D3's opencode half, D's note on the two one-text header tests, and H2.

Scope: `devpro/harnesses/resources/opencode/index.ts`, `devpro/harnesses/resources/opencode/profiler.ts`,
`tests/test_opencode_entry.py`, `tests/profiler/profiler_contract_runner.ts`,
`tests/profiler/test_dispatch_note.py`, `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md`.

Facts it acts on:

- B1 and B2. `index.ts:159-166` `writeNote` reads the child id from `result.sessionID` alone, and
  `index.ts:286` returns unless `call.tool === "subagent"`. `profiler.ts:401` records
  `child_agent_id: subagent ? (childSessionOf(result) ?? null) : null`, where `childSessionOf`
  (`profiler.ts:266`) also reads the prose form, and `plan_target` (`:421`) for both `subagent` and
  `task`. Move the write into `profiler.ts`'s `execute.after` (`:1056` onward), right after the
  call record's append and after the resume append (`:1068-1083`), fed the same child id and target
  that append used. Delete from `index.ts`: `writeNote`, `headerTarget`, `DISPATCH_HEADER`, `Call`,
  `isRecord`, the wrapper constants (`:50-56`), the `spawn` cast (`:141-151`), and the `homedir`
  import; `NOTE_TIMEOUT_MS` (`:59`) moves with the write. The `execute.after` registration stays in
  `index.ts` for the reminder: its guard at `:286`,
  `if (call.tool !== "subagent" || call.status !== "completed") return`, stays as it is, and so
  does `injectReminder(call.sessionID)` at `:295`. Only the `writeNote` call between them goes.
- B3. The run becomes `node:child_process` `execFile`, promisified and awaited, with
  `NOTE_TIMEOUT_MS` as its timeout. `package.json`'s devDependencies hold `"@types/node":
  "^26.6.6"` (read this session), so it type-checks with no new dependency.
- B4. The wrapper is `join(here, "tools", "devpro.sh")`, where `here` is `profiler.ts`'s own
  directory (`profiler.ts:40`; `registry.json` is read beside it at `:41`). Every install writes
  the wrapper under its own root: `devpro/install/install.py:581`, `wrapper = root / WRAPPER`,
  except a re-entry run (`:578-584`, "A re-entry run writes neither the copy … nor the wrapper").
  Before deleting the user-level fallback, confirm that the opencode install's root is the
  directory that `profiler.ts` is copied into, and report what you found. If it is not, stop the B4
  change: keep the project-then-user wrapper lookup, moved as it stands into `profiler.ts`, and
  report the premise as failed. The rest of the item proceeds.
- B6. `index.ts:124-125` and `profiler.ts:683-684` link `PROJECT_DOCS/SPEC/plan-status-form.md`,
  which no consumer project has. State the header line's form in place.
- D3, opencode half. A brief whose first non-blank line opens with `devpro-dispatch` but fails
  `DISPATCH_HEADER` (`profiler.ts:686`) is named on stderr through the capture's `log`.
- B2's whole-document words. `profiler.ts`'s `design`/`plan` comparison is pinned to
  `devpro/profiler/read.py:121`, `WHOLE_DOCUMENTS = ("design", "plan")`, by a test in
  `tests/profiler/test_dispatch_note.py`.
- The notes. TypeScript 9 (`Call`'s dead fields, `if (!call.completed)`) goes with `Call`.
  TypeScript 10, `:126-127`'s wrong test name, goes with that comment. TypeScript 12: the review cites
  `tests/test_opencode_entry.py:476`. That line falls inside
  `test_a_second_compaction_attaches_again_while_the_marker_is_spent_by_one_prompt` (`def` at
  `:450`, docstring from `:451`; `grep -n 'def test' tests/test_opencode_entry.py` places no other
  `def` between `:450` and `:476`). Correct that docstring to the case the test drives. Where every
  claim in it does match the test, leave it and report so.
- The one-text tests. `tests/profiler/test_dispatch_note.py:39`
  (`test_the_header_line_is_one_text_the_two_resources_carry`) holds `index.ts` and `profiler.ts`
  to one pattern. With `index.ts`'s copy gone, it is deleted. Its survivor is
  `tests/profiler/test_claude_dispatch_note.py:116`
  (`test_the_header_line_is_one_text_capture_and_profiler_ts_carry`); `git grep -n 'def
  test_the_header_line_is_one_text' -- tests` (ran) returns those two lines only.

Tests:

- B2: a prose-only result (`(sessionID: ses_x)` in the text, no `sessionID` field) whose brief names
  a package writes `ses_x` into the row. It fails today, where `writeNote` reads only the field.
- B1: a `task` call whose brief names a package writes its note. It fails on the `subagent`-only
  guard.
- B5: a dispatch naming an absent package logs the refusal's reason, leaves the record standing and
  leaves the status document unchanged. It fails on a write path that swallows the refusal.
- D3: a malformed `devpro-dispatch` first line is named on stderr. It fails on today's silent
  unjoined result.

Done-line: `just lint` exits 0 (its `_lint-typescript` checks the shipped `.ts` files); `just
lint-runner-typescript` exits 0; `just test devpro` passes (exit 0); `just test docs` reports
`broken: 0` and no orphan; `just dev-check-design-deltas-applied`
reports `pairs: 40, landed: 35, pending: 5, drifted: 0, conflicting: 0, problems: 0`.

### BD5 The claude capture and the board read the header target as the verb judges it

Lifetime: shipped. Rating: expert. Applies [the dispatch note
write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md) (1 pair): its *Becomes* replaces the leaf's whole
body below its title. That text also clears H3's coined "composing session" and its dated framing.

Covers D1, D2, D3's claude half, D's note on `plan_target`'s docstring (Python N9), and H3.

Scope: `devpro/profiler/read.py`, `devpro/profiler/capture.py`, `tests/profiler/test_claude_dispatch_note.py`,
`tests/profiler/test_dispatch_note.py`, `tests/dashboard/test_server.py` (D2's case),
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`.

Facts it acts on:

- D1. `read.py:152`: `_PACKAGE_ID = re.compile(r"[A-Za-z][A-Za-z0-9._-]*")`, applied at `:147`.
  planform's package ID is any text without spaces. `capture.py:321` returns `plan_target(…)`, so
  the claude capture drops `1` or `#3` silently. Drop `_PACKAGE_ID`: a non-empty target without
  spaces passes, and the verb's `no such package` refusal judges it, with its stderr line
  (`capture.py:323-335`).
- D2. `read.py:306-318` `_plan_targets` overwrites per record, so the last record wins: "where
  acknowledgments of one child disagree, the latest one read stands". Keep the first non-null
  target per child, and correct the docstring.
- D3, claude half. `capture.py:312-321` `header_target` returns None for a first line opening
  `devpro-dispatch` that fails `DISPATCH_HEADER`. Name that line on stderr.
- Python N9. `read.py:142-143`: "the same word is the verb's subcommand, so it is spelled out here"
  states nothing checkable. Delete the sentence.

Tests:

- D1: a header naming `1` reaches the verb and its refusal is on stderr. It fails on the dropped
  target.
- D2: a `design`-targeted launch followed by a target-less resume keeps `design`. It fails on
  last-record-wins.
- D3: a malformed header line is named on stderr. It fails on today's silent None.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 40, landed: 36, pending: 4, drifted: 0, conflicting: 0, problems: 0`, with the dispatch-note-write
pair among those `landed`.

### BD6 The opencode resolver reads only the stores that changed

Lifetime: shipped. Rating: expert. No design entry: the resolver's account in
`the-opencode-capture.md` states no read cost, and the fix leaves it true.

Covers C1 and the C note.

Scope: `devpro/harnesses/resources/opencode/profiler.ts` (`resolveDiscovered`),
`tests/profiler/profiler_contract_runner.ts`, `tests/profiler/test_capture.py`.

Facts it acts on:

- C1. `profiler.ts:766-776` reads and parses every `.jsonl` store on every tick (`readStore(file)`
  inside the loop), while the same loop computes `digest` from `mtimeMs` and `size` (`:772`).
  Cache per file `{child_agent_id, at}` keyed by that digest, and re-read only a file whose digest
  moved.
- The C note: `sessionsHeld(ctx)` (`:783`) runs even with no candidate and no stale dispatch to
  decide; skip it then. `entries` is initialized to `[]` at `:757` and set to `[]` again in the
  `catch` at `:761`; drop the second.

Tests: a tick over an unchanged store does not re-read it. The runner's stand-in counts reads. The
test fails on today's loop, which reads every store each tick. The existing resolver cases pin the
decisions.

Done-line: `just lint` exits 0 (its `_lint-typescript` checks the shipped `.ts` files); `just
lint-runner-typescript` exits 0; `just test devpro` passes (exit 0).

### BD7 One dispatch color, told apart on every surface

Lifetime: shipped. Rating: expert — choosing the sixteen colors is a design choice. Applies [the
page template and its presentation](ACTIVE_DESIGN/architecture-delta/the-page-template-and-its-presentation.md)
(1 pair), which also removes H5's "earlier eight" history.

Covers owner decision 2, E1–E4, both E notes, F1 and H5's second item. The palette stays at sixteen
hues, alternating in value: SPEC's `the-agents-column.md` keeps "sixteen hues, alternating in value".

Scope: `devpro/kanban/assets/board.css`, `devpro/kanban/assets/board.js` (`headerDots`, and the card
dots), `devpro/kanban/server.py` (`dispatch_colors`), `devpro/profiler/read.py` (`dispatch_notes`),
`devpro/profiler/view.html`, `devpro/profiler/pages.py` (`contexts_of`, `ansi_colors`, `paint`),
`tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`,
`tests/profiler/test_page_data.py`,
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md`.

Facts it acts on:

- E1. Consecutive dispatches take consecutive indices (`read.dispatch_hues`, `read.py:192`). Dark
  `--c7`/`--c8` are two pinks 12° apart, OKLab ΔE 10.4. Dark `--c11`/`--c13` are ΔE 1.8. The other
  close pairs are dark `--c4`/`--c5`, light `--c4`/`--c5`, `--c0`/`--c1`, `--c3`/`--c11` and dark
  `--c1`/`--c14`. These are the review's measurements (`ACTIVE_PLAN_REVIEW.md`, E1); recompute them
  from `board.css`'s `--c` values in the test below, not from any scratch probe. The comment at `board.css:10-11`, "so adjacent hues hold apart", is false today. Reorder
  each mode's palette so that each index takes a wide hue step from the one before it, the last
  from the first included, and replace the near-duplicates. The palette keeps sixteen hues and
  their value alternation.
- E2. Labels below 4.5:1 today. Light, white text: `--c2` 2.43, `--c14` 2.81, `--c12` 3.69, `--c10`
  4.24, `--c0` 4.09. Dark, `#18181b` text: `--c9` 3.76, `--c3` 4.29, `--c7` 4.40. The comment at
  `view.html:110-111` is false. Bring each hue to at least 4.5:1 against its mode's label color, in
  the same pass as E1.
- E4. `board.js:324-337` `headerDots` sets no `title`. Each dot, header and card, takes its
  dispatch's agent name as its `title`. A header dot reads the name from the agents entry it already
  holds. A card dot has no name today. `read.py:365-372` `dispatch_notes` returns
  `[str(dispatch.hue) for dispatch in running if dispatch.id in named]`, and `server.py:206` stores
  that list as the card's `dispatch_colors`, which `board.js:348-351` iterates as hues. So the card
  payload carries hues only, and `tests/dashboard/test_server.py:465` pins it as
  `[["1"], ["1"], [], []]`. Each entry becomes the dispatch's hue and its agent name. Reference
  search `git grep -n 'dispatch_notes(' -- devpro tests` (ran) returns `server.py:206` and
  `read.py:365`. `dispatch_colors` appears at `board.js:348,351`, `server.py:12,206` and
  `tests/dashboard/test_server.py:432,465,506`.
- E note 1. `pages.contexts_of` (`pages.py:315`) skips only the root's hue, so a page's
  non-dispatch fresh context can take a hue that one of the page's dispatch contexts wears. The pair
  extends the skip to those hues while any hue remains.
- E note 2. `pages.py:68`: `ANSI_COLORS = (36, 33, 35, 32, 34, 31)`, applied at `:614` modulo 6, so
  the terminal tree shows a dispatch in a color other than its hue, and hues 1, 7 and 13 collide.
  SPEC's `the-agents-column.md` requires "the same in every visualization of the dispatch". Render
  each palette hue in its own terminal color, with a 256-color or truecolor escape of the hue's
  value, so that no two hues share one. `ansi_colors` (`pages.py:611`) returns `dict[str, int]`,
  and `paint` (`:502`) takes that type. Reference search
  `git grep -n 'ansi_colors(\|def paint' -- devpro tests` (ran) returns `pages.py:502,611,645` only.
- F1. `tests/dashboard/test_server.py:1044`
  (`test_a_child_pages_fresh_context_skips_the_roots_hue`) no longer reaches the
  `while next_hue == root_hue` skip, and its docstring says hue 1 above an assertion of 3. Give the
  page a non-dispatch fresh context and assert the hue the pair's rule gives it.

Tests:

- E3. Replace `test_the_palette_is_sixteen_hues_alternating_in_value`
  (`test_board_panel.py:555`), which passes today's palette, with a test that keeps the width and
  value-alternation checks and adds: a minimum OKLab ΔE between cyclic neighbors, a minimum ΔE over
  all pairs, and a minimum contrast of 4.5:1 against each mode's label color. Each threshold is a
  named constant, set so that the review's measured pairs above fail it. The test fails on today's
  palette.
- Drop its `sorted(found) == list(range(DISPATCH_HUES))` range check. It duplicates
  `test_the_palette_size_is_held_across_read_and_css`, which survives.
- E note 1, in `tests/profiler/test_page_data.py` beside
  `test_a_dispatching_calls_context_wears_the_dispatchs_color` (`:116`): a page holding a dispatch
  context and a non-dispatch fresh context gives the two different hues. It fails on today's
  root-only skip.
- E note 2, in `tests/profiler/test_page_data.py`: `ansi_colors` over contexts wearing each of the
  sixteen hues gives sixteen distinct terminal colors. It fails on the six-color modulo.
- E4, in `tests/dashboard/test_server.py`: a card's dispatch entry carries the running dispatch's
  agent name beside its hue. It fails on today's hue-only `dispatch_colors`.
  `test_a_running_dispatch_colors_its_packages_dots` (`:430`, its `:465` pin) is updated in scope.
  The `title` attributes that `board.js` sets get no test: under owner decision 3 there is no
  browser target, and the server's payload is the half a test can reach.

Done-line: `just test kanban` passes (exit 0); `just test profiler` passes (exit 0); `just test
docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 40, landed: 37, pending: 3, drifted: 0,
conflicting: 0, problems: 0`.

### BD8 Board and page tidy-up

Lifetime: shipped. Rating: expert — passing the hue map down is a small design. No design entry.

Covers F2 under owner decision 3, and the F notes.

Scope: `tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`,
`tests/profiler/test_page_data.py`, `devpro/kanban/server.py` (`_card`), `devpro/profiler/read.py`
(`dispatcher_of` and the history reads), `devpro/profiler/pages.py` (`contexts_of`'s parameter and
its callers), `devpro/dashboard/server.py` (its `dispatcher_of` call).

Facts it acts on:

- F2 and decision 3. `test_the_column_headers_derive_their_dots_from_the_entries_targets`
  (`test_board_panel.py:575`) asserts `board.js` source substrings. Keep its `HEADER_TARGET` mapping
  assertion (`:590`) and delete the rest, including the `headerDots` body match (`:592`). No browser
  test replaces it: the owner's daily use checks the board.
- `_card` (`server.py:271-278`) sets `card["plan_target"] = dispatch.plan_target`, which
  `asdict(dispatch)` already holds, and its docstring says otherwise. Delete the line and correct
  the docstring.
- The duplicate assertion. `test_a_whole_document_dispatch_colors_no_card_s_dot`
  (`test_server.py:504`) re-asserts the agents payload that
  `test_the_payload_carries_each_dispatch_s_plan_target` (`:468`) pins. Delete it there; the
  survivor is `:468`.
- The dispatch history is rebuilt several times per read. `read.py:177-179` computes `dispatch_hues`
  and `_history`, and `dispatcher_of` (`read.py:601`) recomputes `dispatch_hues` at each level
  (`:635`). Compute the map once and pass it in. Reference search `git grep -n 'dispatcher_of(' --
  devpro tests` (ran) returns `devpro/dashboard/server.py:189`, `devpro/profiler/pages.py:858`,
  `devpro/profiler/read.py:601` (the definition), `devpro/profiler/read.py:628` (its recursive call)
  and `tests/profiler/test_page_data.py:180`.
- `pages.py:320`: `dispatch_hues: dict[str, int] | None = None` shadows the imported
  `dispatch_hues`, and its `None` default is silent. Rename it and make it required. Reference
  search `git grep -n 'contexts_of(' -- devpro tests` (ran) returns `devpro/profiler/pages.py:315`
  (the definition), `pages.py:641`, `pages.py:689`, `devpro/profiler/read.py:632` and
  `tests/profiler/test_page_data.py:173`. `devpro/dashboard/server.py:189` and `pages.py:858` pass
  `contexts_of` itself as an argument, so the shape `dispatcher_of` calls it with changes there too.

Tests: no case is added. The refactors keep the tests that pin hue and payload behavior, which run
unchanged.

Done-line: `just test kanban` passes (exit 0); `just test profiler` passes (exit 0).

### BD9 The kanban dot rules have one home

Lifetime: persistent. Rating: mechanical — every edit is an entry applied verbatim. Applies
[columns-and-cards](ACTIVE_DESIGN/spec-delta/columns-and-cards.md) (2 pairs) and the SPEC delta's
[the-agents-column](ACTIVE_DESIGN/spec-delta/the-agents-column.md) entry's join pair.

Covers H4.

Scope: `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/columns-and-cards.md`,
`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`.

Facts it acts on: each pair's *As it stands* is the leaf's current text, which P4 and P6 landed.
`just dev-check-design-deltas-applied` reports these three pairs `pending` before this item.

Done-line: `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 40, landed: 40, pending: 0, drifted: 0,
conflicting: 0, problems: 0`.
