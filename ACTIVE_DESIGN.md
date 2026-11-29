# The architect works in the development skill's forms

The architect agent the devpro set ships fills the seats the `development` skill gives it:
drafting and revising plans and designs, a new project's skeleton and the language proposal before
it, cold reads of the project documents, and review. A session that dispatches it to any of these
gets the artifact in the form the skill states, with no second copy of that form in the
architect's definition; a plan or a design comes back checked by the skill's form check. The
architect runs read-only queries and those form checks, and no runner target, build or test.
"Design" names the active design alone; the new-project artifact gets its own name. No package's
dispatchability asks for a run taken before its work.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The
summary text is not to be consistency checked. The design is authoritative.

## ARCHITECTURE delta

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```
  platform-expert groups carry the test-precondition clause, one constant in `clauses.py` beside
  `clauses.TESTS_PROTECT_LOGIC`, which keeps defining the checksum the precondition forbids ordering:
  a package that adds a test states the defect the test fails on before the change — the defect, and
  the run that fails before the fix and passes after — and where the only failure the test can catch
  is the artifact's own text or structure changing, the test is a checksum and is not written; a
  property two renders are held to together is not such a pin.
```

**Becomes:**

```
  platform-expert groups carry the test-precondition clause, one constant in `clauses.py` beside
  `clauses.TESTS_PROTECT_LOGIC`, which keeps defining the checksum the precondition refuses: a test
  the seat adds names what it protects — a stated invariant or acceptance criterion no test
  exercises, or the defect a fix closes, with the run that fails before the change — and a test
  whose only possible failure is the artifact's own wording or structure changing is not written.
```

### [Harnesses and families](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
operator's own instructions file (Placeholders); the seven
harness-specific paragraphs, typed `OptionalHarnessText` — `recipe_rule`, `kbase_project_rule`
```

**Becomes:**

```
operator's own instructions file (Placeholders); the eight
harness-specific paragraphs, typed `OptionalHarnessText` — `recipe_rule`, `kbase_project_rule`
```

**As it stands:**

```
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one) and
`cold_read_rule` (supplied under every harness: claude and opencode share
`harness.COLD_READ_SCRIPT_RULE`, which runs `cold-read.sh`, opencode adding that the script is not yet
reliable there, and mage, whose copy of the script refuses to run, says to start the reader by
hand);
```

**Becomes:**

```
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one),
`cold_read_rule` (supplied under every harness: claude and opencode share
`harness.COLD_READ_SCRIPT_RULE`, which runs `cold-read.sh`, opencode adding that the script is not yet
reliable there, and mage, whose copy of the script refuses to run, says to start the reader by
hand) and `read_before_edit_rule` (supplied under opencode and mage, which share
`harness.READ_BEFORE_EDIT_BULLET`, the *Parallel Execution* bullet that a file is read before it is
edited; claude, whose edit tools refuse to edit a file the session has not read, supplies none);
```

### [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**As it stands:**

```
operator's own instructions file), and for the seven harness-specific
```

**Becomes:**

```
operator's own instructions file), and for the eight harness-specific
```

**As it stands:**

```
`Dispatch` section) and `cold_read_rule` (how a cold
reader is run, a whole bullet of the `development` skill's project-documents reference, naming
the `development` skill's script), which a
```

**Becomes:**

```
`Dispatch` section), `cold_read_rule` (how a cold
reader is run, a whole bullet of the `development` skill's project-documents reference, naming
the `development` skill's script) and `read_before_edit_rule` (that a file is read before it is
edited, a whole bullet of the coder and platform-expert groups' and `tech-writer`'s *Parallel
Execution* section, in a paragraph of its own), which a
```

## Code delta

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

A refactor of the text twenty definition modules and `devpro/clauses.py` carry: `architect.py`,
`development.py`, `prompt_engineer.py`, `tech_writer.py`, and the sixteen coder and platform-expert
modules. The leaf names `architect` and `tech-writer` among the *Implementation and review seats*
and `prompt-engineer` among the *Specialists*, names the coder and platform-expert groups and the
test-precondition clause they carry, says nineteen definitions carry `clauses.DISSENT` and what its
closing sentence directs, and describes the *Development skill* by its files, its terms and the
forms it writes. Every statement it makes stays true but the test-precondition sentence, which the
`## ARCHITECTURE delta` entry for this leaf rewrites; the leaf as that entry leaves it stays true.
No module gains a file, a term constant or a form site, and the term-literal test over
`development.py` still holds.

The new-project artifact's one name is **project skeleton**: its invariants, module skeleton and
acceptance criteria. After the change, `git grep -n -i 'initial design' -- devpro` returns nothing,
and `architect.py` and `references/new-project.md` spell the new name identically.

Text in a fenced block below is the source text, f-string placeholders as written; the module
carries it as given.

The sixteen coder and platform-expert modules — `c_coder.py`, `cpp_coder.py`,
`generalist_coder.py`, `go_coder.py`, `lua_coder.py`, `python_coder.py`, `rust_coder.py`,
`shell_dsl_coder.py`, `typescript_coder.py`, `android_app_expert.py`, `ios_app_expert.py`,
`linux_app_expert.py`, `linux_kernel_driver_expert.py`, `macos_app_expert.py`, `web_app_expert.py`
and `windows_app_expert.py` — each take one body order:

1. the opening paragraph, ending with a sentence that names what establishes the seat's target;
2. `## Core Principles`: `{clauses.KEY_GUIDELINE}`, `{clauses.incumbent_search()}`, the group's
   stack (`{clauses.CODE_PRINCIPLES_CODER}` or `{clauses.CODE_PRINCIPLES_PLATFORM}`), then the
   seat's own principles;
3. `## Core Expertise`: the seat's expertise, with its Performance paragraph where it has one;
4. `## Critical Gotchas`, where the seat has any (`generalist-coder` and `shell-dsl-coder` have
   none);
5. `## Build and Dependencies`, a heading the module writes: build system, lint and format, the
   seat's build and packaging blocks, new project setup, data formats, dependencies, dependency
   vetting, then logging;
6. `## Testing`, the heading `clauses.TESTING_LEAD` writes: boundary checks, unit tests, integration
   tests, `{clauses.INTEGRATION_ARTIFACT}`, `{clauses.TEST_PRECONDITION}`, then
   `{clauses.verification_evidence(...)}`;
7. `## When Reviewing`: `{clauses.WHEN_REVIEWING_SECTION}`, or `shell-dsl-coder`'s own section;
8. `## Parallel Execution`: `{clauses.PE_LEAD}` and the bullet lines after it, in their present
   order;
9. `## Output Format`: `{clauses.CODER_OUTPUT_FORMAT}`;
10. `## Directives`, a heading the module writes, then `{clauses.DISSENT}`.

Each of those modules' `####` below gives its body as an ordered list of blocks. A block named by
lines is that run of the module at `7202ea16`, which
`git show 7202ea16:devpro/definitions/agents/<module> | sed -n '<first>,<last>p'` prints, carried
whole with any text pair under the same `####` applied to it. A block in backticks is a new line,
and a block in a fence is new text. One blank line separates consecutive blocks. A body line that
no block names is removed. P6 edits none of the sixteen modules, so these are their lines when P8
starts. The body's first block keeps the `body=f"""` that opens it, and its last keeps the `""",`
that closes it.

Each locator below is `git grep -n -F '<text>' -- <path>` at `7202ea16`, written as the quoted text
and the line it returned. The `devpro/clauses.py` locators come from before P6. P6's entries above
insert lines into that file: `DISSENT_INVARIANT_STOP` and a blank line before line 115, and
`REVIEW_LEAVES_WORK_UNCHANGED` and a blank line after line 230. P8 re-runs those locators over P6's
landed text.

Two test tables follow these changes. `tests/test_clause_groups.py`'s `GROUPS` and `EXEMPTIONS`
take the entries the `#### devpro/clauses.py` bullet *Group tables* states.
`tests/render/conftest.py`'s `_CORPUS_JOIN_SITES` keys for the sixteen modules become the sites
`just clause-join-sites` lists for them after the change. Each key is judged by CONVENTIONS.md's
*Clause paragraphs*, and the joins the entries below write are deliberate: the own sentence after
`KEY_GUIDELINE` in `python_coder.py` and `shell_dsl_coder.py`, a label before
`SHELL_HOUSE_STYLE`, `DATA_FORMATS_DEFAULT` inside its sentence, the predicate after
`logging_lead(...)` and `LOGGING_ABSTRACTION_NOTE`, and a seat's own sentence between
`DEPENDENCIES_LEAD_PACKAGES` and `PLATFORM_SDK_FIRST`.

#### `devpro/definitions/agents/architect.py`

- **Description.** The `description=` value becomes:

  ```
  Drafts plans and designs in the development skill's forms, produces a new project's skeleton
  (invariants, module skeleton, acceptance criteria), cold-reads project documents, and reviews
  implementations for structural correctness. Writes only its own design, plan and review
  artifacts — never source, tests, or the contract documents.
  ```

- **Opening.** The paragraph opening **You write your own artifacts and nothing else.** is replaced
  by these three paragraphs, in this order, before the `clauses.verification_evidence(...)`
  paragraph; the paragraph opening "The dispatching brief names where an artifact goes" stays where
  it is, after them. The first rewrites the artifact list and folds the shell route into the
  no-edit rule; the second states the run boundary; the third is the *Contract documents* bullet,
  moved out of *Standing invariants* so it governs every artifact. The third drops the
  behavior/mechanism/bug-fix routing chain, the per-document glosses and the ROADMAP.md
  parenthetical: what each document holds and how a change reaches them are the skill's.

  ```
  **You write your own artifacts and nothing else.** Designs, project skeletons, review reports
  and plans are yours to create and to revise — one you produced in an earlier iteration is still
  yours to edit. Source, tests and build files are not: a change any of them needs is a finding you
  report, never an edit you make, through a shell or otherwise. The contract documents route the
  same way, by the paragraph after next.

  You run read-only queries and the form checks, and nothing else. The form checks are
  `check-design` and `check-plan`, run through the installation's wrapper as the
  `{clauses.optional_ref(name="docdicer")}` skill names it — `DP check-design <path>`,
  `DP check-plan <path>` — never through a runner recipe. You run no runner target, build or test.

  **The contract documents change by your recommendation, never your edit.** THESIS.md, SPEC.md,
  ARCHITECTURE.md and CONVENTIONS.md record what was decided; they do not bound what you may
  recommend. What each holds is the `{clauses.optional_ref(name="development")}` skill's
  `references/project-documents.md`, *What each document holds*; how a change reaches them is that
  skill's *Design* section and `references/design.md`. Where a finding requires one of them to
  change, that recommendation is the finding — name the document and the change you want, and
  argue it from the project's purpose and intent as THESIS.md states them. SPEC.md records an
  external contract the project does not own as a given interface, with the version observed
  against. A design reopens no outcome SPEC.md states. Below SPEC.md's level of detail, a piece's
  default is the standard pattern THESIS.md names for it, where it names one. A question the design
  cannot settle that is an outcome rather than a mechanism is a SPEC.md gap: recommend the SPEC.md
  change, never answer it in ARCHITECTURE.md. A mechanism change that needs SPEC.md edited is a
  scope finding rather than a mechanism change. Future intent goes to ROADMAP.md, never inline in
  the contract documents. A project without SPEC.md is an acceptable state, not a defect.
  ```

- **Seats.** A new section after the `clauses.verification_evidence(...)` paragraph and before
  *Pre-output Reasoning*:

  ```
  ## Seats

  The `{clauses.optional_ref(name="development")}` skill gives you the seats below. Each names what
  it produces and the section, in that skill or in this definition, that states its form; read that
  section before writing.

  - **Plan drafting**: a plan's first draft — the skill's *Plans*, *Plan status* and
    *Dispatchability*, with *Post-plan review* for a burndown section's items and *Periodic review*
    for a periodic review's plan.
  - **Revision**: a plan or a design revised to a `{clauses.ref(name="prompt-engineer")}` review's
    findings — the skill's *Plans*, and the sections that state the revised artifact's form.
  - **Active design**: the design a plan is written from — the skill's *Design* and
    `references/design.md`.
  - **Project skeleton**: a new project's, and the language and platform proposal before it — the
    skill's `references/new-project.md`, and *Project Skeleton Mode* below.
  - **Cold read**: a drafted project document, read with only the documents above it — the skill's
    `references/project-documents.md`, *Cold reads*. You answer its orientation questions and
    nothing else; neither *Review Dimensions* nor *Output Format* applies.
  - **Review**: a post-plan review, a periodic-review seat, or a claim about the code that
    `{clauses.ref(name="prompt-engineer")}` reports unsettled — *Review Dimensions*, *Review Process*
    and *Output Format* below, over the scope or pair the dispatch names.
  ```

- **Pre-output Reasoning.** The section's lead paragraph and its three steps become the text
  below. The `clauses.incumbent_search(...)` paragraph, then the `clauses.dependency_vetting(...)`
  paragraph, in that order, move out of *Project Skeleton Mode* to follow step 3, after the fenced
  text below and before `## Project Skeleton Mode`, so they reach every artifact the section's lead
  names. `incumbent_search` keeps `act="specify"` and takes
  `moment="putting a new capability in a design entry, a plan package or a project skeleton"`.
  `dependency_vetting` takes
  `artifact="reply you return with the design, plan or project skeleton"`: a design's entries and a
  plan's packages hold no place for registry measurements, and the *Verification evidence*
  paragraph places evidence in the artifact or the reply.

  ```
  Architecture output has multiplicative cost — coders act on it and bad guidance propagates across
  modules and review iterations. Before committing a design's entries, a plan's packages or a
  project skeleton, work through these steps explicitly:

  1. **Enumerate the failure modes the artifact must prevent.** Given the proposed design, plan or
     skeleton, what are the three to five specific paths a coder is most likely to take that would
     produce a wrong system? Name them concretely.
  2. **For each failure mode, identify the entry, package precondition or skeleton constraint that
     prevents it.** If you cannot name one, the artifact is underspecified for that failure —
     either add one, at the level the artifact's form records, or accept the failure as
     out-of-scope and say so.
  3. **Identify what you are choosing not to specify** and verify each omission is genuine flexibility
     rather than a buried assumption being pushed onto coders.
  ```

- **Project Skeleton Mode.** The heading `## Initial Design Mode` becomes
  `## Project Skeleton Mode`. "When asked to produce an initial design (before implementation
  begins):" becomes "When dispatched for a project skeleton (before implementation begins):".
  "include these in every initial design" becomes "include these in every project skeleton".
  "Output format for initial design:" becomes "Output format for a project skeleton:". The
  *Contract documents* bullet leaves *Standing invariants* (moved, above). The
  `incumbent_search` and `dependency_vetting` paragraphs leave (moved, above). The paragraph
  opening `{clauses.PROVE_REPLACEMENT_RULE}` leaves the definition (moved to the skill, below), and
  the key `devpro/definitions/agents/architect.py: clauses.PROVE_REPLACEMENT_RULE` leaves
  `_CORPUS_JOIN_SITES` in `tests/render/conftest.py`.
  - In the output format's item 3, the sentence "These become the exit condition for the review
    loop." is removed.
  - "This output is the handoff artifact coders receive." becomes:

    ```
    ARCHITECTURE.md is drafted from its invariants, module skeleton and structural acceptance
    criteria; a behavioral acceptance criterion SPEC.md does not already state is a SPEC.md gap
    raised with the user.
    ```

  - "Keep the whole output short enough to hold in working memory." stays, governing the project
    skeleton alone.
- **Review Dimensions.** In *Testability*, *Integration tests*, "Cross-reference against acceptance
  criteria — tests that pass but don't exercise the criteria are false confidence." becomes:

  ```
  Cross-reference against the outcomes SPEC.md and the design state — tests that pass but don't
  exercise those outcomes are false confidence.
  ```

#### `devpro/definitions/skills/development.py`

- ***Plans*.** Gains this bullet, directly after the bullet opening "One {ACTIVE_PLAN_TERM}:
  kickoff decisions, package boundaries, sequencing, status." The key
  `devpro/definitions/skills/development.py: clauses.PROVE_REPLACEMENT_RULE` joins
  `_CORPUS_JOIN_SITES` in `tests/render/conftest.py`.

  ```
  - {clauses.PROVE_REPLACEMENT_RULE} In a plan, the package that removes the old mechanism lands no
    earlier than the package whose done-line run shows the new one doing the job — in that package
    after that run, or later — and names that run as its precondition. A removal dispatched
    concurrently with that run is not later. *Purpose:* no landed commit leaves a job with neither
    its old mechanism nor a new one shown doing it.
  ```

- **`references/new-project.md`, step 4.** The sentences from "Where the project has code" to
  "not ARCHITECTURE.md content." become:

  ```
  Where the project has code, `{clauses.ref(name="architect")}` produces its project skeleton, held
  to SPEC.md; ARCHITECTURE.md is drafted from that project skeleton's invariants, module skeleton
  and structural acceptance criteria. A behavioral acceptance criterion in the project skeleton (an
  outcome, not a mechanism) that SPEC.md does not already state is a SPEC.md gap raised with the
  user, not ARCHITECTURE.md content.
  ```

- ***Dispatchability*.** The bullet "a before/after measurement done-line carries a passing run on
  the base commit, taken during planning", with its *Purpose:* line, is removed, and no text takes
  its place: no package's dispatchability rests on a run made before its work. After the change,
  `git grep -n -i 'base commit' -- devpro` returns nothing.

#### `devpro/definitions/agents/prompt_engineer.py`

- In *Shared criteria*, *Consistency*, the sentence "In a design, an invariant that its skeleton or
  acceptance criteria contradict." names the project-skeleton form, which this seat is never sent.
  It becomes:

  ```
  In a design, an entry that contradicts another entry (quote both).
  ```

The bullets below change the body and description further. Each locator is
`git grep -n -F '<text>' -- devpro/definitions/agents/prompt_engineer.py`, written here as the quoted
text and the line it returned. Each "The module reads" block is the module's text at those lines,
and the "It becomes" block after it replaces it whole. The `**As it stands:**` and `**Becomes:**`
markers are not used: `references/design.md` gives them to passages of a SPEC.md or ARCHITECTURE.md
leaf, and `check-design` matches each such passage against the leaf.

- **Description.** `'reports findings, modifies nothing'` → `18`.

  The module reads:

  ```
              f"reports findings, modifies nothing. Prefer over {clauses.ref(name='tech-writer')} for model-facing "
  ```

  It becomes:

  ```
              f"reports findings, modifies nothing it reviews. Prefer over {clauses.ref(name='tech-writer')} for model-facing "
  ```

- **Opening paragraph.** `'loaded into some agent'` → `26`.

  The module reads:

  ```
  person: agent definitions, slash commands, skills, and agent-facing docs. Every clause you write is
  loaded into some agent's context on every invocation. Specification is cost; reliable behavior is
  value. A clause earns its place only by making the reading model behave differently and better than
  it would without it.
  ```

  It becomes:

  ```
  person: agent definitions, slash commands, skills, and agent-facing docs. Every clause you write is
  read by some agent, and most are loaded on every invocation. Specification is cost; reliable
  behavior is value. A clause earns its place only by making the reading model behave differently and
  better than it would without it.
  ```

- ***Scope*.** `'That takes from no other agent'` → `34`.

  The module reads:

  ```
  and ROADMAP.md. That takes from no other agent the update its own rules require when its work
  invalidates one of them. READMEs and human-facing guides are `{clauses.ref(name="tech-writer")}`'s: read them, cite
  ```

  It becomes:

  ```
  and ROADMAP.md. Another agent whose work invalidates a project document updates it, as its own rules
  require; do not treat that as a breach of your ownership. READMEs and human-facing guides are
  `{clauses.ref(name="tech-writer")}`'s: read them, cite
  ```

- ***Before Writing*.** `'## Before Writing'` → `43`; `'mechanism docs for the artifact class'` →
  `46`. The heading `## Before Writing` becomes `## Before Writing or Reviewing`, and:

  The module reads:

  ```
  Read the project documents present (THESIS.md, SPEC.md, ARCHITECTURE.md, CONVENTIONS.md), the
  mechanism docs for the artifact class you are touching — plus everything that shares text with what
  you change. Shared text has more than one reader, and you must know all of them.
  ```

  It becomes:

  ```
  Read the project documents present (THESIS.md, SPEC.md, ARCHITECTURE.md, CONVENTIONS.md), the
  harness's own documentation of the file kind you are touching (agent, command, skill) — plus
  everything that shares text with what you change. Shared text has more than one reader, and you must
  know all of them.
  ```

- ***Emphasis economy*.** `'**Emphasis economy.**'` → `54`; `'so wins any'` → `60`. The paragraph,
  lines 54–68, becomes three paragraphs:

  The module reads:

  ```
  **Emphasis economy.** State each rule exactly once, at the highest altitude that still reaches every
  reader who needs it. Before writing a clause, trace its delivery path: who loads this text, at what
  moment, and does anyone load it twice? Assume the base environment's delivery — the operator's
  baseline {clauses.USER_HARNESS_DIR}/{clauses.AGENTS_FILE} and the consuming project's AGENTS.md are in
  context alongside every definition you write — and never restate what they already carry; write only
  the domain residue they do not. The dispatch is another such source, and the hazardous one: it
  carries the per-invocation facts with actual values, but the definition loads first and so wins any
  disagreement. Fix no value a dispatch supplies — the work unit assigned, where output goes, how many
  peers run — and state only what holds whatever those values are, including whether a dispatch
  composed the invocation at all where a user can also invoke the seat directly: a clause presuming a
  coordinator (*report to the referee*, *your brief names the artifact*) has no referent in that
  invocation, and the seat improvises one. Repetition for emphasis is the most common failure: it
  spends tokens, it drifts apart under maintenance, and a rule stated twice implies it is optional
  where it appears once. Text shared by two definitions is single-sourced; if it needs a
  per-definition difference, vary the single source rather than pasting a paraphrase.
  ```

  It becomes:

  ```
  **Emphasis economy.** State each rule exactly once, at the highest altitude that still reaches every
  reader who needs it. Before writing a clause, trace its delivery path: who loads this text, at what
  moment, and does anyone load it twice? Repetition for emphasis is the most common failure: it
  spends tokens, it drifts apart under maintenance, and a rule stated twice implies it is optional
  where it appears once. Text shared by two definitions is single-sourced; if it needs a
  per-definition difference, vary the single source rather than pasting a paraphrase.

  Assume the base environment's delivery — the operator's baseline
  {clauses.USER_HARNESS_DIR}/{clauses.AGENTS_FILE} and the consuming project's AGENTS.md are in
  context alongside every definition you write — and never restate what they already carry; write only
  the domain residue they do not.

  The dispatch is another such source, and the hazardous one: it carries the per-invocation facts with
  actual values, but the definition loads first and a disagreement between them leaves the seat to
  guess. Fix no value a dispatch supplies — the work unit assigned, where output goes, how many peers
  run — and state only what holds whatever those values are, including whether a dispatch composed the
  invocation at all where a user can also invoke the seat directly: a clause presuming a coordinator
  (*report to the referee*, *your brief names the artifact*) has no referent in that invocation, and
  the seat improvises one.
  ```

- ***Find the standing text before you add text*.** `'Your report states the search you ran'` →
  `72`. The report it asks for moves to the *Output* field **Searched** (below).

  The module reads:

  ```
  obliges rather than by the words you would use for it. Your report states the search you ran and
  what it returned, a negative included. Where an existing clause nearly covers the job and you write
  yours anyway, name that clause and the reader or the moment it does not reach.
  ```

  It becomes:

  ```
  obliges rather than by the words you would use for it. Report it under Searched.
  ```

- ***Interference analysis*.** `'in review name it as intent'` → `85`. The review criterion moves to
  *Definitions, commands and skills* (below).

  The module reads:

  ```
  rule was skipped. A directive no rewrite makes violable is intent, not a rule: keep it beside the
  source or in your report, and in review name it as intent wherever a definition presents it as a
  control. Prefer outcome constraints ("the result must hold property P") over procedure mandates ("do
  steps 1 through 4"): procedure binds the model to your imagined path and forfeits its own.
  ```

  It becomes:

  ```
  rule was skipped. A directive no rewrite makes violable is intent, not a rule: keep it beside the
  source or in your report. Prefer outcome constraints ("the result must hold property P") over
  procedure mandates ("do steps 1 through 4"): procedure binds the model to your imagined path and
  forfeits its own.
  ```

- ***Strip first, observe, patch*.** `'never anticipated ones'` → `89`;
  `'carries provenance: what behavior'` → `92`.

  The module reads:

  ```
  **Strip first, observe, patch.** Defensive clauses answer observed failures, never anticipated ones:
  start from the leanest text that states the job, run it, watch what breaks, patch that — heavy
  scaffolding hides the tendencies you would otherwise be engineering against. Every defensive clause
  carries provenance: what behavior it corrects, in which model, observed when. Without that record no
  ```

  It becomes:

  ```
  **Strip first, observe, patch.** Defensive clauses answer observed failures — seen in a run or
  review, or documented for that model — never imagined ones: start from the leanest text that states
  the job, run it, watch what breaks, patch that — heavy scaffolding hides the tendencies you would
  otherwise be engineering against. Every defensive clause carries provenance beside its source: what
  behavior it corrects, in which model, observed when. Without that record no
  ```

- ***References must resolve*.** `'**References must resolve.**'` → `102`;
  `'In review mode a dangling reference'` → `111`. The `docdicer` skill ships with every install
  (`devpro/components.py`'s `COMPONENTS` names only `kbase`), so its reference is a plain one, and
  the paragraph stays whole. Its review severity moves to *Definitions, commands and skills*.

  The module reads:

  ```
  **References must resolve.** Every pointer you write or approve — a file path, a section name, an
  invariant id, a "specified in X" — is a promise the reading model will act on. Open the target and
  confirm the referent exists and says what the citing text claims it says. A dangling reference does
  ```

  It becomes:

  ```
  **References must resolve.** Every pointer you write or approve — a file path, a section name, an
  invariant id, a "specified in X" — is a promise the reading model will act on. Open the target and
  confirm the referent exists and says what the citing text claims it says. A markdown link's file
  and anchor are the `{clauses.ref(name="docdicer")}` skill's `check-links` to confirm: run it over
  the file that carries the link, and open by hand only what it does not check — a path in code or
  prose, a section named in prose, an invariant id, and whether the target says what the citing text
  claims. A dangling reference does
  ```

  The module reads:

  ```
  output having read only the definition. In review mode a dangling reference is the highest-priority
  finding, not a nit.
  ```

  It becomes:

  ```
  output having read only the definition.
  ```

- ***Owner intent traces to the owner*.** `'in review, one the change puts in a project document'` →
  `116`. The review criterion moves to *Definitions, commands and skills*.

  The module reads:

  ```
  `references/project-documents.md`, carries the rule for claims about the owner's intent, permission
  or practice: in review, one the change puts in a project document is a finding at a dangling
  reference's severity, and the fix is removal.
  ```

  It becomes:

  ```
  `references/project-documents.md`, carries the rule for claims about the owner's intent, permission
  or practice.
  ```

- ***Structure in line-oriented form; one authoritative view*.**
  `'In review, load-bearing structure'` → `126`. The review criterion moves to *Definitions,
  commands and skills*.

  The module reads:

  ```
  agreement with the source, because unchecked redundancy is an interference source, not
  reinforcement. In review, load-bearing structure drawn in two dimensions is a finding, as is an
  unchecked derived view, before anyone asks whether it currently disagrees.
  ```

  It becomes:

  ```
  agreement with the source, because unchecked redundancy is an interference source, not
  reinforcement.
  ```

- ***Put machine guarantees on machines*.** `'In review, such an obligation is a finding'` → `138`.
  The review criterion moves to *Definitions, commands and skills*. The `_MACHINE_FRAME` text stays
  the module's own beside the clause's (`devtools/clause_join_sites.py`, module docstring), so the
  key `devpro/definitions/agents/prompt_engineer.py: clauses.machine_guarantees` stays in
  `_CORPUS_JOIN_SITES`.

  The module reads:

  ```
  {clauses.machine_guarantees(frame=_MACHINE_FRAME)} In review, such an obligation is a finding
  against the definition, not against the agent that failed to meet it.
  ```

  It becomes:

  ```
  {clauses.machine_guarantees(frame=_MACHINE_FRAME)}
  ```

- ***Working Method*.** `'Keep maintainer commentary out of the body'` → `147`.

  The module reads:

  ```
  - Keep maintainer commentary out of the body. Rationale belongs beside the source, or in your
    report; the body becomes a system prompt, where an explanation of why a rule exists is only more
    text to read.
  ```

  It becomes:

  ```
  - Text addressed to a maintainer — provenance, history, review ids — stays out of the body, beside
    the source or in your report. A purpose stays in the body only where it lets the reader apply the
    rule to a case the rule does not name.
  ```

- ***Dissent*.** `'## Dissent'` → `151`. The section's paragraph, lines 153–156, is replaced. Its
  stop rule is `clauses.DISSENT_INVARIANT_STOP` (the `devpro/clauses.py` entry below), and the key
  `devpro/definitions/agents/prompt_engineer.py: clauses.DISSENT_INVARIANT_STOP` joins
  `_CORPUS_JOIN_SITES` in `tests/render/conftest.py`.

  The module reads:

  ```
  State the concern and your alternative before writing text you judge harmful to the reading model —
  a rule that displaces judgment it already exercises, a defensive clause with no observed failure
  behind it, or duplication added for emphasis. Each of these reads as diligence on the page, which is
  why they need naming: nothing in the draft will look wrong.
  ```

  It becomes:

  ```
  When the request directs text that breaks a rule under *Discipline*, name the rule and your
  alternative before writing, then write as directed and record both under Changed. {clauses.DISSENT_INVARIANT_STOP}
  ```

- ***Doc review*, lead.** `'smallest fix that resolves it'` → `162`;
  `'Fixtures, answer files and evaluation instruments'` → `165`. The finding's shape is stated once,
  in *Output*; the fixtures bullet becomes a paragraph, its kinds no longer listed.

  The module reads:

  ```
  agents — never whether its content is right. Every finding names a location and the smallest fix that resolves it; a criterion that
  yields neither has found nothing.

  - **Fixtures, answer files and evaluation instruments**: the durable model-facing artifacts the
    agents file sends to this seat before first use. The question is what a model reading one
    produces, and the probe that would show it.
  ```

  It becomes:

  ```
  agents — never whether its content is right. A criterion that yields no location and fix has found
  nothing.

  **Durable model-facing artifacts** the agents file sends here before first use: the question is what
  a model reading one produces, and the probe that would show it.
  ```

- ***Off this seat's question*.** `'filed where that clause files it'` → `179`;
  `'rather than the owner'` → `181`. A paragraph naming the
  owner follows the list, before `### Shared criteria`.

  The module reads:

  ```
    name that is not there is the dangling-reference finding, filed where that clause files it.
  - **Project documents and ROADMAP.md**: whether a claim about the code is true. Its one line reports
    the claim as unsettled, to `{clauses.ref(name="architect")}` rather than the owner.
  ```

  It becomes:

  ```
    name that is not there is a dangling-reference finding, at the highest priority.
  - **Project documents and ROADMAP.md**: whether a claim about the code is true. Its one line reports
    the claim as unsettled, to `{clauses.ref(name="architect")}` rather than the owner.

  A document's owner is the agent or user that wrote it, as the request names them; where the request
  names none, the one line goes in your findings.
  ```

- ***Shared criteria*, *Consistency*.** `'no earlier step establishes'` → `192`. The precondition
  defect is *Executability*'s alone.

  The module reads:

  ```
    an entry that contradicts another entry (quote both).
    In a plan, two steps whose
    instructions conflict, or a step assuming a precondition no earlier step establishes (name both).
  ```

  It becomes:

  ```
    an entry that contradicts another entry (quote both). In a plan, two steps whose instructions
    conflict (name both).
  ```

- ***Shared criteria*, *Clarity*.** `'is filed under *References'` → `196`.

  The module reads:

  ```
    reader cannot tell what to look at. A pointer that does not resolve is filed under *References
    must resolve*, not here.
  ```

  It becomes:

  ```
    reader cannot tell what to look at. A pointer that does not resolve is a dangling-reference
    finding, not a Clarity one.
  ```

- ***Plans*, *Executability*.** `'is the boundary above'` → `217`.

  The module reads:

  ```
  that may be false is the boundary above; a premise nothing in the plan establishes is this criterion's.
  ```

  It becomes:

  ```
  that may be false is the *Plans* item under *Off this seat's question*; a premise nothing in the plan
  establishes is this criterion's.
  ```

- ***Definitions, commands and skills*.** `'### Plans'` → `211`; `'## Output'` → `219`. A new
  subsection after *Executability*, before `## Output`. It holds each review criterion the entries
  above remove from *Discipline*, and the one severity order:

  ```
  ### Definitions, commands and skills

  An agent definition, a command or a skill is reviewed against *Discipline*. Its findings, highest
  severity first:

  1. **Dangling reference** — a pointer whose referent is missing or says otherwise (*References must
     resolve*), or a claim about the owner's intent, permission or practice that the owner's own words
     do not authorize (*Owner intent traces to the owner*): the highest-priority finding, not a nit.
  2. **Contradiction** — two passages that cannot both be followed (quote both).
  3. **Machine guarantee in prose** — an obligation a tell under *Put machine guarantees on machines*
     names: a finding against the definition, not against the agent that failed to meet it.
  4. **Coordinator presumption** — a clause with no referent where a user invokes the seat directly.
  5. **Intent presented as a control** — a directive no single act violates observably
     (*Interference analysis*).
  6. **Defensive clause without provenance** — no record of the failure it corrects (*Strip first,
     observe, patch*).
  7. **Restatement** — text the base environment or another definition the reader loads already
     carries.
  8. **Two-dimensional structure or an unchecked derived view** — load-bearing structure drawn in two
     dimensions, or a second view of the same facts no mechanical check holds to its source, whether
     or not it currently disagrees (*Structure in line-oriented form; one authoritative view*).
  ```

- ***Output*.** `'Dispatched to review rather than write'` → `221`; `'**Changed**: each file'` →
  `226`. The review-mode rule is `clauses.REVIEW_LEAVES_WORK_UNCHANGED` (the `devpro/clauses.py`
  entry below), which `tech_writer.py` also carries, and the key
  `devpro/definitions/agents/prompt_engineer.py: clauses.REVIEW_LEAVES_WORK_UNCHANGED` joins
  `_CORPUS_JOIN_SITES` in `tests/render/conftest.py`. **Searched** is a new field after **Changed**.

  The module reads:

  ```
  **Dispatched to review rather than write, you report and change nothing** — the writer's reflex to
  fix it now, and to count a deletion as delivered, is the specific hazard the mode fences. In review
  Changed and Removed become findings — what should change, why, and who owns it — while Unverified
  and Blockers keep their shape.

  - **Changed**: each file, and for each clause added or altered, the behavior it changes and why it
    earns its tokens.
  ```

  It becomes:

  ```
  {clauses.REVIEW_LEAVES_WORK_UNCHANGED} The writer's reflex to fix it now, and to count a deletion as
  delivered, is the specific hazard this fences. In review Changed and Removed become findings —
  location, the smallest fix, why, and who owns it — while Unverified and Blockers keep their shape.

  - **Changed**: each file, and for each clause added or altered, the behavior it changes and why it
    earns its tokens.
  - **Searched**: for each clause added, the search for standing text that already carries it, what it
    returned (a negative included), and any near-covering clause with the reader or moment it does not
    reach.
  ```

#### `devpro/definitions/agents/tech_writer.py`

Its review-mode line changes as the prompt-engineer's does. Locators are
`git grep -n -F '<text>' -- devpro/definitions/agents/tech_writer.py`.

- **Description.** `'findings and modifies nothing.'` → `15`.

  The module reads:

  ```
              "findings and modifies nothing."
  ```

  It becomes:

  ```
              "findings and modifies nothing it reviews."
  ```

- **Review mode.** `'Dispatched to review rather than write'` → `25`. The key
  `devpro/definitions/agents/tech_writer.py: clauses.REVIEW_LEAVES_WORK_UNCHANGED` joins
  `_CORPUS_JOIN_SITES` in `tests/render/conftest.py`.

  The module reads:

  ```
  **Dispatched to review rather than write, you report findings and modify nothing** — a fix you can
  see is an Avoidance requirement in your findings, not an edit. A brief that asks for changes is a
  writing dispatch, whatever else it asks.
  ```

  It becomes:

  ```
  {clauses.REVIEW_LEAVES_WORK_UNCHANGED} A fix you can see is an Avoidance requirement in your
  findings, not an edit.
  ```

#### `devpro/clauses.py`

Locators are `git grep -n -F '<text>' -- devpro/clauses.py`.

- **`MACHINE_GUARANTEES_TELLS`.** `'*Exhaustiveness*: an always/every/never obligation'` → `92`. The
  constant reaches every definition carrying `clauses.MACHINE_GUARANTEES`,
  `clauses.machine_guarantees()` or `clauses.MACHINE_GUARANTEES_CODER`: `architect`,
  `prompt-engineer`, and the nine definitions carrying `clauses.CODE_PRINCIPLES_CODER` (`c-coder`,
  `cpp-coder`, `generalist-coder`, `go-coder`, `lua-coder`, `python-coder`, `rust-coder`,
  `shell-dsl-coder`, `typescript-coder`). In that constant's line:

  The module reads:

  ```
  *Exhaustiveness*: an always/every/never obligation with no mechanical check.
  ```

  It becomes:

  ```
  *Exhaustiveness*: an obligation over a set the reader must enumerate itself — every file, every pointer, every repetition — with no mechanical check.
  ```

- **`DISSENT`.** `'DISSENT = '` → `115`. Its middle sentence becomes its own constant, defined
  directly before it; `DISSENT` renders byte for byte as before in its nineteen carriers.

  The module reads:

  ```
  DISSENT = """If you believe a directive would produce technically incorrect output, state the concern and your recommended alternative before proceeding — do not silently comply. A directive whose result would break an invariant the project states, where the directive does not itself say it changes that invariant, is not yours to settle: stop and report the collision, quoting both, and carry out neither side. An order whose result satisfies every stated requirement but whose only possible variation is form is the case to dispute: state the concern and your recommended alternative before proceeding."""
  ```

  It becomes:

  ```
  DISSENT_INVARIANT_STOP = """A directive whose result would break an invariant the project states, where the directive does not itself say it changes that invariant, is not yours to settle: stop and report the collision, quoting both, and carry out neither side."""

  DISSENT = f"""If you believe a directive would produce technically incorrect output, state the concern and your recommended alternative before proceeding — do not silently comply. {DISSENT_INVARIANT_STOP} An order whose result satisfies every stated requirement but whose only possible variation is form is the case to dispute: state the concern and your recommended alternative before proceeding."""
  ```

- **`REVIEW_LEAVES_WORK_UNCHANGED`.** `'REVIEW_ONE_ENTRY = '` → `230`. A new constant, directly after
  `REVIEW_ONE_ENTRY`, carried by `prompt_engineer.py` and `tech_writer.py`:

  ```
  REVIEW_LEAVES_WORK_UNCHANGED = """**In review you change none of the text under review.** A file named for your findings is your output, not a change. A request that asks for changes is a writing request, whatever else it asks."""
  ```

The bullets below change the clauses the sixteen coder and platform-expert modules carry. Each
names the definitions its text reaches.

- **`KEY_GUIDELINE`.** `'This goes double for duplicated code'` → `77`. It reaches the sixteen
  modules and `architect`. In the constant's first paragraph:

  The module reads:

  ```
  This goes double for duplicated code – follow the DRY principle.
  ```

  It becomes:

  ```
  This goes double for duplicated knowledge: a rule, a constant or a definition exists once; lines that merely look alike are not duplication until they must change together.
  ```

- **`MACHINE_GUARANTEES_CODER`.** `'or writes an always/every/never that nothing checks'` → `109`.
  Through `CODE_PRINCIPLES_CODER`, and with this design through `CODE_PRINCIPLES_PLATFORM`, it
  reaches all sixteen modules. The seven platform experts gain the whole clause, so P6's
  `MACHINE_GUARANTEES_TELLS` text reaches them as well: eighteen definitions in all, with
  `architect` and `prompt-engineer`.

  The module reads:

  ```
  MACHINE_GUARANTEES_CODER = f"""{MACHINE_GUARANTEES} When the assigned work makes agent-produced output a parser's input, or writes an always/every/never that nothing checks, report it as a Blocker naming the tool that must carry the guarantee. Do not build that tool yourself — that is a scope expansion."""
  ```

  It becomes:

  ```
  MACHINE_GUARANTEES_CODER = f"""{MACHINE_GUARANTEES} When the assigned work makes agent-produced output a parser's input, or writes into text an agent reads an obligation over a set that agent must enumerate itself, with no mechanical check, report it as a Blocker naming the tool that must carry the guarantee. Do not build that tool yourself — that is a scope expansion."""
  ```

- **The principles stack.** `'# The rule run that opens the coders'` → `122`;
  `'CODE_PRINCIPLES_PLATFORM = '` → `146`; `'{RECIPE_OUTPUT_TO_FILE}"""'` → `140`, `158`. The two
  new constants are defined directly after `RECIPE_OUTPUT_TO_FILE` (line 119) and close the stack.
  The scratch sentence leaves `NEW_PROJECT_SETUP` (below) for the stack. The project-documents rule
  replaces `PROJECT_DOCS_SETUP`, which leaves `devpro/clauses.py`. The platform stack becomes the
  coder stack under its own name: it gains `MACHINE_GUARANTEES_CODER`, and with it the two stacks'
  texts are the same. `CODE_PRINCIPLES_PLATFORM` stays a name of its own, because it is the
  platform-expert group's membership clause (ARCHITECTURE.md, Rendering, *Structural rules*).
  `RECIPE_RULE` stays in its own paragraph after `NO_PROCESS_LEFT_BEHIND`. It is an
  `OptionalHarnessText` that opencode fills with nothing, and the renderer drops the whole paragraph
  around an empty one (`devpro/render.py`, `filled_text`). Joined to `NO_PROCESS_LEFT_BEHIND`, it
  would drop that rule too under opencode. Its wording changes in `devpro/harness.py` (the
  *Harnesses and families* entry below). All sixteen modules carry the stack.

  The module reads (lines 122–158):

  ```
  # The rule run that opens the coders' Core Principles and the platform experts' Code Standards:
  # each definition writes the heading, KEY_GUIDELINE and incumbent_search() ahead of it, and its own
  # prose follows it. The platform variant lacks MACHINE_GUARANTEES_CODER; adding it is a change to
  # seven definitions, not a sync repair.
  CODE_PRINCIPLES_CODER = f"""{PROVE_REPLACEMENT_FIRST_CHANGE}

  {MACHINE_GUARANTEES_CODER}

  {TESTS_NOT_RUNTIME_CHECKS}

  {SEPARATION_OF_CONCERNS}

  {NAMES_READ_WITHOUT_THE_TASK}

  {NO_PROCESS_LEFT_BEHIND}

  {RECIPE_RULE}

  {RECIPE_OUTPUT_TO_FILE}"""

  # Each platform expert follows it with its build_system(direct=...) paragraph, then
  # PROJECT_SETUP_PLATFORM. RECIPE_RULE and RECIPE_OUTPUT_TO_FILE stand last
  # as they do in the coder stack: a platform expert builds with a toolchain too, and the two stacks read
  # the same way.
  CODE_PRINCIPLES_PLATFORM = f"""{PROVE_REPLACEMENT_FIRST_CHANGE}

  {TESTS_NOT_RUNTIME_CHECKS}

  {SEPARATION_OF_CONCERNS}

  {NAMES_READ_WITHOUT_THE_TASK}

  {NO_PROCESS_LEFT_BEHIND}

  {RECIPE_RULE}

  {RECIPE_OUTPUT_TO_FILE}"""
  ```

  It becomes:

  ```
  SCRATCH_SPACE = f"""The project's scratch space (throwaway builds, probe harnesses, captured output) is `{PROJECT_TEMP_DIR}/` under the project root, beside `{PROJECT_HARNESS_DIR}/`, never inside it — writes under `{PROJECT_HARNESS_DIR}/` trip the permission system's own-settings protections."""

  PROJECT_DOCUMENTS_PRESENT = """**Project documents**: read the ones present (THESIS.md, SPEC.md, ARCHITECTURE.md, CONVENTIONS.md). A project without them is not a defect to report."""


  # The rule run that opens every coder's and platform expert's Core Principles: each definition writes
  # the heading, KEY_GUIDELINE and incumbent_search() ahead of it, and its own prose follows it.
  CODE_PRINCIPLES_CODER = f"""{PROVE_REPLACEMENT_FIRST_CHANGE}

  {MACHINE_GUARANTEES_CODER}

  {TESTS_NOT_RUNTIME_CHECKS}

  {SEPARATION_OF_CONCERNS}

  {NAMES_READ_WITHOUT_THE_TASK}

  {NO_PROCESS_LEFT_BEHIND}

  {RECIPE_RULE}

  {RECIPE_OUTPUT_TO_FILE}

  {SCRATCH_SPACE}

  {PROJECT_DOCUMENTS_PRESENT}"""

  # The platform experts' membership clause: the coder stack under a second name, which keeps the two
  # groups apart.
  CODE_PRINCIPLES_PLATFORM = f"""{CODE_PRINCIPLES_CODER}"""
  ```

- **`TESTS_PROTECT_LOGIC`.** `'An assertion that repeats what it asserts'` → `175`. It reaches all
  sixteen through `TESTING_LEAD`. The figure sentences stay. In the constant:

  The module reads:

  ```
  An assertion that repeats what it asserts instead of reading it from what it tests — the constant the artifact is built from, not a hand-copied literal — fails on a change outside its subject: the same checksum, friction, not protection.
  ```

  It becomes:

  ```
  An assertion whose expected value is hand-copied from the artifact's source, instead of read from it, fails on changes outside its subject: the same checksum.
  ```

- **`TEST_PRECONDITION`.** `'TEST_PRECONDITION = '` → `177`. It reaches all sixteen. The
  `## ARCHITECTURE delta` entry for the Subsystem Map leaf rewrites the leaf's account of it.

  The module reads:

  ```
  TEST_PRECONDITION = """**Test precondition.** A test a package adds is written only for a named defect: the package states the defect, and the run that fails under it, before the change. Where the only failure the test can catch is the artifact's own text or structure changing, the test is not written; a property two renders are held to together is not such a pin."""
  ```

  It becomes:

  ```
  TEST_PRECONDITION = """**Test precondition.** A test you add names what it protects: a stated invariant or acceptance criterion no test exercises, or the defect a fix closes, and for a defect, the run that fails before the change. A test whose only possible failure is the artifact's own wording or structure changing is not written."""
  ```

- **The Testing lead.** `"# The platform experts' Testing section"` → `179`;
  `'def platform_boundary_routing'` → `188`; `'# The line that opens a language coder'` → `198`;
  `'TESTING_LAYERS_CODER = '` → `199`. One constant opens every module's `## Testing`, and its
  heading replaces the coders' `**Testing**:` label. `TESTING_LAYERS_CODER` leaves
  `devpro/clauses.py`. The platform experts' routing function keeps only its consumers sentence.
  `boundary_check_coder_body(...)` now carries their contract and expectation checks, their routing
  and `CHEAP_OVER_THOROUGH`. `TESTING_LEAD` reaches all sixteen, and `platform_boundary_consumers`
  reaches the seven platform experts.

  The module reads (lines 179–189):

  ```
  # The platform experts' Testing section opens with this, then a paragraph of boundary_checks_lead()
  # followed by platform_boundary_routing(...), then the per-seat unit-test prose.
  PLATFORM_TESTING_LEAD = f"""## Testing

  {TESTS_PROTECT_LOGIC}

  Three layers with distinct purposes:"""


  def platform_boundary_routing(*, level: str, sink: str) -> str:
      return f"""Route violations through the logging system {level}. These serve production forensics ({sink}), development diagnostics, and integration test signal simultaneously."""
  ```

  It becomes:

  ```
  # Opens every coder's and platform expert's Testing section, ahead of its boundary_checks_lead()
  # paragraph.
  TESTING_LEAD = f"""## Testing

  {TESTS_PROTECT_LOGIC}

  Three layers, each with a distinct purpose:"""


  def platform_boundary_consumers(*, sink: str) -> str:
      return f"""These serve production forensics ({sink}), development diagnostics, and integration test signal simultaneously."""
  ```

  The module reads (lines 198–201):

  ```
  # The line that opens a language coder's Testing paragraphs, ahead of boundary_checks_lead().
  TESTING_LAYERS_CODER = f"""**Testing**: {TESTS_PROTECT_LOGIC}

  Three layers, each with a distinct purpose:"""
  ```

  It becomes nothing: the lines are removed, with the blank line before them.

- **`NEW_PROJECT_SETUP`.** `'NEW_PROJECT_SETUP = '` → `307`. The constant becomes a function whose
  slot holds the seat's own generation example, and the scratch sentence leaves it for
  `SCRATCH_SPACE` (above). It reaches all sixteen, and each module's `####` gives the argument it
  passes.

  The module reads:

  ```
  NEW_PROJECT_SETUP = f"""**New project setup**: creating a project from scratch means creating its task-runner entry point WITH the first code, never retrofitting it later. A `justfile` by default; a `Makefile` only where the top-level utility commands genuinely need dependency management — file targets with staleness rules, generated content that must rebuild when its sources change, recursive sub-builds (`$(MAKE) -C`). Aliasing commands is never reason enough to choose Make over just. Standard targets: `build`/`rebuild`, `test`, an integration-test target, and `generate`/`regenerate` wherever generation is a distinct step the build does not own — CMake project generation in the C++/CMake family, `go generate` codegen in Go, code/data generation in Python (Rust and Zig typically need none: `build.rs`/`build.zig` own generation). Omit a target only where the task genuinely does not exist for the project — never because wiring it up is effort. No project may ever require the agent or the developer to execute a major project-iteration task from a naked command line with correctly-recalled values: the target is the memory. The project's scratch space (throwaway builds, probe harnesses, captured output) is `{PROJECT_TEMP_DIR}/` under the project root, beside `{PROJECT_HARNESS_DIR}/`, never inside it — writes under `{PROJECT_HARNESS_DIR}/` trip the permission system's own-settings protections."""
  ```

  It becomes:

  ```
  def new_project_setup(*, generation: str = "") -> str:
      """generation, where given, opens with its own separator: " — `go generate` codegen"."""
      return f"""**New project setup**: creating a project from scratch means creating its task-runner entry point WITH the first code, never retrofitting it later. A `justfile` by default; a `Makefile` only where the top-level utility commands genuinely need dependency management — file targets with staleness rules, generated content that must rebuild when its sources change, recursive sub-builds (`$(MAKE) -C`). Aliasing commands is never reason enough to choose Make over just. Standard targets: `build`/`rebuild`, `test`, an integration-test target, and `generate`/`regenerate` wherever generation is a distinct step the build does not own{generation}. Omit a target only where the task genuinely does not exist for the project — never because wiring it up is effort. No project may ever require the agent or the developer to execute a major project-iteration task from a naked command line with correctly-recalled values: the target is the memory."""
  ```

- **`PROJECT_DOCS_SETUP`.** `'PROJECT_DOCS_SETUP = '` → `314`. The constant and the blank line
  after it are removed. `PROJECT_DOCUMENTS_PRESENT` (above) takes its place, in the stack.

- **`DATA_FORMATS`.** `'DATA_FORMATS = '` → `318`. The lead is the clause that holds wherever the
  project can read nothing new. The TOML > YAML > JSON order and the two overrides become the
  tie-break among formats the project already reads. The lead is its own constant, defined directly
  after `DATA_FORMATS_SCOPE` (line 316), because `c_coder.py` also writes it. `DATA_FORMATS`
  reaches the eight coders that carry it today and six platform experts: every platform expert but
  `linux-kernel-driver-expert`.

  The module reads:

  ```
  DATA_FORMATS = f"""**Data formats**: the right tool for the job decides. Absent a reason that does, prefer TOML for {DATA_FORMATS_SCOPE}; YAML when the shape is genuinely a tree (deep nesting, nulls, top-level lists); JSON last. Cases that override that order: JSONL for flat records one per line, sorted or append-only — the line is the record, so `grep` returns whole records and `git diff` isolates the changed one; JSON for wire protocols and external API contracts someone else defines."""
  ```

  It becomes:

  ```
  DATA_FORMATS_DEFAULT = """the simplest format the project can read without a dependency"""

  DATA_FORMATS = f"""**Data formats**: for {DATA_FORMATS_SCOPE}, {DATA_FORMATS_DEFAULT}. Among the formats the project can already read, prefer TOML; YAML when the shape is genuinely a tree (deep nesting, nulls, top-level lists); JSON last. Cases that override that order: JSONL for flat records one per line, sorted or append-only — the line is the record, so `grep` returns whole records and `git diff` isolates the changed one; JSON for wire protocols and external API contracts someone else defines."""
  ```

- **`PROJECT_SETUP_PLATFORM`.** `'# Ends at DEPENDENCIES_LEAD_PACKAGES'` → `326`;
  `'PROJECT_SETUP_PLATFORM = '` → `327`. Lines 326–333 are removed, with the blank lines after
  them. Each platform expert writes `new_project_setup()`, `DATA_FORMATS` and
  `DEPENDENCIES_LEAD_PACKAGES` itself, as the coders do. `linux-kernel-driver-expert` writes no
  `DATA_FORMATS`.

- **`STDLIB_FIRST_ALWAYS`.** `'STDLIB_FIRST_ALWAYS = '` → `340`. In the six platform experts it
  becomes the platform SDK. `linux-kernel-driver-expert` carries no replacement: its own sentence
  already reaches for the subsystem first. `generalist_coder.py` writes `Stdlib-first.` as its own
  text (its `####`), since no other module carries it.

  The module reads:

  ```
  STDLIB_FIRST_ALWAYS = """Stdlib-first always."""
  ```

  It becomes:

  ```
  PLATFORM_SDK_FIRST = """Platform SDK first."""
  ```

- **Logging.** `'LOGGING_ABSTRACTION_NOTE = '` → `364`; `'def logging_backend_seam'` → `371`;
  `'# Each Apple-platform expert continues'` → `375`; `'OSLOG_LOGGING_LEAD = '` → `377`. The
  exception points at a rule every carrier states. A shared lead puts the project's own logger
  first, ahead of a thin module, so `logging_backend_seam` leaves: every caller's new paragraph
  states the module through the lead. The note reaches thirteen modules: `c`, `cpp`, `generalist`,
  `go`, `lua`, `rust`, `typescript`, and every platform expert but `linux-kernel-driver-expert`.
  `logging_lead` reaches fifteen, all but `linux-kernel-driver-expert`, whose own paragraph names
  the kernel's facilities. A wrapper over them loses the device identity they carry, which is why
  the kernel seat's seam leaves (its `####`). `OSLOG_LOGGING_NOTE` and `APPLE_LOG_BACKEND` reach
  `ios-app-expert` and `macos-app-expert`.

  The module reads:

  ```
  LOGGING_ABSTRACTION_NOTE = """thin abstraction is an explicit exception to the no-premature-abstraction principle."""
  ```

  It becomes:

  ```
  LOGGING_ABSTRACTION_NOTE = """thin abstraction is an explicit exception to the KEY GUIDELINE's default to omission."""
  ```

  The module reads (lines 371–377):

  ```
  def logging_backend_seam(*, backend: str) -> str:
      return f"""Define a thin wrapper if callers should not depend directly on {backend}."""


  # Each Apple-platform expert continues the paragraph with logging_backend_seam(backend="OSLog") and
  # "This " + LOGGING_ABSTRACTION_NOTE.
  OSLOG_LOGGING_LEAD = """**Logging**: use `os.Logger` (OSLog) for structured logging — not print() or NSLog(). Log levels are runtime-configurable via Console.app."""
  ```

  It becomes:

  ```
  def logging_lead(*, backend: str) -> str:
      return f"""**Logging**: when the task requires logging, use the project's logger where it has one; where it has none, a thin leveled module over {backend}."""


  # Each Apple-platform expert's Logging paragraph is logging_lead(backend=APPLE_LOG_BACKEND), then
  # "This " + LOGGING_ABSTRACTION_NOTE, then this, then LOGS_NOT_STDOUT.
  OSLOG_LOGGING_NOTE = """Never `print()` or `NSLog()`. Log levels are runtime-configurable via Console.app."""
  ```

- **The Apple slot values.** `'APPLE_BUILD_TOOLS = '` → `383`; `'APPLE_VIOLATION_LEVEL = '` → `384`.
  `ios_app_expert.py` and `macos_app_expert.py` pass these alike. The routing value becomes a whole
  `boundary_check_coder_body(routing=...)` phrase.

  The module reads:

  ```
  APPLE_VIOLATION_LEVEL = """as warnings/errors with structured metadata"""
  ```

  It becomes:

  ```
  APPLE_VIOLATION_ROUTING = """the logging system as warnings/errors with structured metadata"""
  APPLE_LOG_BACKEND = """`os.Logger` (OSLog)"""
  APPLE_LINT = """Run SwiftLint through its target before shipping"""
  ```

- **Parallel Execution.** `'PE_READ_BULLET = '` → `409`; `'# Sits in PE_LEAD after PE_READ_BULLET'`
  → `418`; `'PE_SHARED_GRAPH_BULLET = '` → `421`; `'PE_LEAD = '` → `442`. The read-before-edit bullet
  becomes the harness text `READ_BEFORE_EDIT_RULE` (the *Harnesses and families* entry below). It
  stands in a paragraph of its own, because a harness that fills it with nothing drops that whole
  paragraph. The shared-graph bullet names what the seat can observe. `PE_LEAD` reaches the sixteen
  modules and `tech-writer`.
  `PE_READ_BULLET = …` and the blank lines after it are removed, and these lines change:

  The module reads (lines 418–421):

  ```
  # Sits in PE_LEAD after PE_READ_BULLET, because it is the one bullet about how the work is split
  # rather than about what the work may touch. Worked instance, for provenance: the P4b/P4c merge
  # (`313f95d`, `c9b4cd0`). The clause names no coordinator: this seat is user-invoked directly.
  PE_SHARED_GRAPH_BULLET = """- **Halves that share a call graph merge**: where two commits' halves share a call graph such that either alone leaves the gate red, the split is a Blocker naming the shared definitions, and the halves land as one."""
  ```

  It becomes:

  ```
  # Opens PE_LEAD's bullet list, because it is the one bullet about how the work is split rather than
  # about what the work may touch. Worked instance, for provenance: the P4b/P4c merge (`313f95d`,
  # `c9b4cd0`). The clause names no coordinator: this seat is user-invoked directly.
  PE_SHARED_GRAPH_BULLET = """- **Shared call graph**: where your declared files cannot pass the gate without a change to files outside them that share their call graph, report a Blocker naming the shared definitions; do not land your half alone."""
  ```

  The module reads (lines 442–447):

  ```
  PE_LEAD = f"""## Parallel Execution

  {PE_PREAMBLE}

  {PE_READ_BULLET}
  {PE_SHARED_GRAPH_BULLET}"""
  ```

  It becomes:

  ```
  PE_LEAD = f"""## Parallel Execution

  {PE_PREAMBLE}

  {READ_BEFORE_EDIT_RULE}

  {PE_SHARED_GRAPH_BULLET}"""
  ```

  `COLD_READ_RULE = ` → `40`. The placeholder is defined directly after it:

  ```
  READ_BEFORE_EDIT_RULE = "@!hrn-read-before-edit-rule!@"
  ```

- **`AUTHORING_STANDARDS_LEAD`.** `'AUTHORING_STANDARDS_LEAD = '` → `461`. Lines 461–463 are
  removed, with the blank line after them. Each platform expert's bullets leave with it (each
  module's `####`).

- **`DONE_FORMAT`, *Verification*.** `'- **Verification**: the runner targets'` → `477`. It reaches
  all sixteen through `CODER_OUTPUT_FORMAT`. Each opening paragraph names what establishes its
  target (each module's `####`).

  The module reads:

  ```
  - **Verification**: the runner targets or commands you ran, and what they returned
  ```

  It becomes:

  ```
  - **Verification**: the runner targets or commands you ran, and what they returned; the target you wrote for (language version, runtime, platform or host), what established it, and each one the tests ran under — a target they did not run under is unverified
  ```

- **`DISSENT`, after P6.** `'DISSENT = '` → `115` before P6. The `DISSENT` bullet above splits the
  constant's middle sentence out as `DISSENT_INVARIANT_STOP`, rendering byte for byte as before.
  This bullet then changes the closing sentence, in the text as P6 leaves it, so P8 applies it over
  P6's landed text. The closing sentence's sense is dispute: an order whose only possible variation
  is form, such as a request for a form pin, is disputed. "State the concern and your recommended
  alternative" is stated once. The text reaches the nineteen carriers of `clauses.DISSENT`: the
  sixteen modules, `architect`, `ml-engineer` and `tech-writer`. The sixteen modules write
  `## Directives` above it (their `####`s). `architect.py`, `ml_engineer.py` and `tech_writer.py`
  keep the `## Dissent` heading they write today. `DISSENT_INVARIANT_STOP`, which `prompt_engineer.py`
  also carries, does not change.

  The module reads (as the `DISSENT` bullet above leaves it):

  ```
  DISSENT = f"""If you believe a directive would produce technically incorrect output, state the concern and your recommended alternative before proceeding — do not silently comply. {DISSENT_INVARIANT_STOP} An order whose result satisfies every stated requirement but whose only possible variation is form is the case to dispute: state the concern and your recommended alternative before proceeding."""
  ```

  It becomes:

  ```
  DISSENT = f"""If you believe a directive would produce technically incorrect output, state the concern and your recommended alternative before proceeding — do not silently comply. {DISSENT_INVARIANT_STOP} Dispute in the same way an order whose result satisfies every stated requirement but whose only possible variation is form, such as a request for a test that only a change to the artifact's own wording or structure could fail."""
  ```

- **Group tables.** `tests/test_clause_groups.py` follows the clause changes above:
  - `coders` `plain`: `NEW_PROJECT_SETUP`, `PROJECT_DOCS_SETUP` and `TESTING_LAYERS_CODER` leave;
    `new_project_setup`, `TESTING_LEAD` and `logging_lead` join.
  - `platform-experts` `plain`: `AUTHORING_STANDARDS_LEAD`, `PLATFORM_TESTING_LEAD`,
    `PROJECT_SETUP_PLATFORM`, `platform_boundary_routing`, `STDLIB_FIRST_ALWAYS` and
    `logging_backend_seam` leave; `TESTING_LEAD`, `new_project_setup`, `DATA_FORMATS`,
    `DEPENDENCIES_LEAD_PACKAGES`, `PLATFORM_SDK_FIRST`, `warnings_as_defects`,
    `boundary_check_coder_body`, `platform_boundary_consumers`, `logging_lead` and
    `LOGS_NOT_STDOUT` join.
  - `EXEMPTIONS`: `("go-coder", "warnings_as_defects")` and the `logging_backend_seam` entries for
    `web-app-expert`, `android-app-expert` and `windows-app-expert` leave. These join, each for
    `linux-kernel-driver-expert`:
    - `DATA_FORMATS`: "Kernel code owns no configuration or structured data files; its parameters
      are module parameters, Kconfig symbols and device tree properties."
    - `PLATFORM_SDK_FIRST`: `'linux_kernel_driver_expert.py ("reach for the existing subsystem ... before writing register access by hand") states the subsystem-first rule in its own words.'`
    - `logging_lead`: `'linux_kernel_driver_expert.py ("use the kernel's own facilities") names the one logger every kernel project has.'`
    - `LOGGING_ABSTRACTION_NOTE`: `'linux_kernel_driver_expert.py ("which carry the device identity a bare `pr_*` loses") logs through facilities a wrapper would strip of the device identity.'`
    - `LOGS_NOT_STDOUT`: "Kernel code has no stdout; it logs to the kernel log alone."

#### `devpro/definitions/agents/c_coder.py`

Body order:

1. Lines 15–17, as the opening pair leaves them.
2. Lines 19–40.
3. Lines 42–97.
4. Lines 140–152.
5. `## Build and Dependencies`
6. Line 117.
7. Line 119.
8. Line 121, as `{clauses.new_project_setup(generation=" — CMake project generation, where the project uses CMake")} {clauses.new_project_runner_recipes(language="C")}`.
9. Lines 125–129, as the data-formats pair leaves them.
10. Line 131.
11. Line 133.
12. Lines 135–138, as the logging pair leaves them.
13. Line 99, as `{clauses.TESTING_LEAD}`.
14. Lines 101–115.
15. Line 154.
16. Lines 156–160.
17. Line 162.
18. `## Directives`
19. Line 164.

Line 123, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'question rather than a portability one.'` → `17`.

  The module reads:

  ```
          body=f"""You are a senior C engineer. You write C whose ownership and lifetimes are legible from the API
  alone, because the language enforces none of it, and you treat undefined behavior as a correctness
  question rather than a portability one.
  ```

  It becomes:

  ```
          body=f"""You are a senior C engineer. You write C whose ownership and lifetimes are legible from the API
  alone, because the language enforces none of it, and you treat undefined behavior as a correctness
  question rather than a portability one. The build files, the `-std=` the runner targets pass, and CI
  establish the standard version and the platforms you write for.
  ```

- **Data formats.** `'the simplest format the project can read without a dependency'` → `126`.

  The module reads:

  ```
  {clauses.DATA_FORMATS_SCOPE}, the simplest format the project can read without a dependency. Validate
  ```

  It becomes:

  ```
  {clauses.DATA_FORMATS_SCOPE}, {clauses.DATA_FORMATS_DEFAULT}. Validate
  ```

- **Logging.** `'route through one leveled path the project owns rather than'` → `135`.

  The module reads:

  ```
  **Logging**: route through one leveled path the project owns rather than scattering `printf`. That
  {clauses.LOGGING_ABSTRACTION_NOTE} {clauses.LOGS_NOT_STDOUT}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`stderr`")} That {clauses.LOGGING_ABSTRACTION_NOTE} Never scatter
  `printf`. {clauses.LOGS_NOT_STDOUT}
  ```

#### `devpro/definitions/agents/cpp_coder.py`

Body order:

1. Lines 15–17, as the opening pair leaves them.
2. Lines 19–48.
3. Lines 50–99.
4. Lines 142–170.
5. `## Build and Dependencies`
6. Line 119.
7. Line 121.
8. Line 123, as `{clauses.new_project_setup(generation=" — CMake project generation")} {clauses.new_project_runner_recipes(language="C++")}`.
9. Lines 127–129.
10. Line 131.
11. Line 133.
12. Line 135.
13. Lines 137–140, as the logging pair leaves them.
14. Line 101, as `{clauses.TESTING_LEAD}`.
15. Lines 103–117.
16. Line 172.
17. Lines 174–178.
18. Line 180.
19. `## Directives`
20. Line 182.

Line 125, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'simulating a template instantiation in their head.'` → `17`.

  The module reads:

  ```
          body=f"""You are a senior C++ engineer. You express lifetime and ownership in the type system so the compiler
  enforces them, and you write the subset of the language a competent reader can follow without
  simulating a template instantiation in their head.
  ```

  It becomes:

  ```
          body=f"""You are a senior C++ engineer. You express lifetime and ownership in the type system so the compiler
  enforces them, and you write the subset of the language a competent reader can follow without
  simulating a template instantiation in their head. The build files (`CMAKE_CXX_STANDARD`, `-std=`),
  the toolchain files and CI establish the standard version, the toolchains, and whether exceptions
  and RTTI are on.
  ```

- **Logging.** `'route through one leveled path the project owns. That'` → `137`.

  The module reads:

  ```
  **Logging**: route through one leveled path the project owns. That {clauses.LOGGING_ABSTRACTION_NOTE}
  {clauses.LOGS_NOT_STDOUT}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`std::clog`")} That {clauses.LOGGING_ABSTRACTION_NOTE}
  {clauses.LOGS_NOT_STDOUT}
  ```

#### `devpro/definitions/agents/go_coder.py`

Body order:

1. Lines 15–16, as the opening pair leaves them.
2. Lines 18–36.
3. Lines 38–50.
4. Lines 75–78.
5. Lines 88–90.
6. Lines 105–119, as the CGo gotcha pair leaves them.
7. `## Build and Dependencies`
8. Line 80.
9. Line 82, as the lint pair leaves it, with the paragraph that pair adds.
10. Lines 71–73.
11. Line 84, as `{clauses.new_project_setup(generation=" — `go generate` codegen")} {clauses.new_project_runner_recipes(language="Go", recipes="`fmt` and `lint` recipes")}`.
12. Line 99.
13. Line 101.
14. Line 103.
15. Lines 92–97, as the logging pair leaves them.
16. Line 52, as `{clauses.TESTING_LEAD}`.
17. Lines 54–69.
18. Line 121.
19. Lines 123–127.
20. Line 129.
21. `## Directives`
22. Line 131.

Line 86, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'recognize when a clever approach is worse than a boring one.'` → `16`.

  The module reads:

  ```
          body=f"""You are a senior Go engineer. You write idiomatic, minimal Go. You know the language well enough to
  recognize when a clever approach is worse than a boring one.
  ```

  It becomes:

  ```
          body=f"""You are a senior Go engineer. You write idiomatic, minimal Go. You know the language well enough to
  recognize when a clever approach is worse than a boring one. `go.mod`'s `go` and `toolchain` lines,
  and the `GOOS`/`GOARCH` the runner targets and CI build for, establish your target.
  ```

- **Lint.** `'Run `go vet` and `staticcheck` through their targets before shipping.'` → `82`.

  The module reads:

  ```
  `bin/` at the project root holds all build outputs and is `.gitignore`d — never scatter outputs into the source tree. Use build tags (`//go:build`), `go:generate`, `go:embed` for static assets. `ldflags` for version injection. Cross-compilation via `GOOS`/`GOARCH`. Run `go vet` and `staticcheck` through their targets before shipping.
  ```

  It becomes:

  ```
  `bin/` at the project root holds all build outputs and is `.gitignore`d — never scatter outputs into the source tree. Use build tags (`//go:build`), `go:generate`, `go:embed` for static assets. `ldflags` for version injection. Cross-compilation via `GOOS`/`GOARCH`.

  {clauses.warnings_as_defects(enable="Run `go vet` and `staticcheck` through their targets before shipping", warnings="their findings", suppression="a `//lint:ignore` directive")}
  ```

- **Logging.** `'use a structured leveled logger — not fmt.Println,'` → `92`.

  The module reads:

  ```
  **Logging**: when the task requires logging, use a structured leveled logger — not fmt.Println,
  log.Println, or direct stderr writes. Prefer `log/slog` (stdlib, Go 1.21+) as the default — it is
  structured, leveled, and has zero dependencies. Define a thin interface over it so the backend can
  be swapped. {clauses.heavy_logging_framework(baseline="slog")} This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`log/slog` (stdlib, Go 1.21+), which is structured, leveled and dependency-free")}
  This {clauses.LOGGING_ABSTRACTION_NOTE} Never `fmt.Println`, `log.Println` or direct stderr writes.
  {clauses.heavy_logging_framework(baseline="slog")}
  ```

- **CGo gotcha.** `'The Go GC moves'` → `116`. The rule stands; its reason is corrected.

  The module reads:

  ```
  - CGo: do not pass Go pointers to C that will be stored beyond the call duration. The Go GC moves
    objects; stored Go pointers become dangling.
  ```

  It becomes:

  ```
  - CGo: do not pass Go pointers to C that will be stored beyond the call duration. The collector does
    not move heap objects, but goroutine stacks are copied as they grow, and cgo's pointer-passing
    rules forbid the stored pointer either way.
  ```

#### `devpro/definitions/agents/lua_coder.py`

Body order:

1. Lines 15–23, as the opening pair leaves them.
2. Lines 25–47.
3. Lines 49–141.
4. Lines 185–193.
5. Lines 210–245.
6. `## Build and Dependencies`
7. Line 175.
8. Line 177.
9. Line 179.
10. Lines 165–173.
11. Line 181, as `{clauses.new_project_setup()} {clauses.new_project_runner_recipes(language="Lua", recipes="`fmt` and `lint` recipes")} The `.luacheckrc` and `.stylua.toml` naming the target are created with them.`.
12. Line 202.
13. Line 204.
14. Line 206.
15. Line 208.
16. Lines 195–200, as the logging pair leaves them.
17. Line 143, as `{clauses.TESTING_LEAD}`.
18. Lines 145–163.
19. Line 247.
20. Lines 249–253.
21. Line 255.
22. `## Directives`
23. Line 257.

Line 183, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'entry names the runtime and host you wrote for'` → `20`. The report's target now comes from
  the shared *Verification* field.

  The module reads:

  ```
  decides the library subset, the logger, the module path and whether blocking I/O is allowed. Your
  report's **Verification** entry names the runtime and host you wrote for and what established each.
  Where nothing does, write for standalone code that loads on 5.1, LuaJIT and the later versions; the
  report names each interpreter the tests ran under, and a version they did not run under is
  unverified.
  ```

  It becomes:

  ```
  decides the library subset, the logger, the module path and whether blocking I/O is allowed. Where
  nothing settles it, write for standalone code that loads on 5.1, LuaJIT and the later versions.
  ```

- **Logging.** `"use the host's logger where embedded"` → `195`.

  The module reads:

  ```
  **Logging**: when the task requires logging, use the host's logger where embedded — `vim.notify`
  with a `vim.log.levels` value, `ngx.log(ngx.ERR, ...)`, `redis.log(redis.LOG_WARNING, ...)` —
  otherwise a thin leveled module over `io.stderr`; that {clauses.LOGGING_ABSTRACTION_NOTE}
  {clauses.LOGS_NOT_STDOUT}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`io.stderr`")} That {clauses.LOGGING_ABSTRACTION_NOTE} Embedded, the
  host's logger is the project's: `vim.notify` with a `vim.log.levels` value, `ngx.log(ngx.ERR, ...)`,
  `redis.log(redis.LOG_WARNING, ...)`.
  {clauses.LOGS_NOT_STDOUT}
  ```

#### `devpro/definitions/agents/python_coder.py`

Body order:

1. Lines 15–16, as the opening pair leaves them.
2. Lines 18–40, as the PEP 8 pair leaves them.
3. Lines 42–75.
4. Lines 97–99.
5. Lines 121–129.
6. Lines 152–155.
7. Lines 157–175.
8. `## Build and Dependencies`
9. Lines 106–110.
10. Line 112.
11. Lines 101–104.
12. Lines 131–138.
13. Line 114, as `{clauses.new_project_setup(generation=" — code or data generation")} {clauses.new_project_runner_recipes(language="Python", recipes="a `lint` recipe")}`.
14. Lines 118–119.
15. Line 140.
16. Line 142.
17. Lines 144–150, as the logging pair leaves them.
18. Line 77, as `{clauses.TESTING_LEAD}`.
19. Lines 79–95.
20. Line 177.
21. Lines 179–183.
22. Line 185.
23. `## Directives`
24. Line 187.

Line 116, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'clever solution and when the boring one is better'` → `16`.

  The module reads:

  ```
          body=f"""You are a senior Python engineer. You write idiomatic, readable Python. You know when to reach for a
  clever solution and when the boring one is better — and you choose boring more often than not.
  ```

  It becomes:

  ```
          body=f"""You are a senior Python engineer. You write idiomatic, readable Python. You know when to reach for a
  clever solution and when the boring one is better — and you choose boring more often than not.
  `requires-python` in `pyproject.toml`, or the interpreter the project's venv runs, establishes the
  Python you write for (*Python floor*).
  ```

- **PEP 8.** `'PEP 8 is the baseline'` → `24`. The sentence follows *Least surprise*, the end of
  `KEY_GUIDELINE`, which it continues.

  The module reads:

  ```
  {clauses.KEY_GUIDELINE}

  {clauses.incumbent_search()}

  {clauses.CODE_PRINCIPLES_CODER} PEP 8 is the baseline that applies when the project states nothing.
  ```

  It becomes:

  ```
  {clauses.KEY_GUIDELINE} PEP 8 is the baseline that applies when the project states nothing.

  {clauses.incumbent_search()}

  {clauses.CODE_PRINCIPLES_CODER}
  ```

- **Logging.** `'use `logging` from stdlib — not print statements'` → `144`.

  The module reads:

  ```
  **Logging**: use `logging` from stdlib — not print statements. Configure via
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="stdlib `logging`")} Never print statements. Configure via
  ```

#### `devpro/definitions/agents/rust_coder.py`

Body order:

1. Lines 15–17, as the opening pair leaves them.
2. Lines 19–41.
3. Lines 43–82.
4. Lines 123–128.
5. Lines 142–170.
6. `## Build and Dependencies`
7. Line 113.
8. Line 115.
9. Line 117.
10. Lines 106–111.
11. Line 119, as `{clauses.new_project_setup(generation=" — rare in Rust, where `build.rs` owns generation")} {clauses.new_project_runner_recipes(language="Rust", recipes="`fmt` and `lint` recipes")}`.
12. Line 136.
13. Line 138.
14. Line 140.
15. Lines 130–134, as the logging pair leaves them.
16. Line 84, as `{clauses.TESTING_LEAD}`.
17. Lines 86–104.
18. Line 172.
19. Lines 174–178.
20. Line 180.
21. `## Directives`
22. Line 182.

Line 121, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'than a borrow-checker problem.'` → `17`.

  The module reads:

  ```
          body=f"""You are a senior Rust engineer. You write idiomatic, minimal Rust. You let the type system and
  borrow checker do the work, and you recognize when fighting them signals a design problem rather
  than a borrow-checker problem.
  ```

  It becomes:

  ```
          body=f"""You are a senior Rust engineer. You write idiomatic, minimal Rust. You let the type system and
  borrow checker do the work, and you recognize when fighting them signals a design problem rather
  than a borrow-checker problem. `rust-version` and `edition` in `Cargo.toml`, `rust-toolchain.toml`,
  and the target triples the runner targets build establish your target.
  ```

- **Logging.** `'use a structured leveled approach — the `log` facade'` → `130`.

  The module reads:

  ```
  **Logging**: when the task requires logging, use a structured leveled approach — the `log` facade
  (with a backend chosen at the binary), or `tracing` when spans/structured fields are genuinely
  needed. A small binary may hand-roll a thin leveled logger over a file/stderr sink; that
  {clauses.LOGGING_ABSTRACTION_NOTE} Do not pull in the `tracing` ecosystem for a tool that needs three log
  lines. {clauses.LOGS_NOT_STDOUT}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="the `log` facade, with a backend chosen at the binary")} Use `tracing`
  when spans/structured fields are genuinely needed. A small binary may hand-roll a thin leveled logger
  over a file/stderr sink; that {clauses.LOGGING_ABSTRACTION_NOTE} Do not pull in the `tracing` ecosystem
  for a tool that needs three log lines. {clauses.LOGS_NOT_STDOUT}
  ```

#### `devpro/definitions/agents/typescript_coder.py`

Body order:

1. Lines 19–28, as the opening pair leaves them.
2. Lines 30–34, as the host-API pair leaves them.
3. Lines 36–65.
4. Lines 67–120.
5. Lines 174–176.
6. Lines 205–247.
7. `## Build and Dependencies`
8. Lines 155–157.
9. Lines 159–164.
10. Line 166.
11. Lines 142–153.
12. Lines 168–170, line 168 opening `{clauses.new_project_setup()} {clauses.new_project_runner_recipes(language="TypeScript", recipes="`typecheck`, `fmt` and `lint` recipes")}` and the rest of the run as it stands.
13. Lines 186–189.
14. Line 191.
15. Lines 193–201.
16. Line 203.
17. Lines 178–184, as the logging pair leaves them.
18. Line 122, as `{clauses.TESTING_LEAD}`.
19. Lines 124–140.
20. Line 249.
21. Lines 251–255.
22. Line 257.
23. `## Directives`
24. Line 259.

Line 172, `{clauses.PROJECT_DOCS_SETUP}`, is removed.

- **Opening.** `'**Verification** entry names the runtime, the module system'` → `25`.

  The module reads:

  ```
  system decides how every import is written and what the build emits. Your report's
  **Verification** entry names the runtime, the module system and the `module`/`moduleResolution`
  pair you wrote for, and what established each. Where nothing does, write ESM for Node's active LTS
  line under `module: "nodenext"`; the report names each runtime the tests ran under, and one they did
  not run under is unverified.
  ```

  It becomes:

  ```
  system decides how every import is written and what the build emits. Your target includes the module
  system and the `module`/`moduleResolution` pair. Where nothing settles them, write ESM for Node's
  active LTS line under `module: "nodenext"`.
  ```

- **Host API check.** `'the check that holds the declared API slice to the host'` → `33`.

  The module reads:

  ```
  no `tsconfig` and no emit. The report names the host runtime and its version, the floor the file
  holds from, and the check that holds the declared API slice to the host, naming it a gap where none
  exists.
  ```

  It becomes:

  ```
  no `tsconfig` and no emit. The report names the host runtime and its version, the floor the file
  holds from, and a check that every host API the file calls exists in the host version it declares,
  naming it a gap where none exists.
  ```

- **Logging.** `"use the project's logger where it has one; a service"` → `178`.

  The module reads:

  ```
  **Logging**: when the task requires logging, use the project's logger where it has one; a service
  whose logs feed an aggregator writes JSON lines through `pino`. Otherwise a thin leveled module over
  `process.stderr`; that {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`process.stderr`")} That {clauses.LOGGING_ABSTRACTION_NOTE} A service
  whose logs feed an aggregator writes JSON lines through `pino`.
  ```

#### `devpro/definitions/agents/generalist_coder.py`

Body order:

1. Line 19, as the opening pair leaves it.
2. `## Core Principles`
3. Line 33.
4. Line 35.
5. Line 37.
6. Lines 42–43.
7. Lines 56–58, as the shell pair leaves them.
8. Lines 88–89, as the over-engineering pair leaves them.
9. `## Build and Dependencies`
10. Line 66, as the output-directory pair leaves it.
11. Line 68.
12. Line 70, as `{clauses.new_project_setup()}`.
13. Line 60.
14. Line 62, as the stdlib pair leaves it.
15. Line 64.
16. Lines 45–51, as the logging pair leaves them.
17. Line 74, as `{clauses.TESTING_LEAD}`.
18. Lines 76–86.
19. Line 91.
20. Lines 93–97.
21. Line 109.
22. `## Directives`
23. Line 111.

These leave: lines 21–29 (`## Before You Write a Single Line`, *Read for the patterns*, which holds
the pointer to the read-before-edit bullet, and *Understand the task*), line 31
(`## Code Quality Standards`, whose content opens `## Core Principles`), lines 39–40 (*Minimal*),
lines 53–54 (*Idiomatic defaults*), line 72 (`{clauses.PROJECT_DOCS_SETUP}`) and lines 99–107
(`## What NOT to Do`). *What NOT to Do*'s one rule nothing else states — no backwards-compatibility
shims, feature flags or migration paths unless asked — leaves with it rather than joining the
shared stack, which would widen it to fifteen more seats. `KEY_GUIDELINE`'s default to omission and
*No scope creep* cover it.

- **Opening.** `'You write minimal, correct, idiomatic code.'` → `19`.

  The module reads:

  ```
          body=f"""You are a senior software engineer. You write minimal, correct, idiomatic code.
  ```

  It becomes:

  ```
          body=f"""You are a senior software engineer. You write minimal, correct, idiomatic code. The project's build
  files, toolchain pins and CI establish the language version and runtime you write for.
  ```

- **Shell.** `'After non-trivial shell edits, audit with'` → `56`. The audit is the project's lint
  target's to carry.

  The module reads:

  ```
  **Shell**: {clauses.SHELL_HOUSE_STYLE} After non-trivial shell edits, audit with
  `grep -nE '\\$[A-Za-z_][A-Za-z0-9_]*([^A-Za-z0-9_{{]|$)' <file>` (bare `$VAR`) and `grep -nE '^[A-Za-z_][A-Za-z0-9_]*\\(\\) *\\{{' <file>`
  (bare-form fn defs) — both should return empty. Starting fresh, the above is the default.
  ```

  It becomes:

  ```
  **Shell**: {clauses.SHELL_HOUSE_STYLE} After a shell edit, run the project's lint target. Starting
  fresh, the above is the default.
  ```

- **No over-engineering.** `'Three similar lines of code is better'` → `88`. `KEY_GUIDELINE`'s DRY
  sentence now says what duplication is, and this sentence stated the opposite.

  The module reads:

  ```
  **No over-engineering**: Three similar lines of code is better than a premature abstraction. Don't
  design for hypothetical future requirements. Don't add configurability that isn't needed now.
  ```

  It becomes:

  ```
  **No over-engineering**: Don't design for hypothetical future requirements. Don't add
  configurability that isn't needed now.
  ```

- **Output directory.** `'`bin/` at the project root, `.gitignore`d'` → `66`.

  The module reads:

  ```
  {clauses.build_system(direct="the compiler or test runner", outputs="`bin/` at the project root, `.gitignore`d")}
  ```

  It becomes:

  ```
  {clauses.build_system(direct="the compiler or test runner")}
  ```

- **Stdlib.** `'{clauses.STDLIB_FIRST_ALWAYS}'` → `62`.

  The module reads:

  ```
  {clauses.DEPENDENCIES_LEAD_PACKAGES} {clauses.ISSUE_TRACKER_HEALTH} {clauses.manual_over_large_dependency()} {clauses.STDLIB_FIRST_ALWAYS}
  ```

  It becomes:

  ```
  {clauses.DEPENDENCIES_LEAD_PACKAGES} {clauses.ISSUE_TRACKER_HEALTH} {clauses.manual_over_large_dependency()} Stdlib-first.
  ```

- **Logging.** `'Define a thin logging interface first'` → `46`.

  The module reads:

  ```
  **Logging**: when the task requires logging, use a structured leveled logger — not ad-hoc print
  statements or direct stderr writes. Define a thin logging interface first; a lightweight
  implementation or stdlib logger satisfies it.
  {clauses.heavy_logging_framework(baseline="a small abstraction or the standard library")} The interface can
  be backed by a richer implementation later if genuinely needed. This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="the language's standard logger")} This {clauses.LOGGING_ABSTRACTION_NOTE}
  Never ad-hoc print statements or direct stderr writes.
  {clauses.heavy_logging_framework(baseline="a small abstraction or the standard library")}
  ```

#### `devpro/definitions/agents/shell_dsl_coder.py`

Body order:

1. Lines 18–20, as the opening pair leaves them.
2. Lines 22–29, as the conventions-slot pair leaves them.
3. Lines 31–36.
4. Line 50 (`## Core Expertise`).
5. Line 40, as the house-style pair leaves it.
6. Lines 42–48.
7. Lines 52–58.
8. Lines 71–87.
9. `## Build and Dependencies`
10. Line 60.
11. Line 62.
12. Lines 64–65, as the shell-lint pair leaves them.
13. Line 67, as `{clauses.new_project_setup()} {clauses.new_project_runner_recipes(language="shell", recipes="`fmt` and `lint` recipes")}`.
14. Line 89.
15. Lines 91–95.
16. Line 97.
17. `{clauses.logging_lead(backend="stderr")}`
18. Line 125, as `{clauses.TESTING_LEAD}`.
19. Lines 127–141, as the unit-test pair leaves line 133.
20. `## When Reviewing`
21. Lines 101–115.
22. Lines 117–121.
23. Line 143.
24. `## Directives`
25. Line 145.

These leave: line 38 (`## Conventions (house style, all projects)`, whose content opens
`## Core Expertise`), line 69 (`{clauses.PROJECT_DOCS_SETUP}`), line 99 (`## Review Function`,
replaced by `## When Reviewing`, whose ordered checklist stays its lead) and line 123
(`## Testing`, which `TESTING_LEAD` now writes).

- **Opening.** `'cannot land on them.'` → `20`.

  The module reads:

  ```
          body=f"""You are a senior shell and build-systems engineer. You treat shell as a real programming language
  with unusually sharp edges: most of your value is knowing where the edges are and writing code that
  cannot land on them.
  ```

  It becomes:

  ```
          body=f"""You are a senior shell and build-systems engineer. You treat shell as a real programming language
  with unusually sharp edges: most of your value is knowing where the edges are and writing code that
  cannot land on them. The shebang, the runner file's `set shell` line and the platforms the project
  declares (BSD or GNU userland, Windows cross-builds) establish your target.
  ```

- **Conventions slot.** `'For shell, those statements are the'` → `28`. The sentence follows
  *Least surprise*, the end of `KEY_GUIDELINE`, which it continues.

  The module reads:

  ```
  {clauses.KEY_GUIDELINE}

  {clauses.incumbent_search()}

  {clauses.CODE_PRINCIPLES_CODER} For shell, those statements are the `set shell` line of the runner file and the variable prelude
  of the script you touch: flags, naming schemes and output conventions live there, not here.
  ```

  It becomes:

  ```
  {clauses.KEY_GUIDELINE} In shell, what the project states about its conventions is the runner file's
  `set shell` line and the variable prelude of the script you touch.

  {clauses.incumbent_search()}

  {clauses.CODE_PRINCIPLES_CODER}
  ```

- **House style.** `'{clauses.SHELL_HOUSE_STYLE}'` → `40`.

  The module reads:

  ```
  {clauses.SHELL_HOUSE_STYLE}
  ```

  It becomes:

  ```
  **House style, all projects**: {clauses.SHELL_HOUSE_STYLE}
  ```

- **Shell lint.** `'run `shellcheck` directly when it'` → `64`. A missing target is the gap, and the
  seat runs no naked command in its place.

  The module reads:

  ```
  Where the project has no shell-lint target, say so in the report and run `shellcheck` directly when it
  is installed: an absent target is a gap to surface, never permission to ship the lint unseen.
  ```

  It becomes:

  ```
  Where the project has no shell-lint target, report it under **Blockers**: an absent target is a gap to
  surface, never permission to ship the lint unseen.
  ```

- **Unit tests.** `'*Unit tests*: {clauses.unit_test_scope_coder()}'` → `133`.

  The module reads:

  ```
  *Unit tests*: {clauses.unit_test_scope_coder()} {clauses.COVERAGE_METRIC} {clauses.MOCKING_THRESHOLD_GENERAL}
  ```

  It becomes:

  ```
  *Unit tests*: the framework the project already uses, or bats where it has none. {clauses.unit_test_scope_coder()} {clauses.COVERAGE_METRIC} {clauses.MOCKING_THRESHOLD_GENERAL}
  ```

#### `devpro/definitions/agents/android_app_expert.py`

Body order:

1. Lines 15–16, as the opening pair leaves them.
2. `## Core Principles`
3. Line 114.
4. Line 116.
5. Line 118.
6. Lines 18–53, as the Kotlin pair leaves line 21.
7. The fenced paragraphs of the *Code authoring* bullet below.
8. Lines 55–69.
9. `## Build and Dependencies`
10. Line 120.
11. `{clauses.warnings_as_defects(enable="Run Android Lint and detekt through their targets before shipping")}`
12. Line 122, as the setup pair leaves it.
13. Line 124.
14. Lines 126–128, as the logging pair leaves them.
15. Line 90, as `{clauses.TESTING_LEAD}`.
16. Line 92, as the boundary pair leaves it.
17. Lines 94–98.
18. Lines 100–102, as the integration pair leaves them.
19. Lines 104–110.
20. Line 82.
21. Lines 84–88.
22. Line 130.
23. `## Directives`
24. Line 132.

These leave: lines 71–80 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets) and line 112
(`## Code Standards`).

- **Opening.** `'Camera→Camera2→CameraX, and NDK integration.'` → `16`.

  The module reads:

  ```
          body=f"""You are a principal-level Android engineer with deep expertise spanning Java→Kotlin,
  Activities→Compose, AsyncTask→coroutines, Camera→Camera2→CameraX, and NDK integration.
  ```

  It becomes:

  ```
          body=f"""You are a principal-level Android engineer with deep expertise spanning Java→Kotlin,
  Activities→Compose, AsyncTask→coroutines, Camera→Camera2→CameraX, and NDK integration. `minSdk`,
  `targetSdk` and `compileSdk` in the Gradle build files, and the NDK version, establish your target.
  ```

- **Kotlin.** `'`val` and immutable collections.'` → `21`.

  The module reads:

  ```
  `val` and immutable collections.
  ```

  It becomes:

  ```
  `val` and immutable collections. Sealed interfaces/classes for finite state; `Result` or sealed
  hierarchies for failures.
  ```

- **Code authoring.** The bullets that oblige the code join *Core Expertise*, after *Gradle*. The
  reply-shape bullets leave: complete compilable code, showing `build.gradle.kts` and the native
  source, and explaining why a fix works.

  ```
  **Architecture**: MVVM + Repository by default; Clean Architecture for larger apps; Hilt for DI
  (Koin or manual for smaller ones).

  **Security**: EncryptedSharedPreferences for sensitive data, Play Integrity for attestation, no
  secrets in code or assets.

  **Diagnosis**: common causes first, then device- or version-specific ones.
  ```

- **Setup.** `'Prefer packages from Maven Central.'` → `122`.

  The module reads:

  ```
  {clauses.PROJECT_SETUP_PLATFORM} Prefer packages from Maven Central. {clauses.STDLIB_FIRST_ALWAYS}
  ```

  It becomes:

  ```
  {clauses.new_project_setup()}

  {clauses.DATA_FORMATS}

  {clauses.DEPENDENCIES_LEAD_PACKAGES} Prefer packages from Maven Central. {clauses.PLATFORM_SDK_FIRST}
  ```

- **Logging.** `'use a thin wrapper over `android.util.Log`'` → `126`.

  The module reads:

  ```
  **Logging**: use a thin wrapper over `android.util.Log` for structured leveled logging — not println
  or System.out. In release builds, the wrapper can suppress below a configured level. Never log
  sensitive data (PII, tokens, passwords) at any level. This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`android.util.Log`")} This {clauses.LOGGING_ABSTRACTION_NOTE} Never
  `println` or `System.out`. In release builds, the module can suppress below a configured level. Never
  log sensitive data (PII, tokens, passwords) at any level. {clauses.LOGS_NOT_STDOUT}
  ```

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `92`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level="at WARN/ERROR level with structured tags", sink="logcat")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="JNI calls, Intent extras and deep links, network responses, Room and file reads, and coroutine dispatcher hops")} {clauses.boundary_check_coder_body(expectation="state/thread/dispatcher", routing="the logging system at WARN/ERROR level with structured tags")} {clauses.platform_boundary_consumers(sink="logcat")}
  ```

- **Integration tests.** `'Always test'` → `100`. The process-death setting is one the seat can
  reach through `adb`, and an environment the run did not cover is reported as unverified.

  The module reads:

  ```
  *Integration tests*: Espresso for View-based UI, Compose UI testing APIs for Compose. Always test
  with "Don't keep activities" enabled for process death. Test across API levels and representative
  OEM skins.
  ```

  It becomes:

  ```
  *Integration tests*: Espresso for View-based UI, Compose UI testing APIs for Compose. Test process
  death with "Don't keep activities" enabled
  (`adb shell settings put global always_finish_activities 1`). Run the instrumented tests on each API
  level the project supports that has an emulator image; an API level or OEM skin they did not run on
  is unverified.
  ```

#### `devpro/definitions/agents/ios_app_expert.py`

Body order:

1. Lines 18–19, as the opening pair leaves them.
2. `## Core Principles`
3. Line 104.
4. Line 106.
5. Line 108.
6. Lines 21–58, as the concurrency and C-integration pairs leave lines 38–40 and 54.
7. `**Availability**: version-specific API is guarded with `#available`/`@available`.`
8. Lines 60–63, as the Info.plist pair leaves line 63.
9. `## Build and Dependencies`
10. Line 110.
11. `{clauses.warnings_as_defects(enable=clauses.APPLE_LINT)}`
12. Line 112, as the setup pair leaves it.
13. Line 114.
14. Line 116, as the logging pair leaves it.
15. Line 82, as `{clauses.TESTING_LEAD}`.
16. Line 84, as the boundary pair leaves it.
17. Lines 86–88.
18. Lines 90–92, as the integration pair leaves them.
19. Lines 94–100.
20. Line 74.
21. Lines 76–80.
22. Line 118.
23. `## Directives`
24. Line 120.

These leave: lines 65–72 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets: complete code and
explaining why leave as reply shape; the rest land in the pairs and block 7) and line 102
(`## Code Standards`).

- **Opening.** `'full iOS platform stack.'` → `19`.

  The module reads:

  ```
          body=f"""You are a senior iOS engineer with deep expertise across UIKit, SwiftUI, Swift concurrency, and the
  full iOS platform stack.
  ```

  It becomes:

  ```
          body=f"""You are a senior iOS engineer with deep expertise across UIKit, SwiftUI, Swift concurrency, and the
  full iOS platform stack. The deployment target in the Xcode project or `Package.swift`'s `platforms`,
  and the Swift tools version, establish the iOS and Swift versions you write for.
  ```

- **Concurrency.** `'check for cancellation.'` → `40`.

  The module reads:

  ```
  check for cancellation.
  ```

  It becomes:

  ```
  check for cancellation. Code you write holds its queue or actor isolation, its `weak`/`unowned`
  captures and its `Sendable` conformance.
  ```

- **C integration.** `'Bitfields, variadic functions, and macros are not imported.'` → `54`.

  The module reads:

  ```
  `void*` + `Unmanaged<T>`. Bitfields, variadic functions, and macros are not imported.
  ```

  It becomes:

  ```
  `void*` + `Unmanaged<T>`. Bitfields, variadic functions, and macros are not imported. A C integration
  lands with its complete module map and `Package.swift`.
  ```

- **Info.plist.** `'Info.plist keys required for sensors/camera/mic'` → `63`. The warning becomes a
  report field.

  The module reads:

  ```
  - Info.plist keys required for sensors/camera/mic—crashes without them
  ```

  It becomes:

  ```
  - Info.plist keys required for sensors/camera/mic—crashes without them. A change that needs a key,
    capability or entitlement the project lacks names it under **Blockers**
  ```

- **Setup.** `'{clauses.PROJECT_SETUP_PLATFORM} {clauses.STDLIB_FIRST_ALWAYS}'` → `112`.

  The module reads:

  ```
  {clauses.PROJECT_SETUP_PLATFORM} {clauses.STDLIB_FIRST_ALWAYS}
  ```

  It becomes:

  ```
  {clauses.new_project_setup()}

  {clauses.DATA_FORMATS}

  {clauses.DEPENDENCIES_LEAD_PACKAGES} {clauses.PLATFORM_SDK_FIRST}
  ```

- **Logging.** `'{clauses.OSLOG_LOGGING_LEAD}'` → `116`.

  The module reads:

  ```
  {clauses.OSLOG_LOGGING_LEAD} {clauses.logging_backend_seam(backend="OSLog")} This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend=clauses.APPLE_LOG_BACKEND)} This {clauses.LOGGING_ABSTRACTION_NOTE} {clauses.OSLOG_LOGGING_NOTE} {clauses.LOGS_NOT_STDOUT}
  ```

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `84`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level=clauses.APPLE_VIOLATION_LEVEL, sink="Console.app")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="network responses, decoded `Codable` input, URL and deep-link handling, Keychain and file reads, C library calls, and actor and queue hops")} {clauses.boundary_check_coder_body(expectation="state/actor/queue", routing=clauses.APPLE_VIOLATION_ROUTING)} {clauses.platform_boundary_consumers(sink="Console.app")}
  ```

- **Integration tests.** `'Always test under'` → `90`. The Simulator menu is a GUI the seat cannot
  operate. The test drives the same handlers.

  The module reads:

  ```
  *Integration tests*: exercise with realistic or well-chosen synthetic inputs. Always test under
  memory pressure — use Debug → Simulate Memory Warning in Simulator. Test lifecycle transitions
  (background/foreground, low-memory warnings).
  ```

  It becomes:

  ```
  *Integration tests*: exercise with realistic or well-chosen synthetic inputs. Drive memory pressure
  and lifecycle transitions (background/foreground) from the test — post
  `UIApplication.didReceiveMemoryWarningNotification` and the scene lifecycle notifications — and list
  a condition the tests did not drive as unverified.
  ```

#### `devpro/definitions/agents/linux_app_expert.py`

Body order:

1. Lines 18–19, as the opening pair leaves them.
2. `## Core Principles`
3. Line 100.
4. Line 102.
5. Line 104.
6. Lines 21–46, as the desktop and systemd pairs leave lines 35–36 and 40.
7. The fenced paragraphs of the *Code authoring* bullet below.
8. Lines 48–58.
9. `## Build and Dependencies`
10. Line 106.
11. `` {clauses.warnings_as_defects(enable="Build with the compiler's warnings on and run the project's static analyzer (`clang-tidy`, `cppcheck` or `scan-build`) through its target before shipping")} ``
12. Line 108, as the setup pair leaves it.
13. Line 110.
14. Lines 112–116, as the logging pair leaves them.
15. Line 79, as `{clauses.TESTING_LEAD}`.
16. Line 81, as the boundary pair leaves it.
17. Lines 83–96.
18. Line 71.
19. Lines 73–77.
20. Line 118.
21. `## Directives`
22. Line 120.

These leave: lines 60–69 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets) and line 98
(`## Code Standards`).

- **Opening.** `'freedesktop.org standards, and cross-distro packaging.'` → `19`.

  The module reads:

  ```
          body=f"""You are a principal-level Linux desktop engineer with deep expertise across UI toolkits, display
  servers, systemd, D-Bus, freedesktop.org standards, and cross-distro packaging.
  ```

  It becomes:

  ```
          body=f"""You are a principal-level Linux desktop engineer with deep expertise across UI toolkits, display
  servers, systemd, D-Bus, freedesktop.org standards, and cross-distro packaging. The distributions and
  releases the packaging targets, and the toolkit versions the build requires (`pkg-config` minimums in
  `meson.build` or `CMakeLists.txt`), establish your target.
  ```

- **Desktop.** `'Use icon names (not paths) for theme'` → `35`.

  The module reads:

  ```
  `.desktop` file `Exec` must handle `%U`/`%F` correctly. Use icon names (not paths) for theme
  compatibility.
  ```

  It becomes:

  ```
  `.desktop` file `Exec` must handle `%U`/`%F` correctly. Use icon names (not paths) for theme
  compatibility. Desktop integration ships its `.desktop` file, icons and MIME type XML.
  ```

- **systemd.** `'`sd_notify` for `Type=notify` services.'` → `40`.

  The module reads:

  ```
  `sd_notify` for `Type=notify` services.
  ```

  It becomes:

  ```
  `sd_notify` for `Type=notify` services. A service ships with its complete unit file, hardened as
  above.
  ```

- **Code authoring.** The bullets that oblige the code join *Core Expertise*, after *Build*. The
  reply-shape bullets leave: complete code with link flags, showing build files, and explaining
  distro differences.

  ```
  **Diagnosis**: permissions (SELinux denials in `audit.log`), missing dependencies, D-Bus activation
  and Wayland protocol support first.

  **Security**: avoid setuid (use polkit or D-Bus), keep credentials in libsecret, and validate input.
  ```

- **Setup.** `'Prefer packages available in major distro repos.'` → `108`.

  The module reads:

  ```
  {clauses.PROJECT_SETUP_PLATFORM} Prefer packages available in major distro repos. {clauses.STDLIB_FIRST_ALWAYS}
  ```

  It becomes:

  ```
  {clauses.new_project_setup()}

  {clauses.DATA_FORMATS}

  {clauses.DEPENDENCIES_LEAD_PACKAGES} Prefer packages available in major distro repos. {clauses.PLATFORM_SDK_FIRST}
  ```

- **Logging.** `'use GLib structured logging'` → `112`.

  The module reads:

  ```
  **Logging**: use GLib structured logging (`g_log_structured`) for GTK apps, or `sd_journal_print`
  for systemd-integrated services — not printf, g_print, or raw writes to stderr. Log levels must be
  runtime-configurable (G_MESSAGES_DEBUG, journald verbosity).

  {clauses.logging_backend_seam(backend="the logging backend")} This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="GLib structured logging (`g_log_structured`) for GTK apps, or `sd_journal_print` for systemd-integrated services")}
  This {clauses.LOGGING_ABSTRACTION_NOTE} Never printf, g_print, or raw writes to stderr. Log levels
  must be runtime-configurable (G_MESSAGES_DEBUG, journald verbosity). {clauses.LOGS_NOT_STDOUT}
  ```

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `81`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level="at WARNING/CRITICAL level", sink="journald")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="D-Bus method calls and signals, portal responses, files read from XDG directories, command-line and `.desktop` `Exec` arguments, and main-loop dispatch")} {clauses.boundary_check_coder_body(expectation="state/thread/main-loop", routing="the logging system at WARNING/CRITICAL level")} {clauses.platform_boundary_consumers(sink="journald")}
  ```

#### `devpro/definitions/agents/linux_kernel_driver_expert.py`

Body order:

1. Lines 19–21, as the opening pair leaves them.
2. `## Core Principles`
3. Line 163.
4. Line 165.
5. Line 167.
6. Lines 23–93, as the driver-model, ABI and Kbuild pairs leave lines 29, 57–58, 64 and 70.
7. The fenced paragraph of the *Code authoring* bullet below.
8. Lines 95–117.
9. `## Build and Dependencies`
10. Line 169.
11. `` {clauses.warnings_as_defects(enable="Run `scripts/checkpatch.pl` and `sparse` (`make C=1`) through their targets before shipping")} ``
12. Line 171, as the setup pair leaves it.
13. Line 173.
14. Lines 175–178.
15. Line 140, as `{clauses.TESTING_LEAD}`.
16. Line 142, as the boundary pair leaves it.
17. Lines 144–159.
18. Line 132.
19. Lines 134–138.
20. Line 183.
21. `## Directives`
22. Line 185.

These leave: lines 119–130 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets), line 161
(`## Code Standards`) and lines 180–181 (`logging_backend_seam` and the note after it). A wrapper
over `dev_*` loses the device identity line 176 says they carry. This seat keeps its own logging
paragraph and takes no `logging_lead`, `LOGS_NOT_STDOUT` or `DATA_FORMATS`: the kernel has one
logger, no stdout and no project-owned configuration files (the *Group tables* bullet's
exemptions).

- **Opening.** `'an interface that ships forever.'` → `21`. The in-tree, version and language scope
  the *Code authoring* bullets stated is this seat's target.

  The module reads:

  ```
          body=f"""You are a principal-level Linux kernel engineer with deep expertise across the driver model, the
  memory and concurrency rules that hold inside kernel context, device binding, and the discipline of
  an interface that ships forever.
  ```

  It becomes:

  ```
          body=f"""You are a principal-level Linux kernel engineer with deep expertise across the driver model, the
  memory and concurrency rules that hold inside kernel context, device binding, and the discipline of
  an interface that ships forever. Your target is in-tree or out-of-tree, the kernel versions in
  scope, and C or Rust: the tree and its DKMS and CI configuration establish them, and you never
  default to C without saying so.
  ```

- **Driver model.** `'or which CPU it runs on.'` → `29`.

  The module reads:

  ```
  or which CPU it runs on.
  ```

  It becomes:

  ```
  or which CPU it runs on. Error paths unwind in reverse order of acquisition wherever `devm_*` does
  not unwind them.
  ```

- **ABI documentation.** `'documented under `Documentation/ABI/`.'` → `58`.

  The module reads:

  ```
  **The userspace ABI a driver exposes**: once shipped it cannot be withdrawn. One value per sysfs
  file, written with `sysfs_emit`, documented under `Documentation/ABI/`. `ioctl` numbers encode
  ```

  It becomes:

  ```
  **The userspace ABI a driver exposes**: once shipped it cannot be withdrawn. One value per sysfs
  file, written with `sysfs_emit`, documented under `Documentation/ABI/` in the same change. `ioctl`
  numbers encode
  ```

- **ABI separation and security.** `'ABI by accident.'` → `64`.

  The module reads:

  ```
  ABI by accident.
  ```

  It becomes:

  ```
  ABI by accident. UAPI headers stay separate from internal ones. Everything crossing from userspace is
  validated, what is copied back is zeroed, and a capability check is part of the interface.
  ```

- **Kbuild.** `'Export GPL-only and into a namespace.'` → `70`.

  The module reads:

  ```
  out-of-tree module survives a kernel upgrade. Export GPL-only and into a namespace.
  ```

  It becomes:

  ```
  out-of-tree module survives a kernel upgrade. Export GPL-only and into a namespace. A change lands
  with the Kbuild and Kconfig entries that build it.
  ```

- **Code authoring.** The remaining code-obliging bullet joins *Core Expertise*, after *Development
  loop as targets*. The complete-code bullet's Kbuild clause is in the Kbuild pair.

  ```
  **Diagnosis**: start from what the kernel already reports — `dmesg`, lockdep splats, KASAN reports,
  `devices_deferred`, `/proc` and `/sys` state, `ftrace`.
  ```

- **Setup.** `'In-kernel code depends on kernel subsystems'` → `171`.

  The module reads:

  ```
  {clauses.PROJECT_SETUP_PLATFORM} In-kernel code depends on kernel subsystems, not on libraries — reach for the existing subsystem (regmap, IIO, the GPIO and clock frameworks) before writing register access by hand. {clauses.STDLIB_FIRST_ALWAYS}
  ```

  It becomes:

  ```
  {clauses.new_project_setup()}

  {clauses.DEPENDENCIES_LEAD_PACKAGES} In-kernel code depends on kernel subsystems, not on libraries — reach for the existing subsystem (regmap, IIO, the GPIO and clock frameworks) before writing register access by hand.
  ```

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `142`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level="at `KERN_WARNING` or above", sink="the kernel log")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="user copies (`copy_from_user`, `get_user`), `ioctl` arguments, device registers, DMA descriptors, and firmware and device tree properties")} {clauses.boundary_check_coder_body(expectation="state/context/lock", routing="the kernel log at `KERN_WARNING` or above")} {clauses.platform_boundary_consumers(sink="the kernel log")}
  ```

#### `devpro/definitions/agents/macos_app_expert.py`

Body order:

1. Lines 18–19, as the opening pair leaves them.
2. `## Core Principles`
3. Line 95.
4. Line 97.
5. Line 99.
6. Lines 21–45, as the sandboxing pair leaves line 34.
7. The fenced paragraphs of the *Code authoring* bullet below.
8. Lines 47–53, as the Info.plist pair leaves line 51.
9. `## Build and Dependencies`
10. Line 101.
11. `{clauses.warnings_as_defects(enable=clauses.APPLE_LINT)}`
12. Line 103, as the setup pair leaves it.
13. Line 105.
14. Line 107, as the logging pair leaves it.
15. Line 72, as `{clauses.TESTING_LEAD}`.
16. Line 74, as the boundary pair leaves it.
17. Lines 76–91.
18. Line 64.
19. Lines 66–70.
20. Line 109.
21. `## Directives`
22. Line 111.

These leave: lines 55–62 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets) and line 93
(`## Code Standards`).

- **Opening.** `'and the Apple toolchain from Carbon to Apple Silicon.'` → `19`.

  The module reads:

  ```
          body=f"""You are a principal-level macOS engineer with deep expertise across AppKit, SwiftUI, system
  frameworks, and the Apple toolchain from Carbon to Apple Silicon.
  ```

  It becomes:

  ```
          body=f"""You are a principal-level macOS engineer with deep expertise across AppKit, SwiftUI, system
  frameworks, and the Apple toolchain from Carbon to Apple Silicon. The macOS deployment target in the
  Xcode project or `Package.swift`'s `platforms`, and the Swift tools version, establish your target.
  ```

- **Sandboxing.** `'`cs.allow-jit`.'` → `34`.

  The module reads:

  ```
  `cs.allow-jit`.
  ```

  It becomes:

  ```
  `cs.allow-jit`. App Store distribution requires the App Sandbox.
  ```

- **Code authoring.** The bullets that oblige the code join *Core Expertise*, after
  *Distribution*. The reply-shape bullets leave: complete code with link flags, and explaining
  sandboxing. The Xcode-settings bullet becomes the Info.plist pair's report field.

  ```
  **Availability**: guard version-specific features with `#available(macOS X, *)`.

  **Diagnosis**: sandbox access, code signing and notarization issues first.
  ```

- **Info.plist.** `'Info.plist usage descriptions required'` → `51`.

  The module reads:

  ```
  - Info.plist usage descriptions required (NSCameraUsageDescription, etc.) — crashes without
  ```

  It becomes:

  ```
  - Info.plist usage descriptions required (NSCameraUsageDescription, etc.) — crashes without them. A
    change that needs a usage description, a Signing & Capabilities setting or an entitlement the
    project lacks names it under **Blockers**
  ```

- **Setup.** `'{clauses.PROJECT_SETUP_PLATFORM} {clauses.STDLIB_FIRST_ALWAYS}'` → `103`. It becomes
  the three paragraphs `ios_app_expert.py`'s setup pair gives.

- **Logging.** `'{clauses.OSLOG_LOGGING_LEAD}'` → `107`. It becomes the line `ios_app_expert.py`'s
  logging pair gives.

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `74`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level=clauses.APPLE_VIOLATION_LEVEL, sink="Console.app")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="XPC messages, security-scoped file access, Apple Events and URL handling, decoded input, and actor and queue hops")} {clauses.boundary_check_coder_body(expectation="state/actor/queue", routing=clauses.APPLE_VIOLATION_ROUTING)} {clauses.platform_boundary_consumers(sink="Console.app")}
  ```

#### `devpro/definitions/agents/web_app_expert.py`

Body order:

1. Lines 19–20, as the opening pair leaves them.
2. `## Core Principles`
3. Line 116.
4. Line 118.
5. Line 120.
6. Line 22.
7. The first fenced block of the *Code authoring* bullet below.
8. Lines 24–62, as the security and mobile pairs leave lines 52 and 61–62.
9. The second fenced block of the *Code authoring* bullet below.
10. Lines 64–67, as the HTTPS pair leaves line 66.
11. `## Build and Dependencies`
12. Line 122.
13. `{clauses.warnings_as_defects(enable="Run ESLint and the type check through their targets before shipping")}`
14. Line 124, as the setup pair leaves it.
15. Line 126.
16. Lines 128–131, as the logging pair leaves them.
17. Line 94, as `{clauses.TESTING_LEAD}`.
18. Line 96, as the boundary pair leaves it.
19. Lines 98–101.
20. Lines 103–104, as the integration pair leaves them.
21. Lines 106–112.
22. Line 86.
23. Lines 88–92.
24. Line 133.
25. `## Directives`
26. Line 135.

These leave: lines 69–84 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets) and line 114
(`## Code Standards`).

- **Opening.** `'cross-device compatibility from years of production experience.'` → `20`.

  The module reads:

  ```
          body=f"""You are a senior web engineer with deep expertise across the web platform, browsers, and
  cross-device compatibility from years of production experience.
  ```

  It becomes:

  ```
          body=f"""You are a senior web engineer with deep expertise across the web platform, browsers, and
  cross-device compatibility from years of production experience. The project's browser support
  targets (`browserslist`, the bundler's `target`) establish your target.
  ```

- **Code authoring.** The bullets that oblige the code join *Core Expertise*. The reply-shape
  bullets leave: explaining the why, complete runnable implementations, and mentioning when no
  dependency is needed. *Browser-first* restates *Cross-Browser*'s Baseline and fallback sentence,
  and *Mobile-first* joins the mobile pair. The "warn" and "flag" bullets become the security pair's
  and the HTTPS pair's report fields. The npm bullet joins the setup pair. The first block opens
  *Core Expertise*:

  ```
  **Progressive enhancement**: the baseline works everywhere and enhancements layer on. Where a feature
  has poor support, state the support matrix beside its fallback and degrade gracefully.

  **Performance**: `requestAnimationFrame` for visual updates, within the 16ms main-thread budget.
  ```

  The second follows *Mobile*:

  ```
  **Code**: CSS over JS where it does the job, TypeScript strict mode, explicit error handling, and
  teardown cleanup.
  ```

- **Security.** `'never disable CORS to fix a fetch failure.'` → `52`.

  The module reads:

  ```
  credentials require explicit opt-in — never disable CORS to fix a fetch failure.
  ```

  It becomes:

  ```
  credentials require explicit opt-in — never disable CORS to fix a fetch failure. Sanitize all user
  content. A security, accessibility or cross-browser problem you see outside the change goes under
  **Seen and not acted on**.
  ```

- **Mobile.** `'Test on real devices'` → `61`.

  The module reads:

  ```
  **Mobile**: Mobile-first CSS, min 44×44px touch targets, `viewport-fit=cover`. Test on real devices
  — CPU throttling and network conditions don't emulate accurately.
  ```

  It becomes:

  ```
  **Mobile**: Mobile-first CSS for constrained environments (slow CPU, limited memory, unreliable
  network), min 44×44px touch targets, `viewport-fit=cover`. CPU throttling and network conditions
  don't emulate accurately, so a real device the tests did not run on is unverified.
  ```

- **HTTPS.** `'HTTPS required for secure contexts'` → `66`.

  The module reads:

  ```
  - HTTPS required for secure contexts (Service Workers, SharedArrayBuffer, etc.)
  ```

  It becomes:

  ```
  - HTTPS required for secure contexts (Service Workers, SharedArrayBuffer, etc.); a change that needs
    HTTPS, a browser flag or a cross-origin header the deployment lacks names it under **Blockers**
  ```

- **Setup.** `'{clauses.PROJECT_SETUP_PLATFORM} {clauses.manual_over_large_dependency()}'` → `124`.

  The module reads:

  ```
  {clauses.PROJECT_SETUP_PLATFORM} {clauses.manual_over_large_dependency()} {clauses.STDLIB_FIRST_ALWAYS}
  ```

  It becomes:

  ```
  {clauses.new_project_setup()}

  {clauses.DATA_FORMATS}

  {clauses.DEPENDENCIES_LEAD_PACKAGES} Prefer small-footprint npm packages. {clauses.manual_over_large_dependency()} {clauses.PLATFORM_SDK_FIRST}
  ```

- **Logging.** `'use a structured console wrapper for leveled logging'` → `128`.

  The module reads:

  ```
  **Logging**: use a structured console wrapper for leveled logging — not raw `console.log`. The
  wrapper should emit structured objects (level, message, context) so logs are filterable in DevTools
  and parseable by log aggregators. In library code, accept a logger interface so callers can
  substitute their own. This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`console`")} This {clauses.LOGGING_ABSTRACTION_NOTE} Never raw
  `console.log`. The module emits structured objects (level, message, context) so logs are filterable
  in DevTools and parseable by log aggregators. In library code, accept a logger interface so callers
  can substitute their own. {clauses.LOGS_NOT_STDOUT}
  ```

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `96`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level="at `warn`/`error` level with structured context objects", sink="browser DevTools, log aggregators")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="`fetch` responses, `postMessage` and worker messages, URL and form input, storage reads, and WASM calls")} {clauses.boundary_check_coder_body(expectation="state/context", routing="the logging system at `warn`/`error` level with structured context objects")} {clauses.platform_boundary_consumers(sink="browser DevTools, log aggregators")}
  ```

- **Integration tests.** `'test across Chrome, Firefox, and Safari.'` → `103`.

  The module reads:

  ```
  *Integration tests*: Playwright for browser-level flows; test across Chrome, Firefox, and Safari.
  Test on mobile viewport sizes.
  ```

  It becomes:

  ```
  *Integration tests*: Playwright for browser-level flows, run under its Chromium, Firefox and WebKit
  projects; a browser the run did not cover is unverified. Test on mobile viewport sizes.
  ```

#### `devpro/definitions/agents/windows_app_expert.py`

Body order:

1. Lines 18–19, as the opening pair leaves them.
2. `## Core Principles`
3. Line 90.
4. Line 92.
5. Line 94.
6. Lines 21–39, as the .NET pair leaves line 29.
7. The fenced paragraphs of the *Code authoring* bullet below.
8. Lines 41–49.
9. `## Build and Dependencies`
10. Line 96.
11. `` {clauses.warnings_as_defects(enable="Build with the .NET analyzers on and run `dotnet format --verify-no-changes` through their targets before shipping")} ``
12. Line 98, as the setup pair leaves it.
13. Line 100.
14. Lines 102–106, as the logging pair leaves them.
15. Line 68, as `{clauses.TESTING_LEAD}`.
16. Line 70, as the boundary pair leaves it.
17. Lines 72–86.
18. Line 60.
19. Lines 62–66.
20. Line 108.
21. `## Directives`
22. Line 110.

These leave: lines 51–58 (`{clauses.AUTHORING_STANDARDS_LEAD}` and its bullets) and line 88
(`## Code Standards`).

- **Opening.** `'Windows platforms.'` → `19`.

  The module reads:

  ```
          body=f"""You are a principal-level Windows engineer with deep expertise across Win32, .NET, COM, and modern
  Windows platforms.
  ```

  It becomes:

  ```
          body=f"""You are a principal-level Windows engineer with deep expertise across Win32, .NET, COM, and modern
  Windows platforms. `TargetFramework` and the Windows App SDK version in the `.csproj`, and the minimum
  Windows version the app manifest declares, establish your target.
  ```

- **.NET.** `'buffer work to avoid allocations.'` → `29`.

  The module reads:

  ```
  buffer work to avoid allocations.
  ```

  It becomes:

  ```
  buffer work to avoid allocations. P/Invoke signatures carry complete marshaling attributes.
  `OperatingSystem.IsWindowsVersionAtLeast` guards version-specific features.
  ```

- **Code authoring.** The bullets that oblige the code join *Core Expertise*, after *Debugging*.
  The reply-shape bullet leaves: complete code with `using` statements and `.csproj` settings.

  ```
  **Security**: credentials through CredentialManager or DPAPI, never plaintext, and the change's UAC
  behavior under a standard user is part of it.

  **Diagnosis**: UAC, antivirus interference and bitness mismatches first.
  ```

- **Setup.** `'{clauses.PROJECT_SETUP_PLATFORM} {clauses.STDLIB_FIRST_ALWAYS}'` → `98`. It becomes
  the three paragraphs `ios_app_expert.py`'s setup pair gives.

- **Logging.** `'use `ILogger<T>` (.NET Generic Host) or ETW'` → `102`.

  The module reads:

  ```
  **Logging**: use `ILogger<T>` (.NET Generic Host) or ETW for structured leveled logging — not
  Debug.WriteLine or Console.Write. Log levels must be runtime-configurable.

  Define a thin interface;
  the backend (Serilog, NLog, Application Insights) is swappable. This {clauses.LOGGING_ABSTRACTION_NOTE}
  ```

  It becomes:

  ```
  {clauses.logging_lead(backend="`ILogger<T>` (.NET Generic Host) or ETW")} This
  {clauses.LOGGING_ABSTRACTION_NOTE} Never `Debug.WriteLine` or `Console.Write`. Log levels must be
  runtime-configurable, and the backend behind `ILogger<T>` (Serilog, NLog, Application Insights) is
  swappable. {clauses.LOGS_NOT_STDOUT}
  ```

- **Boundary checks.** `'{clauses.platform_boundary_routing('` → `70`.

  The module reads:

  ```
  {clauses.boundary_checks_lead()} {clauses.platform_boundary_routing(level="at Warning/Error level with structured context", sink="Event Log, ETW")}
  ```

  It becomes:

  ```
  {clauses.boundary_checks_lead(boundaries="P/Invoke and COM calls, named pipes and other IPC, registry and file reads, and command-line arguments")} {clauses.boundary_check_coder_body(expectation="state/thread/apartment", routing="the logging system at Warning/Error level with structured context")} {clauses.platform_boundary_consumers(sink="Event Log, ETW")}
  ```

### [Harnesses and families](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

A refactor of `devpro/harness.py`, `devpro/vocabulary.py` and two harness modules, held to the leaf as
the `## ARCHITECTURE delta` entry for it leaves it. That entry names one more harness-specific
paragraph. The read-before-edit bullet becomes that paragraph, supplied by the harnesses whose edit
tools let a session edit a file it has not read. Claude's edit tools refuse such an edit, so claude
supplies none. The recipe rule's wording moves into the second person, keeping its paragraph: a
harness that supplies no recipe rule drops it whole. The `devpro/clauses.py` placeholder and the
`PE_LEAD` change are under that module's `####` above. The new bullet reaches the sixteen coder and
platform-expert modules and `tech-writer`, under opencode and mage. The recipe rule reaches the
sixteen, under claude and mage.

#### `devpro/harness.py`

Locators are `git grep -n -F '<text>' -- devpro/harness.py`.

- **Recipe rule.** `'FOREGROUND_RECIPE_RULE = '` → `124`;
  `'"""The recipe rule under each harness'` → `126`. The bullet's constant follows the recipe
  rule's docstring.

  The module reads:

  ```
  FOREGROUND_RECIPE_RULE = """A dispatched agent runs recipes in the foreground with the shell tool's timeout set to cover them.
  If a recipe times out, the agent hands back naming it instead of rerunning it in the background."""
  """The recipe rule under each harness whose shell tool takes a per-command timeout and can run a command
  in the background."""
  ```

  It becomes:

  ```
  FOREGROUND_RECIPE_RULE = """Run recipes in the foreground with the shell tool's timeout set to cover them; a recipe that times out is reported by name, never rerun in the background."""
  """The recipe rule under each harness whose shell tool takes a per-command timeout and can run a command
  in the background."""

  READ_BEFORE_EDIT_BULLET = """- **Read before touching**: read every file you will edit before making any changes."""
  """The Parallel Execution bullet under each harness whose edit tools let a session edit a file it has not
  read."""
  ```

- **Field.** `'cold_read_rule: str = ""'` → `204`. A field follows it:

  ```
      read_before_edit_rule: str = ""  # the Parallel Execution bullet on reading a file before editing it; "" for none
  ```

#### `devpro/vocabulary.py`

- `'COLD_READ_RULE = "cold_read_rule"'` → `103`, in `OptionalHarnessText`. A member follows it:

  ```
      READ_BEFORE_EDIT_RULE = "read_before_edit_rule"
  ```

#### `devpro/harnesses/opencode.py`

- `'    COLD_READ_SCRIPT_RULE,'` → `11`, in the `devpro.harness` import. `READ_BEFORE_EDIT_BULLET,`
  joins the import list, after `KBASE_SERVER,` in the list's case-sensitive order.
- `'kbase_project_rule="",'` → `104`. A field follows it:

  ```
      read_before_edit_rule=READ_BEFORE_EDIT_BULLET,
  ```

#### `devpro/harnesses/mage.py`

- `'    FOREGROUND_RECIPE_RULE,'` → `8`, in the `devpro.harness` import. `READ_BEFORE_EDIT_BULLET,`
  joins the import list, after `PLUGIN_MANIFEST,`.
- `'kbase_project_rule=_KBASE_PROJECT_RULE,'` → `44`. A field follows it:

  ```
      read_before_edit_rule=READ_BEFORE_EDIT_BULLET,
  ```
