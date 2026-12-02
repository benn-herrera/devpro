# B3a The opencode gate's refusal names a nested dispatch's target

Lifetime: shipped. Rating: mechanical. Seat: `devpro:typescript-coder`. Covers the opencode half of
R3's refusal text, by the owner's R3 decision: a dispatched agent's own dispatches take the target
its own brief's header line names. The refusal carries it so the refused agent can act on it.

Order: after B1 and B2, which also edit `profiler.ts`, and before B3, whose one-text test then holds
this sentence in both gates.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts`'s `dispatchCheck` (:741-766) builds both of its
  refusals as `` `refused: ${missing}. ${accepted}.` `` (:757, :766). Each becomes
  `` `refused: ${missing}. ${NESTED_TARGET} ${accepted}.` ``.
- `NESTED_TARGET` is a module constant beside `WHOLE_DOCUMENTS` (:692), holding exactly:

  > A dispatched agent's own dispatches take the target its own brief's header line names.

- B3 puts the same sentence, at the same place, into the claude gate's refusal.

Facts:

- `git grep -n 'refused: \${missing}' -- devpro/harnesses/resources/opencode/profiler.ts` answers
  :757 and :766.
- `git grep -n 'refused:' -- tests/profiler/opencode-capture.test.ts` gives the gate cases that read
  the refusal. Each asserts on a fragment, which the inserted sentence leaves standing; an exact
  whole-message assertion among them is updated to carry the sentence.

Tests pinning changed behavior: `tests/profiler/opencode-capture.test.ts`'s gate cases.

Test added: in `opencode-capture.test.ts`, a refused brief's message contains the `NESTED_TARGET`
sentence between the missing part and the accepted form. Defect: an agent refused inside dispatched
work is not told which target its own dispatches take.

Done-line: `just test bun` (under 1s); `just lint` (unmeasured).
