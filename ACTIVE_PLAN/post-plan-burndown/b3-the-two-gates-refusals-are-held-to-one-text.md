# B3 The two gates' refusals are held to one text, and a gate failure says what to do

Lifetime: shipped. Rating: expert. Seat: `devpro:python-coder`. Covers R11, R7, and the claude
half of R3's refusal text. It runs after B1 and B3a.

Scope:

- **R3, the claude gate's refusal names a nested dispatch's target.** B3a put the sentence into the
  opencode gate's refusal. `devpro/profiler/gate.py`'s refusal (:74), today
  `f"refused: {'; '.join(missing)}. {accepted}."`, becomes
  `f"refused: {'; '.join(missing)}. {NESTED_TARGET} {accepted}."`.
  - `NESTED_TARGET` is a module constant in `gate.py`, holding the sentence B3a's `profiler.ts`
    constant holds, byte for byte:

    > A dispatched agent's own dispatches take the target its own brief's header line names.

  - This is the owner's R3 decision. The refusal carries it so the refused agent can act on it.
- **R11, the shared text.** With R3's sentence in both gates at the same place, the refusals agree
  through the accepted form; no other code changes.
  - `devpro/profiler/gate.py`'s refusal (:66-74) and `profiler.ts`'s `dispatchCheck` (:751-766)
    share the `refused: ` lead, the same missing-header sentence, the R3 sentence, and the accepted
    form "`` accepted form: `devpro-dispatch: <target>` as the brief's first non-blank line,
    `<target>` one of <valid> ``".
  - Claude's refusal continues with `` ; `run_in_background: true`; a description opening
    `[<target>] ` ``.
- **The leaf.** `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md:39` ("the
  refusal's accepted-form text is the opencode gate's") is restated to that: the shared sentences
  are one text, and claude adds its background and description clauses after them.
- **A new runner,** `tests/profiler/profiler_gate_runner.ts`, in the form of
  `tests/profiler/profiler_mask_runner.ts`.
  - It calls `profiler.ts`'s exported `dispatchCheck(root, brief)` on the root and brief it reads
    from stdin, and prints the `DispatchRefusal` message.
  - `just lint-runner-typescript` type-checks it with the other runners. Where `tests/tsconfig.json`
    lists runners by name, it is added there.
- **A new one-text test** in `tests/profiler/test_gate.py`. It stages one root holding
  `ACTIVE_PLAN.md` and an `ACTIVE_PLAN_STATUS.md` whose status table has one row, `P1`, so both
  gates read the same valid targets.
  - It runs the Python gate in process over a payload whose brief is "Say hello." with
    `run_in_background: true`.
  - It runs the TypeScript gate over the same brief through the new runner, by
    `tests/profiler/conftest.py`'s `_run_ts` (:225).
  - It asserts that the TypeScript refusal, its final `.` removed, is a prefix of the Python refusal.
    That prefix spans the R3 sentence, so a change to either gate's copy of it fails the test.
  - `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`
    names the test, as it names its other one-text tests.
- **R7, the gate-failure refusal.** `devpro/profiler/cli.py`'s `gate` branch message, "refused: the
  dispatch gate failed, not the brief: …", adds the act to take: a reissued call is refused the same
  way until the gate is fixed, so report the failure rather than retry.
  - `tests/profiler/test_gate.py`'s gate-failure case asserts the new message.

Facts:

- `git grep -n 'accepted form'` answers `gate.py:71` and `profiler.ts:752`.
- `git grep -n 'def _run_ts' tests/profiler/conftest.py` answers :225. Its callers pass a runner
  file, as at :287 with `profiler_digest_runner.ts`.
- `git grep -n 'dispatchCheck' -- tests` answers `tests/profiler/opencode-capture.test.ts` alone, so
  no runner calls it yet.
- `git grep -n 'dispatch gate failed' -- devpro tests` answers `cli.py` and its pin in
  `tests/profiler/test_gate.py`.

Tests pinning changed behavior: `tests/profiler/test_gate.py`'s gate-failure case (R7), and its
refusal cases, which assert on fragments that the inserted R3 sentence leaves standing. A
whole-message assertion among them is updated to carry the sentence.

Tests added:

- **R3.** In `test_gate.py`, a refused brief's message contains the `NESTED_TARGET` sentence between
  the missing part and the accepted form. Defect: an agent refused inside dispatched work is not
  told which target its own dispatches take.
- **The one-text case above.** Defect: a wording change to one gate's refusal leaves the other's
  unchanged, and the two harnesses teach different forms.
- **R7.** The gate-failure case's new assertion. Defect: the dispatcher retries a refusal that
  cannot pass.

Done-line:

- `just test profiler` (about 9s);
- `just test bun` (under 1s);
- `just lint` (unmeasured), which runs `lint-runner-typescript`;
- `just check-links` (under 1s).
