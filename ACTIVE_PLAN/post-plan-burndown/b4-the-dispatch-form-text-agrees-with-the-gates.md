# B4 The dispatch-form text agrees with the gates

Lifetime: shipped. Rating: expert. Seat: `devpro:prompt-engineer`. Covers R5, R6, R9. R7 is B3's.

Implements the two R5 pairs of
[Plan Status Form (SPEC)](../../ACTIVE_DESIGN/spec-delta/plan-status-form.md), the owner's R5
decision that a brief or follow-up under no package opens with `devpro-dispatch: no-doc-or-ticket`,
with no plan condition. It applies 2 pairs: deltas-applied reads `landed: 36`.

- **The header-line bullet.** "any other brief or follow-up message carries none." becomes "any
  other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`."
- **The opencode gate bullet's no-plan sentence.** A dispatch made with no plan under way "carries
  no header line" becomes "opens with a header line as any brief does". The gate still refuses
  nothing there, and no note is written. Without this pair, the leaf would give opencode two
  contrary rules where no plan exists.

**The retouched pair.** The first R5 pair rewrites text that the entry's first pair (the header-line
bullet) landed, so that pair's Becomes no longer matches the leaf. In this change, the first pair's
Becomes is re-pointed to the bullet as the R5 pair leaves it, and its As stays as written
([A delta application ends verified](../../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)).
This is the one design edit the item makes.

Scope:

- **R5, opencode's text.** `devpro/harnesses/opencode.py:27`'s `_DISPATCH_FORM_RULE` ends "any
  other brief or follow-up message carries none." It becomes: a brief or follow-up attending no
  package, no whole active design and no whole active plan opens with
  `devpro-dispatch: no-doc-or-ticket`, whether or not a plan is under way, as the two pairs leave
  the leaf.
  - `devpro/harnesses/mage.py`'s `_DISPATCH_FORM_RULE` is left as it stands, by the owner's R2
    decision.
- **R6, the *Dispatch* pointer.** `devpro/definitions/skills/development/skill.py:354-355`, "only
  where that definition gives it one", becomes "only where *Plan status* gives it one".
- **R9, a redundant opening.** `devpro/harnesses/claude.py:46`'s `_DISPATCH_FORM_RULE` drops its
  opening "Under claude".
- **A breakage left for B10.**
  `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md:24-30` still describes opencode's
  and mage's `dispatch_form_rule` as one follow-up rule. After this item opencode's differs, so the
  clause is stale. B10 rewrites that clause.

Facts:

- `git grep -n 'that definition gives it' -- devpro` answers `skill.py:354`. The phrase wraps
  there, ending "one" on :355.
- `git grep -n 'carries none' -- devpro/harnesses` answers `opencode.py` and `mage.py`'s constants.
- `git grep -n 'Under claude every dispatched' -- devpro` answers `claude.py:46` alone.

Tests pinning changed behavior: none read the dispatch-form text.
`git grep -n 'DISPATCH_FORM\|dispatch_form_rule' -- tests` answers nothing. The render references
change only at `just retake-reference`, which waits for acceptance
([Reference retakes follow acceptance](../../PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md#reference-retakes-follow-acceptance)).
Tests added: none.

Done-line:

- the claude run, `just render`, then `just render-diff`: the development skill's `SKILL.md` pair
  shows R6's and R9's edits;
- the opencode run, `just render b4-opencode --harness=opencode`, then
  `just render-diff reference-opencode b4-opencode`: the same pair shows R5's and R6's edits;
- the mage run, `just render b4-mage --harness=mage`, then
  `just render-diff reference-mage b4-mage`: the same pair shows R6's edit alone;
- `just test render` (unmeasured);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 36`, under 1s);
- `just check-links` (under 1s).
