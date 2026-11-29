# Plan: the architect works in the development skill's forms

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), one entry under
`## Code delta`, [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map). Each package cites
the parts of that entry it implements. It does not restate them.

## Kickoff decisions

- **The packages run from the returned plan.** No package runs while this plan is set aside. Set-aside
  work returns under its `ACTIVE_` names only once no `ACTIVE_*` file or diced tree is at the
  repository root (the `development` skill's *Plans*). That holds when `git ls-files 'ACTIVE_*'`
  prints nothing and no `ACTIVE_*` entry is on disk at the root. This plan then becomes
  `ACTIVE_PLAN.md`, and its design becomes `ACTIVE_DESIGN.md`. The same move rewrites every
  citation of `ARCHITECT_REFACTOR_DESIGN.md` in this plan, each link and its `#anchor` included, to
  `ACTIVE_DESIGN.md`. The anchors themselves stay the same.
- **Fenced text is spliced, not reworded.** Text in the design entry's fenced blocks goes into the
  module with its words, order, f-string placeholders and line breaks kept. Its first line
  continues the line where the replaced run starts. Each later line takes the surrounding list
  item's continuation indent, and none takes any indent where the site is not a list item. Text
  that followed the replaced run on its last line starts the next line, at the same indent. The
  `description=` value is the one exception, as P2 states.
- **Source, not install output.** Every edit goes to `devpro/definitions/` and `tests/`. The tree
  under `.claude/skills/devpro/` is untracked install output rendered from those modules
  (`git ls-files .claude` → no output). No package edits it, and no package's done-line installs
  it.
- **Tracked before dispatch.** The design and this plan are committed before P1 is dispatched.
  Set-aside work cites only tracked paths, as `ROADMAP_DESIGNS/README.md` states, and every brief
  cites the design.
- **Reference searches exclude this plan and its design.** Every `git grep` below carries
  `':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`, which covers both files under both of
  their names. Each stated answer is what that search returned.
- **Serial, P1 → P2 → P2a → P3 → P4.** P1 and P2 both edit `tests/render/conftest.py` and share
  the `render` test surface. P2 also depends on P1 (see its precondition). P2a edits the skill body
  P1 leaves.
- **The line cap is P2a's.** `just test render` fails one test after P1:
  `skills/development/SKILL.md renders at 511 lines after the banner; the cap is 500`
  (`test_no_rendered_definition_exceeds_the_line_cap`). P1 and P2 leave that failure, and P2a
  resolves it. Every other `render` test passes at P1's and P2's ends.
- **The skill takes the replacement rule before the architect gives it up.** P1 adds the
  `clauses.PROVE_REPLACEMENT_RULE` bullet to the development skill. P2 removes the architect's
  paragraph, and its precondition observes that P1 landed.
- **Done-lines.** `just test render`, then `just test dupe_sweep`, then `just lint`, each run once at
  the package's end. `render` and `dupe_sweep` are the surfaces the justfile's `TEST_SURFACE_MAP`
  maps to `devpro/definitions/` (`devpro/definitions/ render dupe_sweep`) and to `tests/render/`
  (`tests/render/ render`). `just lint` checks the Python formatting of the modules each package
  edits. The surfaces are named directly, not through `just test-changed`: that target selects from
  whatever is uncommitted in the shared tree, so another session's edits would change its selection.
  No package takes a run before its work, and no package adds a testing step beyond its done-line.

## Status

| Package | Title | State | Rating | Lifetime |
|---|---|---|---|---|
| P1 | The skill and prompt-engineer texts | landed | mechanical | shipped |
| P2 | The architect definition | in progress: dispatch acad88024e01ab1d5 on the step-down model | mechanical | shipped |
| P2a | Concision pass over the development skill body | drafted | expert | shipped |
| P3 | Post-plan review | dispatchable | expert | persistent |
| P4 | Post-plan burndown: drafting | dispatchable | expert | persistent |

## P1 — The skill and prompt-engineer texts

Agent: `devpro:python-coder`.

Implements [`devpro/definitions/skills/development.py`](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy)
and [`devpro/definitions/agents/prompt_engineer.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsprompt_engineerpy).

**Precondition.** The facts below were taken at `481b327b`, and `development.py` has changed
since: `git diff --stat 481b327b -- devpro/definitions/skills/development.py` prints a line. Before
dispatch, the dispatching session re-runs each fact's command against the tree, and restates in
this plan every answer that differs.

**Scope.**

- `devpro/definitions/skills/development.py`: the skill body's *Plans* and *Dispatchability*
  sections, and the `references/new-project.md` file body's step 4.
- `devpro/definitions/agents/prompt_engineer.py`: *Shared criteria*, *Consistency*.
- `tests/render/conftest.py`: one key added to `_CORPUS_JOIN_SITES`.

**Facts.**

- Insertion point for the *Plans* bullet:
  `grep -n 'One {ACTIVE_PLAN_TERM}: kickoff' devpro/definitions/skills/development.py` → `190`. The
  new bullet goes directly after that bullet, which ends at its *Purpose:* line (193). It is a
  top-level bullet, so its continuation lines take the 2-space indent.
- Removed *Dispatchability* bullet:
  `grep -n 'before/after measurement done-line' devpro/definitions/skills/development.py` → `322`.
  The bullet and its *Purpose:* line span 322–324. Nothing replaces it.
- Step 4 sentences: `git grep -n -i 'initial design' -- devpro/definitions/skills/development.py` →
  `573`, `574`, `575`. The replaced run starts at "Where the" at the end of line 572 and ends at
  "not ARCHITECTURE.md content." on line 576
  (`grep -n 'not ARCHITECTURE.md content' devpro/definitions/skills/development.py` → `576`). The
  site is numbered item 4, whose continuation indent is 3 spaces. The text after the run on line 576,
  `` `{clauses.ref(name="prompt-engineer")}` reviews ``, starts the next line.
- Consistency sentence:
  `grep -n 'its skeleton or acceptance criteria contradict' devpro/definitions/agents/prompt_engineer.py`
  → `190`. The sentence opens "In a design," at the end of line 189, inside a bullet whose
  continuation indent is 2 spaces. The text after it on line 190, "In a plan, two steps whose",
  starts the next line.
- Join site, reference searches:
  `git grep -l '_CORPUS_JOIN_SITES' -- ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'` →
  `tests/render/conftest.py`, `tests/render/test_structural_rules.py`.
  `git grep -l 'PROVE_REPLACEMENT_RULE' -- ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'` →
  `devpro/clauses.py`, `devpro/definitions/agents/architect.py`, `tests/render/conftest.py`. The
  added key is `"devpro/definitions/skills/development.py: clauses.PROVE_REPLACEMENT_RULE"`. The test
  compares sorted lists, so placement is free. Path order puts the key before
  `"devpro/definitions/skills/kbase.py: clauses.kb_orientation_docs"`
  (`grep -n 'skills/kbase.py: clauses.kb_orientation_docs' tests/render/conftest.py` → `404`). The
  design settles this site as a join, because the bullet's own sentence continues the clause.
- Design-stated outcome this package completes:
  `git grep -n -i 'base commit' -- devpro ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'` →
  `devpro/definitions/skills/development.py:322` only. After P1 it returns nothing.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_the_join_sites_are_the_ones_the_corpus_holds` (`tests/render/test_structural_rules.py`)
  holds `_CORPUS_JOIN_SITES`. The one added key is in scope.
- `test_development_bodies_spell_each_term_through_its_constant`
  (`tests/render/test_structural_rules.py`) reads every `body=` literal in `development.py`, the
  file bodies included. The new texts write out no `*_TERM` value
  (`grep -n '^[A-Z_]*_TERM = ' devpro/definitions/skills/development.py` lists them). Not in scope.
- `test_no_rendered_definition_exceeds_the_line_cap` (`tests/render/test_prose.py`) caps a rendered
  body at 500 lines (`RENDERED_DEFINITION_LINE_CAP`, `tests/render/conftest.py:426`). The skill body
  spans source lines 46–554
  (`grep -n -e 'body=f"""## Route' -e 'has been verified."""' devpro/definitions/skills/development.py`
  → `46`, `554`), which is 509 lines. This package adds 5 lines and removes 3. Not in scope.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P2 — The architect definition

Agent: `devpro:python-coder`.

Implements [`devpro/definitions/agents/architect.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsarchitectpy),
and with it the entry's remaining outcomes ([Subsystem Map](ACTIVE_DESIGN.md#subsystem-map)).

**Precondition.** P1's `Status` row reads `landed`, and
`grep -n 'skills/development.py: clauses.PROVE_REPLACEMENT_RULE' tests/render/conftest.py` prints
one line. Landing P1 required its passing done-line, and that run showed the skill carrying the rule
this package removes from the architect.

**Scope.**

- `devpro/definitions/agents/architect.py`: `description=`, the body's opening paragraphs, the new
  `## Seats` section, *Pre-output Reasoning*, *Initial Design Mode* (becoming *Project Skeleton
  Mode*), and *Review Dimensions*' *Testability* item.
- `tests/render/conftest.py`: one key removed from `_CORPUS_JOIN_SITES`.

**Facts.** All are `grep -n` over `devpro/definitions/agents/architect.py` unless a command says
otherwise.

- `description=(` → `11`. The value spans 12–15. This is the exception to the kickoff's splice
  rule: join the design's fenced lines with single spaces into one line of text.
  `test_every_description_is_one_line_with_balanced_code_spans` (`tests/render/test_prose.py`)
  requires a description to be one line.
- `^\*\*You write your own artifacts` → `24`. The paragraph spans 24–29. `^The dispatching brief
  names` → `31`. The design's three paragraphs replace 24–29, and line 31's paragraph stays after
  them.
- `clauses.verification_evidence(` → `34`. The call spans 34–37. `## Seats` goes after it, before
  `## Pre-output Reasoning` (`39`).
- The lead paragraph and three steps of *Pre-output Reasoning* are the lines between
  `## Pre-output Reasoning` (`39`) and `## Initial Design Mode` (`54`): 41–52.
  `clauses.incumbent_search` → `121`. `clauses.dependency_vetting` → `128`. Both paragraphs move,
  in that order, to follow step 3 and stand before `## Project Skeleton Mode`, with the arguments
  the design gives.
- `## Initial Design Mode` → `54`. `When asked to produce` → `56`. `include these in every initial
  design` → `62`. `Output format for` → `130`. `These become the exit condition` → `134`. That
  sentence spans 134–135, inside numbered item 3, whose continuation indent is 3 spaces.
  `^Keep the whole output` → `147` stays. `^This output is the handoff` → `149`.
- `- **Contract documents**` → `66`. The bullet spans 66–80 and leaves *Standing invariants*. Its
  replacement is the third opening paragraph.
- `clauses.PROVE_REPLACEMENT_RULE` → `123`. The paragraph spans 123–126 and leaves the definition.
- `Cross-reference against acceptance` → `182`. The sentence starts mid-line 182 and ends at line
  183's end, inside a nested bullet whose continuation indent is 5 spaces.
- Join site, reference search:
  `git grep -l 'PROVE_REPLACEMENT_RULE' -- ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`,
  taken before P1 → `devpro/clauses.py`, `devpro/definitions/agents/architect.py`,
  `tests/render/conftest.py`. After P1 it also lists `devpro/definitions/skills/development.py`. The
  removed key is `"devpro/definitions/agents/architect.py: clauses.PROVE_REPLACEMENT_RULE"`
  (`grep -n 'architect.py: clauses.PROVE_REPLACEMENT_RULE' tests/render/conftest.py` → `355`). The
  `clauses.optional_ref` and `clauses.ref` placeholders in the new text count as the module's own
  text (`devtools/clause_join_sites.py`, the `PLACEHOLDER.fullmatch(piece)` test). No new site is
  listed.
- Design-stated outcomes this package completes:
  `git grep -n -c -i 'initial design' -- devpro ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`
  → `devpro/definitions/agents/architect.py:7`, `devpro/definitions/skills/development.py:3`,
  taken before P1. P1 removes the `development.py` hits. After P2 the command returns nothing.
  `architect.py` and `references/new-project.md` both spell the new name as **project skeleton**.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_the_join_sites_are_the_ones_the_corpus_holds`: the one removed key is in scope.
- `test_every_description_is_one_line_with_balanced_code_spans`: not in scope. See the description
  fact above.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P2a — Concision pass over the development skill body

Agent: `devpro:prompt-engineer`.

Implements the *The skill body, whole* bullet of
[`devpro/definitions/skills/development.py`](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy).

**Precondition.** P2's `Status` row reads `landed`.

**Scope.** `devpro/definitions/skills/development.py`: the skill definition's `body=` literal only,
`grep -n -e 'body=f"""## Route' -e 'has been verified."""' devpro/definitions/skills/development.py`
→ `46`, `556`, taken after P1. The `references/*.md` file bodies in the same module are not in
scope.

**Facts.**

- The cap: `RENDERED_DEFINITION_LINE_CAP = 500` (`tests/render/conftest.py:426`), counted over the
  rendered body after the banner (`tests/render/test_prose.py:62`).
- After P1 the rendered skill body is 511 lines: `just test render` reports
  `skills/development/SKILL.md renders at 511 lines after the banner; the cap is 500`. The pass
  removes at least 11 rendered lines.

**How.** Tighten wording: cut restatement, redundant qualifiers and words that carry nothing,
everywhere in the body, not by removing a rule. Every rule keeps its obligation, its conditions and
its *Purpose:* line's claim. Every `*_TERM` value stays spelled through its constant, and every
`{clauses.…}` placeholder stays. Rewrapping to the 100-column width is in scope. The report lists
each rule whose wording changed, by its section and its opening words.

**Tests pinning what changes.**

- `test_no_rendered_definition_exceeds_the_line_cap`: the package makes it pass, unedited.
- `test_development_bodies_spell_each_term_through_its_constant` and
  `test_the_join_sites_are_the_ones_the_corpus_holds` (`tests/render/test_structural_rules.py`)
  hold the term spellings and the clause join sites. Not in scope.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`, all passing.

## P3 — Post-plan review

**Precondition.** This plan is at the root:
`head -1 ACTIVE_PLAN.md` → `# Plan: the architect works in the development skill's forms`. No other
plan's review document is there: `git ls-files ACTIVE_PLAN_REVIEW.md` → no output, and
`command ls ACTIVE_PLAN_REVIEW.md` → no such file.

The post-plan reviewers are given the project documents and the design. They are not given this
plan. They review the changes P1, P2 and P2a landed, and those changes' tests, against the project's
standards and fitness for purpose. The seat is `devpro:prompt-engineer`. Each reviewer writes
their own review in the scratch directory. The session synthesizes the reviews into
`ACTIVE_PLAN_REVIEW.md`. This row is `landed` in the commit that adds that document.

**Done-line.** `just dev-check-links`.

## Post-plan burndown

### P4 — Post-plan burndown: drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
