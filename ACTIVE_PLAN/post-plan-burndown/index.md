# Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the post-plan review PR1 landed in
`5370a9c0`. Each answers one root-cause group of its findings, R5–R25. R1–R4 are decisions put to
the owner, and an item for each is added once it is decided.

- **Order.** The items run in their listed order, never two at once, because they share one build
  and several share files. B1 runs first, since B3, B4, B7 and B9 edit what B1 moves. B10 runs after
  B1 and B3, since all three edit the same leaves.
- **Line numbers** are at `5370a9c0`; the cited name is the locator.
- **The gate is in force.** Each item's dispatch opens its brief with `devpro-dispatch: <ID>`, sets
  `run_in_background: true`, and opens its description with `[<ID>] `.
- **The Every-package rules** above apply to each item.

Contents:

- [PB1 Post-plan burndown: draft the items](pb1-post-plan-burndown-draft-the-items.md)
- [B1 One home for each rule the profiler states twice](b1-one-home-for-each-rule-the-profiler-states-twice.md)
- [B2 The opencode capture parses the header line once](b2-the-opencode-capture-parses-the-header-line-once.md)
- [B3 The two gates' refusals are held to one text](b3-the-two-gates-refusals-are-held-to-one-text.md)
- [B4 The dispatch-form text agrees with the gates](b4-the-dispatch-form-text-agrees-with-the-gates.md)
- [B5 The page and the board panel behave as stated](b5-the-page-and-the-board-panel-behave-as-stated.md)
- [B6 The agents card links its session once, encoded](b6-the-agents-card-links-its-session-once-encoded.md)
- [B7 The stated snapshot behavior gets its tests, and a flaky test is fixed](b7-the-stated-snapshot-behavior-gets-its-tests-and-a-flaky-test-is-fixed.md)
- [B8 Obviated fixtures and stale TypeScript text go](b8-obviated-fixtures-and-stale-typescript-text-go.md)
- [B9 Stale Python text goes](b9-stale-python-text-goes.md)
- [B10 The project documents name the code as it stands](b10-the-project-documents-name-the-code-as-it-stands.md)
- [B11 README names the dashboard's port as it is chosen](b11-readme-names-the-dashboard-s-port-as-it-is-chosen.md)
