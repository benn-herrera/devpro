# P3 The dispatch note write, opencode capture

Lifetime: shipped. Applies [the opencode
capture](ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md) (1 pair), [the dispatch note
write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md) (whole new leaf, no pairs), and
the [harness-profiler/index](../../ACTIVE_DESIGN/architecture-delta/harness-profiler-index.md) entry (1 pair).

Scope: `devpro/harnesses/resources/opencode/profiler.ts` and
`devpro/harnesses/resources/opencode/index.ts`; their TypeScript stand-in/tests; the ARCHITECTURE
document changes above.

Facts it acts on:

- The record write for a subagent or task call is the opencode plugin's `execute.after`:
  `git grep -ln "execute.after" -- devpro` returns `devpro/harnesses/resources/opencode/profiler.ts`,
  `devpro/harnesses/resources/opencode/index.ts`, `devpro/profiler/read.py` (ran; read.py's hit is
  the Python reader of the same records, not a writer).
- The header line the capture reads is the one the plan-status-form entry defines: the brief's first
  line holding a non-whitespace character; the capture reads nothing of the brief beyond it.
- The verb invocation is a subprocess of the hook, run once per record write after the append; its
  failure leaves the record standing, names the reason on stderr, and raises nothing.
- `git grep -n plan_target` returns nothing today (ran): the field is new.

Tests: the runner's stand-in gains the launch shape; the added case fails on a capture that writes
no `plan_target` for a `design`- or `plan`-naming brief, or that raises a verb failure out of the
hook.

Done-line: `just test devpro` passes (exit 0); `just lint-runner-typescript` exits 0 with no type
error; `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the later packages' pairs. The leaf's
claude paragraph describes behavior P8 completes; between this package and P8 the leaf is ahead of
the claude code, which the plan accounts for here.

The pairs' links arrive destination-relative and need no rebasing: the opencode-capture pair's text
links `the-dispatch-note-write.md` in its own directory and
`../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form` from
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/`, both read as written in the design
(`ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md`); `just test docs` is the check that
confirms it.

