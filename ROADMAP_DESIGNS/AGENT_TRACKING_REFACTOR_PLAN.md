# Agent tracking refactor — plan

Parked plan. It names no `Release:` line; it is taken up only once no `ACTIVE_*` file or diced tree
stands at the repository root. It cites its design as
[AGENT_TRACKING_REFACTOR_DESIGN.md](AGENT_TRACKING_REFACTOR_DESIGN.md), in this directory. Its
8 SPEC delta, 1 Code delta and 5 ARCHITECTURE delta entries are cited by link in each package's
*Applies* line below, never carried; each package that implements an entry
applies it to its target verbatim except its relative links, which are rebased to the destination
file, and `just dev-check-design-deltas-applied` verifies the application.

The plan moves the plan status table into a status document the activity capture writes the dispatch
notes of, adds the `edit-plan-ticket` verb the capture writes those notes through, and makes one
dispatch color the same on every surface it shows. On take-up, the taking session moves this plan to
`ACTIVE_PLAN.md` and runs `just dev-check-plan` over it. The `## Status` table moves into the new
`ACTIVE_PLAN_STATUS.md` only after P1's reader change has landed: P1's reader accepts the table in
either place, but the readers today read the plan alone, and a table moved ahead of them leaves them
finding none.

Out of scope, everywhere below: the in-flight plan and active design are another session's — no
package edits `ACTIVE_PLAN.md`, `ACTIVE_DESIGN/` or `ROADMAP.md`, and migrating the in-flight plan to
the status-document form is nobody's package here; that form change applies at next plan creation,
and the in-flight plan migrates at its merge or dies embedded at its landing.

Run order is linear, P1 through PR1 then PB1; no concurrency is intended, and every package shares
the build tree. The checkpoint gate is the one CONVENTIONS binds
([the gates](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)); the
landing rule there governs the final gate run.

## Status

| Package | State | Rating | Lifetime | Dispatch |
|---|---|---|---|---|
| P1 | dispatchable | expert | shipped | |
| P2 | dispatchable | expert | shipped | |
| P3 | dispatchable | expert | shipped | |
| P4 | dispatchable | expert | shipped | |
| P5 | dispatchable | expert | shipped | |
| P6 | dispatchable | expert | shipped | |
| P7 | dispatchable | expert | persistent | |
| P8 | dispatchable | expert | shipped | |
| P9 | dispatchable | expert | shipped | |
| PR1 | dispatchable | expert | persistent | |
| PB1 | dispatchable | expert | persistent | |

## Design

[AGENT_TRACKING_REFACTOR_DESIGN.md](AGENT_TRACKING_REFACTOR_DESIGN.md). Five of its entries share
two headings and so two anchors — `index` (the kanban index, the deployed-surfaces index, the
harness-profiler index) and `the-agents-column` (the SPEC delta's, the ARCHITECTURE delta's) — so
each citation below names which delta's entry it applies.

### P1 Status document in the plan-form readers

Lifetime: shipped. Applies [check-plan](AGENT_TRACKING_REFACTOR_DESIGN.md#check-plan) (all 3 pairs).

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
[edit-plan-ticket](AGENT_TRACKING_REFACTOR_DESIGN.md#edit-plan-ticket) (whole new leaf, no pairs)
and the deployed-surfaces [index](AGENT_TRACKING_REFACTOR_DESIGN.md#index) entry (1 pair).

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
  ([a module split runs one way](../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-module-split-runs-one-way.md#a-module-split-runs-one-way))
  when choosing where the validation reads from.

Tests: each refusal row of the entry's condition table (`no such package`, `not a state`,
`no such dispatch`, the usage error, `no project root`, `cannot read`) gets the case that fails
without it; idempotence gets the second `--add-agent-id` of the same id leaving the cell unchanged.
Each test names the defect it fails on.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the later packages' pairs.

### P3 The dispatch note write, opencode capture

Lifetime: shipped. Applies [the opencode
capture](AGENT_TRACKING_REFACTOR_DESIGN.md#the-opencode-capture) (1 pair), [the dispatch note
write](AGENT_TRACKING_REFACTOR_DESIGN.md#the-dispatch-note-write) (whole new leaf, no pairs), and
the harness-profiler [index](AGENT_TRACKING_REFACTOR_DESIGN.md#index) entry (1 pair).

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
(AGENT_TRACKING_REFACTOR_DESIGN.md:393-405); `just test docs` is the check that confirms it.

### P4 The board joins the Dispatch cell

Lifetime: shipped. Applies
[plan-status-form](AGENT_TRACKING_REFACTOR_DESIGN.md#plan-status-form) (all 6 pairs), the kanban
[index](AGENT_TRACKING_REFACTOR_DESIGN.md#index) entry (2 pairs), [the plan columns are
read-only](AGENT_TRACKING_REFACTOR_DESIGN.md#the-plan-columns-are-read-only) (1 pair), and the
ARCHITECTURE delta's [the-agents-column](AGENT_TRACKING_REFACTOR_DESIGN.md#the-agents-column) entry's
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
[the-agents-column](AGENT_TRACKING_REFACTOR_DESIGN.md#the-agents-column) entry's palette pair (the
one-home derivation) and [the page template and its
presentation](AGENT_TRACKING_REFACTOR_DESIGN.md#the-page-template-and-its-presentation) (1 pair),
and the SPEC delta's [the-agents-column](AGENT_TRACKING_REFACTOR_DESIGN.md#the-agents-column)
entry's color pair (sixteen hues).

Scope: `devpro/profiler/read.py`, `devpro/kanban/assets/board.css`, `devpro/kanban/assets/board.js`,
`devpro/profiler/pages.py`, and the definitions color constants the palette's narrowing retires
options from (the search below names them). Tests as below.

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
[columns-and-cards](AGENT_TRACKING_REFACTOR_DESIGN.md#columns-and-cards) (2 pairs), the SPEC delta's
[the-agents-column](AGENT_TRACKING_REFACTOR_DESIGN.md#the-agents-column) entry's join pair, and the
ARCHITECTURE delta's [the-agents-column](AGENT_TRACKING_REFACTOR_DESIGN.md#the-agents-column)
entry's payload pair. With this package's run, `just dev-check-design-deltas-applied` reports
nothing.

Scope: `devpro/profiler/read.py` (each agents entry carries the dispatch's `plan_target`),
`devpro/kanban/server.py` (the board panel's header-dot payload), `devpro/kanban/assets/board.js`
(the Design and Drafted column headers' dots; a card's dot never names a whole-document dispatch),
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
write](AGENT_TRACKING_REFACTOR_DESIGN.md#the-dispatch-note-write) leaf landed with P3; this package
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
  ([the dispatch note write](AGENT_TRACKING_REFACTOR_DESIGN.md#the-dispatch-note-write), the
  harnesses' timing paragraph).

Tests: the write path's cases run against P7's fixture and fail on a capture that writes the note
before the record stands, that drops a verb failure silently, or that misses the header line's
blank-line tolerance.

Done-line: `just test profiler` passes (exit 0), with the write-path cases in
`tests/profiler/test_claude_dispatch_note.py` among the run.

### P9 Definitions and skill text

Lifetime: shipped. Applies the Code delta's [the development skill's *Plan status*
section](AGENT_TRACKING_REFACTOR_DESIGN.md#the-development-skills-plan-status-section) entry — the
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
`just dev-check-design-deltas-applied` reports `pairs: 24, landed: 24, pending: 0, drifted: 0,
conflicting: 0, problems: 0`.

### PR1 Post-plan review

Lifetime: persistent. The reviewers are given the project documents and
[AGENT_TRACKING_REFACTOR_DESIGN.md](AGENT_TRACKING_REFACTOR_DESIGN.md), not this plan: the coder for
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
