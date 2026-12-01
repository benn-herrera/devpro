# Plan: maintenance batch — check, render and board fixes, module splits, test-suite cost

Design: [ACTIVE_DESIGN.md](../ACTIVE_DESIGN.md). Each package cites the entries it implements by link.
It applies every `**As it stands:**`/`**Becomes:**` pair of its SPEC and ARCHITECTURE entries
verbatim, rebasing only relative links: a link in a Becomes is written relative to the design at
the repository root, and the applier rewrites it relative to the target leaf. The design carries
37 pairs, 12 SPEC and 25 ARCHITECTURE. Each package below names the pairs it applies and the
`landed` count the deltas-applied run reports once it lands.

**Run order.** Linear: P1, P2, P3, P3a, P4, P5, then S1, S2, S3, then T0 through T5, then PR1, then the
burndown. **No two packages run concurrently.** Every package edits the `devpro` package or the
test tree that `just test` builds and runs, so all of them share one build. Each package closes in
one commit carrying its work.

**Gates.** The checkpoint gate is the one CONVENTIONS binds
([the gates](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)): `just test`,
then `just lint`, then `just sweep-python`. The landing rule there governs the final gate run.

**Every package below:**

- **Verification is proportionate.** Reading the edited file is the default. A test runs only
  where an edit's correctness is genuinely in doubt, and it is the smallest test that could fail.
  The done-line runs once, at the package's end. Its measured cost is stated beside it.
- **A package that applies pairs** ends with `just dev-check-design-deltas-applied`
  ([A delta application ends verified](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)).
  The run exits 1 until T1, which applies the last pair; T5, the last implementation package, runs
  the plan's final delta check. That exit is expected where the summary
  reads `drifted: 0, conflicting: 0, problems: 0` with the `landed` count the package names. It is
  then followed by the search for the replaced wording
  ([A delta application ends by searching the doc set](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)),
  and each stale hit is reported, not edited.
- **A failing test** on behavior the package does not state it changes is an interrupt, never
  edited to pass
  ([A failing test is an interrupt](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-failing-test-is-an-interrupt.md#a-failing-test-is-an-interrupt)).
- **No agent edits the status table.** Scratch goes under `.devpro-temp/` only.

**Measured costs** at the plan's base commit, from the 2026-11-30 runs:

- `just test` (wall time, with check-links and check-wheel after the pytest part): 126s.
- `just test devpro`: 115–121s.
- `just test profiler`: 14–18s.
- `just test kanban`: 33–58s.
- `just test render`: 2.5–2.7s.
- `just test dupe_sweep`: 0.1s.
- `just check-wheel`: 4.9s.
- `just lint`: 2.3s.
- `just render`: 0.7s.
- `just render-diff`: 0.3s.
- `just lint-runner-typescript`: 0.2s.
- `just check-links`: under 1s.

`just sweep-python` has no measured cost; the session measures it at its first gate run.

Contents:

- [P1 Plain check-design passes a landed pair](p1-plain-check-design-passes-a-landed-pair.md)
- [P2 A table loses only the row an unfilled reference stands in](p2-a-table-loses-only-the-row-an-unfilled-reference-stands-in.md)
- [P3 Agent names read without the plugin's namespace](p3-agent-names-read-without-the-plugin-s-namespace.md)
- [P3a check-design reads a rebased link as the file it names](p3a-check-design-reads-a-rebased-link-as-the-file-it-names.md)
- [P4 One public home for ticketedit's error, the placed level and the hook events](p4-one-public-home-for-ticketedit-s-error-the-placed-level-and-the-hook-events.md)
- [P5 A resumed dispatch moves to the target its follow-up's header line names](p5-a-resumed-dispatch-moves-to-the-target-its-follow-up-s-header-line-names.md)
- [S1 The profiler page renderer becomes the `pages/` package](s1-the-profiler-page-renderer-becomes-the-pages-package.md)
- [S2 The development skill becomes a definition package](s2-the-development-skill-becomes-a-definition-package.md)
- [S3 The dashboard server's tests split along the server's seams](s3-the-dashboard-server-s-tests-split-along-the-server-s-seams.md)
- [T0 The suite's time limit and the duration report](t0-the-suite-s-time-limit-and-the-duration-report.md)
- [T1 The profiler's TypeScript tests run under bun against one record fixture set](t1-the-profiler-s-typescript-tests-run-under-bun-against-one-record-fixture-set.md)
- [T2 Tests over the 100ms line justify their cost or carry `slow`](t2-tests-over-the-100ms-line-justify-their-cost-or-carry-slow.md)
- [T3 Shared expensive setup and joined tests](t3-shared-expensive-setup-and-joined-tests.md)
- [T4 Every test run's scratch under `.devpro-temp/`](t4-every-test-run-s-scratch-under-devpro-temp.md)
- [T5 The test runners' Bun calls are type-checked](t5-the-test-runners-bun-calls-are-type-checked.md)
- [PR1 Post-plan review](pr1-post-plan-review.md)
- [Post-plan burndown](post-plan-burndown.md)
