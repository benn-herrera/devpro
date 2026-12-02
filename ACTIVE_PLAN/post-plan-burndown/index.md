# Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the post-plan review PR1 landed in
`5370a9c0`. Each answers one root-cause group of its findings. R1–R5 carry the owner's decisions:

- **R1.** The bridge stamps `taken_at` first, and the remaining window is a known limit: B12.
- **R2.** Mage is out of scope: no item changes mage's value or text. R10 therefore closes with no
  item: opencode's text and mage's stop being one text once B4 rewrites opencode's.
- **R3.** A dispatched agent's own dispatches take the target its own brief's header line names:
  B3a and B3 carry it in the gates' refusals, and B13 in the dispatch-form text and SPEC.
- **R4.** `profiler init claude` keeps registering the gate, and the profiler skill says so: B14.
- **R5.** A brief or follow-up under no package opens with `devpro-dispatch: no-doc-or-ticket`: B4.

The rules for running these items:

- **Order.** The items run in the order below, never two at once, because they share one build and
  several share files:
  - B1 runs first, since B3, B7, B9 and B12 edit what B1 moves.
  - B3a runs after B1 and B2, which edit `profiler.ts`, and before B3, whose one-text test
    spans its sentence.
  - B4 runs after B3, since R7 moved from B4 to B3 and both touch the gate's tests.
  - B10 runs after B1, B3 and B4, since they edit the same leaves.
  - B12, B13 and B14 run last, in that order. B13 runs after B4, since both edit the header-line
    bullet and the dispatch-form constants.

  Landed design pairs climb from 34: B4 brings 36, B12 37, B13 38.
- **Line numbers are at `5370a9c0`.** This base overrides the Every-package rule's `95aaf93c` for
  every item here. The cited name is the locator.
- **The gate is in force.** Each item's dispatch opens its brief with `devpro-dispatch: <ID>`, sets
  `run_in_background: true`, and opens its description with `[<ID>] `.
- **[The Every-package rules](../entry-point.md)** apply to each item, with the line-number base
  above.

Contents:

- [PB1 Post-plan burndown: draft the items](pb1-post-plan-burndown-draft-the-items.md)
- [B1 One home for each rule the profiler states twice](b1-one-home-for-each-rule-the-profiler-states-twice.md)
- [B2 The opencode capture parses the header line once](b2-the-opencode-capture-parses-the-header-line-once.md)
- [B3a The opencode gate's refusal names a nested dispatch's target](b3a-the-opencode-gate-s-refusal-names-a-nested-dispatch-s-target.md)
- [B3 The two gates' refusals are held to one text, and a gate failure says what to do](b3-the-two-gates-refusals-are-held-to-one-text.md)
- [B4 The dispatch-form text agrees with the gates](b4-the-dispatch-form-text-agrees-with-the-gates.md)
- [B5 The page and the board panel behave as stated](b5-the-page-and-the-board-panel-behave-as-stated.md)
- [B6 The agents card links its session once, encoded](b6-the-agents-card-links-its-session-once-encoded.md)
- [B7 The stated snapshot behavior gets its tests, and a flaky test is fixed](b7-the-stated-snapshot-behavior-gets-its-tests-and-a-flaky-test-is-fixed.md)
- [B8 Obviated fixtures and stale TypeScript text go](b8-obviated-fixtures-and-stale-typescript-text-go.md)
- [B9 Stale Python text goes](b9-stale-python-text-goes.md)
- [B10 The project documents name the code as it stands](b10-the-project-documents-name-the-code-as-it-stands.md)
- [B11 README names the dashboard's port as it is chosen](b11-readme-names-the-dashboard-s-port-as-it-is-chosen.md)
- [B12 The bridge stamps its report first, and the column names its one known limit](b12-the-bridge-stamps-its-report-first.md)
- [B13 A nested dispatch takes its own brief's target](b13-a-nested-dispatch-takes-its-own-brief-s-target.md)
- [B14 The profiler skill says `init` registers the dispatch gate](b14-the-profiler-skill-says-init-commits-the-gate.md)
