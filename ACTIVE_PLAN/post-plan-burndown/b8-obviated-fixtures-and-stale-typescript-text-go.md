# B8 Obviated fixtures and stale TypeScript text go

Lifetime: shipped. Rating: mechanical. Seat: `devpro:typescript-coder`. Covers R23, and R24's
TypeScript half.

Scope:

- **R23, fixtures with no reader.**
  - Delete `tests/fixtures/profiler-records/close-set/` and `closeSetRun`
    (`tests/profiler/capture-scenario.ts:313` to the function's end).
  - In `tests/profiler/opencode-capture.test.ts`, delete its import (:19), its run (:136-137), and
    the `"close-set"` key of the byte compare (:138, :154). The `capture` half stays.
  - Delete the close-set half of `tests/profiler/regenerate-capture-fixtures.ts` (:2's clause,
    `closeSetRun` in :8's import, :27-31).
  - Delete `ses_plans`' five dispatches (`call_40`–`call_44`) and their comment from
    `capture-scenario.ts` (:246 to the loop's end).
  - The note cases in `tests/test_opencode_entry.py` (`_note_run`'s callers, :582 onward) stay:
    they pin what `ses_plans` did, over a real install.
  - Then `just regenerate-profiler-fixtures`.
- **R24, stale comments in `devpro/harnesses/resources/opencode/profiler.ts`, each edit given.**
  - :351-353, the call-record comment: "save `resumes`: claude marks a follow-up on its
    `SendMessage` record, and opencode's follow-up is recorded as its call" is deleted. The
    sentence reads "…so a reader never meets a missing key. A field a hook supplies…".
  - :87, the debug sink comment: "the server address's failure, " is deleted from its list of
    observations.
  - :795, `IDLE`'s comment, "The lifecycle record the idle hook writes, and the one the close-set
    reads as an episode's end.", becomes "The lifecycle record the idle hook writes, which the
    page's join reads as an episode's end."
  - :83, `DEBUG_FILE`'s `resolver-debug.jsonl` becomes `capture-debug.jsonl`, and so do the four
    sink paths in `opencode-capture.test.ts` (:235, :263, :289, :323).
- **R24, stale test comments.**
  - `capture-scenario.ts`'s `ses_plans` comment goes with the dispatches above.
  - In `opencode-capture.test.ts`, the gate-case comments naming `plan_target` (:479-480, :484-485)
    are reworded:
    - "its `plan_target` read taking any first line" becomes "its capture judging no brief";
    - "and records its `plan_target` as `null` or its word" becomes "unjudged".

Facts:

- `git grep -n 'closeSetRun\|close-set'` answers the sites above and `profiler.ts:795`.
- `git grep -n 'ses_plans' -- tests` answers `capture-scenario.ts:246, 253` and the fixture file.
  `tests/test_opencode_entry.py` holds no `ses_plans`; its note cases are `_note_run`'s callers.
- `git grep -n 'resolver-debug' -- devpro tests` answers `profiler.ts:83` and
  `opencode-capture.test.ts:235, 263, 289, 323`.
- `git grep -n "server address's failure" -- devpro` answers `profiler.ts:87`.
- `git grep -n 'plan_target' -- tests/profiler/opencode-capture.test.ts` answers :480, :485.

Tests pinning changed behavior: `opencode-capture.test.ts`'s fixture compare (its capture half),
its sink-path cases, and `tests/test_opencode_entry.py`'s note cases. Tests added: none.

Done-line:

- `just regenerate-profiler-fixtures` (unmeasured), then `just test bun` (under 1s);
- `just test profiler` (about 9s);
- `just test devpro` (unmeasured);
- `just lint` (unmeasured).
