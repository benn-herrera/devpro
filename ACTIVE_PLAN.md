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
  `devpro/clauses.py` and `tests/`. The tree under `.claude/skills/devpro/` is untracked install
  output rendered from those modules (`git ls-files .claude` → no output). No package edits it, and
  no package's done-line installs it. Each review dispatch (P5, P7) runs `just agents` itself,
  directly before it goes out (its *Precondition*), so its reviewer reads text rendered from the
  committed source. That is a render, not a test run.
- **Tracked before dispatch.** The design and this plan are committed before P1 is dispatched,
  and again before each of P5 and P7 is dispatched:
  `git diff --quiet HEAD -- ACTIVE_DESIGN.md ACTIVE_PLAN.md` exits 0. Set-aside work cites only
  tracked paths, as `ROADMAP_DESIGNS/README.md` states, and every brief cites the design.
- **Reference searches exclude this plan and its design.** Every `git grep` below carries
  `':!ACTIVE_*' ':!ROADMAP_DESIGNS/ARCHITECT_REFACTOR_*'`, which covers both files under both of
  their names. Each stated answer is what that search returned.
- **Strictly serial: P1 → P2 → P5 → P7 → P6 → P8 → P3 → P4.** No package is dispatched until the
  one before it has landed. P1 and P2 both edit `tests/render/conftest.py` and share the `render`
  test surface. P2 also depends on P1 (see its precondition). P5 lands before P7 is dispatched.
  P6 and P8 are drafted only after both reviews have landed, from the user's evaluation of both
  reviews' findings. Both refactors may change `devpro/clauses.py`, which the two groups of
  definitions share: `git grep -l 'pe_declare_bullet' -- devpro` lists
  `devpro/definitions/agents/prompt_engineer.py` beside all sixteen coder and platform-expert
  modules. P6 and P8 also edit definition modules on the same `render` surface.
- **The line cap is left to `ROADMAP.md`.** `just test render` fails one test after P1:
  `skills/development/SKILL.md renders at 511 lines after the banner; the cap is 500`
  (`test_no_rendered_definition_exceeds_the_line_cap`). P1, P2, P6 and P8 leave that failure. The
  `ROADMAP.md` ticket *(STICKY) Periodic load-bearing-ness pruning pass* resolves it. Every other
  `render` test passes at P1's and P2's ends.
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
  *Plans*, reviewed in its changed text only". P6 and P8 are those packages. After P7 lands,
  `devpro:architect` drafts both from the entries. Their text gets one `devpro:prompt-engineer`
  review and one revision, and the session sets their rows by their state. Being found in the
  work, they do not breach the approved plan's running to completion (*Design*).
- **The session runs the review packages' done-lines.** `devpro:architect` runs no runner target
  (the rendered `architect.md`: "You run no runner target, build or test."). P5's and P7's
  done-lines run in the dispatching session after the architect's entries come back.
- **The skill takes the replacement rule before the architect gives it up.** P1 adds the
  `clauses.PROVE_REPLACEMENT_RULE` bullet to the development skill. P2 removes the architect's
  paragraph, and its precondition observes that P1 landed.
- **Done-lines.** A package that edits `devpro/definitions/` or `devpro/clauses.py` runs
  `just test render`, then `just test dupe_sweep`, then `just lint`, each once at the package's
  end. P5 and P7 edit no source and state their own. `render` and `dupe_sweep` are the surfaces
  the justfile's `TEST_SURFACE_MAP` maps to `devpro/definitions/`
  (`devpro/definitions/ render dupe_sweep`), to `devpro/clauses.py`
  (`devpro/clauses.py render dupe_sweep`) and to `tests/render/` (`tests/render/ render`).
  `just lint` checks the Python formatting of the modules each package edits. The surfaces are named directly, not through `just test-changed`: that target selects from
  whatever is uncommitted in the shared tree, so another session's edits would change its selection.
  No package takes a run before its work, and no package adds a testing step beyond its done-line.

## Status

| Package | Title | State | Rating | Lifetime |
|---|---|---|---|---|
| P1 | The skill and prompt-engineer texts | landed | mechanical | shipped |
| P2 | The architect definition | landed | mechanical | shipped |
| P5 | AR1: prompt-engineer review | landed | expert | persistent |
| P7 | AR2: coder and platform-expert review | landed | expert | persistent |
| P6 | AR3: prompt-engineer refactor | drafted: package text not yet written | expert | shipped |
| P8 | AR4: coder and platform-expert refactor | drafted: package text not yet written | expert | shipped |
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

Drafted, once P7 lands, from the entries that replace the design's AR3 ticket.

## P8 — AR4: coder and platform-expert refactor

Drafted, once P7 lands, from the entries that replace the design's AR4 ticket.

## P3 — Post-plan review

**Precondition.** This plan is at the root:
`head -1 ACTIVE_PLAN.md` → `# Plan: the architect works in the development skill's forms`. No other
plan's review document is there: `git ls-files ACTIVE_PLAN_REVIEW.md` → no output, and
`command ls ACTIVE_PLAN_REVIEW.md` → no such file.

The post-plan reviewers are given the project documents and the design. They are not given this
plan. They review the changes this plan's shipped packages landed, and those changes' tests,
against the project's standards and fitness for purpose. The changes are given to them as those
packages' landing commits. The seat is `devpro:prompt-engineer`. Each reviewer writes
their own review in the scratch directory. The session synthesizes the reviews into
`ACTIVE_PLAN_REVIEW.md`. This row is `landed` in the commit that adds that document.

**Done-line.** `just dev-check-links`.

## Post-plan burndown

### P4 — Post-plan burndown: drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
