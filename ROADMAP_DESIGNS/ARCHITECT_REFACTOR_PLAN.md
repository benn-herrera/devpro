# Plan: the architect works in the development skill's forms

Design: [ARCHITECT_REFACTOR_DESIGN.md](ARCHITECT_REFACTOR_DESIGN.md), one entry under
`## Code delta`, [Subsystem Map](ARCHITECT_REFACTOR_DESIGN.md#subsystem-map). Each package cites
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
- **Serial, P1 → P2 → P3 → P4.** P1 and P2 both edit `tests/render/conftest.py` and share the
  `render` test surface. P2 also depends on P1 (see its precondition).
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
- **The parked recommendation leaves with P2.** `ROADMAP_DESIGNS/ARCHITECT_REFACTOR.md` is the
  recommendation this design replaces. P2's commit deletes it, because P2 is the commit that
  completes the work it recommended. No `ROADMAP.md` ticket points at it
  (`git grep -n ARCHITECT_REFACTOR -- ROADMAP.md` → no output, exit 1), so no package edits
  `ROADMAP.md` or runs `just dev-check-roadmap`.

## Status

| Package | Title | State | Rating | Lifetime |
|---|---|---|---|---|
| P1 | The skill and prompt-engineer texts | dispatchable | mechanical | shipped |
| P2 | The architect definition | dispatchable | mechanical | shipped |
| P3 | Post-plan review | dispatchable | expert | persistent |
| P4 | Post-plan burndown: drafting | dispatchable | expert | persistent |

## P1 — The skill and prompt-engineer texts

Agent: `devpro:python-coder`.

Implements [`devpro/definitions/skills/development.py`](ARCHITECT_REFACTOR_DESIGN.md#devprodefinitionsskillsdevelopmentpy)
and [`devpro/definitions/agents/prompt_engineer.py`](ARCHITECT_REFACTOR_DESIGN.md#devprodefinitionsagentsprompt_engineerpy).

**Scope.**

- `devpro/definitions/skills/development.py`: the skill body's *Plans* and *Dispatchability*
  sections, and the `references/new-project.md` file body's step 4.
- `devpro/definitions/agents/prompt_engineer.py`: *Shared criteria*, *Consistency*.
- `tests/render/conftest.py`: one key added to `_CORPUS_JOIN_SITES`.

**Facts.**

- Insertion point for the *Plans* bullet:
  `grep -n 'One {ACTIVE_PLAN_TERM}: kickoff' devpro/definitions/skills/development.py` → `189`. The
  new bullet goes directly after that bullet, which ends at its *Purpose:* line (192). It is a
  top-level bullet, so its continuation lines take the 2-space indent.
- Removed *Dispatchability* bullet:
  `grep -n 'before/after measurement done-line' devpro/definitions/skills/development.py` → `321`.
  The bullet and its *Purpose:* line span 321–323. Nothing replaces it.
- Step 4 sentences: `git grep -n -i 'initial design' -- devpro/definitions/skills/development.py` →
  `558`, `559`, `560`. The replaced run starts at "Where the" at the end of line 557 and ends at
  "not ARCHITECTURE.md content." on line 561
  (`grep -n 'not ARCHITECTURE.md content' devpro/definitions/skills/development.py` → `561`). The
  site is numbered item 4, whose continuation indent is 3 spaces. The text after the run on line 561,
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
  `devpro/definitions/skills/development.py:321` only. After P1 it returns nothing.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_the_join_sites_are_the_ones_the_corpus_holds` (`tests/render/test_structural_rules.py`)
  holds `_CORPUS_JOIN_SITES`. The one added key is in scope.
- `test_development_bodies_spell_each_term_through_its_constant`
  (`tests/render/test_structural_rules.py`) reads every `body=` literal in `development.py`, the
  file bodies included. The new texts write out no `*_TERM` value
  (`grep -n '^[A-Z_]*_TERM = ' devpro/definitions/skills/development.py` lists them). Not in scope.
- `test_no_rendered_definition_exceeds_the_line_cap` (`tests/render/test_prose.py`) caps a rendered
  body at 500 lines (`RENDERED_DEFINITION_LINE_CAP`, `tests/render/conftest.py:426`). The skill body
  spans source lines 46–539
  (`grep -n -e 'body=f"""## Route' -e 'has been verified."""' devpro/definitions/skills/development.py`
  → `46`, `539`), which is 494 lines. This package adds 5 lines and removes 3. Not in scope.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P2 — The architect definition

Agent: `devpro:python-coder`.

Implements [`devpro/definitions/agents/architect.py`](ARCHITECT_REFACTOR_DESIGN.md#devprodefinitionsagentsarchitectpy),
and with it the entry's remaining outcomes ([Subsystem Map](ARCHITECT_REFACTOR_DESIGN.md#subsystem-map)).

**Precondition.** P1's `Status` row reads `landed`, and
`grep -n 'skills/development.py: clauses.PROVE_REPLACEMENT_RULE' tests/render/conftest.py` prints
one line. Landing P1 required its passing done-line, and that run showed the skill carrying the rule
this package removes from the architect.

**Scope.**

- `devpro/definitions/agents/architect.py`: `description=`, the body's opening paragraphs, the new
  `## Seats` section, *Pre-output Reasoning*, *Initial Design Mode* (becoming *Project Skeleton
  Mode*), and *Review Dimensions*' *Testability* item.
- `tests/render/conftest.py`: one key removed from `_CORPUS_JOIN_SITES`.
- `ROADMAP_DESIGNS/ARCHITECT_REFACTOR.md`: deleted.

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
- Deleting `ROADMAP_DESIGNS/ARCHITECT_REFACTOR.md`:
  `git grep -n 'ARCHITECT_REFACTOR' -- ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'` → no
  output, exit 1. No other tracked file cites it. Delete it with `git rm`.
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

## P3 — Post-plan review

**Precondition.** This plan is at the root:
`head -1 ACTIVE_PLAN.md` → `# Plan: the architect works in the development skill's forms`. No other
plan's review document is there: `git ls-files ACTIVE_PLAN_REVIEW.md` → no output, and
`command ls ACTIVE_PLAN_REVIEW.md` → no such file.

The post-plan reviewers are given the project documents and the design. They are not given this
plan. They review the changes P1 and P2 landed, and those changes' tests, against the project's
standards and fitness for purpose. The seat is `devpro:prompt-engineer`. Each reviewer writes
their own review in the scratch directory. The session synthesizes the reviews into
`ACTIVE_PLAN_REVIEW.md`. This row is `landed` in the commit that adds that document.

**Done-line.** `just dev-check-links`.

## Post-plan burndown

### P4 — Post-plan burndown: drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
