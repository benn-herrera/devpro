"""The development skill's `SKILL.md` body and its terms. Each term is one constant here, and every
mention in the skill's files interpolates it, so no two files can name a slot differently.
"""

from devpro import clauses

ACTIVE_DESIGN_TERM = "active design"
ACTIVE_PLAN_TERM = "active plan"
PARKED_DESIGNS_TERM = "parked-designs directory"
SCRATCH_TERM = "scratch directory"
CHECKPOINT_GATE_TERM = "checkpoint gate"
REFERENCE_SEARCH_TERM = "reference search"
STEP_DOWN_MODEL_TERM = clauses.STEP_DOWN_MODEL_TERM
STEP_DOWN_APPLICATION_TERM = clauses.STEP_DOWN_APPLICATION_TERM
POST_PLAN_REVIEWERS_TERM = "post-plan reviewers"
REVIEW_DOCUMENT_TERM = "review document"
STATUS_DOCUMENT_TERM = "status document"
PLAN_SIZE_LIMIT_TERM = "plan size limit"
PERIODIC_REVIEW_INTERVAL_TERM = "periodic review interval"
CONCURRENT_DISPATCHES_TERM = "concurrent dispatches"
SPEC_DELTA_TERM = "## SPEC delta"
ARCHITECTURE_DELTA_TERM = "## ARCHITECTURE delta"
CODE_DELTA_TERM = "## Code delta"
ROADMAP_TERM = "roadmap"
DESIGN_SUMMARY_LINE_TERM = (
    "The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary "
    "text is not to be consistency checked. The design is authoritative."
)
# docdicer's command name, not a mention of the roadmap term, which no body may spell literally.
CHECK_ROADMAP_COMMAND = "check-roadmap"

SKILL_BODY = f"""## Route

| the situation | read |
| --- | --- |
| starting a new project | `references/new-project.md` |
| a rule needs a term that has no default and is unbound, or the user asks to set up the process | `references/project-setup.md` |
| a project with process already written takes up this skill | `references/adopting.md` |
| planning or running a release | `references/release.md` |
| writing, revising or reviewing the project documents | `references/project-documents.md` |
| writing or applying a design's deltas | `references/design.md` |
| a drive the user names at need — a survey, an observation, a reorganization — or the question of what drives exist | `references/intermittent-drives.md` |
| the {PERIODIC_REVIEW_INTERVAL_TERM}'s plans have landed and the user judges the project to hold a coherent set of functionality, or the user directs a review over work accumulated across plans | `references/periodic-review.md` |
| a plan holding a shipped package is written, or reaches its end | `references/post-plan-review.md` |

A reference is read only when its row is reached; the rest of this file applies in every case.

## Terms

**Fixed terms.**

| Term | Fixed as | What it is |
| --- | --- | --- |
| {ACTIVE_DESIGN_TERM} | `ACTIVE_DESIGN.md` at the repository root, else the `ACTIVE_DESIGN/` tree there, read from its `entry-point.md` | the one design under way, which feeds a plan |
| {ACTIVE_PLAN_TERM} | `ACTIVE_PLAN.md` at the repository root, or the `ACTIVE_PLAN/` tree there, read from its `entry-point.md` | the one plan under way |
| {STATUS_DOCUMENT_TERM} | `ACTIVE_PLAN_STATUS.md` at the repository root | the {ACTIVE_PLAN_TERM}'s status table, under a `## Status` heading |
| {PARKED_DESIGNS_TERM} | `ROADMAP_DESIGNS/` at the repository root | where work set aside waits |
| {ROADMAP_TERM} | `ROADMAP.md` at the repository root for its tickets, and the {PARKED_DESIGNS_TERM} for work set aside | intended work not yet taken up, at whatever stage of refinement |
| {SCRATCH_TERM} | `{clauses.PROJECT_TEMP_DIR}/` at the repository root | untracked working files |
| {REFERENCE_SEARCH_TERM} | `git grep -l '<name>'` | lists the files containing a name — the record a plan quotes, not how references are found |
| {POST_PLAN_REVIEWERS_TERM} | the agent for each domain the plan changed substantively — a change where a defect would pass unseen without that seat: the coder for each changed language, `{clauses.ref(name="architect")}` where structure, or the project documents' claims about the code, changed, `{clauses.ref(name="tech-writer")}` where READMEs or human-facing guides changed, `{clauses.ref(name="prompt-engineer")}` where model-facing text, the project documents or ROADMAP.md changed | the agents that review a finished plan |
| {REVIEW_DOCUMENT_TERM} | `ACTIVE_PLAN_REVIEW.md` at the repository root | the post-plan review's findings, which the burndown items are drafted from |
| `{clauses.optional_ref(name="docdicer")}` verbs | `dice`, `undice`, `check-design`, `check-plan`, `{CHECK_ROADMAP_COMMAND}`, `edit-plan-ticket` | the `{clauses.optional_ref(name="docdicer")}` skill's verbs; run on a diced document, a check runs on its `entry-point.md` |

**Bindable terms.** A project binds one with a line `<term>: <value>` in CONVENTIONS.md, and a
binding replaces the default. A term marked — has no default.

| Term | Default | What it is |
| --- | --- | --- |
| {CHECKPOINT_GATE_TERM} | — | the runner targets run before a checkpoint commit |
| {STEP_DOWN_MODEL_TERM} | the pair the sentence after this table names; — where none follows | the model a mechanical dispatch runs on |
| {STEP_DOWN_APPLICATION_TERM} | — | how a mechanical dispatch gets the {STEP_DOWN_MODEL_TERM} where a dispatch cannot choose its model |
| {PLAN_SIZE_LIMIT_TERM} | {clauses.PLAN_SIZE_LIMIT_DEFAULT} | the length past which a plan or design is diced |
| {PERIODIC_REVIEW_INTERVAL_TERM} | {clauses.PERIODIC_REVIEW_INTERVAL_DEFAULT} | the number of landed plans between periodic reviews |
| {CONCURRENT_DISPATCHES_TERM} | {clauses.CONCURRENT_DISPATCHES_DEFAULT} | the agents that may run at once |

Where CONVENTIONS.md binds no {STEP_DOWN_MODEL_TERM}, it is `{clauses.STEP_DOWN_MODEL}` — both
disciplines' mechanical members; a dispatch runs on the side its dispatched agent's `category=`
line names.

Before treating a bindable term as unbound, run `git grep -n -F '<term>:' -- '*CONVENTIONS*'` with
the term's exact name; no hit, or a hit only in a `TODO:` note, means unbound. When a rule needs a
bindable term that has no default and is unbound, ask the user for it then, through
`references/project-setup.md`, before applying the rule: never substitute a plausible value.
*Purpose:* a guessed gate passes work the project's own gate would refuse.

## Skipping a step

- A step that applies to the work is dropped only when the user directs it, never because you judge
  it unneeded. A lifetime the user approves in a plan is such a direction for the steps that
  lifetime drops. *Purpose:* only the user changes how much process the work gets.
- You may propose a skip: a lighter plan where the code's intended lifetime warrants it, naming the
  lifetime; or going straight to the plan, where the design is small and was substantively settled
  in the conversation so far. The proposal names each step it drops and what that step's
  *Purpose* says is lost. It takes effect only when the user adopts it.
- When the user directs a skip you did not propose, advise once, at the decision: name the step and
  what its *Purpose* says is lost. The user's answer stands for that work; raise it again only if
  circumstances change in a way that bears on that *Purpose*. *Purpose:* advice about the process is
  given without being repeated.
- Record a directed skip as the user's direction where later readers look: the plan's stated
  lifetime, or a line in place of the section it drops. Going straight to the plan needs no record:
  a plan with no design behind it shows that on its face. *Purpose:* a later reader does not take a
  directed skip for a gap and raise it again.
- A condition that a directed skip drops counts as met wherever another rule requires it,
  *Dispatchability* included.

## Design

- The {ACTIVE_DESIGN_TERM} is where a request becomes the design a plan is written from. Design comes
  before a plan; going straight to the plan is a skip (*Skipping a step*) except for a review over
  accumulated work (*Periodic review*). *Purpose:* requirements are settled and
  reviewed before packages are cut from them, and the step between a request and a plan has a known
  place.
- A design the session dispatches an agent to draw up goes to `{clauses.ref(name="architect")}`,
  which also makes the revision that follows each of the design's reviews: its test review and
  its one `{clauses.ref(name="prompt-engineer")}` review (*Plans*). *Purpose:* the design is
  drafted and revised by one seat, as the plan is.
- The session may draft a design itself where the user drives the design, as through a settled
  question-and-answer. *Purpose:* the session may draft a design but not a plan (*Plans*), and a
  drafted design neither owes the dispatch nor forbids it.
- After its level-1 heading, a design's final form states its intent: the outcomes and for whom, in
  a few sentences, with no history or rationale. The rest is the change it makes to SPEC.md,
  ARCHITECTURE.md and the code. `references/design.md` gives the opening's form and how the entries
  are written. Its only `##` sections are `{SPEC_DELTA_TERM}`, `{ARCHITECTURE_DELTA_TERM}` and
  `{CODE_DELTA_TERM}`, spelled exactly so, in that order; it carries each one its change has entries
  for, and at least one. Every code change the design makes is a `{CODE_DELTA_TERM}` entry, a change
  that implements one of its `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` entries included,
  holding two parts: `**CODE:**`, the code change, then `**TEST:**`, the design of the tests that
  show it. `{SPEC_DELTA_TERM}` and `{ARCHITECTURE_DELTA_TERM}` entries change only their documents.
  Scope, sequencing and release belong to the plan. A decision finer than SPEC.md and
  ARCHITECTURE.md record is the executing agent's call: how the code inside a `{CODE_DELTA_TERM}`
  entry is written, never whether a code change or a test exists. *Purpose:* what the user accepts
  is the change the work lands in the documents, the code and its tests, not a description a later
  step must translate into it.
- A change to process or house rules (CONVENTIONS.md) or to THESIS.md is not one of a design's
  deltas; the plan carries it.
- While in progress, a design holds its requirements, decisions, constraints and open questions
  under one `## Drafts` heading, as tickets in the {ROADMAP_TERM}'s form (*Roadmap tickets*), and they
  become entries as its questions close. *Purpose:*
  work not yet written as entries has one place, in a form a tool reads.
- A design is offered for acceptance only in its final form, with no open question, and the user
  accepts it before a plan is written from it. Before offering it, run `check-design` on it
  (*Terms*), and fix what it reports until it reports nothing. *Purpose:* what the user accepts is
  complete, so no plan is written from a design still deciding.
- Once the final form passes `check-design` and before it is offered, the design has two reviews,
  each followed by one revision by the design's author: first a test review, then its one
  `{clauses.ref(name="prompt-engineer")}` review (*Plans*). The test review is one dispatch to the
  coder for each language the design's `**TEST:**` parts add, change or delete tests in, and its
  revision follows once all of its dispatches have returned. Its brief gives, for each
  `{CODE_DELTA_TERM}` entry whose `**TEST:**` part is not none, only the entry's `**CODE:**` part,
  its `**TEST:**` part and the SPEC.md or ARCHITECTURE.md statement its tests show. The coder may
  look up and read existing tests and fixtures near the code the `**CODE:**` part changes, to judge
  whether a designed test overlaps one, whether changing an existing test serves better than adding
  one, or whether a larger existing test should be split; it reads them to settle those questions,
  never to survey the suite. It judges by the test-review clause its definition carries, the
  existing tests it read among those already written. A design whose every `**TEST:**` part is none
  has no test review. A `{CODE_DELTA_TERM}` entry whose `**TEST:**` part is not none, added to an
  accepted design, gets a test review of that entry alone, followed by the author's one revision.
  *Purpose:* the tests are judged for test quality alone, by the seat that will write them, while
  a sentence of the design can still change them.
- The plan written from a design cites each entry by a link to it — its leaf in a diced design,
  else its heading's `#anchor` — instead of carrying it, and the package that implements an entry
  under `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` applies it to its target verbatim except
  its relative links: those are written relative to the file the entry is in, and each move rebases
  them where the destination is in another directory. The project's link check, where it has one,
  confirms them. The design's delta application is verified by the dicing verb
  `check-design --deltas-applied`, and is done when that run reports every pair landed.
  *Purpose:* the text the user accepted reaches the contract documents as accepted, its links still
  resolving.
- The {ACTIVE_DESIGN_TERM} stays from before its plan is written until that plan is done, and is
  deleted, with its tree if it was diced, in the commit that lands the plan. A requirement or
  structural decision found while the plan runs is entered in the design, as an entry under its
  delta, once the user decides it; the entry records the user's decision. Once it is entered, run
  `check-design` on the design and fix what it reports. A package that entry adds to
  the plan is a later change under *Plans*, reviewed in its changed text only; found in the work
  rather than a question planning could have asked, it does not breach an approved plan's running
  to completion. *Purpose:* the plan and its reviewers read one accepted statement of the change for
  the plan's whole life, and the design leaves once the work it describes has landed.

## Plans

- The plan's first draft is the {clauses.ref(name="architect")} definition's to write: the session
  dispatches it — from the accepted design where one precedes the plan, from the findings where
  none does. The main session drafts a plan, or a burndown section's items, itself only when the user
  asks the session itself to, and a request for the plan is not that ask. *Purpose:* the plan is
  written by the seat that revises it after its review, so one discipline owns the artifact, and what
  the session approves is that discipline's output.
- Plans and designs are tracked files; notes not yet shaped into either are scratch, in the
  {SCRATCH_TERM}. *Purpose:* a plan or design survives in version control, and unshaped
  notes are not mistaken for either.
- A reference's target is at least as durable as the document that cites it: a tracked document
  cites only tracked paths; an untracked brief may cite scratch. *Purpose:* a citation that outlives
  its target sends the next reader to invent what it said.
- The plan states each package's intended lifetime, and by default it gets: **shipped** — reaches
  a user — the whole
  of this skill; **persistent** — tracked in the repository, never reaches a user: tests, the
  project documents, ROADMAP.md, CI, configuration — the done-line and the {CHECKPOINT_GATE_TERM},
  no post-plan review; **transient** — the {SCRATCH_TERM} only, never committed. The plan sets the
  lifetime, never the agent doing the work; code that outlives its stated lifetime gets the whole
  process before it ships. *Purpose:* process costs what the code will cost to keep, and no one
  lowers the bar by leaving the lifetime unstated.
- One {ACTIVE_PLAN_TERM}: kickoff decisions, package boundaries, sequencing, status. *Purpose:*
  agents execute from one current statement of intent, not from an account of how it was reached.
- {clauses.PROVE_REPLACEMENT_RULE} In a plan, the package that removes the old mechanism lands no
  earlier than the package whose done-line run shows the new one doing the job — in that package
  after that run, or later — and names that run as its precondition. A removal dispatched
  concurrently with that run is not later. *Purpose:* no landed commit leaves a job with neither
  its old mechanism nor a new one shown doing it.
- On landing, the plan and its {STATUS_DOCUMENT_TERM} are replaced by the next plan's, or deleted.
  *Purpose:* a landed plan left in place reads as work still under way.
- Setting work aside moves every `ACTIVE_*` file or diced tree at the repository root into the
  {PARKED_DESIGNS_TERM}, its `ACTIVE_` prefix replaced by `<topic>_`, all under one topic no file
  there already uses; the plan drops its `Release:` line, and its citations of the files it names
  are rewritten to the names those files have there — a diced design cited through its
  `entry-point.md`. Set-aside work returns under its `ACTIVE_` names
  only once no `ACTIVE_*` file or diced tree is at the root.
  It leaves the {PARKED_DESIGNS_TERM} as *Roadmap tickets* states. *Purpose:* work set aside
  survives without competing with the work under way, one piece of work is in one place at a time,
  and a returned plan finds its design under the name it cites.
- A document or leaf the plan names as settling its subject outranks the plan: the work implements
  the document or leaf, the landing commit names the plan line the document or leaf overrode, and
  the landing does not edit the document or leaf. A leaf or section a design entry changes is that
  entry's target, not such a document: the package that implements the entry edits it.
  *Purpose:* a disagreement between plan and requirement is resolved in the open, never by quietly
  rewriting the requirement.
- A plan or design longer than the {PLAN_SIZE_LIMIT_TERM} when it is offered for approval is diced
  (*Terms*), and dispatches cite its leaves. A design is diced at its `##` and `###` headings only, so
  each entry and each ticket is one file. Once approved,
  a plan is diced only when the user asks. *Purpose:* each executor reads whole the part it acts on.
- A diced design keeps no monolith beside its tree: the dice's passing exit — the leaves reassembling
  the monolith, every link resolving — retires the monolith, and the tree is the design's one source
  from then on. Edit a diced design leaf by leaf, or undice it to one working monolith, edit that and
  re-dice the tree from it, leaving no monolith behind. *Purpose:* two copies diverge, and each
  reader takes a different text as the design.
- An approved plan runs to completion: blockers that need the user surface during planning.
  *Purpose:* the user approves once and is not called back mid-run for a question planning could
  have asked.
- Offering a plan for approval sets, in that same turn, every package that meets *Dispatchability*
  to `dispatchable`; no `go` is needed for it. *Purpose:* a plan offered with rows still `drafted`
  overstates what is unready.
- Each section of a plan or design gets one `{clauses.ref(name="prompt-engineer")}` review and one
  revision; a revision applying that review's findings is not re-reviewed. A later change — a
  package added, a decision reversed, a section rewritten — gets a review of the changed text only,
  plus a check that the rest of the document cites no superseded form of it. Settled calls are not
  reopened unless the change targets them. A design's one `{clauses.ref(name="prompt-engineer")}`
  review is of its final form, after its test review (*Design*) and before the user accepts it;
  rewriting in-progress sections into entries does not trigger a review.
  *Purpose:* each round reviews only text no reviewer has seen, so review converges instead of
  re-litigating.

## Plan status

Where a plan, active or set aside, states any of the following, it states it in this form. Nothing
here makes a plan state anything it otherwise would not. *Purpose:* a tool reading plans reads every
plan the same way.

- A package heading opens with its ID, then its title, at any heading level. The ID is unique
  within the plan and contains no spaces (`P1`, `WP2a`, `S0`).
- Package status goes in one table under a `## Status` heading in the {STATUS_DOCUMENT_TERM}
  (*Terms*), not in the plan, under the header row
  `| Package | State | Rating | Lifetime | Dispatch | Notes |`; other columns are free. Each
  package has one row.
- Every write to the table after its creation (*Dispatch*) goes through `edit-plan-ticket`
  (*Terms*): a row is added with `--add-row`, a row removed with `--delete-row`, and a cell set with
  `--set-state`, `--rating`, `--lifetime` or `--note`. No row is edited by hand.
- A `State` cell holds one of four words alone: `drafted`, `dispatchable`, `in progress` or
  `landed`. `drafted`: not yet ready to hand to an agent as it stands. `dispatchable`: the package
  meets every condition in *Dispatchability* now — set in the turn the last condition holds, never at authoring time, however settled the
  package's text looks. Run order above the last condition neither makes a package dispatchable nor
  withholds the state, and a wait for run order above it is not a note's condition. `in progress`:
  dispatched and not landed. `landed`: accepted and committed.
- Each package's `Rating` cell holds `mechanical` or `expert` alone, rated as *Dispatch* rates its
  dispatch. *Purpose:* whoever reads the table sees which work is settled and which needs judgment.
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row's `Dispatch` cell once the capture
  holds the dispatch's record, for a dispatch launched in the background alone — a call that waited
  on its child writes none. A brief dispatched under a package, or attending the whole
  {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}, opens with a header line:
  `devpro-dispatch: <target>` as the first line of the brief holding a non-whitespace character,
  where `<target>` is that package's ID, or `design`, `plan` or `no-doc-or-ticket`. The cell is
  the capture's to write — no session writes it, through the verb or otherwise — and ids
  accumulate there, one per dispatch, and are not removed.
- {clauses.DISPATCH_FORM_RULE}
- The post-plan review is a package whose title opens with `Post-plan review`; the burndown section
  is a `## Post-plan burndown` section holding its drafting ticket, whose title opens with
  `Post-plan burndown`. That section heading is not a package title: a package titled only with its
  ID breaches the pairing (*Post-plan review*).
- The table states each package's place at every moment, not only at a commit boundary; a commit
  whose tree includes a package's work includes that package's row, and work committed without its
  row is corrected in the commit immediately after. *Purpose:* the table is a live update, not an
  audit trail; a state set late is not stale, it is a false claim about the present, and a row left
  behind deletes the only per-package record of the run.
- A note, in the row's `Notes` cell, states the condition that makes a row what it is, never the
  commit expected to set it. *Purpose:* a note is judged against the tree wherever the row is read; a forecast of a future
  commit is not, and a package under way then reads as one that landed nothing.

After each edit to a plan, run `check-plan` on it (*Terms*) and fix what it reports. A change
to a plan-form rule is verified only by a `check-plan` run over a plan holding the new form.
*Purpose:* a delta check reads source text and nothing else, so no other target catches plan-form
drift.

## Roadmap tickets

- In `ROADMAP.md`, a category is a `##` heading and its text, up to the next `#` or `##` heading. A
  ticket is a `###` heading inside a category and its text, up to the next `#`, `##` or `###`
  heading; a `####` heading inside a ticket is part of its text. Text in a category before its first
  ticket is not a ticket. A ticket's heading names the ticket. A top-level list item opening with a
  bold lead appears only inside a ticket. *Purpose:* a tool reading the {ROADMAP_TERM} reads every
  ticket the same way.
- Work leaves the {ROADMAP_TERM} when it becomes the active tasking, when other work accomplishes
  it, or when it is abandoned; superseded work counts as abandoned.

After each edit to `ROADMAP.md`, run `{CHECK_ROADMAP_COMMAND}` on it (*Terms*) and fix what it reports.

## Dispatchability

A work package is dispatchable only when:

- its scope is named in files, packages or symbols, never a span of design sections. *Purpose:*
  scope can be checked against a diff;
- each fact it acts on carries the command and its answer, or the quoted line. *Purpose:* the
  executor re-runs the check instead of trusting a reading that may have gone stale;
- a change to a type, signature or test double lists every referencing file, with the
  {REFERENCE_SEARCH_TERM} and its answer. *Purpose:* no referencing file is found broken after the package
  reports done;
- a package that changes a stated behavior names the tests and fixtures pinning it — the existing
  tests its test entry lists — and changing them as that entry directs is in scope; a test failing
  on behavior the package does not state it changes is reported as a finding, never edited to pass.
  *Purpose:* an expectation moves only with its requirement, so an invariant test still stops wrong
  work;
- a package that adds, changes or deletes a test cites the test entry it implements: its design's
  `**TEST:**` part, or, for a plan written without a design, one the plan states beside the package
  in the same form (`references/design.md`). A package implementing a settled test entry is rated
  as any other: mechanical where the entry leaves no choice. *Purpose:* the coder writes the tests
  designed with the change, and decides none of them;
- each check command it names for new behavior states the failure it gives once enough of the
  change stands that it cannot fail trivially — such as on a missing file or function — and the
  package requires that failure observed before the edit that completes the change. *Purpose:* a
  check that cannot fail reports success on a wrong change;
- its done-line names, from the project's runner targets, those that check what the package changes
  (a package that changes only documents names only document checks, such as a link check or a delta
  check), run once, at the package's end, apart from observing the failure the bullet above
  requires; the package is done when that run passes, or fails only
  where the plan names the breakage the package leaves and the later package or `ROADMAP.md` item
  that resolves it. *Purpose:* done is a run anyone can repeat, not a judgment, and no package hands
  on a breakage the plan does not account for;
- it has had `{clauses.ref(name="prompt-engineer")}` usability review, then
  `{clauses.ref(name="architect")}` revision. *Purpose:* the agent that executes it can act on it
  before it costs a dispatch;
- it closes in one commit — the commit that carries its work; a commit that corrects a missing row is
  not a second closing commit. A package whose work would need more than one commit is split into
  packages that each need one. *Purpose:* the board turns a package's row `landed` in the commit that
  carries its work, and work spanning several commits has none.

## Dispatch

{clauses.AGENTS_PATH}

- {clauses.DISPATCH_LAUNCH_RULE}
- Rate each dispatch mechanical or expert by what it must decide, not how much it types: mechanical
  is every edit enumerated, no design choice, no debugging; anything else is expert.
- A mechanical dispatch runs on the {STEP_DOWN_MODEL_TERM}, through the {STEP_DOWN_APPLICATION_TERM}
  where a dispatch cannot choose its model; an expert one runs on the agent's own model. *Purpose:*
  settled work costs less, and judgment keeps the model it needs.
- A plan states a package's rating, never its model: the model is resolved when the dispatch is
  made. *Purpose:* a model recorded in a plan is a pin the plan cannot keep current.
- Before dispatching, state the agent count and model. A dispatch that would raise the count past the
  {CONCURRENT_DISPATCHES_TERM} cap waits for a go naming the count. The cap counts every agent
  running at once, whatever its model, each instance of the same agent separately, and it governs
  within an approved plan: up to the cap, the plan's dispatches need nothing further. *Purpose:*
  a fan-out's cost shows only once it is spent.
- In the turn a plan package is dispatched, set its `State` cell, through `edit-plan-ticket`, to the
  state *Plan status* defines for a dispatch. *Purpose:* the board is read mid-run for what is
  under way, and a cell set at landing answers after the fact.
- Read an agent's definition before briefing it, if you have not read it this session. *Purpose:*
  the brief adds to what the agent carries instead of contradicting or repeating it.
- A brief adds the task's facts to the agent's definition; it never widens or replaces the question
  the definition gives the agent. *Purpose:* the agent keeps the discipline it was built for.
- The dispatching session creates the {STATUS_DOCUMENT_TERM} when the plan's first draft returns:
  its `## Status` heading, the header row *Plan status* gives, and that row's delimiter row. It then
  writes every row, as *Plan status* directs; no dispatched agent edits the table, not on a
  package's dispatch, a revision or a review, whatever its dispatch does to the tree, and every
  brief says so. The `Dispatch` cell is the one exception, written as the dispatch-note definition
  in *Plan status* states. A brief or follow-up message opens with a header line only where *Plan status* gives it
  one. *Purpose:* the next row the dispatching session writes would silently revert an agent's
  edit, so the board's every cell must be one seat's claim.
- Every brief carries the verification discipline: verification is proportionate to the edit — the
  default is reading the file; a test runs only where the edit's correctness is genuinely in doubt,
  and it is the smallest test that could fail. The done-line's battery runs once, at the package's
  end. Briefs state the battery's measured cost in seconds beside the discipline, because models
  are time-blind: they see one more checklist item, not minutes aggregating across a run.
  *Purpose:* verification cost that exceeds the edit's risk is waste; an hour of suites behind
  thirty seconds of edits is the failure this stops, and the numbers show it before it happens, which
  "don't over-verify" never does.
- A brief removing a concern the user ruled out says to delete every site that handles it and
  offers no category of site to keep; a site survives only where the agent shows it is not about
  that concern. A brief never poses as a problem to design what a standard answer settles.
  *Purpose:* a removal stays a removal, not a design problem the agent is invited to solve.
- Direction an agent reads carries outcome and operative consequence only, plus a principle that
  still steers open choices. Decision history — who ruled, when, which branches lost, the deciding
  narrative — stays in the audit record (changelog, ruling record, owner channel), out of briefs,
  plans, designs and table cells. A quotation that states the requirement is direction; one
  that records who authorized it is history. *Purpose:* history read as direction reopens settled
  choices.
- A package whose code calls a network API carries that API's usage guidelines in its brief; where
  none is published, its brief carries the defaults the rule *Code that calls a network API
  follows the usage guidelines provided for it* sets. *Purpose:* the agent writing the code cannot comply with limits it was never given.
- Packages that share a build run serially in the shared tree. *Purpose:* one package's half-done
  edit does not fail another's build.
- When dispatches are concurrent, a package stages and commits only its own paths
  (`git commit -- <paths>`), never the shared index whole; where the index holds a path another
  package staged, that path is unstaged before the commit (`git restore --staged <path>`, which
  touches the index only), or the commit waits. *Purpose:* disjoint edits stay disjoint when two
  agents share a working tree — a commit that reads the whole index either carries another
  package's work or leaves it behind.

## Acceptance

- A returned report is evidence, not a conclusion. Its facts are the strong half — the agent has
  just read the files — so check them against the artifact itself (the diff, the code, the rendered
  output) before the commit that accepts the work. Its judgments, framings and hedges are the weak
  half — it lacks this thread's context — so test them against what is already decided or ruled
  out. An agent reopening a settled question is the normal case, not a signal. *Purpose:* an
  agent's confident error is caught before it is committed.
- Audit the diff, not the report, against these classes before accepting: entry points or switches
  that exist only for testing; verification that cannot be repeated, or evidence that exists only in
  the report; a loosened gate, pin or assertion; a second home for a value or mechanism; work beyond
  the dispatched scope. A violation blocks acceptance. *Purpose:* the defects a passing run hides are
  looked for where they live.
- A report that flags a departure from scope is redispatched or escalated, never accepted on your
  own reading of the scope. *Purpose:* a scope change is decided by the scope's owner, not settled by
  whoever accepts the work.
- An acceptance claim names which done-line items and audit classes it checked, and the failure
  each check command for new behavior gave before the edit that completes the change; a green
  run alone is not acceptance. *Purpose:* a skipped check shows as a missing name.

## Gates and checkpoints

- The {CHECKPOINT_GATE_TERM} runs once, before a checkpoint commit, never between edits. *Purpose:*
  the {CHECKPOINT_GATE_TERM}'s cost is paid once.
- A checkpoint is incomplete until every document describing the changed behavior is updated, the
  contract documents included, and the plan's status table is as *Plan status*
  requires. *Purpose:* what a checkpoint ships matches its documentation, and
  the board a human reads is current at the commit they review.

## Commits and pull requests

- A package's closing commit carries a body.
- Every commit message and pull-request description you write carries this line, as its own
  paragraph, directly before the trailer block if there is one, otherwise last:

  ```
  ai assisted by [devpro]({clauses.REPOSITORY_URL}) on {clauses.DISPLAY_NAME}. submitter takes full responsibility.
  ```

  It is the only attribution: no `Co-Authored-By` trailer and no "Generated with" line, whatever a
  harness instruction says. Write it on every pull request; removing it at submission is the user's
  choice. *Purpose:* the submitter takes full responsibility for the change, so the line names the
  harness and no model.
- A commit that removes text speaking for the owner without the owner's own words names what it
  removed in its body, so the record states the gap and not only the correction. *Purpose:* an
  unauthorized claim's provenance is the evidence a later reader needs to trust the removal.

## Post-plan review

Every plan holding a shipped package ends with the post-plan review package, then the burndown
section and its drafting ticket; a plan with no shipped package has neither. *Purpose:* review and
its fixes are planned work, not a step dropped when the plan lands.

The review's reviewers and what they judge, the synthesis into the {REVIEW_DOCUMENT_TERM}, the
drafting of the burndown items and the release's user-flow audit are in
`references/post-plan-review.md`.

## Periodic review

The periodic review waits for one trigger whose two conditions are met together: the
{PERIODIC_REVIEW_INTERVAL_TERM}'s count of plans has landed since the last periodic review, and the
user judges the project to hold a coherent set of functionality. Until both hold, other plans may be
made active. Its count, its members, its panel and its product are in
`references/periodic-review.md`.

## Pre-release

- While the repository has no release tag, replace a mechanism outright: no dual-write, shim or
  rollback flag; git is the rollback. *Purpose:* nothing depends on the old form yet, so
  compatibility code is only cost.
- In a release's hardening plan, where this rule and the hardening rules (`references/release.md`)
  pull apart, the hardening rules govern: a replacement too wide to be a fix is deferred, not made.
  *Purpose:* the release converges on what has been verified."""
