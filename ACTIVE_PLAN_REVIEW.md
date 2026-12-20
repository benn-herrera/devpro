# Post-plan review — Render integration tests, and an empty anchor that leaves no line

Reviewed: the changes RT1 and RT2 landed, `git diff edc47751..06f3a2e8`, judged against the project
documents and `ACTIVE_DESIGN.md`. Seats: `devpro:prompt-engineer` (the definition text as rendered,
and the applied SPEC and ARCHITECTURE passages), `devpro:python-coder` (the tests and the
`gemma_4.py` comment), `devpro:architect` (`structural-rules.md` as a claim about the code and the
suite, and structure). No seat found a Critical issue. Passed: the prompt-engineer *Doc review*
opening, the applied-mathematician anchor paragraph under claude and gemma-4, the `expect_one`
move, the `tests/test_placeholder.py` deletion, the `gemma_4.py` comment, `agents-file.md`'s
changed sentence against `devpro/install/agents_file.py`, and the two suites' independence.

Findings are grouped by root cause.

## R1 — The development skill's network-API bullet points at a rule that may not be loaded

- Seat: prompt-engineer (F1). The *Dispatch* bullet now names the agents-file rule *Code that calls
  a network API follows the usage guidelines provided for it* instead of stating its defaults.
  SPEC.md, Agents File, writes the agents file on a claude or opencode project install and under
  mage, and "for any other install … never": a user-level install carries the skill with no agents
  file unless the operator runs `install-agents-file`. There the pointer names nothing, and a
  coordinator writing a brief has no defaults.
- Owner decision needed: where the network-API defaults live so that every prompt that needs them
  has them once. Restating them in the skill again fails *No passage twice in one prompt* wherever
  both load.

## R2 — SPEC *No passage twice in one prompt* lost three precisions

- Seat: prompt-engineer. In `PROJECT_DOCS/SPEC/rendering.md`:
  - F2: the old text made the agents file's own rendered definition "a prompt alone"; the new one
    lets the agents file read as paired with itself, which flags every passage in it;
  - F5: "banner carrier" is applied to a skill's supporting files, whose carrier is a banner
    comment under every harness, while the term's only statement is keyed by harness;
  - F6 (low): the removed ARCHITECTURE sub-bullet held how an `@<path>` line names a definition;
    nothing states it now.

## R3 — ARCHITECTURE *A shared clause is reached once per prompt* is stale against the new SPEC

- Seats: architect (W1, W2, W3, N1), prompt-engineer (F3, F4). In
  `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`:
  - it calls itself how a definition's source is written to meet SPEC; this change's own two
    duplicates were a module's own text, not a shared clause, and only the suite caught them;
  - its sub-bullet exempts `clauses.VALUE_CONSTANTS`, written to match the old SPEC carve-out for
    filled values; the new SPEC holds every filled value to the rule, and `SCRATCH_PARAGRAPH` (25
    words, carried by the agents file) would obey ARCHITECTURE and fail SPEC;
  - its per-clause count is stricter than anything checked: 18 shared clauses are under 15 words;
    a scratch count found none reached twice today;
  - "the render suite" names nothing in the project documents; name the test;
  - it calls `VALUE_CONSTANTS` names; it holds values.
  `VALUE_CONSTANTS`' only reader is `devtools/clause_join_sites.py`, for a different rule.

## R4 — Test assertions pinned to wording SPEC does not state

- Seat: python-coder. In `tests/render/test_render.py`:
  - W2: the `map-entry-matches-nothing` and `map-leaves-a-category` refusal cases require the
    settings path in the message; SPEC requires no naming for either;
  - N6: the `int` refusal case pins Python's spelling of the type;
  - N1: the tuning test compares the banner line, where SPEC says "below its banner";
  - W1: the comments above `REPEAT_RUN_WORDS` and `LINE_CAP` cite SPEC by name, which AGENTS.md's
    coding rule forbids.

## R5 — Tests weaker than their oracle, or built from restated facts

- Seat: python-coder, architect.
  - W3 (python): `test_tuning_text_only_adds_at_anchors` checks only that the opcodes are inserts;
    a family adding text away from its anchor, or text that is not its overlay, passes. Check each
    inserted block against `families()["gemma-4"].overlays`;
  - N4 (python): whether the `model` field is present is hard-coded per harness; SPEC ties it to
    the model rendering empty, so derive it from `inherit_text`;
  - N3 (python): `_agents()` reads `discover()`; the set a render ships is
    `render.rendered_definitions(ctx)`, and `discover()` breaks once an agent sits behind a
    component;
  - N2 (python): the helper `rendered_definitions(root)` shares a name with
    `devpro.render.rendered_definitions(ctx)` and means another thing; rename it;
  - N5 (python): `_mark_line` and the line-cap `next()` raise a bare `StopIteration` naming no file;
  - N7 (python): the fixture's slot argvs pass `--harness` twice and rely on argparse's last-wins;
  - N5 (architect): the `claude-no-kbase` slot is not checked for repeats.

## Recorded, no fix proposed

- The fixture's `python-coder` step-down pin has no observable effect: no rendered agent carries the
  step-down placeholder and `tuning.md` is written only by `install`. Showing it needs an
  install-suite test reading `tuning.md`; a design question, not a defect in this change
  (python-coder, N8).
- The suite's slots are a fixed list rather than read from `harnesses()` and `families()`; the
  settings values are restated in the assertions; the isolated-run setup appears in both suites'
  shared fixtures (architect, N2–N4). Each is a deliberate fixture choice the design made.
