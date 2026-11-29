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

## Code delta

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

A refactor of the text three definition modules carry. The leaf names `architect` among the
*Implementation and review seats*, `prompt-engineer` among the *Specialists*, and describes the
*Development skill* by its files, its terms and the forms it writes; every statement it makes stays
true. No module gains a file, a term constant or a form site, and the term-literal test over
`development.py` still holds.

The new-project artifact's one name is **project skeleton**: its invariants, module skeleton and
acceptance criteria. After the change, `git grep -n -i 'initial design' -- devpro` returns nothing,
and `architect.py` and `references/new-project.md` spell the new name identically.

Text in a fenced block below is the source text, f-string placeholders as written; the module
carries it as given.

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

## Drafts

### AR1 Prompt engineer agent structure and rules review

Review prompt engineer agent for effectiveness, contradictions, utility, constriction (smothering)
Produce actionable items and update AR3 with the specifics.

### AR2 Coder agent structure and rules review

Review coder agents for effectiveness, contradictions, utility, constriction (smothering)
Emphasize the common structure as much as possible. Most of the differences in the coding agents are around
language or platform specifics.

Produce actionable items and update AR4 with the specifics.

### AR3 Prompt engineer agent structure refactor

TBD - AR1 actionable results will go here


### AR4 Coder agent structure refactor

TBD - AR2 actionable results will go here
