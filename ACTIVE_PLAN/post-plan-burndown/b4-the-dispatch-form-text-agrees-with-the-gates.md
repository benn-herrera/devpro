# B4 The dispatch-form text agrees with the gates

Lifetime: shipped. Rating: expert. Seat: `devpro:prompt-engineer`. Covers R5, R6, R7, R9.

**Precondition: the design carries the SPEC entry R5 needs.** R5 changes SPEC's first header-line
bullet, `PROJECT_DOCS/SPEC/plan-status-form.md`, which states under opencode that a brief under no
package carries no header line, while its gate bullet refuses such a brief. The main session enters
that pair in the design once the owner decides it. This item applies it, and deltas-applied reads
`landed:` 34 plus the entry's pair count (34 landed at `5370a9c0`). Until the entry stands, B4's
row stays `drafted`.

Scope:

- **R5, opencode and mage.** The shared constant B1 created in `devpro/harness.py` states that a
  brief or follow-up attending no package, no whole active design and no whole active plan opens with
  `devpro-dispatch: no-doc-or-ticket`. The SPEC pair above says the same.
- **R6, the *Dispatch* pointer.** `devpro/definitions/skills/development/skill.py:354`, "only where
  that definition gives it one", becomes "only where *Plan status* gives it one".
- **R7, the gate-failure refusal.** `devpro/profiler/cli.py`'s `gate` branch message, "refused: the
  dispatch gate failed, not the brief: …", adds the act: a reissued call is refused the same way until
  the gate is fixed, so report the failure rather than retry.
- **R9, a redundant opening.** `devpro/harnesses/claude.py:46`'s `_DISPATCH_FORM_RULE` drops its
  opening "Under claude".

Facts: `git grep -n 'that definition gives it one' -- devpro` answers `skill.py:354` alone.
`git grep -n 'dispatch gate failed' -- devpro tests` answers `cli.py` and its pin in
`tests/profiler/test_gate.py`.

Tests pinning changed behavior: `tests/profiler/test_gate.py`'s gate-failure case, updated to the
new message, and the render references. Tests added: none.

Done-line:

- `just render`, then `just render-diff`; `just render b4-opencode --harness=opencode`, then
  `just render-diff reference-opencode b4-opencode`; `just render b4-mage --harness=mage`, then
  `just render-diff reference-mage b4-mage`. The development skill's `SKILL.md` pair shows the
  edited bullets in each run;
- `just test profiler` (about 9s);
- `just test render` (unmeasured);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (34 plus the entry's pair count, every pair landed, under 1s);
- `just check-links` (under 1s).

