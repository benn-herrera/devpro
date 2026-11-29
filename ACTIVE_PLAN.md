# Plan: the architect works in the development skill's forms

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its `## Code delta` entry
[Subsystem Map](ACTIVE_DESIGN.md#subsystem-map-1) carries P1's and P2's changes and the AR3 and AR4
entries P5 and P7 entered; its `## ARCHITECTURE delta` and the Harnesses and families Code delta
entry carry the rest of AR4. Each package cites the parts of the design it implements. It does not
restate them.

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
- **Source, not install output.** Every source edit goes to `devpro/definitions/`,
  `devpro/clauses.py` and `tests/`. P8a's also go to `devpro/harness.py`, `devpro/vocabulary.py`
  and `devpro/harnesses/`. P8a and P8b also apply `## ARCHITECTURE delta` pairs to
  `PROJECT_DOCS/ARCHITECTURE/` leaves. The tree under `.claude/skills/devpro/` is untracked install
  output rendered from those modules (`git ls-files .claude` → no output). No package edits it, and
  no package's done-line installs it. Each review dispatch (P5, P7) runs `just agents` itself,
  directly before it goes out (its *Precondition*), so its reviewer reads text rendered from the
  committed source. That is a render, not a test run.
- **Tracked before dispatch.** The design and this plan are committed before P1 is dispatched,
  and again before each later package is dispatched, a precondition's corrections to this plan
  included:
  `git diff --quiet HEAD -- ACTIVE_DESIGN.md ACTIVE_PLAN.md` exits 0. Set-aside work cites only
  tracked paths, as `ROADMAP_DESIGNS/README.md` states, and every brief cites the design.
- **Reference searches exclude this plan and its design.** Every `git grep` below carries
  `':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`, which covers both files under both of
  their names. Each stated answer is what that search returned.
- **Strictly serial: P1 → P2 → P5 → P7 → P6 → P8a → P8b → P8c → P8d → P8e → P3 → P4.** No
  package is dispatched until the one before it has landed. P1 and P2 both edit
  `tests/render/conftest.py` and share the `render` test surface. P2 also depends on P1 (see its
  precondition). P5 lands before P7 is dispatched. P6 and P8a–P8e each edit `devpro/clauses.py`.
  The prompt-engineer, the tech-writer and the two groups of definitions share that module:
  `git grep -l 'pe_declare_bullet' -- devpro` lists `devpro/clauses.py`,
  `devpro/definitions/agents/prompt_engineer.py` and `devpro/definitions/agents/tech_writer.py`
  beside all sixteen coder and platform-expert modules. They also edit definition modules on the
  same `render` surface, and each one's locators are taken over the tree the one before it leaves.
- **Locators are re-run at each dispatch.** Each package shifts the lines of the next. Before each
  of P6 and P8a–P8e goes out, the dispatching session re-runs the `git grep -n -F` locators of the
  blocks that package applies. Where an answer this plan states has moved (such as `→ 190` or
  `→ 204`), the session restates it in the package. The design's locator answers and line ranges
  go into the brief, computed at dispatch, and are never written into this plan.
- **A block is applied as the design gives it.** A design `####` names its blocks by each bullet's
  bold lead. A package names the bullets it applies and, where a bullet holds more than one pair,
  which pair. A "The module reads:" block is replaced whole by the "It becomes:" block after it.
  The replacement is byte for byte once the fence's own list indent is removed, with f-string
  placeholders and line breaks kept. Where the site is a list item, *Fenced text is spliced*'s
  indent rule governs. A new block goes where the design places it. Where the design says "P8", it
  means P8a–P8e.
- **Join sites move with the text.** After its edits, a package that edits a definition module runs
  `just clause-join-sites` with that module's path, once per module it edited. That runner target
  takes paths (`just --list`: "list clauses.* join sites"; CONVENTIONS.md, *Clause paragraphs*).
  It prints each site as `<path>:<line>: clauses.X + clauses.Y`. A key is a printed line with its
  `:<line>` dropped: `"<path>: clauses.X + clauses.Y"`. The `_CORPUS_JOIN_SITES` keys for those
  modules become the keys of the lines it prints. A listed site that the design's fenced text
  produces is deliberate, as the Subsystem Map Code delta entry's paragraph on the two test tables
  states. A listed site that the design's fenced text does not itself produce is reported as a
  finding.
- **One commit per package.** Each of P6 and P8a–P8e closes in one commit carrying the paths its
  Scope names, with its `Status` row set to `landed`. The dispatching session makes that commit
  after it audits the work. The coder makes no commit. P8c's edits leave no state short of the
  whole package that passes its tests, so P8c takes no partial commit.
- **Intermediate renders the design does not describe.** P8a and P8c each land text in a state
  the design does not state, because it states only the end state. No test fails on either state,
  and P8d resolves both.
  - From P8a on, under claude, `generalist_coder.py`'s *Read for the patterns* paragraph cites a
    read-before-edit bullet that claude no longer renders. P8d removes the paragraph.
  - From P8c on, each coder's `{clauses.TESTING_LEAD}` line writes `## Testing` where its
    `**Testing**:` paragraph stood. The build and dependency paragraphs that follow it then render
    under that heading. `python_coder.py`'s PEP 8 sentence and `shell_dsl_coder.py`'s conventions
    sentence follow the stack's new last paragraph. P8d moves them.
- **The line cap is left to `ROADMAP.md`.** `just test render` fails one test after P1:
  `skills/development/SKILL.md renders at 511 lines after the banner; the cap is 500`
  (`test_no_rendered_definition_exceeds_the_line_cap`). P1, P2, P6 and P8a–P8e leave that failure.
  `just test devpro`, which P8a runs, covers `tests/` and reports the same one failure. The
  `ROADMAP.md` ticket *(STICKY) Periodic load-bearing-ness pruning pass* resolves it. Every other
  `render` test passes at each of those packages' ends.
- **The design's open `## Drafts` is P7's to close.** `just dev-check-design` reports one problem
  while the design has a `## Drafts` section, whatever tickets it holds. The problem line is:

  ```
  ACTIVE_DESIGN.md:<line>: section is not a delta: found ` ## Drafts `; accepted: no level-2 heading but `## SPEC delta`, `## ARCHITECTURE delta`, `## Code delta`: make this a heading of another level, or plain text
  ```

  The summary line is `design checked: ACTIVE_DESIGN.md, entries: <N>, problems: 1`, and the exit
  status is 1. P5 leaves this breakage, because the AR2 and AR4 tickets are still open when it
  lands. P7 resolves it: it removes those tickets and the heading, and after it the run prints only
  `design checked: ACTIVE_DESIGN.md, entries: <N>, problems: 0` and exits 0. `<N>` counts the
  design's `###` entries. An entry that extends the existing `### [Subsystem Map]` entry does not
  raise it, so no done-line rests on `<N>`.
- **A review reports rendered lines; the entries carry the source.** P5 and P7 cite the rendered
  definitions by file and line. The entries that the user's decisions become name the source
  module or shared clause. `devpro:architect` enters them from the user's decisions, under its
  *Active design* seat, and checks them with `DP check-design` as its definition says. The
  `development` skill's *Design* gives an entry added to an accepted design that `check-design`
  run, "checked again with `check-design` the same way", and no review of its own. The review goes
  to the package the entry adds: "A package that entry adds to the plan is a later change under
  *Plans*, reviewed in its changed text only". P6 and P8a–P8e are those packages, drafted by
  `devpro:architect` from the entries. Their text gets one `devpro:prompt-engineer` review and one
  revision, and the session sets their rows by their state. Being found in the
  work, they do not breach the approved plan's running to completion (*Design*).
- **The session runs the review packages' done-lines.** `devpro:architect` runs no runner target
  (the rendered `architect.md`: "You run no runner target, build or test."). P5's and P7's
  done-lines run in the dispatching session after the architect's entries come back.
- **The skill takes the replacement rule before the architect gives it up.** P1 adds the
  `clauses.PROVE_REPLACEMENT_RULE` bullet to the development skill. P2 removes the architect's
  paragraph, and its precondition observes that P1 landed.
- **Done-lines.** A package that edits `devpro/definitions/` or `devpro/clauses.py` runs
  `just test render`, then `just test dupe_sweep`, then `just lint`, then the further targets its
  own done-line names, each once at the package's end. P5 and P7 edit no source and state their
  own. The surfaces are those the justfile's `TEST_SURFACE_MAP` maps to the paths a package edits:
  `devpro/definitions/ render dupe_sweep`, `devpro/clauses.py render dupe_sweep`,
  `tests/render/ render`, `tests/test_clause_groups.py render`, `devpro/ devpro wheel` (which
  covers `devpro/harness.py`, `devpro/vocabulary.py` and `devpro/harnesses/`) and
  `PROJECT_DOCS/ docs`. A package that applies an `## ARCHITECTURE delta` pair also runs
  `just dev-check-design-deltas-applied` ("run check that ACTIVE_DESIGN deltas have been applied to
  project docs", `just --list`). `just lint` checks the Python formatting of the modules each
  package edits. The surfaces are named directly, not through `just test-changed`: that target selects from
  whatever is uncommitted in the shared tree, so another session's edits would change its selection.
  No package takes a run before its work, and no package adds a testing step beyond its done-line.

## Status

| Package | Title | State | Rating | Lifetime |
|---|---|---|---|---|
| P1 | The skill and prompt-engineer texts | landed | mechanical | shipped |
| P2 | The architect definition | landed | mechanical | shipped |
| P5 | AR1: prompt-engineer review | landed | expert | persistent |
| P7 | AR2: coder and platform-expert review | landed | expert | persistent |
| P6 | AR3: prompt-engineer refactor | landed | mechanical | shipped |
| P8a | AR4: harness texts | landed | mechanical | shipped |
| P8b | AR4: shared wording in place | landed | mechanical | shipped |
| P8c | AR4: shared blocks restructured | in progress: dispatch aeef647bced38ea80 on the step-down model | mechanical | shipped |
| P8d | AR4: the coders' section order | dispatchable | mechanical | shipped |
| P8e | AR4: the platform experts' section order | dispatchable | mechanical | shipped |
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
and with it the entry's remaining outcomes ([Subsystem Map](ACTIVE_DESIGN.md#subsystem-map-1)).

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

## P5 — AR1: prompt-engineer review

Agent: `devpro:prompt-engineer`.

Carries out the design's `## Drafts` ticket *AR1 Prompt engineer agent structure and rules
review*. The user's decisions on its findings replace the ticket *AR3 Prompt engineer agent
structure refactor*. Both are cited by heading text, not by link: both headings leave the design
when this package lands.

**Precondition.** Directly before this package goes out, the dispatching session:

- confirms the source is committed: `git status --porcelain -- devpro` prints nothing;
- runs `just agents` ("install this checkout's devpro here, from the built wheel", `just --list`;
  ARCHITECTURE.md's *Installing this repository*). This is a render, not a test run, and it makes
  the rendered tree match the source;
- confirms that the run changed no tracked file: `git status --porcelain` lists what it listed
  before the run;
- states `git rev-parse --short HEAD` in the brief. The findings cite lines at that commit.

**Scope.** The reviewer reads the rendered definition `.claude/skills/devpro/agents/prompt-engineer.md`.
It may read other rendered files under `.claude/skills/devpro/` that the definition cites, and it
may search `.claude/skills/devpro/agents/*.md` for a passage it reports. It never reads
`devpro/definitions/` or `devpro/clauses.py`. It writes its findings to
`.devpro-temp/p5-ar1-findings.md` and modifies nothing else.

**What the review states.** Each finding is actionable: it names the change it asks for. The
review applies the ticket's four criteria to `prompt-engineer.md`:

- effectiveness: whether each section produces the behavior it is there for;
- contradictions: two passages that cannot both be followed, with both quoted;
- utility: text that earns no behavior, such as a restatement or a rule no dispatch reaches;
- constriction ("smothering"): text whose volume or tightness crowds out judgment the seat needs.

Each finding cites the rendered file and line (`prompt-engineer.md:<line>`). A finding on a passage
that other rendered definitions also carry lists those files. A finding names no source module or
shared clause. Translating a finding into `devpro/definitions/` or `devpro/clauses.py` belongs to
the AR3 entries and to P6, which implements them.

**Landing.** P5 lands when all of these hold:

- the session has relayed the findings to the user;
- `devpro:architect`, under its *Active design* seat, has entered the user's decisions in the
  design as entries in place of the AR3 ticket, and the AR1 and AR3 tickets have left
  `## Drafts`;
- the architect's `DP check-design ACTIVE_DESIGN.md` reports only the kickoff's open `## Drafts`
  problem. This is the check the `development` skill's *Design* gives an entry added to an accepted
  design. The entries get no review of their own (kickoff, *A review reports rendered lines*).

The entries take the form that the `development` skill's `references/design.md` gives. A decision
that keeps every ARCHITECTURE.md statement true is a `## Code delta` entry, and one that changes
what an ARCHITECTURE.md leaf says is a `## ARCHITECTURE delta` entry. A `## Code delta` entry held
to the Subsystem Map leaf goes under the existing `### [Subsystem Map]` entry, with no second
`###` for that leaf. A decision on a module that the entry already has a `####` for extends that
`####`. A decision on any other module, `devpro/clauses.py` included, adds a `####` for it. Where the
change makes the entry's opening paragraph false ("A refactor of the text three definition modules
carry"), the architect rewrites that sentence.

Where the user decides that no finding needs a change, no entry is entered, the AR1 and AR3 tickets
still leave `## Drafts`, and P6 leaves the plan in the same commit. The commit that carries the
design change closes P5.

**Done-line.** The dispatching session runs `just dev-check-design`, then `just dev-check-links`,
each once, after the architect's entries come back.

- `just dev-check-design` exits 1. Its output is the kickoff's `## Drafts` problem line and
  `design checked: ACTIVE_DESIGN.md, entries: <N>, problems: 1`. The breakage is the AR2 and AR4
  tickets still being open, and P7 resolves it (kickoff, *The design's open `## Drafts`*).
  `grep -n '^### AR' ACTIVE_DESIGN.md` prints exactly two lines:
  `### AR2 Coder agent structure and rules review` and `### AR4 Coder agent structure refactor`.
- `just dev-check-links` exits 0 and prints `links checked: <N>, broken: 0`, then
  `documents checked: <M>, problems: 0`.

## P7 — AR2: coder and platform-expert review

Agent: `devpro:prompt-engineer`.

Carries out the design's `## Drafts` ticket *AR2 Coder agent structure and rules review*. The
user's decisions on its findings replace the ticket *AR4 Coder agent structure refactor*. Both are
cited by heading text, not by link: both headings leave the design when this package lands.

**Precondition.** P5's `Status` row reads `landed`. Then, directly before this package goes out,
the dispatching session takes P5's four precondition steps: it confirms the committed source, runs
`just agents`, confirms that no tracked file changed, and states the commit in the brief. After
`just agents`, it runs the section-layout command below and puts its output in the brief.

**Scope.** The reviewer reads the sixteen rendered coder and platform-expert definitions:

`command ls .claude/skills/devpro/agents/ | grep -e '-coder\.md$' -e '-app-expert\.md$' -e '-driver-expert\.md$'`
→ `android-app-expert.md`, `c-coder.md`, `cpp-coder.md`, `generalist-coder.md`, `go-coder.md`,
`ios-app-expert.md`, `linux-app-expert.md`, `linux-kernel-driver-expert.md`, `lua-coder.md`,
`macos-app-expert.md`, `python-coder.md`, `rust-coder.md`, `shell-dsl-coder.md`,
`typescript-coder.md`, `web-app-expert.md`, `windows-app-expert.md`.

That is the set the ARCHITECTURE.md Subsystem Map lists as language coders, generalist-coder,
shell-dsl-coder and platform experts. The listing's patterns leave out `marketing-comms-expert.md`,
the one other `*-expert.md` file. `grep -l 'Test precondition' .claude/skills/devpro/agents/*.md`
confirms the set: it returns the same sixteen files, because the coder and platform-expert groups
carry that clause and `marketing-comms-expert.md` does not. The reviewer may read other rendered
files under `.claude/skills/devpro/` that these definitions cite. It never reads
`devpro/definitions/` or `devpro/clauses.py`. It writes its findings to
`.devpro-temp/p7-ar2-findings.md` and modifies nothing else.

**Section layouts.** The structure is compared at the level of `##` sections. Each file's `##`
headings, in order, come from this command, run from `.claude/skills/devpro/agents/`:

```
for f in $(command ls | grep -e '-coder\.md$' -e '-app-expert\.md$' -e '-driver-expert\.md$'); do printf '%s: ' "$f"; grep '^## ' "$f" | cut -c4- | paste -sd'|' -; done
```

At `3291dc25` it printed four layouts:

- `c`, `cpp`, `go`, `lua`, `python`, `rust` and `typescript-coder.md`: Core Principles | Core
  Expertise | Critical Gotchas | When Reviewing | Parallel Execution | Output Format
- `android`, `ios`, `linux`, `macos`, `web` and `windows-app-expert.md`, and
  `linux-kernel-driver-expert.md`: Core Expertise | Critical Gotchas | Code Authoring Standards |
  When Reviewing | Parallel Execution | Testing | Code Standards | Output Format
- `shell-dsl-coder.md`: Core Principles | Conventions (house style, all projects) | Core
  Expertise | Review Function | Parallel Execution | Testing | Output Format
- `generalist-coder.md`: Before You Write a Single Line | Code Quality Standards | When Reviewing
  | Parallel Execution | What NOT to Do | Output Format

**What the review states.** Every finding is actionable. The review applies P5's four criteria to
the sixteen definitions: effectiveness, contradictions, utility and constriction ("smothering").
It proposes one common section layout. It classifies each file's departure from that layout as
either a language or platform specific, which stays, or a finding toward the common layout. Within a
section, it compares content across files and states as findings the differences that are not
language or platform specifics. It does not inventory every difference.

**Findings file.** `.devpro-temp/p7-ar2-findings.md` opens with the section-layout output from
the brief and the proposed common layout. Then it lists the findings, grouped by the files they
reach. Each finding cites `<file>.md:<line>`. A finding on text that several files carry cites one
`<file>.md:<line>` and names the files that carry it: `all sixteen`, `the seven platform experts`,
`the seven language coders`, or a list. Translating a finding into source belongs to the AR4
entries and to P8, as P5 states for AR3.

**Landing.** As P5's, with AR2 and AR4 in place of AR1 and AR3, and P8 in place of P6. The
`## Drafts` heading leaves the design with these last tickets. An AR4 entry that changes source
text an AR3 entry also changes states that text as it reads after the AR3 entry, and P8 applies it
over P6's landed text.

**Done-line.** The dispatching session runs `just dev-check-design`, then `just dev-check-links`,
each once, after the architect's entries come back.

- `just dev-check-design` exits 0 and prints only
  `design checked: ACTIVE_DESIGN.md, entries: <N>, problems: 0`.
  `grep -n '^### AR' ACTIVE_DESIGN.md` prints nothing.
- `just dev-check-links` exits 0 and prints `links checked: <N>, broken: 0`, then
  `documents checked: <M>, problems: 0`.

## P6 — AR3: prompt-engineer refactor

Agent: `devpro:python-coder`.

Implements these blocks of the [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map-1) Code delta entry:

- [`devpro/definitions/agents/prompt_engineer.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsprompt_engineerpy):
  every bullet after "The bullets below change the body and description further", from
  *Description* to *Output*. The `####`'s first bullet, *Consistency*, landed in P1
  (`grep -n 'an entry that contradicts another entry' devpro/definitions/agents/prompt_engineer.py`
  → `190`).
- [`devpro/definitions/agents/tech_writer.py`](ACTIVE_DESIGN.md#devprodefinitionsagentstech_writerpy):
  *Description* and *Review mode*.
- [`devpro/clauses.py`](ACTIVE_DESIGN.md#devproclausespy): `MACHINE_GUARANTEES_TELLS`, `DISSENT`
  and `REVIEW_LEAVES_WORK_UNCHANGED`. These are the three bullets before "The bullets below change
  the clauses the sixteen coder and platform-expert modules carry".

**Precondition.** P7's `Status` row reads `landed`. The session re-runs these blocks' locators
(kickoff, *Locators are re-run at each dispatch*).

**Scope.**

- `devpro/clauses.py`: the `MACHINE_GUARANTEES_TELLS` line; `DISSENT_INVARIANT_STOP`, new, directly
  before `DISSENT`; `DISSENT`; `REVIEW_LEAVES_WORK_UNCHANGED`, new, directly after
  `REVIEW_ONE_ENTRY`.
- `devpro/definitions/agents/prompt_engineer.py`: `description=`; the opening paragraph; *Scope*;
  *Before Writing*, whose heading changes; *Emphasis economy*; *Find the standing text before you
  add text*; *Interference analysis*; *Strip first, observe, patch*; *References must resolve*;
  *Owner intent traces to the owner*; *Structure in line-oriented form; one authoritative view*;
  *Put machine guarantees on machines*; *Working Method*; *Dissent*; *Doc review*'s lead; *Off this
  seat's question*; *Shared criteria*'s *Consistency* and *Clarity*; *Plans*' *Executability*;
  `### Definitions, commands and skills`, new; *Output*.
- `devpro/definitions/agents/tech_writer.py`: `description=` and the review-mode paragraph.
- `tests/render/conftest.py`: three keys added to `_CORPUS_JOIN_SITES`.

**Facts.**

- `DISSENT` renders byte for byte as before in its nineteen carriers
  (`git grep -l -F '{clauses.DISSENT}' -- devpro/definitions | wc -l` → `19`). Its closing
  sentence changes in P8b, over this package's text.
- Reference searches:
  `git grep -l -e DISSENT_INVARIANT_STOP -e REVIEW_LEAVES_WORK_UNCHANGED -- . ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`
  → no output. `git grep -l 'MACHINE_GUARANTEES_TELLS' -- . ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`
  → `devpro/clauses.py`.
- The added keys, which the design names:
  `"devpro/definitions/agents/prompt_engineer.py: clauses.DISSENT_INVARIANT_STOP"`,
  `"devpro/definitions/agents/prompt_engineer.py: clauses.REVIEW_LEAVES_WORK_UNCHANGED"` and
  `"devpro/definitions/agents/tech_writer.py: clauses.REVIEW_LEAVES_WORK_UNCHANGED"`. The key
  `"devpro/definitions/agents/prompt_engineer.py: clauses.machine_guarantees"` stays. The
  test compares sorted lists, so placement is free. The kickoff's join-site run over
  `prompt_engineer.py` and `tech_writer.py` confirms the set.
- The `clauses.ref(name="docdicer")` placeholder in *References must resolve* counts as the module's
  own text: `devtools/clause_join_sites.py:96`, the `PLACEHOLDER.fullmatch(piece)` test.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_the_join_sites_are_the_ones_the_corpus_holds` (`tests/render/test_structural_rules.py`):
  the three added keys are in scope.
- No test pins a replaced text:
  `git grep -l -F -e 'Dispatched to review' -e 'modifies nothing' -e 'always/every/never' -- tests devtools`
  → no output.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P8a — AR4: harness texts

Agent: `devpro:python-coder`.

Implements:

- the `## ARCHITECTURE delta` entries [Harnesses and families](ACTIVE_DESIGN.md#harnesses-and-families)
  and [Placeholders](ACTIVE_DESIGN.md#placeholders): their four pairs, applied verbatim (the
  `development` skill's *Design*);
- the [Harnesses and families](ACTIVE_DESIGN.md#harnesses-and-families-1) Code delta entry, all of
  it: [`devpro/harness.py`](ACTIVE_DESIGN.md#devproharnesspy) (*Recipe rule*, *Field*),
  [`devpro/vocabulary.py`](ACTIVE_DESIGN.md#devprovocabularypy),
  [`devpro/harnesses/opencode.py`](ACTIVE_DESIGN.md#devproharnessesopencodepy) and
  [`devpro/harnesses/mage.py`](ACTIVE_DESIGN.md#devproharnessesmagepy);
- [`devpro/clauses.py`](ACTIVE_DESIGN.md#devproclausespy): *Parallel Execution*, both pairs and
  the `READ_BEFORE_EDIT_RULE` placeholder after `COLD_READ_RULE`.

**Precondition.** P6's `Status` row reads `landed`. The session re-runs these blocks' locators. P6
edits none of the harness modules, and its two `devpro/clauses.py` insertions shift the
*Parallel Execution* locators.

**Scope.**

- `devpro/harness.py`: `FOREGROUND_RECIPE_RULE`'s value; `READ_BEFORE_EDIT_BULLET` and its
  docstring, new, after the recipe rule's docstring; the `Harness` field `read_before_edit_rule`,
  new, after `cold_read_rule`.
- `devpro/vocabulary.py`: `OptionalHarnessText.READ_BEFORE_EDIT_RULE`, new, after `COLD_READ_RULE`.
- `devpro/harnesses/opencode.py`, `devpro/harnesses/mage.py`: the import and the field each.
- `devpro/clauses.py`: `READ_BEFORE_EDIT_RULE`, new; `PE_READ_BULLET` and the blank lines after it,
  removed; `PE_SHARED_GRAPH_BULLET` and its comment; `PE_LEAD`.
- `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` and
  `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`: the four pairs.

`devpro/harnesses/claude.py` is not edited. The field's default `""` is claude's "supplies none",
as `cold_read_rule: str = ""` is the default beside it
(`grep -n 'cold_read_rule: str = ""' devpro/harness.py` → `204`).

**Facts.**

- Reference searches, each with the kickoff's exclusions: `PE_READ_BULLET` →
  `devpro/clauses.py`. `FOREGROUND_RECIPE_RULE` → `devpro/harness.py`, `devpro/harnesses/claude.py`,
  `devpro/harnesses/mage.py`, `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`. Its
  value changes and its name does not, so no referencing file changes.
  `git grep -l -i 'read_before_edit'` → no output.
- Changed types, the reference search with the kickoff's exclusions:
  `git grep -l 'OptionalHarnessText'` →
  `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`,
  `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`, `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`,
  `devpro/harness.py`, `devpro/render.py`, `devpro/vocabulary.py`, `tests/render/conftest.py`,
  `tests/render/test_families.py`, `tests/render/test_placeholders.py`. `devpro/render.py` iterates
  the enum, and the tests name members or iterate it, so the new member needs no edit there.
  `Harness(` is built only in the three harness modules: `git grep -n 'HARNESS = Harness(' -- devpro`
  → `devpro/harnesses/claude.py:156`, `devpro/harnesses/mage.py:28`,
  `devpro/harnesses/opencode.py:89`. The tests derive harnesses with `dataclasses.replace` by
  keyword. With the field's `""` default, no file outside the scope changes.
- `PE_LEAD` reaches seventeen definitions, the sixteen and `tech-writer`
  (`git grep -l -F 'clauses.PE_LEAD' -- devpro/definitions | wc -l` → `17`). Under claude their
  *Parallel Execution* loses the read-before-edit bullet's paragraph. Under opencode and mage the
  paragraph is kept.
- Delta-application search (CONVENTIONS.md, *A delta application ends by searching the doc set*):
  `git grep -n -E 'seven harness-specific|the seven$' -- PROJECT_DOCS` →
  `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md:9` and
  `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md:20`, both this package's own pair targets.
  After it, the same command returns nothing.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_the_text_module_spells_each_render_placeholder_as_the_renderer_fills_it`
  (`tests/render/test_placeholders.py`) is parametrized over `OptionalHarnessText`. It gains a
  `READ_BEFORE_EDIT_RULE` case of its own, which the new `clauses.READ_BEFORE_EDIT_RULE` satisfies.
  Not edited.
- No test pins a replaced text:
  `git grep -l -F -e 'Read before touching' -e 'Halves that share' -e 'dispatched agent runs recipes' -- tests devtools`
  → no output.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`, `just test devpro`,
`just test wheel`, `just test docs`, `just dev-check-design-deltas-applied`.

- `just dev-check-design-deltas-applied` exits 1. Its paths are absolute. It prints a line ending
  `ACTIVE_DESIGN.md:19: pending: …/PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` and `landed` lines
  for the four pairs at lines 42, 56, 80 and 92. Then comes a summary ending
  `ACTIVE_DESIGN.md, pairs: 5, landed: 4, pending: 1, drifted: 0, conflicting: 0, problems: 0`,
  followed by the two lines ``error: recipe `dev-devpro` failed …`` and
  ``error: recipe `dev-check-design-deltas-applied` failed …``. The pending pair is the Subsystem
  Map leaf's, and P8b applies it.

## P8b — AR4: shared wording in place

Agent: `devpro:python-coder`.

Implements:

- the `## ARCHITECTURE delta` entry [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map): its pair,
  applied verbatim;
- [`devpro/clauses.py`](ACTIVE_DESIGN.md#devproclausespy), seven bullets:
  - *`KEY_GUIDELINE`*;
  - *`MACHINE_GUARANTEES_CODER`*;
  - *`TESTS_PROTECT_LOGIC`*;
  - *`TEST_PRECONDITION`*;
  - *Logging*, its first pair only (the `LOGGING_ABSTRACTION_NOTE` line);
  - *`DONE_FORMAT`, Verification*;
  - *`DISSENT`, after P6*;
- the *Opening* bullet of each of the sixteen coder and platform-expert `####`s. In
  [`generalist_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsgeneralist_coderpy), also *No
  over-engineering*.

**Precondition.** P8a's `Status` row reads `landed`. The session re-runs these blocks' locators.
`DISSENT`'s "The module reads" is the text P6 left:
`grep -n -F '{DISSENT_INVARIANT_STOP}' devpro/clauses.py` prints the `DISSENT` line.

**Scope.**

- `devpro/clauses.py`: the seven blocks above.
- The sixteen coder and platform-expert modules under `devpro/definitions/agents/`: the
  `body=f"""` opening paragraph of each. In `generalist_coder.py`, also *No over-engineering*.
- `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`: the pair.

`tests/render/conftest.py` is not edited. No paragraph this package edits in the sixteen modules
holds a `clauses.*` interpolation. So the kickoff's join-site run over the sixteen lists exactly
their current `_CORPUS_JOIN_SITES` keys, and any other result is a finding.

**Facts.**

- `MACHINE_GUARANTEES_CODER` reaches the nine coders through `CODE_PRINCIPLES_CODER`. It reaches the
  seven platform experts only once P8c's stack lands.
- Delta-application search: `git grep -n -E 'forbids ordering|named defect|two renders are held' -- PROJECT_DOCS`
  → `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:14` and `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:18`,
  both inside this package's pair target. After it, that command returns nothing. The leaf's `clauses.DISSENT` sentence stays true over the new closing
  sentence ("directs the dispute its closing sentence names").

**Tests pinning what changes.**
`test_a_command_repeating_a_clause_the_output_it_loads_carries_is_refused`
(`tests/render/test_prose.py`) takes `clauses.DISSENT` as its fixture and lists each of its
sentences' first 120 characters as the expected `_double_paragraphs` output, the third truncated
mid-word (`git grep -n -F 'case to disput' -- tests` → `tests/render/test_prose.py:254`). Its
third expected string moves to the new closing sentence's first 120 characters; in scope. No
other test pins a replaced text:
`git grep -l -F -e 'This goes double' -e 'nothing checks' -e 'repeats what it asserts' -e 'no-premature-abstraction' -e 'the case to dispute' -e 'Three similar lines' -e 'what they returned' -- tests devtools`
→ no output. `git grep -l -F 'named defect' -- tests devtools` → `tests/profiler/test_fill.py`, a
docstring that cites `clauses.TEST_PRECONDITION` by name and asserts nothing about its text. Not
in scope. A failure in any test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`, `just test docs`,
`just dev-check-design-deltas-applied`.

- `just dev-check-design-deltas-applied` exits 0. Its paths are absolute. It prints `landed` lines
  for all five pairs, and a summary ending
  `ACTIVE_DESIGN.md, pairs: 5, landed: 5, pending: 0, drifted: 0, conflicting: 0, problems: 0`.

## P8c — AR4: shared blocks restructured

Agent: `devpro:python-coder`.

Implements:

- [`devpro/clauses.py`](ACTIVE_DESIGN.md#devproclausespy): *The principles stack*, *The Testing
  lead* (both pairs), `NEW_PROJECT_SETUP`, `PROJECT_DOCS_SETUP`, `DATA_FORMATS`,
  `PROJECT_SETUP_PLATFORM`, `STDLIB_FIRST_ALWAYS`, *Logging*'s second pair (`logging_backend_seam`
  and `OSLOG_LOGGING_LEAD` becoming `logging_lead` and `OSLOG_LOGGING_NOTE`), *The Apple slot
  values*, and *Group tables*. From *Group tables* it applies
  everything except the platform-experts `plain` list's loss of `AUTHORING_STANDARDS_LEAD`, which
  P8e applies.
- In the sixteen modules' `####`s, the edits that those clause changes require, each where its text
  stands now. No block moves.
  - Each coder: the body-order item "as `{clauses.TESTING_LEAD}`", which rewrites the
    `{clauses.TESTING_LAYERS_CODER}` line. The `{clauses.PROJECT_DOCS_SETUP}` line is removed, with
    the blank line after it. The `{clauses.NEW_PROJECT_SETUP}` line takes the form its body-order
    item gives. For typescript-coder only the line's opening changes, as that item says. *Logging*,
    in all but `shell_dsl_coder.py`, which takes its body-order item
    `{clauses.logging_lead(backend="stderr")}` as a new paragraph directly after its
    `{clauses.dependency_vetting()}` line.
  - `c_coder.py`: *Data formats*. `go_coder.py`: *Lint*. `generalist_coder.py`: *Stdlib*.
    `shell_dsl_coder.py`: its `## Testing` heading line is removed, with the blank line after it,
    because `TESTING_LEAD` now writes the heading.
  - Each platform expert: the body-order item "as `{clauses.TESTING_LEAD}`", which rewrites the
    `{clauses.PLATFORM_TESTING_LEAD}` line. *Boundary checks*. *Setup*: `macos_app_expert.py` and
    `windows_app_expert.py` take the text `ios_app_expert.py`'s pair gives. *Logging*:
    `macos_app_expert.py` takes `ios_app_expert.py`'s line. In `linux_kernel_driver_expert.py`, the
    `logging_backend_seam` line and the `LOGGING_ABSTRACTION_NOTE` line after it leave, with the
    blank line before them.
  - Each of the seven platform experts, the kernel seat included, takes its body-order
    `{clauses.warnings_as_defects(...)}` item, with that item's arguments: item 11, or item 13 in
    `web_app_expert.py`. The item goes in as a new paragraph, directly after the module's one
    `{clauses.build_system(...)}` line. *Group tables* adds `warnings_as_defects` to the
    platform-experts `plain` list. Today no platform expert carries it, and no Setup, Logging or
    Boundary pair adds it.

**Precondition.** P8b's `Status` row reads `landed`. The session re-runs these blocks' locators.

**Scope.**

- `devpro/clauses.py`: the blocks above.
- The sixteen coder and platform-expert modules: the edits above.
- `tests/test_clause_groups.py`: `GROUPS` and `EXEMPTIONS` as *Group tables* states, with the
  exception above. The `("generalist-coder", "new_project_runner_recipes")` reason names the
  removed constant. Its `NEW_PROJECT_SETUP's standard set covers it.` becomes
  `new_project_setup()'s standard set covers it.`
- `tests/render/conftest.py`: in `_clause_with_a_baited_harness_value`,
  `devpro.clauses.NEW_PROJECT_SETUP` becomes `devpro.clauses.SCRATCH_SPACE`. The helper needs a
  clause that carries the `PROJECT_HARNESS_DIR` hole. Before this package that clause is
  `NEW_PROJECT_SETUP` alone (`git grep -n -F '{PROJECT_HARNESS_DIR}' -- devpro/clauses.py` →
  `307`). After it, the scratch sentence that holds the hole is `SCRATCH_SPACE`. Also the
  `_CORPUS_JOIN_SITES` keys for the sixteen modules (kickoff, *Join sites move with the text*).

`AUTHORING_STANDARDS_LEAD` and each platform expert's authoring bullets stay until P8e.

**Facts.** Each reference search below is `git grep -l -w '<symbol>' -- . ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`,
written as the symbol and the files it returned:

- `TESTING_LAYERS_CODER`, `NEW_PROJECT_SETUP`, `PROJECT_DOCS_SETUP` → `devpro/clauses.py`, the nine
  coder modules, `tests/test_clause_groups.py`. `NEW_PROJECT_SETUP` also →
  `tests/render/conftest.py`.
- `PLATFORM_TESTING_LEAD`, `platform_boundary_routing` → `devpro/clauses.py`, the seven
  platform-expert modules, `tests/test_clause_groups.py`. `PROJECT_SETUP_PLATFORM` → the same and
  `tests/render/conftest.py`.
- `STDLIB_FIRST_ALWAYS` → `devpro/clauses.py`, the seven platform-expert modules,
  `generalist_coder.py`, `tests/render/conftest.py`, `tests/test_clause_groups.py`.
- `logging_backend_seam` → `devpro/clauses.py`, `ios_app_expert.py`, `linux_app_expert.py`,
  `linux_kernel_driver_expert.py`, `macos_app_expert.py`, `tests/render/conftest.py`,
  `tests/test_clause_groups.py`. `OSLOG_LOGGING_LEAD` → `devpro/clauses.py`, `ios_app_expert.py`,
  `macos_app_expert.py`, `tests/render/conftest.py`. `APPLE_VIOLATION_LEVEL` → `devpro/clauses.py`,
  `ios_app_expert.py`, `macos_app_expert.py`.
- The `tests/render/conftest.py` hits beyond the helper above are `_CORPUS_JOIN_SITES` keys, which
  the join-site run replaces.
- After this package,
  `git grep -l -w -e TESTING_LAYERS_CODER -e NEW_PROJECT_SETUP -e PROJECT_DOCS_SETUP -e PLATFORM_TESTING_LEAD -e platform_boundary_routing -e PROJECT_SETUP_PLATFORM -e STDLIB_FIRST_ALWAYS -e logging_backend_seam -e OSLOG_LOGGING_LEAD -e APPLE_VIOLATION_LEVEL -- . ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`
  → no output.
- Work order: `devpro/clauses.py`, then the sixteen modules, then the two test tables, then the
  join-site runs.
- Per-module checklist, run after the edits. Each `git grep -c -F '<string>' -- devpro/definitions/agents/<module>`
  returns the count shown after this package. Today it returns `0`, except where an item says
  otherwise.
  - Each of the nine coders: `{clauses.TESTING_LEAD}` → 1, `{clauses.new_project_setup(` → 1,
    `{clauses.logging_lead(` → 1, `PROJECT_DOCS_SETUP` → 0 (today 1).
  - `c_coder.py`: `{clauses.DATA_FORMATS_DEFAULT}` → 1, `Never scatter` → 1,
    `, where the project uses CMake` → 1.
  - `cpp_coder.py`: ``logging_lead(backend="`std::clog`")`` → 1.
  - `go_coder.py`: `//lint:ignore` → 1, ``Never `fmt.Println` `` → 1.
  - `lua_coder.py`: `Embedded, the` → 1.
  - `python_coder.py`: `Never print statements.` → 1.
  - `rust_coder.py`: ``Use `tracing` `` → 1.
  - `typescript_coder.py`: ``logging_lead(backend="`process.stderr`")`` → 1.
  - `generalist_coder.py`: `manual_over_large_dependency()} Stdlib-first.` → 1,
    `Never ad-hoc print statements` → 1.
  - `shell_dsl_coder.py`: `logging_lead(backend="stderr")` → 1, and `grep -c '^## Testing'` → 0
    (today 1).
  - Each of the seven platform experts: `{clauses.TESTING_LEAD}` → 1,
    `{clauses.platform_boundary_consumers(` → 1, `{clauses.new_project_setup()}` → 1,
    `{clauses.warnings_as_defects(` → 1.
  - The six platform experts other than `linux_kernel_driver_expert.py`: `{clauses.DATA_FORMATS}` → 1,
    `{clauses.PLATFORM_SDK_FIRST}` → 1, `{clauses.logging_lead(` → 1, `{clauses.LOGS_NOT_STDOUT}` → 1.
  - `linux_kernel_driver_expert.py`: `logging_backend_seam` → 0 and `LOGGING_ABSTRACTION_NOTE` → 0
    (today 1 each).
  - `ios_app_expert.py` and `macos_app_expert.py`: `logging_lead(backend=clauses.APPLE_LOG_BACKEND)`
    → 1, `routing=clauses.APPLE_VIOLATION_ROUTING` → 1, `warnings_as_defects(enable=clauses.APPLE_LINT)`
    → 1.
- The new `linux-kernel-driver-expert` exemption quotes occur in its module, with whitespace
  collapsed: "reach for the existing subsystem", "before writing register access by hand", "use
  the kernel's own facilities", "which carry the device identity a bare `pr_*` loses" → one hit
  each. The `rust-coder` `heavy_logging_framework` quote survives the rust *Logging* pair. The
  `logging_backend_seam` exemptions leave with the clause.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_every_member_carries_what_its_group_carries` and
  `test_every_exemption_quote_occurs_in_its_definition_module` (`tests/test_clause_groups.py`): the
  tables above are in scope.
- `test_the_join_sites_are_the_ones_the_corpus_holds`: the sixteen modules' keys are in scope.
- The `tests/render/test_families.py` case built from `_clause_with_a_baited_harness_value`: the
  helper's clause is in scope. Its assertion is not.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P8d — AR4: the coders' section order

Agent: `devpro:python-coder`.

Implements, in the `####`s of the nine coder modules
([`c_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsc_coderpy),
[`cpp_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentscpp_coderpy),
[`go_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsgo_coderpy),
[`lua_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentslua_coderpy),
[`python_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentspython_coderpy),
[`rust_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsrust_coderpy),
[`typescript_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentstypescript_coderpy),
[`generalist_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsgeneralist_coderpy),
[`shell_dsl_coder.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsshell_dsl_coderpy)):

- each *Body order* list, with the lines it says leave. The block rules and the ten-section layout
  are in the [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map-1) entry's opening;
- the pairs P8b and P8c did not apply: `go_coder.py`'s *CGo gotcha*; `python_coder.py`'s *PEP 8*;
  `generalist_coder.py`'s *Shell* and *Output directory*; `shell_dsl_coder.py`'s *Conventions
  slot*, *House style*, *Shell lint* and *Unit tests*; `typescript_coder.py`'s *Host API check*.

**Precondition.** P8c's `Status` row reads `landed`. The session re-runs this package's locators.
It then maps each body-order block to the lines that hold it in the tree P8c left, and states
the mapped ranges in the brief. It reads the mapping from the hunk headers of
`git diff -U0 7202ea16 HEAD -- devpro/definitions/agents/<module>`. A block P8c already wrote in
place is mapped to where it now stands: the `{clauses.TESTING_LEAD}` line, the `new_project_setup`
line, and `shell_dsl_coder.py`'s `logging_lead` line. A line P8c removed has no block.

**Scope.** The nine coder modules, and their `_CORPUS_JOIN_SITES` keys in
`tests/render/conftest.py`.

**Facts.**

- The design writes three joins here. `KEY_GUIDELINE` followed by the module's own sentence, in
  `python_coder.py` and `shell_dsl_coder.py`, replaces each module's `clauses.CODE_PRINCIPLES_CODER`
  key. The label before `SHELL_HOUSE_STYLE` in `shell_dsl_coder.py` adds a key.
- After this package, `grep '^## ' devpro/definitions/agents/<module>` lists, in each of the nine,
  the layout's headings in order: `## Core Principles`, `## Core Expertise`, `## Critical
  Gotchas` (in all but `generalist_coder.py` and `shell_dsl_coder.py`), `## Build and Dependencies`,
  `## When Reviewing`, `## Parallel Execution`, `## Directives`. `## Testing` and `## Output Format`
  come from clauses. `TESTING_LEAD` writes `## Testing` between *Build and Dependencies* and *When
  Reviewing*. `## Output Format` lies between *Parallel Execution* and *Directives*.
- Move check, which the session runs at audit, once per module:
  `diff <(git show HEAD:devpro/definitions/agents/<module> | sort) <(sort devpro/definitions/agents/<module>)`.
  It prints only these lines: the ones this package's pairs change, the new lines its body-order
  list adds (headings and new blocks), the lines that list says leave, and blank lines. A pure move
  changes no other line, so any other line it prints is text the mapping dropped or duplicated.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_the_join_sites_are_the_ones_the_corpus_holds`: the nine modules' keys are in scope.
- `test_every_exemption_quote_occurs_in_its_definition_module`: the `shell-dsl-coder` and `rust-coder`
  quotes stand in text this package moves but does not reword. Not in scope.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P8e — AR4: the platform experts' section order

Agent: `devpro:python-coder`.

Implements, in the `####`s of the seven platform-expert modules
([`android_app_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsandroid_app_expertpy),
[`ios_app_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsios_app_expertpy),
[`linux_app_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentslinux_app_expertpy),
[`linux_kernel_driver_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentslinux_kernel_driver_expertpy),
[`macos_app_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsmacos_app_expertpy),
[`web_app_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentsweb_app_expertpy),
[`windows_app_expert.py`](ACTIVE_DESIGN.md#devprodefinitionsagentswindows_app_expertpy)):

- each *Body order* list, with the lines it says leave. Those are the `{clauses.AUTHORING_STANDARDS_LEAD}`
  run and its bullets, and `## Code Standards`;
- each *Code authoring* bullet's fenced paragraphs, at the body-order item that places them, and
  `ios_app_expert.py`'s body-order item 7, the *Availability* line;
- the pairs P8b and P8c did not apply: `android_app_expert.py`'s *Kotlin* and *Integration
  tests*; `ios_app_expert.py`'s *Concurrency*, *C integration*, *Info.plist* and *Integration
  tests*; `linux_app_expert.py`'s *Desktop* and *systemd*; `linux_kernel_driver_expert.py`'s
  *Driver model*, *ABI documentation*, *ABI separation and security* and *Kbuild*;
  `macos_app_expert.py`'s *Sandboxing* and *Info.plist*; `web_app_expert.py`'s *Security*,
  *Mobile*, *HTTPS* and *Integration tests*; `windows_app_expert.py`'s *.NET*;
- [`devpro/clauses.py`](ACTIVE_DESIGN.md#devproclausespy): `AUTHORING_STANDARDS_LEAD`, and *Group
  tables*' one entry P8c left: `AUTHORING_STANDARDS_LEAD` leaves the platform-experts `plain` list.

**Precondition.** P8d's `Status` row reads `landed`. The session re-runs this package's locators.
It maps each body-order block to the tree P8c left, from the hunk headers of
`git diff -U0 7202ea16 HEAD -- devpro/definitions/agents/<module>`, and states the mapped ranges
in the brief. P8d edits none of these seven modules. The blocks P8c wrote in place are the
`{clauses.TESTING_LEAD}` line, the setup pair's paragraphs, the logging pair where the module has
one, the boundary pair and the `warnings_as_defects` line.

**Scope.** The seven platform-expert modules; `devpro/clauses.py`, `AUTHORING_STANDARDS_LEAD` and
the blank line after it; `tests/test_clause_groups.py`, the one `plain` entry; the seven modules'
`_CORPUS_JOIN_SITES` keys in `tests/render/conftest.py`.

**Facts.**

- Reference search:
  `git grep -l -w 'AUTHORING_STANDARDS_LEAD' -- . ':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`
  → `devpro/clauses.py`, the seven platform-expert modules, `tests/test_clause_groups.py`. After
  this package it returns no output.
- Move check, which the session runs at audit, once per module: as P8d's, over these seven modules.
  The new lines include the *Code authoring* paragraphs and `ios_app_expert.py`'s *Availability*
  line.
- After this package, `grep '^## ' devpro/definitions/agents/<module>` lists, in each of the seven,
  `## Core Principles`, `## Core Expertise`, `## Critical Gotchas`, `## Build and Dependencies`,
  `## When Reviewing`, `## Parallel Execution`, `## Directives`, with `## Testing` and
  `## Output Format` placed as in P8d.

**Tests pinning what changes.** Updating them is in scope only where this list says so.

- `test_every_member_carries_what_its_group_carries`: the one `plain` entry is in scope.
- `test_the_join_sites_are_the_ones_the_corpus_holds`: the seven modules' keys are in scope.
- `test_every_exemption_quote_occurs_in_its_definition_module`: the `linux-kernel-driver-expert`
  quotes stand in text this package moves but does not reword. Not in scope.

A failure in any other test is reported as a finding and is never edited to pass.

**Done-line.** `just test render`, `just test dupe_sweep`, `just lint`.

## P3 — Post-plan review

**Precondition.** P8e's `Status` row reads `landed`. This plan is at the root:
`head -1 ACTIVE_PLAN.md` → `# Plan: the architect works in the development skill's forms`. No other
plan's review document is there: `git ls-files ACTIVE_PLAN_REVIEW.md` → no output, and
`command ls ACTIVE_PLAN_REVIEW.md` → no such file.

The post-plan reviewers are given the project documents and the design. They are not given this
plan. They review the changes this plan's shipped packages landed, and those changes' tests,
against the project's standards and fitness for purpose. The changes are given to them as those
packages' landing commits: P1, P2, P6 and P8a–P8e. The session lists each one in the brief as
`<label> <hash>`, from
`git log --format='%h %s' f10f6842..HEAD | grep -E '^[0-9a-f]+ (P1|P2|P6|P8[a-e]):'`. The range
starts at `f10f6842`, the commit that returned this plan to the root. Earlier plans' `P1:`, `P2:`
and `P6:` subjects lie outside it. The seats are the `development` skill's
*post-plan reviewers*, by what changed: `devpro:prompt-engineer`, for the model-facing definition
text and the ARCHITECTURE.md leaves; `devpro:python-coder`, for the Python beyond definition text
that P8a adds (`devpro/harness.py`, `devpro/vocabulary.py`, `devpro/harnesses/`) and for the test
tables P8c restructures; and `devpro:architect`, because the project documents' claims about the
code changed through the `## ARCHITECTURE delta` P8a and P8b apply. Each reviewer writes
their own review in the scratch directory. The session synthesizes the reviews into
`ACTIVE_PLAN_REVIEW.md`. This row is `landed` in the commit that adds that document.

**Done-line.** `just dev-check-links`.

## Post-plan burndown

### P4 — Post-plan burndown: drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
