# P3 A per-harness slot for the skill's dispatch form

Lifetime: shipped. Rating: mechanical.

Adds the code P3b's text fills: a new harness-specific paragraph, `dispatch_form_rule`, supplied
empty under every harness, so the rendered output does not change. Dispatched to
`devpro:python-coder`.

Implements [placeholders](../ACTIVE_DESIGN/architecture-delta/placeholders.md): the count becomes "nine", `dispatch_form_rule` joins the member list with its role, and the list's
"and" moves to the new last member. Its text describes the member's role and no harness's supply,
so it is true while every value is empty. It applies 3 pairs: deltas-applied reads `landed: 24`.
The [harnesses and families](../ACTIVE_DESIGN/architecture-delta/harnesses-and-families.md) entry
states what each harness supplies, so P3b applies it.

Scope, following the incumbent `cold_read_rule` member in every step:

- `devpro/vocabulary.py`: `OptionalHarnessText` (:91-104) gains
  `DISPATCH_FORM_RULE = "dispatch_form_rule"`.
- `devpro/harness.py`: the `Harness` dataclass gains `dispatch_form_rule: str = ""`, beside
  `cold_read_rule` (:207), with a comment in the field comments' form: the development skill's
  bullet on a claude dispatch's form and a follow-up's header line; "" for none.
  `Harness.text` (:300-302) and `__post_init__`'s check (:226-228) read every member, so neither
  changes.
- `devpro/clauses.py`: `DISPATCH_FORM_RULE = "@!hrn-dispatch-form-rule!@"`, beside
  `COLD_READ_RULE` (:40).
- `devpro/harnesses/claude.py`, `devpro/harnesses/opencode.py`, `devpro/harnesses/mage.py`: each
  gains a module constant `_DISPATCH_FORM_RULE = ""` and passes `dispatch_form_rule=_DISPATCH_FORM_RULE`
  in its `HARNESS`, as `claude.py:170` passes `agents_path=_AGENTS_PATH_RULE`. P3b fills the
  strings.
- `devpro/definitions/skills/development/skill.py`: `{clauses.DISPATCH_FORM_RULE}` on a line of its
  own directly after the *Plan status* dispatch-note bullet (:253-263). This is the place
  `{clauses.COLD_READ_RULE}` holds before its bullet list at `project_documents.py:106`. An empty
  value drops that line whole (`devpro/render.py:192`).
- `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`, the placeholders entry's three pairs.

Facts:

- `git grep -n 'OptionalHarnessText'`:
  - `devpro/vocabulary.py:91, 130, 145`;
  - `devpro/harness.py:32, 212, 217, 226, 300`;
  - `devpro/render.py:30, 182, 192`;
  - `tests/render/conftest.py:34, 245`;
  - `tests/render/test_families.py:24, 268, 280`;
  - `tests/render/test_placeholders.py:25, 79, 81`;
  - the leaves `rendering/harnesses-and-families.md:10`, `rendering/placeholders.md:21` and
    `subsystem-map.md:44`.

  Every code hit iterates the members or names one, so none needs an edit for a new member.
  `test_placeholders.py:79` parametrizes over every member, so it covers the new one's spelling.
  `subsystem-map.md:44` names one member and no count, so it stays true.
- `git grep -n '\.text(' -- devpro`, the read-boundary calls: `devpro/harness.py:222, 227` and
  `devpro/render.py:182`. These are `Harness.text`'s callers, and each reads every member.
- `git grep -n 'cold_read_rule\|COLD_READ_RULE' -- devpro`: `clauses.py:40`, `harness.py:207`,
  `harnesses/claude.py:171`, `harnesses/mage.py:48`, `harnesses/opencode.py:107`, `vocabulary.py:103`,
  and `definitions/skills/development/project_documents.py:106`. These are the incumbent's homes,
  one per step above.

Tests pinning it: `tests/render/test_placeholders.py`'s member parametrization, and the render
references. Tests added: none. The member adds no rendered behavior while every value is empty.

Done-line:

- `just render`, then `just render-diff`: the claude run. `just render p3-opencode --harness=opencode`,
  then `just render-diff reference-opencode p3-opencode`: the opencode run.
  `just render p3-mage --harness=mage`, then `just render-diff reference-mage p3-mage`: the mage
  run. The observation: in none of the three runs does the development skill's `SKILL.md` pair show
  a span from this package. `--harness=mage` is the slot form the reference retake already uses
  (`devtools/scripts/retake-reference.sh:14`, `reference-mage --harness=mage`), read by
  `devtools/scripts/_render-slot.sh:32-33`;
- `just test render` (unmeasured; the logs show 3-5s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 24`, under 1s);
- `just check-links` (under 1s).

