# P3b The skill states the claude dispatch form

Lifetime: shipped. Rating: expert.

Implements the [Plan Status Form code entry](../ACTIVE_DESIGN/code-delta/plan-status-form.md). The
requirement is the becomes passages of the
[Plan Status Form SPEC entry](../ACTIVE_DESIGN/spec-delta/plan-status-form.md), which P2 has applied
to `PROJECT_DOCS/SPEC/plan-status-form.md`: the header-line bullet, the dispatch-note bullet and
the claude dispatch-gate bullet. Dispatched to `devpro:prompt-engineer` as the author of
model-facing text. It runs after P3, whose slot it fills. It edits only string literals: no
signature, field or import changes. It also applies
[harnesses and families](../ACTIVE_DESIGN/architecture-delta/harnesses-and-families.md), one pair,
whose text states each harness's supply as this package writes it: deltas-applied reads
`landed: 25`.

Scope:

- `devpro/definitions/skills/development/skill.py`, the *Plan status* dispatch-note bullet
  (:253-263). The follow-up clause leaves the shared bullet: "and so does a follow-up message that
  resumes …", and "or follow-up message" in its closing sentence. The bullet then states the
  header line on a dispatched brief alone, under every harness.
- `devpro/harnesses/claude.py`'s `_DISPATCH_FORM_RULE` (P3's constant) states the claude form, as
  one bullet:
  - the header line on every dispatched brief, `no-doc-or-ticket` where none of the others applies;
  - `run_in_background: true`;
  - the description opening with `[<target>] `;
  - no header line on a follow-up, and the target standing for the dispatch's life.
- `devpro/harnesses/opencode.py`'s and `devpro/harnesses/mage.py`'s `_DISPATCH_FORM_RULE` each
  state the follow-up rule the shared bullet held: a follow-up message that resumes a dispatch to
  work under a package, the whole active design or the whole active plan opens with the header
  line, and any other follow-up message carries none.
- Each value is a whole bullet, `- ` first, as the line P3 placed sits directly after a bullet.
- A harness module cannot read `skill.py`'s `{ACTIVE_DESIGN_TERM}` and `{ACTIVE_PLAN_TERM}`, and
  composed text is never rescanned
  ([Composed text is never rescanned](../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md#composed-text-is-never-rescanned)).
  So each value spells the terms out as the rendered skill shows them.

Facts:

- The bullet as it stands, quoted from `skill.py:256-260`: "and so does a follow-up message that
  resumes a dispatch to work under a package, the whole {ACTIVE_DESIGN_TERM} or the whole
  {ACTIVE_PLAN_TERM}: `devpro-dispatch: <target>` as the first line of the brief or follow-up
  message".
- `git grep -n 'devpro-dispatch' -- devpro/definitions` answers `skill.py:258` alone, so no other
  definition carries the form.

Tests pinning it: the render references `just render-diff` compares against
([`render-diff` slots and output](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/render-diff-slots-and-output.md#render-diff-slots-and-output)).
Tests added: none.

Done-line:

- `just render`, then `just render-diff`: the claude run;
- `just render p3b-opencode --harness=opencode`, then
  `just render-diff reference-opencode p3b-opencode`: the opencode run;
- `just render p3b-mage --harness=mage`, then `just render-diff reference-mage p3b-mage`: the mage
  run, in the slot form P3's done-line cites;
- the observation: each run's file list includes the development skill's `SKILL.md`, and `diff -u`
  on that pair shows the dispatch-note bullet's change and the new bullet beneath it. Each list
  also carries every change accepted since the last retake, so the report reads only the skill
  pair's spans;
- `just test render` (unmeasured; the logs show 3-5s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 25`, under 1s);
- `just check-links` (under 1s).

**After this package lands, the session runs `just agents`; the gate is then in force for every
later dispatch (Run order).**

