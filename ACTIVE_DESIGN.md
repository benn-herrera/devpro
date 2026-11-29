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

A refactor of the text four definition modules and `devpro/clauses.py` carry. The leaf names
`architect` and `tech-writer` among the *Implementation and review seats* and `prompt-engineer`
among the *Specialists*, says nineteen definitions carry `clauses.DISSENT`, and describes the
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

## Drafts

### AR2 Coder agent structure and rules review

Review coder agents for effectiveness, contradictions, utility, constriction (smothering)
Emphasize the common structure as much as possible. Most of the differences in the coding agents are around
language or platform specifics.

Produce actionable items and update AR4 with the specifics.

### AR4 Coder agent structure refactor

TBD - AR2 actionable results will go here
