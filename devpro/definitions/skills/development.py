"""development: the skill that carries one development process for the main session — design,
planning, dispatch, acceptance, checkpoints and post-plan review — and the references that start a
project on it, bind its terms, adopt it into a project with process of its own, keep its project
documents and run a release.

Each term is one constant here, and every mention in the skill's files interpolates it, so no
two files can name a slot differently.
"""

from devpro import clauses
from devpro.definition import Definition, SkillFile
from devpro.vocabulary import Kind

ACTIVE_DESIGN_TERM = "active design"
ACTIVE_PLAN_TERM = "active plan"
PARKED_DESIGNS_TERM = "parked-designs directory"
SCRATCH_TERM = "scratch directory"
CHECKPOINT_GATE_TERM = "checkpoint gate"
REFERENCE_SEARCH_TERM = "reference search"
STEP_DOWN_MODEL_TERM = "step-down model"
STEP_DOWN_APPLICATION_TERM = "step-down application"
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

DEFINITIONS = (
    Definition(
        name="development",
        kind=Kind.SKILL,
        description=(
            "Production-grade development process for agentic work under human ownership: starting, "
            "designing, planning, executing, delivering."
        ),
        body=f"""## Route

| the situation | read |
| --- | --- |
| starting a new project | `references/new-project.md` |
| a rule needs a term that has no default and is unbound, or the user asks to set up the process | `references/project-setup.md` |
| a project with process already written takes up this skill | `references/adopting.md` |
| planning or running a release | `references/release.md` |
| writing, revising or reviewing the project documents | `references/project-documents.md` |
| writing or applying a design's deltas | `references/design.md` |
| a drive the user names at need — a survey, an observation, a reorganization — or the question of what drives exist | `references/intermittent-drives.md` |
| the {PERIODIC_REVIEW_INTERVAL_TERM}'s plans have landed and the user judges the project at a coherent boundary, or the user directs a review over work accumulated across plans | `references/periodic-review.md` |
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
| {REFERENCE_SEARCH_TERM} | `git grep -l '<name>'` | lists every file that references a name |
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
  which also makes the one revision that follows the design's one
  `{clauses.ref(name="prompt-engineer")}` review (*Plans*). *Purpose:* the design is drafted and
  revised by one seat, as the plan is.
- The session may draft a design itself where the user drives the design, as through a settled
  question-and-answer. *Purpose:* the session may draft a design but not a plan (*Plans*), and a
  drafted design neither owes the dispatch nor forbids it.
- After its level-1 heading, a design's final form states its intent: the outcomes and for whom, in
  a few sentences, with no history or rationale. The rest is the change it makes to SPEC.md,
  ARCHITECTURE.md and the code. `references/design.md` gives the opening's form and how the entries
  are written. Its only `##` sections are `{SPEC_DELTA_TERM}`, `{ARCHITECTURE_DELTA_TERM}` and
  `{CODE_DELTA_TERM}`, spelled exactly so, in that order; it carries each one its change has entries
  for, and at least one. Scope, sequencing and release belong to the plan, and a decision finer than
  SPEC.md and ARCHITECTURE.md record is the executing agent's call. *Purpose:* what the user accepts
  is the change the work lands in the documents and the code, not a description a later step must
  translate into it.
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
  reopened unless the change targets them. A design's one review is of its final form, before the
  user accepts it; rewriting in-progress sections into entries does not trigger a review.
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
  dispatch. *Purpose:* whoever reads the table sees which work runs on the
  {STEP_DOWN_MODEL_TERM}.
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row's `Dispatch` cell once the capture
  holds the dispatch's record. A brief dispatched under a package, or attending the whole
  {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}, opens with a header line, and so does a
  follow-up message that resumes a dispatch to work under a work package, the whole design or the
  whole plan: `devpro-dispatch: <target>` as the first line of the brief or follow-up message
  holding a non-whitespace character, where `<target>` is that package's ID, or `design` or `plan`;
  any other brief carries none. The
  cell is the capture's to write — no session writes it, through the verb or otherwise — and ids
  accumulate there, one per dispatch, and are not removed.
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
- a package that changes a stated behavior names the tests and fixtures pinning it, and updating
  them is in scope; a test failing on behavior the package does not state it changes is reported as
  a finding, never edited to pass. *Purpose:* an expectation moves only with its requirement, so an
  invariant test still stops wrong work;
- a package that adds a test names the defect the test fails on, by the test-precondition clause
  the coder and platform-expert definitions carry. *Purpose:* an order for a test with no named
  defect is refused before a dispatch exists;
- its done-line names, from the project's runner targets, those that check what the package changes
  (a package that changes only documents names only document checks, such as a link check or a delta
  check), run once, at the package's end; the package is done when that run passes, or fails only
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

- Rate each dispatch mechanical or expert by what it must decide, not how much it types: mechanical
  is every edit enumerated, no design choice, no debugging; anything else is expert. Mechanical
  runs on the {STEP_DOWN_MODEL_TERM}, through the {STEP_DOWN_APPLICATION_TERM} where a dispatch cannot choose
  its model; expert runs on the agent's own model. *Purpose:* settled work costs less, and judgment
  keeps the model it needs.
- A plan states a package's rating, never its model: the {STEP_DOWN_MODEL_TERM} is resolved when the
  dispatch is made, as *Terms* states, not written into the plan. *Purpose:* a model recorded in a
  plan is a pin the plan cannot keep current.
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
  in *Plan status* states. A brief opens with a header line only where that definition gives it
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
  none is published, the brief's defaults are 3 seconds between calls to the same API and no
  concurrent calls to it, and retry, backoff, identification and a per-run cap are the brief's to
  set. *Purpose:* the agent writing the code cannot comply with limits it was never given.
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
- An acceptance claim names which done-line items and audit classes it checked; a green run alone is
  not acceptance. *Purpose:* a skipped check shows as a missing name.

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
  *Purpose:* the release converges on what has been verified.""",
        files=(
            SkillFile(
                path="references/new-project.md",
                body=f"""Take a project from nothing to working under this skill. Work through the steps in order: each
one's answer feeds the next.

1. **What it produces.** Establish with the user what the project's output is — a CLI, library,
   service, app, document set, paper, analysis.
2. **Whether it needs code.** Where it does, settle its language and platform: draw out the user's
   constraints — target platform, ecosystem, deployment, performance, their own familiarity — and
   the `{clauses.ref(name="architect")}` agent may propose from them. This skill recommends no language. *Purpose:* the
   choice follows the project's constraints, not a habit.
3. **What it is built from.** Propose a breakdown of the project into pieces — the standard ones,
   the few new ones, and the new effect where there is one — and have the user correct it.
   *Purpose:* the project documents start from what the project is most like.
4. **The project documents**, drafted from 1–3 as `references/project-documents.md` describes:
   THESIS.md by you with the user, from 3's breakdown; SPEC.md and ARCHITECTURE.md by
   `{clauses.ref(name="tech-writer")}` with the user; CONVENTIONS.md by you, from the choices made in 2. Where the project has code, `{clauses.ref(name="architect")}` produces its project skeleton, held
   to SPEC.md; ARCHITECTURE.md is drafted from that project skeleton's invariants, module skeleton
   and structural acceptance criteria. A behavioral acceptance criterion in the project skeleton (an
   outcome, not a mechanism) that SPEC.md does not already state is a SPEC.md gap raised with the
   user, not ARCHITECTURE.md content.
   `{clauses.ref(name="prompt-engineer")}` reviews
   each of the four drafts before the user accepts it, and authors and reviews their changes from
   then on; the user remains their owner. A project
   with no code may omit ARCHITECTURE.md, at the owner's choice. *Purpose:* each document is drafted
   by the agent whose discipline it needs.

   Dicing them is the `{clauses.optional_ref(name="docdicer")}` skill's.

5. **A runner**, if one is needed: `just` by default; `make` only where the project has targets that
   must rebuild only when their inputs are newer than their outputs. A project on an ecosystem's
   native task surface (npm scripts, cargo) still gets a justfile whose recipes call into it.
   Record the choice in CONVENTIONS.md, then settle the runner targets the {CHECKPOINT_GATE_TERM}
   will name. *Purpose:* the {CHECKPOINT_GATE_TERM} takes the form every done-line takes: runner
   targets.
6. Go to `references/project-setup.md` to bind the terms.

A project with no code has runner targets too: its done-lines and its {CHECKPOINT_GATE_TERM} may
name a link check, a delta check or a document build.""",
            ),
            SkillFile(
                path="references/project-documents.md",
                body=f"""How the project documents are written and kept right. They rank THESIS.md, SPEC.md, ARCHITECTURE.md,
CONVENTIONS.md: the documents *above* one are those before it in that order, and each is written and
checked against them.

## Vocabulary first

One term for each meaning and one meaning for each term, across every document. Use the standard
word wherever one exists. Define only a coinage, or a common word used in a sense a reader would not
assume; a term of art used as its field uses it gets no definition, and a standard word used in its
standard senses, pinned by its context, is not a collision. No all-caps terms: a model reads one as
a placeholder. No location term whose place changes by case: name the directory each case uses.
Terms are settled in THESIS.md first and carry downward: a THESIS.md piece is named with the term
its field uses for that kind of piece, never with the lower documents' current words, and a lower
document may coin a narrower term tied to it. Before the first set is drafted, and before a full
review or a recovery revises a set, write the inventory — each concept, its one term, its meaning in
a sentence, every variant in use and where — in the plan doing the work, and have the user accept
it before any other text changes. A routine edit uses the settled terms; one that needs a new term,
or a new meaning for one, puts it to the user as one line with the proposed term. *Purpose:* a
requirement means one thing only when its words do.

## What each document holds

- **THESIS.md**: what the project is, what each piece is most like, and where each piece stops. A
  passage stays only if it changes what an agent building the project decides; motivation written
  for a person goes in the README.
- **SPEC.md**: outcomes the project's consumer observes, which any compliant implementation, in any
  language, meets.
  It defines every term it uses and never sends its reader to another document for a requirement.
  It presents the one way every consumer runs the system; maintainer conveniences are
  ARCHITECTURE.md's or CONVENTIONS.md's.
- **ARCHITECTURE.md**: how this implementation meets each SPEC.md outcome.
- **CONVENTIONS.md**: the project's own process and house rules. A rule that would hold in every
  project using this skill is not the project's: report it as a change to the installed agent set,
  requested where its `!GENERATED!` banner says.

Code symbols, internal layout, tools and checks are mechanism, never THESIS.md's or SPEC.md's. Each
document opens by listing what it does not hold, in these words, the same across the set: no
consumer-facing behaviors or outcomes (SPEC.md's), no mechanisms or code structure
(ARCHITECTURE.md's), no project-specific process (CONVENTIONS.md's) — naming each that is not its
own. *Purpose:* content drifting into the wrong document shows against its list.

A document kept as a tree (*Terms*) carries that list in its entry point.

## THESIS.md: what each piece is most like

THESIS.md opens with a paragraph saying in plain terms what the project does, and, where its scale
is small, saying so once. Then a table, `piece | most like | it is not`, with a row for every kind of
thing THESIS.md names, or a line saying that kind has none yet:

- **most like** names the standard pattern. A small, scoped version of a larger system carries the
  scoping word here. A new piece is described by the standard pattern it departs from, and how.
- **it is not** names the larger system the piece resembles and must not become, by what makes that
  system larger — external consumers, further media — never by the row's own pattern. It never rules
  out something the system does, and never names something the system already uses.
- For example: `| Storage | A local, internal tiered storage and retrieval scheme | A backup system
  or external tiered storage |`.
- A row is plain, not thin: it names every job the piece does and states no behavior of any of
  them. How a piece treats its inputs (verbatim, merged, replaced whole) is SPEC.md's; what it is
  built from is ARCHITECTURE.md's. Where a check is cut from THESIS.md as mechanism, the property it
  secured stays, stated as a property.

Then two rules: a piece's conventional answer is its default; growing a piece toward its "is not" is
out of scope. Then the new pieces and the new effect, as a closed list: these, and only these. A new
effect is a result the pieces produce together that no piece produces alone, stated as an outcome; a
project with none states none. Novelty language appears only in that list. *Purpose:* an agent
building a piece described as what it is most like draws on everything known about that kind of
piece and makes the expected choices; a piece framed as unprecedented leaves it nothing to
interpolate from, so it invents.

## What the documents leave out

- A topic named only to dismiss it is purged, not disclaimed: the disclaimer teaches the reader the
  topic matters, and a reader working from the standard pattern never raises it unless the text
  does. A concern the user rules out appears in no document and is handled by no code — not even
  code that implements the ruling; errors the platform raises are handled like any other error.
- A check earns its place by enforcing something the contract documents state; a check for a
  condition they do not name is a rule nobody asked for, and goes.
- Specificity past the reader's need: a project document states each subject at the exactness its
  reader needs to act on it or check it, and no finer. Where the code states a fact in its own text —
  a signature, a field list, a value's spelling — the document names the fact and leaves the exact
  form to the code it names, transcribes it only where the document's reader must check that form:
  a transcription is a second home for a statement only the code's changes move.
  The rule holds the durable documents; a plan or a design is
  short-lived and states whatever its work needs.
- A guard that standard tools in the same role lack is a departure: it tells every reader the
  project is different, and they reach for unusual designs elsewhere. It goes unless ARCHITECTURE.md
  states a reason for it that holds.
- Where a comparison with standard tools decides whether one check stays, apply the same comparison
  to every check of that concern.
- A statement of the owner's intent, permission or practice is authorized only by the owner's own
  words; without them it goes. *Purpose:* a claim the owner never made reads the same as one the
  owner made.

*Purpose:* the documents and the code teach their readers only what the project does.

## Cold reads

After a document is drafted, or revised under *Full review* or *Recovering a drifted set*, give it,
with only the documents above it, to `{clauses.ref(name="architect")}` and to the project's coder agent
(`{clauses.ref(name="tech-writer")}` for a project with no code).

{clauses.COLD_READ_RULE}
- Ask orientation questions only: for THESIS.md, what each piece is most like and what it must not
  grow into; for a lower document, what it promises or how it meets that, where it pushes a piece
  past its "is not", what it contradicts, and what in it belongs in another document. Never ask what
  the reader would build or where it was left guessing: the answer is a specification, not a
  reading. Do not point the reader at the "is not" column: the test is whether the document holds
  it unaided.
- SPEC.md is read twice: with THESIS.md, and with no other document.
- A finding counts when it shows a reach past an "is not", a contradiction, content in the wrong
  document, or a term the document uses and does not define. A request for more detail is the next
  document's to answer, not a gap. The reader sets aside the project's context, not general
  knowledge: a finding no generally informed reader would raise is dropped.
- Fix the document read, then read again with fresh readers; stop when findings shrink to trivia,
  usually after two reads.

*Purpose:* the document is tested as its readers will meet it.

## Writing the first set

1. The vocabulary inventory (*Vocabulary first*).
2. Write THESIS.md with the user, from the project's breakdown into pieces; cold-read it.
3. Write SPEC.md against THESIS.md; cold-read it both ways.
4. Write ARCHITECTURE.md against both; cold-read it.
5. Write CONVENTIONS.md last, holding only the rules the work has turned up so far; it grows as the
   project does.

Each document is accepted before the next is started. *Purpose:* each document is written against
settled ones, so a fault is found in the document that holds it, not two documents later.

## Full review

Because each edit to a document is reviewed only as a diff, the documents drift from each other and
from the code unseen. The periodic review (`references/periodic-review.md`) holds a full review of the
project documents, skipped when no substantive document change has landed since the last one. It
reads each changed document whole against the documents above it and against the code, and judges
only what changed since the last full review: a settled passage is not reopened.

Where the documents are diced (*Terms*), the full review reads each one undiced.

Its faults, in the order they are settled, each fix resting on the ones before it:

1. vocabulary;
2. novelty language outside the closed list;
3. contradictions, each checked against the code before the user decides;
4. terms left undefined, and requirements sent to another document;
5. mechanism in the wrong document;
6. a piece pushed past its "is not", where the user decides whether the document or THESIS.md moves.

*Purpose:* drift no diff shows is found on a trigger the process holds, not one someone must
remember, and each review converges because it judges only text no full review has seen.

Where the periodic review staffs it with the panel, the seats report and the order above sequences
the fixes.

## Recovering a drifted set

A set whose faults are too many to correct one by one is revised whole, as its own plan:

- The vocabulary inventory (*Vocabulary first*).
- Undice the documents, where diced, into a tracked working directory the plan names. Revise each as
  one document, top down, against the accepted ones above it, cold-read before the next; then dice
  them back over the originals.
- Within a document, settle one kind of fault at a time, in the order *Full review* lists. A cold
  read lists every kind; each finding waits for its turn.
- Have the user decide principles once, and single findings only where a fact or a call between
  THESIS.md and the document needs it — one line per question, with the proposed answer.
- Another plan that edits the same documents waits until they are diced back. Text that plan will
  delete is cut where this revision meets it, never reworded.

*Purpose:* a whole document is revised more reliably than its leaves.""",
            ),
            SkillFile(
                path="references/project-setup.md",
                body=f"""Bind the terms this skill's rules need and the project has not bound. Ask the owner about each,
and record each answer as a binding (SKILL.md, *Terms*). Where the project has no CONVENTIONS.md,
propose creating one to hold them. Reached because a rule needs one term, ask for that term alone.

- **Each term marked — in the *Bindable terms* table in SKILL.md's *Terms*, other than the two
  below.** Ask for its value; for a gate, the runner targets by name. Record every answer.
- **The {STEP_DOWN_MODEL_TERM}.** Offer the default named in the sentence after the *Bindable terms*
  table, where one is there; where none is, it is a term with no default. Record the answer only
  where it departs from the default.
- **The {STEP_DOWN_APPLICATION_TERM}.** Only where this session's dispatch tool cannot set a model:
  ask how a mechanical dispatch gets the {STEP_DOWN_MODEL_TERM}. Record the answer.

A term with no default that the owner leaves unanswered is written into CONVENTIONS.md as a note
`TODO: <term>:`, so the lookup in SKILL.md's *Terms* finds it, and setup moves on to the next.
*Purpose:* setup reaches its end, and the gap sits where the term's binding will go.""",
            ),
            SkillFile(
                path="references/adopting.md",
                body=f"""Bring a project whose process is already written somewhere under this skill. Nothing moves
without the user's go.

1. **Find every place the project states process**, wherever it lives: a CONVENTIONS tree or single
   file, CONTRIBUTING, README, AGENTS.md, a harness agents file, a linked wiki. Text between the
   `vvv-devpro` and `^^^-devpro` marker lines, or in a file under a `!GENERATED!` or
   `!INSTALLED!` banner, belongs to the installed agent set, not the project: skip it. When this
   step finds no process statement in any place it searched, there is nothing to classify: go to
   `references/project-setup.md`.
2. **Classify each statement** against this skill's rules:
   - **duplicate** of a rule here → propose removing the local copy;
   - **value** for a bindable term here → propose recording it as a binding (SKILL.md, *Terms*);
   - **refinement**, a stricter or narrower version of a rule here → propose stating it in
     CONVENTIONS.md as a local rule;
   - **contradiction** of a rule here, or of what a fixed term is fixed as → propose stating it in
     CONVENTIONS.md as a local rule, which overrules this skill's; where it relocates the
     {ACTIVE_PLAN_TERM}, {ACTIVE_DESIGN_TERM}, {PARKED_DESIGNS_TERM} or `ROADMAP.md`, say that a
     tool reading them will not find them there;
   - **no counterpart** → the project's own; it stays where it is.

   Where the project has no CONVENTIONS.md, propose creating one for the values, refinements and
   contradictions. *Purpose:* each rule has one home, and the project's departures are written
   where this skill's reader looks for them.
3. **Present the classification** with a count per class and the sections of this skill the
   contradictions hit. A statement no class fits cleanly is a question for the user.
4. **Where contradictions hit *Dispatch*, *Acceptance*, or *Gates and checkpoints*, say plainly that
   this skill does not fit the project.** *Purpose:* overruling those sections leaves a different
   process running under this one's name.""",
            ),
            SkillFile(
                path="references/release.md",
                body=f"""A release is a sequence of plans under one owner, each one job — the work one engineer would
contribute — taken through the {ACTIVE_DESIGN_TERM} and the {ACTIVE_PLAN_TERM} like any other work. Its membership
is the plans that carry its `Release:` line and land before the owner activates the hardening plan.
Free development activates plans for the release one at a time, each an ordinary plan with its own
post-plan review and burndown section; the hardening plan, whose H1 heading opens with `Release hardening`, hardens the
release and delivers it. A plan names the release when it is activated for it: the first non-blank
line after the plan's H1 heading is `Release: <version>`, exactly that form. Work in the
{PARKED_DESIGNS_TERM}, plan or design, names no release. *Purpose:* the plan under way shows the
release it serves, and no release is promised for work not yet taken up.

## Scope

- Planning a release's jobs ahead is optional and the owner's choice; a release may also be
  assembled plan by plan. Where the owner plans ahead, the list of intended jobs is the owner's to
  keep, for example in `ROADMAP.md`. *Purpose:* the release's shape is the owner's to set, and the
  skill keeps no list of it.
- Each feature considered and not chosen goes into `ROADMAP.md`, and design already done for it into
  the {PARKED_DESIGNS_TERM} with no release named. *Purpose:* scoping a feature out loses nothing, so
  nothing is kept in to save it.
- Every package in the release's plans is shipped (SKILL.md, *Plans*): persistent work's lifetime is set to shipped
  when its plan is taken into the release. *Purpose:* the process a shipped package owes is paid
  before hardening, not during it.

## The line

- Free development ends when the owner activates the hardening plan; never activate it yourself,
  whatever has landed. *Purpose:* the scope closes when the owner decides it has.
- After the line, nothing new is activated for the release: a new feature or improvement goes into
  `ROADMAP.md`. *Purpose:* hardening converges only on a fixed scope.

## Hardening

- A fix changes only what its defect needs; no refactor, rename or cleanup rides along — those go
  into `ROADMAP.md`. *Purpose:* each fix leaves intact everything already verified, including
  checks a person made that no test repeats.
- A livable issue whose fix needs more change than the defect's own site is deferred: record it in
  `ROADMAP.md` and name it in the hardening plan's status. *Purpose:* the release ships a known issue
  rather than an unverified change of mechanism.
- Each fix's report and commit message state what else it can affect: callers, data, behavior
  outside the defect's own path. Whether hardening is converging is the owner's judgment of those
  consequences, never a measure of the change's size. *Purpose:* the owner judges from what a fix
  can reach, which its size does not show.

## Delivery

- The release is tagged after the hardening plan's drafting ticket lands, on a commit the
  {CHECKPOINT_GATE_TERM} passed on; any change after that run, a version bump included, runs it again.
  *Purpose:* what ships is what was reviewed and verified.""",
            ),
            SkillFile(
                path="references/design.md",
                body=f"""The opening and entries a design's final form holds (SKILL.md, *Design*), in the sections it carries.

- A design opens with a level-1 heading naming the change, then its intent statement before any `##`
  heading, then this line as its own paragraph, verbatim apart from where it wraps:
  "{DESIGN_SUMMARY_LINE_TERM}"
  A diced design holds all three in its `entry-point.md`. *Purpose:* a reader of the entries knows
  what they are for, and a summary is never checked against them.
- `{SPEC_DELTA_TERM}` and `{ARCHITECTURE_DELTA_TERM}` hold one `###` entry per leaf they change; in an
  undiced document, one per section at the level whose `#anchor` the entry's heading links. An entry
  runs to the next `#`, `##` or `###` heading, so a `####` heading inside it is part of its body.
  - The heading of an entry for a diced document names the leaf: a markdown link where the leaf
    exists, plain text where the change creates it.
  - The heading of an entry for an undiced document names the document and section: a markdown link
    to the section's `#anchor` where the section exists, plain text where the change creates it.
  - The body, in that document's voice, is exactly one of: one or more pairs of a passage of the
    target and its replacement; the whole text of a new leaf or section; a statement that the leaf
    or section is removed. Each passage, each replacement and each whole text is a fenced block, a
    pair's passage marked `**As it stands:**` and its replacement `**Becomes:**`.

  *Purpose:* an entry is applied to its target as written, with nothing left to interpret, and the
  headings and tables it carries are never read as the design's or the plan's own.
- `{CODE_DELTA_TERM}` holds one `###` entry per leaf or section the code is held to, for code changes
  that leave SPEC.md and ARCHITECTURE.md as they stand: a fix, where the code breaks a statement the
  leaf or section makes, or a refactor, where it reworks code the leaf or section describes without
  changing what it says. A change to code no leaf or section describes either gets an entry under
  `{ARCHITECTURE_DELTA_TERM}` describing that code, or is finer than the documents record and is the
  executing agent's call.
  - The heading names the leaf or section the entry holds the code to, as for the other deltas; it
    is a link, since the target exists.
  - The body states, for a fix, what the code does against what the leaf or section says; for a
    refactor, what changes in the code and that the leaf or section stays true. Nothing is applied
    to the leaf or section.

  *Purpose:* each designed code change answers to a statement the documents make, so no design
  lands code they do not describe.""",
            ),
            SkillFile(
                path="references/intermittent-drives.md",
                body=f"""The methods for work a user names at need, when the standing cycle does not carry it. Nothing
here runs on a schedule, an interval, or an agent's own judgment: the user directs the drive and
the moment, and no seat starts one — an agent that sees the conditions for one met proposes it to
the user and waits. *Purpose:* the methods a run proved valuable stay written and reusable at
need, without becoming steps the cycle performs by default.

## The constraints

- **The gate.** The user directs the drive and the moment. A drive waits for a quiescent
  repository: the {ACTIVE_PLAN_TERM} landed, its {REVIEW_DOCUMENT_TERM} consumed, no work in flight.
- **The order.** A drive inventories before it judges, and it proposes without executing: the
  rework its findings justify runs as plan packages, never inside the drive.
- **The product.** A findings document — the inventory, the judgments, each fact stated with the
  command that answers it. A drive fixes nothing and runs no probe beyond its stated method. The
  fixes its findings justify go to the next plan's packages or to the {ROADMAP_TERM}, never the
  drive; where the user directs the findings into a review instead, they land as that review's
  findings.
- **The life.** The product document is tracked and dies in the commit that lands the plan it fed.
  A drive's method lives here; a drive's instance lives in the plan it fed and dies with it.
- **The preference.** Where a drive's finding is a check a machine could run every test pass, the
  finding's home is the gates, not the next drive. The drive judges what a machine cannot: shape,
  balance, marginal value.

## The test-suite survey

A full read of the test suite's shape. The inventory first: per-directory collection counts, each
file's subject in a line. Then the lenses the user's brief states — the pattern one run used:

- **Shotgun versus deliberate.** For each parametrized or generated family, ask: does any single
  input case fail for a reason no other case in the family fails for? Where none can, the family
  proves one fact by iterating an input space, and it collapses to a representative per distinct
  failure mode. The count drops as a side effect, never as a goal.
- **Tier balance.** Classify the suite by what its cases exercise — unit, contract/integration,
  end-to-end — and read the unit layer's marginal tests against what the integration tier holds:
  past roughly eighty percent unit coverage, a marginal unit test is a prime suspect for
  form-over-function.
- **Suite health.** Duplicate test names, tests defined where no collection reaches them, a file
  interleaving subjects, a collection count that drifts without a named change.

A survey is the drive to offer after a large restructuring, when the suite has grown materially,
or when the user suspects form-over-function has accumulated — the user directs it.

## The observation drive

Where a contract states a behavioral fact nothing has measured — an outcome the documents assert
and no run has answered — the drive to offer is the observation: measure the fact, and land what
the measurement answers. The shape: state the prediction from the code first; record the method and
the raw output to the {SCRATCH_TERM} before any conclusion; then land one of two things, and they
are different. Where the measurement answers the claim, the measured fact goes into the document
leaf making the claim — and where the observed fact is one a runner could pin every test pass, the
pin goes to the gates as a finding. Where the measurement cannot reach the claim, the leaf states
the unsettled state instead, and the raw record is cited. A residual candidate the observation
leaves after its fact lands goes to the {ROADMAP_TERM}. A worked instance: the wholesale
replacement of a plugin directory under a running session whose own module watches that directory —
the prediction held: the host's file-watch events arrived batched, one refresh landed after the
write pass, and the session's registration was restored without going empty; the measured account
landed beside the entry leaf, and the batching's end went to the {ROADMAP_TERM} as a candidate.

## The suite reorganization drive

Where layout debt accumulates — interleaved subjects, monolithic files, seams the packages suggest
the tests should follow — the drive to offer is the reorganization. The shape: inventory the suite,
propose the layout the package seams name, and cut the move as packages. The acceptance is stated,
not judged by eye: the test runner's collection count before the move and after is equal, or the
difference is exactly the one the move intends, the count taken by the same collection run on both
sides. A worked instance: the suite split along package seams, each directory one seam with its own
conftest, the runner scripts moving with the seam they serve.""",
            ),
            SkillFile(
                path="references/periodic-review.md",
                body=f"""The periodic review's count, its members, its panel and its product. Its trigger is SKILL.md's
*Periodic review*.

- The count is read from the history: a plan's landing commit says it lands a plan, and a periodic
  review's landing commit says it lands a periodic review. *Purpose:* the count needs no file of its
  own to keep current.
- Its members are the reviews it comprises, each with its own subject and last-run date, skipped when
  its subject has had no substantive change since then: one entry, the full review of the project
  documents (`references/project-documents.md`, *Full review*), whose seats are the panel's. Each
  member judges only what changed since it last ran, and reopens nothing settled. *Purpose:* the
  review converges instead of re-litigating the whole project every round.
- The review runs like the burndown section, wider in panel and aperture: its tracking plan opens
  as the panel is dispatched, carrying a ticket per seat beside a ticket for drafting the review's
  plan from the findings; that drafting is the {clauses.ref(name="architect")} definition's to write
  (*Plans*), and the drafted items become dispatchable as any plan's packages do
  (*Dispatchability*). *Purpose:* the review's running state is on the board as any plan's is, and
  its plan is drafted from findings, never before them.
- The full review is staffed by a default panel of eight, two seats for each of
  `{clauses.ref(name="architect")}`, `{clauses.ref(name="prompt-engineer")}`,
  `{clauses.ref(name="tech-writer")}` and the project's coder agent
  (`{clauses.ref(name="tech-writer")}` for a project with no code). Each kind's conformance seat
  judges to that agent's own review criteria and owns no consistency pair, reporting the departures
  from THESIS.md, SPEC.md, ARCHITECTURE.md or CONVENTIONS.md those criteria surface, and its
  consistency seat is the one the pairs below assign. *Purpose:* one seat given both questions
  answers the first and skims the second, so the split is what buys the second question.
- Each consistency seat owns its pairs and reads both sides whole:
  - `{clauses.ref(name="prompt-engineer")}`: THESIS.md against SPEC.md;
  - `{clauses.ref(name="architect")}`: SPEC.md against ARCHITECTURE.md;
  - `{clauses.ref(name="tech-writer")}`: SPEC.md's coverage of `README.md` and the human-facing
    guides against those texts;
  - the project's coder agent: ARCHITECTURE.md against the code, and each CONVENTIONS.md rule
    against how the repository behaves.

  *Purpose:* one owner per pair keeps a single defect from being reported by three seats, and a text
  read in part hides contradictions a whole read shows.
- A review over work accumulated across several landed plans — the periodic review, or one the user
  directs — has no design: it delivers findings, not a contract delta, so it goes straight to a plan,
  which is no skip, and the plan is what the user approves. *Purpose:* a design written before the
  review runs would state findings it has not produced.
- Its members' findings are its post-plan review, written to the {REVIEW_DOCUMENT_TERM} with one ID
  and one entry per defect, naming every seat that reported it, and fixed in its burndown items,
  outside any release's hardening; the items cite those IDs, grouped by root cause. *Purpose:*
  cleanup has a home that is not a release; a defect every seat can see is still one defect, and one
  cause is fixed once.""",
            ),
            SkillFile(
                path="references/post-plan-review.md",
                body=f"""The post-plan review's reviewers, the {REVIEW_DOCUMENT_TERM}, the burndown items and the release's
user-flow audit (SKILL.md, *Post-plan review*).

- The {POST_PLAN_REVIEWERS_TERM} are given the project documents and the design, where there is
  one, not the plan, and review the changes and their tests against the project's standards and
  fitness for purpose. *Purpose:* they judge what shipped, not how well it matches the plan's
  account of itself.
- Each reviewer writes their own review in the {SCRATCH_TERM}, independently, and the session
  synthesizes the reviewers' reviews into the {REVIEW_DOCUMENT_TERM}, de-duplicating findings and
  reconciling them into one account, without waiting for an approval between the last report and
  the write-up. The {REVIEW_DOCUMENT_TERM} is never diced. The review's row is
  `landed` in the commit that adds the {REVIEW_DOCUMENT_TERM}. *Purpose:* the
  burndown items are drafted from one record of what was found.
- Until the review lands, the drafting ticket's body holds only: "Drafted from `ACTIVE_PLAN_REVIEW.md`
  once the post-plan review lands." Drafting the items removes that body, and the section's opening
  names the {REVIEW_DOCUMENT_TERM} they were drafted from.
- The drafting ticket's work: a dispatch to the {clauses.ref(name="architect")}, which drafts the
  section's items from the {REVIEW_DOCUMENT_TERM} — work packages under the section, one per
  root-cause group, each with its own ID, status-table row, rating and one-commit close — then one
  `{clauses.ref(name="prompt-engineer")}` usability review over the drafted items together, the
  revision applied, and each item's row set by its state. The ticket's row still moves through the
  states. *Purpose:* the burndown items' real dispatches are visible on the board, each with its own
  rating.
- The items move through the states individually, and the plan lands once the last item's
  row is `landed`; the drafting ticket stays `landed` throughout. Where the review finds
  nothing needing a fix, the drafting ticket lands having drafted no items, and the plan
  ends — a normal landing. *Purpose:* the count of burndown items per plan is recorded
  data the process's tuning reads.
- The {REVIEW_DOCUMENT_TERM} is deleted in the commit that lands the plan, not before. *Purpose:*
  the burndown items cite it until it lands, and a review left in place after reads as findings still
  open.
- The review of a release's hardening plan (`references/release.md`), and any review the user asks
  to include one, includes a user-flow audit, in the {REVIEW_DOCUMENT_TERM}: of the project's user-facing commands and flows, for
  elements that are redundant, over-composed, split finer than any use needs, ordered against how
  they are used, unnecessary or poorly named. It executes nothing and feeds the next design.
  *Purpose:* friction that no single change caused is found before it accumulates across releases.""",
            ),
        ),
    ),
)
