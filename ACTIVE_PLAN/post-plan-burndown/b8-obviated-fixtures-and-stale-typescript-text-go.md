# B8 Obviated fixtures and stale TypeScript text go

Lifetime: shipped. Rating: mechanical. Seat: `devpro:typescript-coder`. Covers R23, and R24's
TypeScript half.

Scope:

- **R23, fixtures with no reader.**
  - Delete `tests/fixtures/profiler-records/close-set/` and `closeSetRun`
    (`tests/profiler/capture-scenario.ts:313-316` onward).
  - In `tests/profiler/opencode-capture.test.ts`, delete its import (:19) and its half of the byte
    compare (:136-154).
  - Delete the close-set half of `tests/profiler/regenerate-capture-fixtures.ts` (:2, :8, :27-31).
  - Delete `ses_plans`' five dispatches from `capture-scenario.ts` (:246-253 onward). The
    `ses_plans` note cases in `tests/test_opencode_entry.py` stay.
  - Then `just regenerate-profiler-fixtures`.
- **R24, stale comments in `devpro/harnesses/resources/opencode/profiler.ts`.**
  - The `resumes` clause (:352).
  - The debug sink's server-address writer.
  - `IDLE`'s close-set reader (:795).
  - The sink file's name: `DEBUG_FILE`'s `resolver-debug.jsonl` (:83) becomes `capture-debug.jsonl`,
    with `opencode-capture.test.ts`'s sink paths.
- **R24, stale test comments.** `capture-scenario.ts`'s `ses_plans` comment, and
  `opencode-capture.test.ts`'s gate-case comments naming `plan_target`.

Facts:

- `git grep -n 'closeSetRun\|close-set'` answers the sites above and `profiler.ts:795`.
- `git grep -n 'ses_plans' -- tests` answers `capture-scenario.ts:246, 253` and the fixture file.
- `git grep -n 'resolver-debug' -- devpro tests` answers `profiler.ts:83` and
  `opencode-capture.test.ts`'s sink paths.

Tests pinning changed behavior: `opencode-capture.test.ts`'s fixture compare (its capture half),
and `tests/test_opencode_entry.py`'s note cases. Tests added: none.

Done-line: `just regenerate-profiler-fixtures` (unmeasured), then `just test bun` (under 1s);
`just test profiler` (about 9s); `just test devpro` (unmeasured); `just lint` (unmeasured).

