# Z1 The resolver discovers the spawn that never ran

Lifetime: shipped. Applies [the started-store guard](../../ACTIVE_DESIGN/architecture-delta/the-started-store-guard.md)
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

