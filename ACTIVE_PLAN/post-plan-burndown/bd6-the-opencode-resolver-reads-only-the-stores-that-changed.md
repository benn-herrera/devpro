# BD6 The opencode resolver reads only the stores that changed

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

