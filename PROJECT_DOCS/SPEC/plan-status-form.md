# Plan Status Form

The `development` skill gives plans one form for package headings, status and release,
gives a design one final form and the roadmap's tickets one form, and gives one place for the
roadmap's tickets, for the plan and design under way and for those set aside, so that a tool
reading plans, designs and the roadmap finds each in the same place and reads it the same way.
The plan form is conditional: where a plan states package headings, status or a release, it
states them as follows. Nothing here makes a plan state anything it would not otherwise state.
Nothing inside fenced code is part of any form here, and no reader reads it.

Where they are, all at the repository root: the roadmap's tickets at `ROADMAP.md`, the plan under
way at `ACTIVE_PLAN.md` or, where the plan passed the plan size limit before approval and was diced,
the tree `ACTIVE_PLAN/`, the plan's status table at `ACTIVE_PLAN_STATUS.md`, its post-plan review's
findings at `ACTIVE_PLAN_REVIEW.md`, the design under way at `ACTIVE_DESIGN.md`, and plans and
designs set aside in `ROADMAP_DESIGNS/`.
Setting work aside moves every `ACTIVE_*` file or diced tree at the root into `ROADMAP_DESIGNS/`,
its `ACTIVE_` prefix replaced by `<topic>_`, all under one topic no file already there uses
(`ACTIVE_DESIGN.md` becomes `<topic>_DESIGN.md`, `ACTIVE_PLAN_STATUS.md` becomes
`<topic>_PLAN_STATUS.md`, a diced `ACTIVE_DESIGN/` becomes `<topic>_DESIGN/`); the plan drops its
`Release:` line. A plan cites its design by the name the design has in the same place:
`ACTIVE_DESIGN.md` at the root, `<topic>_DESIGN.md` set aside. A plan
cites a diced design through its `entry-point.md`. Returning restores the `ACTIVE_` names and the
citations; the plan names a release again once it is under way for one. Work set aside returns only
once no `ACTIVE_*` file or diced tree is at the root.

Terms:

- **plan** — a tracked document, or a tree of them where the plan was diced, written under the
  `development` skill, that lays out work as work packages and records their progress.
- **design** — a tracked document a plan is written from. It holds no work packages, sequencing or
  status.
- **roadmap** — intended work not yet taken up, at whatever stage of refinement: a ticket in
  `ROADMAP.md`, or a design or plan set aside in `ROADMAP_DESIGNS/`. Work leaves it when it becomes
  the active tasking, is accomplished by other work, or is abandoned (superseded work counts as
  abandoned).
- **work package** — one unit of a plan's work, with its own row in the plan's status table, named
  there by its ID.
- **state** — a work package's progress as its plan's status table records it: `drafted`,
  `dispatchable`, `in progress` or `landed`.
- **rating** — a work package's rating as its plan's status table records it: `mechanical`,
  `expert`, or unrated.
- **status document** — the file beside a plan that holds its status table, named by the plan's
  name with `_STATUS` appended: `ACTIVE_PLAN_STATUS.md` for the plan under way, monolith or tree,
  and `<topic>_PLAN_STATUS.md` for a plan set aside as `<topic>_PLAN.md` or `<topic>_PLAN/`.
- **status table** — the one table under the `## Status` heading of a plan's status document whose
  headers include `Package` and `State`, one row per work package.
- **plan size limit** — the length past which the `development` skill dices a plan before
  it is approved.

**dispatch note** and **identifier** the `development` skill's *Plan status* section defines
(`skills/development/SKILL.md` in the install); the other terms here are this form's.

The form:

A plan states:

- A work package is a row of the plan's status table. An ID names one row only and contains no
  spaces.
- A work package's heading, at any heading level, opens with its row's ID and then its title, with
  any separator.
- The status table sits in the status document under a `## Status` heading, and its headers include
  `Package`, `State`, `Rating`, `Dispatch` and `Notes`. Other columns are free.
- A state cell holds one of four words and nothing else: `drafted`, not yet ready to hand to an
  agent as it stands; `dispatchable`, ready to hand to an agent as it stands; `in progress`,
  dispatched and not yet landed; `landed`, accepted and committed. A state claims the row's
  present: it is set in the turn the act or condition that makes it true happens, and not before — a
  state set ahead of its condition is as false a claim about the present as one set after it.
- A rating cell holds one of two words and nothing else: `mechanical`, every edit enumerated, no
  design choice and no debugging; `expert`, anything else.
- A notes cell holds the row's note: any text, or none.
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**: `devpro-dispatch: <target>` as the first line of the brief
  holding a non-whitespace character, `<target>` the package's ID, `design` or `plan`. Under opencode a follow-up message that resumes a dispatch to work under a
  work package, the whole design or the whole plan opens with a header line in the same form, and
  any other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`. Under claude
  every dispatched brief opens
  with a header line — `no-doc-or-ticket` where it attends none of these — the dispatch's
  description opens with the same target in brackets and a space, `[P2] fix the parser`, and a
  follow-up message carries no header line. Under a0lite every dispatched brief opens with a header
  line, `no-doc-or-ticket` where it attends none of these. At every depth and whether or not a plan
  is under way, a dispatch whose brief does not open with one, or whose target is neither a row of
  the status table nor one of `design`, `plan` and `no-doc-or-ticket`, is refused at the dispatching
  call: a missing header line's refusal names the line it found and the accepted form, a target
  refusal names the target, the accepted form and the valid targets, no child starts, no launch is
  recorded, and the dispatcher corrects the brief and reissues.
  a0lite judges no description. Where no plan is under way, no target names a row. Wherever a
  dispatched brief carries a header line, a dispatch an agent makes from inside its own dispatched
  work takes the target its own brief's header line names.
- A dispatch note is written once the capture holds the dispatch's record, by the activity
  capture, into the row of the package the dispatched brief's header line names, once per
  dispatch, at its launch, for a dispatch launched in the background alone — a call that waited
  on its child writes none — and nothing is read from the brief beyond that line's declaration.
  Under opencode a resuming follow-up's header line writes the resumed dispatch's note into the row
  it names as well; under claude a follow-up writes none. Under a0lite a dispatch the session started
  in the background writes its note at its launch, and one the session waited on writes none, even
  where it ran on past the dispatching call. Under mage, which the activity capture does not record,
  no dispatch note is written. The Dispatch cell is the capture's to
  write, and no session edits it by hand; it records the dispatches that worked the package.
- Under opencode, while the plan under way exists at the project root, the capture enforces the
  header line at the dispatch itself: a subagent dispatch whose brief carries no header line, or whose target names no
  row of the status table and is none of `design`, `plan` and `no-doc-or-ticket`, is refused at the
  dispatching call, the refusal naming what was missing, the accepted form and the valid targets,
  and the dispatcher corrects the brief and reissues; a resuming follow-up without its line is
  refused the same way. Where the plan under way does not exist, nothing is refused: a dispatch
  made then — one that writes the plan's or the design's first draft among them — opens with a header
  line as any brief does, and no note is written for it. `no-doc-or-ticket` is one of the header line's targets, and
  a dispatch the capture read as `no-doc-or-ticket` is the dispatcher's declaration: the dispatch is
  recorded, and no note is written, the Dispatch cell left empty. What remains visible beside the
  gate is what stderr already carries: a first line opening with the header word and not parsing as
  the form is named there, as it is today.
- Under claude the **dispatch gate**, a hook entry beside the capture's, enforces the dispatch's
  form at every dispatching call, at every depth, whether or not the plan under way exists: a
  dispatch is refused unless its brief opens with a header line whose target is a row of the
  status table or one of `design`, `plan` and `no-doc-or-ticket`, and
  its description opens with that target in brackets and a space. The refusal names what was
  missing — for a description whose bracketed target differs from the header line's, both values —
  the accepted form and the valid targets; it reaches the dispatching agent, no child starts, and
  the dispatcher corrects the call and reissues. A failure of the gate's own refuses the call the
  same way, naming the gate's failure. The one call that passes unjudged is one whose gate runs
  past its hook's timeout, which the harness lets through. A follow-up is not judged: under claude
  a dispatch keeps the target it launched with for its life, and work needing another target is a
  new dispatch.
- The post-plan review is a work package whose title opens with `Post-plan review`. The burndown
  section is a `## Post-plan burndown` section holding its drafting ticket, a work package whose
  title opens with `Post-plan burndown` — a heading opening with its ID and then that title; the
  rest of each title is free. A plan has a post-plan review row only with a post-plan burndown row,
  and a burndown row only with a review row.
- A plan carries `Release: <version>` as the first non-blank line after the plan's H1 heading once
  it is the plan under way for that release. A plan set aside for later names no release.
- A release's hardening plan is the plan whose H1 heading opens with `Release hardening`.

A reader of plans:

- Ignores a row whose `Package` cell is empty; it is not a work package.
- Matches a heading to a row by the row's ID, and takes only the title from the heading.
- Takes the status document's table under a `## Status` heading whose headers include `Package` and
  `State` as the status table; where no status document exists, the first such table in the plan
  itself.
- Reads a row with no state word, or opening with any other word, as an error, and a State or
  Rating cell holding text after its word as an error.
- Reads a work package as unrated where the table has no `Rating` column, or its rating cell opens
  with neither rating word.
- Reads a plan as done only when its post-plan review row and its post-plan burndown row, each
  where it has one, are `landed`.
- Reads the identifiers a row's Dispatch cell carries as the dispatch notes naming the dispatches
  the package is under.
- Reads only the `Release hardening` prefix of a hardening plan's H1 heading, nothing after it, and
  reads the release's version only from the `Release:` line.
- Reads a plan held as a tree at `ACTIVE_PLAN/` through its `entry-point.md`; a leaf there is part of
  that one plan.

A design:

- The design under way stays at `ACTIVE_DESIGN.md` from before its plan is written until that plan
  is done, and is deleted in the commit that lands the plan, with its tree if it was diced. It is
  set aside with its plan, or alone before a plan exists. It holds no pending state and marks no
  entry to a stage. The plan cites the design's entries rather than restating them, a requirement
  found while the plan runs is entered in the design, and the plan's post-plan review reads the
  design.
- Work a design has not yet written as entries is held under one `## Drafts` heading, as tickets
  in the roadmap's form.
- A diced design is split at its `##` and `###` headings only, so each entry and each ticket is
  one file.
- A design is offered for acceptance only once a reader of designs finds no breach of its final
  form.

A design's final form:

- It opens with a level-1 heading naming the change, then a statement of its intent before any
  `##` heading, then, as its own paragraph, the `development` skill's design summary line, verbatim
  apart from where it wraps. A diced design holds all three in its `entry-point.md`.
- Its only `##` headings are `## SPEC delta`, `## ARCHITECTURE delta` and `## Code delta`, spelled
  exactly so, in that order, each at most once, and at least one of them.
- Under each, nothing before its first `###` entry; an entry runs to the next `#`, `##` or `###`
  heading. An entry's heading names the leaf, or the section of an undiced document, it changes —
  or, under `## Code delta`, whose statements its code change must keep true: as a link where that
  leaf or section exists, as plain text where the change creates it.
- Every code change the design makes is a `## Code delta` entry, a change that implements one of
  its SPEC or ARCHITECTURE entries included; those entries change only their documents.
- A `## Code delta` entry holds two parts, each opened by a label at the start of a line, leading
  spaces aside, and nothing before the first: `**CODE:**`, the code change, then `**TEST:**`, the design of the tests
  that show it. What a part holds is the design's own: `**TEST:** none` is a test part.

A reader of designs:

- Reports any `##` heading other than the three as a breach of the final form.
- Does not check that an entry's linked leaf or section exists; a link check does.
- Reports a `## Code delta` entry with text before its first part, or whose part labels are not
  exactly one `**CODE:**` followed by one `**TEST:**`, as a breach of the final form. Does not read
  what a part holds.
- Reads the whole design in the roadmap's form, each delta a category and each entry a ticket, and
  reports what a reader of the roadmap reports, other than a missing category, as a breach of the
  final form.

The roadmap's form:

- A category is a `##` heading and the text after it, up to the next `#` or `##` heading. A ticket
  is a `###` heading inside a category and the text after it, up to the next `#`, `##` or `###`
  heading. A `####` heading inside a ticket is part of its text.
- Text inside a category before its first ticket is not a ticket.
- A ticket's heading names the ticket. A top-level list item opening with a bold lead appears only
  inside a ticket.

A reader of the roadmap:

- Reports a `ROADMAP.md` with no category, a `###` heading outside any category, a top-level list
  item opening with a bold lead outside any ticket, and a ticket heading that names nothing, as
  breaches of the form.
