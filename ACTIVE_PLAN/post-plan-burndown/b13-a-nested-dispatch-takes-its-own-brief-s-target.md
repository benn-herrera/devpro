# B13 A nested dispatch takes its own brief's target

Lifetime: shipped. Rating: expert. Seat: `devpro:prompt-engineer`. Covers R3, by the owner's
decision: a dispatched agent's own dispatches take the target its own brief's header line names.

Implements the R3 pair of
[Plan Status Form (SPEC)](../../ACTIVE_DESIGN/spec-delta/plan-status-form.md). It appends to the
header-line bullet: "Under either harness, a dispatch an agent makes from inside its own dispatched
work takes the target its own brief's header line names." It applies 1 pair: deltas-applied reads
`landed: 38`. The pair is an addition, so the header-line pair B4 re-points stays landed.

Scope:

- `devpro/harnesses/claude.py`'s `_DISPATCH_FORM_RULE` and `devpro/harnesses/opencode.py`'s
  `_DISPATCH_FORM_RULE`, as B4 left them, each add the R3 rule in the leaf's terms.
- `devpro/harnesses/mage.py`'s value is left as it stands, by the owner's R2 decision.
- **The leaf** `PROJECT_DOCS/SPEC/plan-status-form.md`, by the pair.

Facts:

- `git grep -n '_DISPATCH_FORM_RULE' -- devpro/harnesses` answers `claude.py:46, 188`,
  `mage.py:21, 51` and `opencode.py:27, 110`.
- `git grep -n 'follow-up message carries no header line\.' -- PROJECT_DOCS/SPEC/plan-status-form.md`
  answers :79 alone. This is the pair's As, and it ends the bullet.

Tests pinning changed behavior: none read the dispatch-form text
(`git grep -n 'DISPATCH_FORM\|dispatch_form_rule' -- tests` answers nothing). The render references
wait for acceptance
([Reference retakes follow acceptance](../../PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md#reference-retakes-follow-acceptance)).
Tests added: none.

Done-line:

- the claude run, `just render`, then `just render-diff`: the development skill's `SKILL.md` pair
  shows the added rule;
- the opencode run, `just render b13-opencode --harness=opencode`, then
  `just render-diff reference-opencode b13-opencode`: the same pair shows the added rule;
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 38`, under 1s);
- `just check-links` (under 1s).
