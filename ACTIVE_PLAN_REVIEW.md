# Post-plan review — the architect works in the development skill's forms

Seats: `devpro:prompt-engineer` (PE), `devpro:python-coder` (PC), `devpro:architect` (AR). Each
reviewed the landing commits P1 `14582dde`, P2 `3291dc25`, P6 `5044f9f6`, P8a `821d12fd`,
P8b `eb086f2c`, P8c `ef89d127`, P8d `ecb8c8e6`, P8e `a6cc14d2` and `80201fb1`, against the project
documents and the design, without the plan. One entry per defect; the seats that reported it follow
its ID.

Held, per the seats: every ARCHITECTURE claim the changes touch matches the code, and
`check-design --deltas-applied` reports all five pairs landed (AR); the sixteen coder and
platform-expert modules follow the common section order (AR, PE); the shared text reaches exactly
its carriers, the A7 figure renders in all sixteen, and no claude render carries the read-before-edit
bullet (PE); no removed symbol is referenced and every new one has a consumer, and `just test
render`, `just test devpro`, `just lint` and `just test dupe_sweep` fail only the line-cap test the
plan names (PC).

## Findings

### R1 — `logging_lead` directs wrapping a standard library that is already the leveled logger (PC: Critical)

- `devpro/clauses.py`, `logging_lead`; carried by `python_coder.py` and `go_coder.py`.
- python-coder renders "a thin leveled module over stdlib `logging`", then "configure via
  `logging.getLogger(__name__)`". stdlib `logging` is the leveled module; a wrapper breaks the
  logger hierarchy and the caller's function and line in records. go-coder is told to wrap
  `log/slog`, which the same sentence calls structured, leveled and dependency-free.
- Fix: python-coder and go-coder say "the project's logger where it has one; otherwise stdlib
  directly" in place of the `logging_lead` call, each with an `EXEMPTIONS` entry for
  `logging_lead`.

### R2 — The architect claims design-drafting and design-revision seats the skill never gives it (AR: Warning)

- `devpro/definitions/agents/architect.py`, *Seats*: the *Active design* bullet and *Revision*'s
  design half. `devpro/definitions/skills/development.py` *Design* and `references/design.md` never
  dispatch the architect to draft or revise a design.
- The owner's resolution (`ROADMAP_DESIGNS/ARCHITECT_REFACTOR.md` Q1, in history before
  `a32a6f2f`): "When the session dispatches an agent to draw up the design, the architect gets
  it." The skill's *Design* is the side that is short.
- Fix: the skill's *Design* states that a design drawn up by dispatch goes to `devpro:architect`,
  and that it revises its design to the design's one `devpro:prompt-engineer` review.

### R3 — The architect's form-check rule forbids the runner recipe the agents file requires (PE: Medium)

- `architect.md:20-23` (`architect.py` opening): form checks run through `DP`, "never through a
  runner recipe". The agents file's *Use existing task automation*: where a target covers a task,
  use it; `justfile` defines `dev-check-plan` and `dev-check-design` for the active files.
- The two cannot both be followed where a recipe covers the file. The `docdicer` skill already
  states the split: the `devpro-check-*` recipes for the active files, `DP` for any other.
- Fix: the architect runs the form checks as the `docdicer` skill names them — the recipe where it
  covers the file, `DP` otherwise. Its run boundary stays: read-only queries and the form checks.

### R4 — The architect's project-skeleton text defines acceptance criteria two ways and restates two rules (PE: High, Medium, Low; AR: Warning)

- `architect.md:152` calls acceptance criteria behavioral outcomes; `:167-169` splits them into
  structural and behavioral. Read literally, every criterion SPEC.md lacks is a SPEC.md gap.
- `:167-169` restates `:35`'s SPEC-gap rule at a different strength, and tells a dispatched seat to
  raise it "with the user".
- `architect.py:173-175` restates `references/new-project.md` step 4's "ARCHITECTURE.md is drafted
  from" the skeleton, in different words; the architect does not draft ARCHITECTURE.md (AR).
- The description omits project skeletons; `architect.md:18` points at "the paragraph after next"
  (PE, Low).
- Fix: define both kinds of criterion once at `:152`; cut the restated SPEC-gap clause and the
  ARCHITECTURE-drafting sentence; name project skeletons in the description; replace the relative
  pointer with the paragraph's lead.

### R5 — The prompt-engineer's two top-severity criteria no longer reach project-document review (PE: High)

- `prompt-engineer.md:107-118, 210-230`. P6 gathered the owner-intent and 2-D-structure criteria
  under `### Definitions, commands and skills`. Before, they named project documents; `## Doc
  review` now names neither.
- Fix: one sentence in the *Doc review* lead that those two criteria apply to every document
  reviewed.

### R6 — `DISSENT`'s closing sentence does not name what "only possible variation is form" refers to (PE: Medium)

- `clauses.DISSENT`, nineteen carriers. Read literally it directs `tech-writer` to dispute ordinary
  rewording requests.
- Fix: name the case — an order for a test or check whose only possible failure is a change of
  wording or structure.

### R7 — The test-precondition clause asks for a statement no output field holds (PE: Medium)

- `clauses.TEST_PRECONDITION`: a new test "names what it protects"; the coders' Output Format has
  no field for it.
- Fix: the Output Format's Verification field names, for each added test, what it protects.

### R8 — The two groups' `plain` tables repeat their shared entries (AR: Warning; PC: Warning)

- `tests/test_clause_groups.py:39-72` and `:90-122`: the same shared clauses listed twice. A clause
  added to one table silently stops being required of the other group.
- Fix: one shared tuple; each group adds only its own entries.

### R9 — Two exemption reasons became false and nothing checks them (PC: Warning)

- `tests/test_clause_groups.py:144-147`, `:172-175`: shell-dsl-coder's and python-coder's
  `LOGGING_ABSTRACTION_NOTE` exemptions say there is no wrapper; since P8c both carry
  `logging_lead`. Neither reason is in the quote form `check_exemption_quotes` checks.
- Fix: restate each as a fact that holds, in the checked quote form, after R1 settles what the two
  seats carry.

### R10 — A `clauses.py` comment is false under two harnesses and cites commits (AR: Note; PC: Warning)

- `devpro/clauses.py:404-406`: says `PE_SHARED_GRAPH_BULLET` opens `PE_LEAD`'s list; under opencode
  and mage the read-before-edit bullet does. It cites commits for provenance, which the agents
  file's comment rule forbids.
- Fix: state that it follows the read-before-edit bullet where a harness supplies one; drop the
  provenance.

### R11 — Tests that duplicate coverage or hand-copy their oracle (PC: Warning, Notes)

- `tests/render/conftest.py:233-239` `_clause_with_a_baited_harness_value` and its case: the same
  claim as the `harness-text` case beside it. Delete; the survivor is
  `test_a_filled_value_carrying_a_hole_reaches_the_body_literally[harness-text]`.
- `tests/render/test_prose.py:150`: repeats `test_no_prompt_delivers_a_span_twice[_double_paragraphs]`
  exactly; its docstring hand-copies a count. Delete.
- `tests/render/test_prose.py:178-186`: hand-copies a three-level chain from the real clauses
  module. Use a one-step chain the fixture defines.
- `tests/render/test_prose.py:55-56`: claude's agents-directory paths as literals. Derive from
  claude's layout fields, or drop the two lines.
- The finding-text width 120 is written three times (`conftest.py:547`, `:710`,
  `test_prose.py:269`). One named constant.

### R12 — Smaller text and structure notes (PE: Low; AR: Notes; PC: Notes)

- The checksum rule stated four times in each coder, at two strengths (PE).
- The scratch-space paragraph restates the agents file's scratch invariant (PE).
- The Searched output field's status in review mode is unstated (PE).
- The coders and platform experts order two Parallel Execution bullets differently with no stated
  reason (AR).
- Under opencode and mage the Parallel Execution list renders loose: a blank line between its first
  two bullets (PC).
- `clauses.py:154`: a plain-alias `CODE_PRINCIPLES_PLATFORM` would blind the double-delivery check
  for the seven platform experts; the comment should say so (PC).

## Not for burndown

- **`_CORPUS_JOIN_SITES` as a form pin (PC).** It fails on every join edit, right or wrong; five
  commits in this plan edited it. CONVENTIONS.md *Clause paragraphs* requires it, so its removal is
  a CONVENTIONS change for the owner.
- **mage's edit tool (PC, unverified).** Whether mage's edit tool refuses an unread file. The owner
  settled that claude is the only harness known to enforce read-before-edit.
- **The design's layout list omits generalist-coder's lack of Core Expertise (AR).** The design
  leaves with the plan.
