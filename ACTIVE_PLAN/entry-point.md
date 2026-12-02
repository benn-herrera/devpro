# Plan: the agents column shows the harness's own running set

Design: [ACTIVE_DESIGN/entry-point.md](../ACTIVE_DESIGN/entry-point.md), diced; each package cites the
entries it implements by link to their leaves and applies each `**As it stands:**`/`**Becomes:**`
pair verbatim, its relative links rebased from the design leaf's directory to the target leaf's.
The design carried 34 pairs through P6, four of them in the two rendering entries added for P3 and
P3b; `just dev-check-design-deltas-applied` read `pairs: 34, landed: 0, pending: 34` once those
entries stood. The burndown adds four more (its index's Order bullet), 38 in all.

**Run order.** Linear: P1, P2, P3, P3b, P4, P5, P6, then PR1, then the burndown. **No two packages run
concurrently**: P1–P5 edit the shipped `devpro` package or the tests one build runs. P6 runs after
P5 because its replacement text describes the code as P4 and P5 leave it. Each package closes in
one commit carrying its work.

- **P1 before P4: retiring the record-derived column.** P4's Precondition names the P1 run that
  shows the replacement doing the job.
- **opencode needs no such proof.** Its column is dropped outright, by the user's decision: P4 and
  P5 remove it, and no package stands up a replacement.
- **P2, P3 and P3b: the gate goes live only with its instructions.** P2 lands the claude dispatch
  gate. P3 adds the per-harness text slot the skill's dispatch form needs, and P3b writes the text
  that tells a dispatcher the form the gate enforces. P3 runs after P2 because P1, P2 and P3 all
  edit `devpro/harnesses/claude.py`. The gate takes effect in this repository at the first
  `just agents` run after P2 lands; until P3b lands, no session runs `just agents`.
- **The gate in force (read this before every dispatch from P4 on).** From the first `just agents`
  run after P3b lands, every `Agent` call in a claude session holding the installed hooks — at
  every depth, a subagent's own dispatches included — must meet three conditions or be refused:
  1. its brief opens with `devpro-dispatch: <target>`;
  2. it sets `run_in_background: true`;
  3. its `description` opens with `[<target>] `.

  `<target>` is the package's ID, `design`, `plan` or `no-doc-or-ticket`. This holds for P4, P5,
  P6, PR1's reviewer dispatches, PB1 and every burndown item: for example, P4's dispatch carries
  `devpro-dispatch: P4` and a description opening `[P4] `. A claude follow-up message carries no
  header line, and it keeps the target its dispatch launched with.

**Gates.** The checkpoint gate is the one CONVENTIONS binds
([the gates](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)): `just test`,
then `just lint`, then `just sweep-python`. The landing rule there governs the final gate run.

**Every package below:**

- **Verification is proportionate.** Reading the edited file is the default. A test runs only
  where an edit's correctness is genuinely in doubt, and it is the smallest test that could fail.
  The done-line runs once, at the package's end.
- **A package that applies pairs** ends with `just dev-check-design-deltas-applied`
  ([A delta application ends verified](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)),
  reading the landed count the package states. It then searches the doc set for the replaced
  wording
  ([A delta application ends by searching the doc set](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)).
  Each stale hit is reported, not edited.
- **A failing test** on behavior the package does not state it changes is an interrupt, never
  edited to pass
  ([A failing test is an interrupt](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-failing-test-is-an-interrupt.md#a-failing-test-is-an-interrupt)).
- **A test the package adds** names the defect it fails on, by the coder definitions'
  test-precondition clause.
- **No agent edits the status table.** Scratch goes under `.devpro-temp/` only.
- **Line numbers are at `95aaf93c`.** An earlier package may have moved them; the cited name is the
  locator.
- **Coder dispatches** go to `devpro:python-coder` for P1, P2, P3 and P4, and to
  `devpro:typescript-coder` for P5, which edits TypeScript only.

**Measured costs** (read from the run logs under `.devpro-temp/` from the last plan's runs, not
re-run for this draft):

| Run | Cost |
| --- | --- |
| `just test kanban` | about 8s (`P3-test-kanban.log`: 7.95s) |
| `just test profiler` | about 9s (`P3-test-profiler.log`: 9.28s) |
| `just test bun` | under 1s (`pr1-bun-test.log`: 249ms) |
| `just test`, pytest part | about 60s (`P2-test.log`: 60.03s); the docs and wheel surfaces add an unmeasured amount |
| `just check-links`, `just dev-check-design-deltas-applied`, `just dev-check-plan` | under 1s each |
| `just lint`, `just render`, `just render-diff`, `just regenerate-profiler-fixtures` | unmeasured; the executor reports each figure beside its run |

Contents:

- [P1 The snapshot path: the bridge reports, the board holds and shows](p1-the-snapshot-path-the-bridge-reports-the-board-holds-and-shows.md)
- [P2 The claude dispatch gate, and the note written at the launch](p2-the-claude-dispatch-gate-and-the-note-written-at-the-launch.md)
- [P3 A per-harness slot for the skill's dispatch form](p3-a-per-harness-slot-for-the-skill-s-dispatch-form.md)
- [P3b The skill states the claude dispatch form](p3b-the-skill-states-the-claude-dispatch-form.md)
- [P4 The record-derived running state goes from the column and the pages](p4-the-record-derived-running-state-goes-from-the-column-and-the-pages.md)
- [P5 The opencode capture writes only what fired](p5-the-opencode-capture-writes-only-what-fired.md)
- [P6 Two CONVENTIONS leaves lose their stale referents](p6-two-conventions-leaves-lose-their-stale-referents.md)
- [PR1 Post-plan review](pr1-post-plan-review.md)
- [Post-plan burndown](post-plan-burndown/index.md)
  - [PB1 Post-plan burndown: draft the items](post-plan-burndown/pb1-post-plan-burndown-draft-the-items.md)
  - [B1 One home for each rule the profiler states twice](post-plan-burndown/b1-one-home-for-each-rule-the-profiler-states-twice.md)
  - [B2 The opencode capture parses the header line once](post-plan-burndown/b2-the-opencode-capture-parses-the-header-line-once.md)
  - [B3a The opencode gate's refusal names a nested dispatch's target](post-plan-burndown/b3a-the-opencode-gate-s-refusal-names-a-nested-dispatch-s-target.md)
  - [B3 The two gates' refusals are held to one text, and a gate failure says what to do](post-plan-burndown/b3-the-two-gates-refusals-are-held-to-one-text.md)
  - [B4 The dispatch-form text agrees with the gates](post-plan-burndown/b4-the-dispatch-form-text-agrees-with-the-gates.md)
  - [B5 The page and the board panel behave as stated](post-plan-burndown/b5-the-page-and-the-board-panel-behave-as-stated.md)
  - [B6 The agents card links its session once, encoded](post-plan-burndown/b6-the-agents-card-links-its-session-once-encoded.md)
  - [B7 The stated snapshot behavior gets its tests, and a flaky test is fixed](post-plan-burndown/b7-the-stated-snapshot-behavior-gets-its-tests-and-a-flaky-test-is-fixed.md)
  - [B8 Obviated fixtures and stale TypeScript text go](post-plan-burndown/b8-obviated-fixtures-and-stale-typescript-text-go.md)
  - [B9 Stale Python text goes](post-plan-burndown/b9-stale-python-text-goes.md)
  - [B10 The project documents name the code as it stands](post-plan-burndown/b10-the-project-documents-name-the-code-as-it-stands.md)
  - [B11 README names the dashboard's port as it is chosen](post-plan-burndown/b11-readme-names-the-dashboard-s-port-as-it-is-chosen.md)
  - [B12 The bridge stamps its report first, and the column names its one known limit](post-plan-burndown/b12-the-bridge-stamps-its-report-first.md)
  - [B13 A nested dispatch takes its own brief's target](post-plan-burndown/b13-a-nested-dispatch-takes-its-own-brief-s-target.md)
  - [B14 The profiler skill says `init` registers the dispatch gate](post-plan-burndown/b14-the-profiler-skill-says-init-commits-the-gate.md)
