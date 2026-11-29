# Development skill concision and term homes

The development skill renders 15 lines over its cap; this change brings it under the cap with the
owner-approved concision edits, fixes the defects the owner ruled on, gives the **dispatch note**
and **identifier** definitions one home in the text that travels with every install — the skill —
and makes the network-API defaults the skill and the agents file teach concrete. The consuming
project's main session reads the skill on every run; the cap guards every install; the agents file
binds every dispatched agent.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary
text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [plan-status-form](PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)

The leaf's Terms list stops defining **dispatch note** and **identifier**: their single home is the
development skill's *Plan status* section, which the rendered skill carries into every install —
the project documents do not travel with it. The Terms list keeps its other entries, narrows its
pointer to those two terms by name at `skills/development/SKILL.md` in the install, and adds
**status table**.

**As it stands:**

```text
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
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row when the dispatch returns. The row's
  State cell's note carries it; the form gives it no cell of its own.
- **identifier** — the id the capture records for a dispatched child: the child session's id under
  opencode, the child agent's id under claude — what the dispatch note names, and what a plan
  reader matches a note's tokens against.
- **plan size limit** — the length past which the `development` skill dices a plan before
  it is approved.
```

**Becomes:**

```text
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
- **status table** — the one table under a plan's `## Status` heading whose headers include
  `Package` and `State`, one row per work package.
- **plan size limit** — the length past which the `development` skill dices a plan before
  it is approved.

**dispatch note** and **identifier** the `development` skill's *Plan status* section defines
(`skills/development/SKILL.md` in the install); the other terms here are this form's.
```

## Code delta

### devpro/definitions/skills/development.py — the development skill's text

The skill renders at 515 lines after the banner against the 500-line cap
(`tests/render/test_prose.py:61`; `just test render` fails on it today). The edits below bring it
to about 497. Each edit's site is the rendered text's; the source maps by the quoted text, keeps
its 100-column wrap and its `{clauses...}` interpolation machinery, and renders a made-for-
verification render only into `.devpro-temp/`, never a path that resolves inside the repository
root.

**Concision edits.**

- **C1** — the `## Plans` list's five stray blank lines between bullets are deleted.
- **C2** — the "main session drafts only when asked" clause keeps one home in *Plans*, extended to
  burndown items: "The main session drafts a plan, or a burndown section's items, itself only when
  the user asks the session itself to, and a request for the plan is not that ask." The *Post-plan
  review* sentence stating it is deleted. *Periodic review*'s becomes "that drafting is the
  devpro:architect definition's to write (*Plans*), and the drafted items take the".
- **C4** — *Dispatch* states the Status table's single writer once: the first bullet drops "The
  writer is the dispatching session, whose row it is. No dispatched agent edits a plan's Status
  table — not on a package's dispatch, not in a revision, not in a review; the dispatching session
  writes every row.", and the brief-reminder bullet becomes "- The dispatching session writes every
  row of a plan's Status table; no dispatched agent edits it, not on a package's dispatch, a
  revision or a review, whatever its dispatch does to the tree, and every brief says so.
  *Purpose:* the next row the dispatching session writes would silently revert an agent's edit, so
  the board's every cell must be one seat's claim."
- **C5** — *Plans* drops the sentence "A plan or design carries outcomes, their consequences and
  the principles still steering open choices, never decision history."; *Dispatch*'s history rule
  reads "out of briefs, plans, designs and table cells."
- **C6** — the periodic review's two findings bullets merge into one: "- Its members' findings are
  its post-plan review, written to the review document with one ID and one entry per defect, naming
  every seat that reported it, and fixed in its burndown items, outside any release's hardening;
  the items cite those IDs, grouped by root cause. *Purpose:* cleanup has a home that is not a
  release; a defect every seat can see is still one defect, and one cause is fixed once."
- **C7** — the post-plan placeholder bullet reads "- Until the review lands, the drafting ticket's
  body holds only: \"Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.\" Drafting
  the items removes that body, and the section's opening names the review document they were drafted
  from."
- **C8** — one Fixed-terms row replaces the four repeated parentheticals: "| dicing verbs | `dice`,
  `undice`, `check-design`, `check-plan`, `check-roadmap` | the `devpro:docdicer` skill's verbs; run
  on a diced document, a check runs on its `entry-point.md` |". The row's name renders as the
  docdicer reference populated (`{docdicer} verbs`) — the terms rule leaves a coined lowercase
  literal no home there — and `check-roadmap` is spelled through its existing command constant; the
  row's substance is as stated. At the landing the session's reserved call was exercised: the same
  parenthetical's two further sites, in the `references/project-documents.md` and
  `references/new-project.md` bodies, get the same `(*Terms*)` replacement — six sites in all.
- **C9** — the narrowly wrapped bullets in *Plan status* and *Dispatchability* are rewrapped to the
  file's 100 columns, the same words.
- **C10** — the periodic trigger drops "— where a project carries incomplete work split across
  plans, the interval's being met is not enough." and "It looks past single changes, at what has
  accumulated across them."
- **C11** — *Terms* drops "The rules use these terms." and the blank line after it.
- **C12** — the concurrent-dispatches Terms cell becomes "the agents that may run at once";
  *Dispatch* reads "A dispatch that would raise the count past the concurrent dispatches cap waits
  for a go naming the count. The cap counts every agent running at once, whatever its model, each
  instance of the same agent separately, and it governs within an approved plan..."
- **C13** — *Periodic review* reads "and the drafted items become dispatchable as any plan's
  packages do (*Dispatchability*)."
- **C14** — the plan-count sentence reads "the `plan-count` runner target, which the consuming
  project provides in its own runner, prints:".
- **C15** — the run-order note reads "Run order above the last condition neither makes a package
  dispatchable nor withholds the state, and a wait for run order above it is not a note's
  condition."
- **C16** — *Design* reads "going straight to the plan is a skip (*Skipping a step*) except for a
  review over accumulated work (*Periodic review*)." and *Periodic review* gains ", which is no
  skip" after "so it goes straight to a plan".
- **C17** — the delta-application sentence keeps its done-when clause and states the operative
  license in its place: each run of whitespace reads as one space, which is what licenses
  reflowing a pair's text as it is applied.
- **C18** — the verification Purpose reads "*Purpose:* verification cost that exceeds the edit's
  risk is waste; an hour of suites behind thirty seconds of edits is the failure this stops, and
  the numbers show it before it happens, which \"don't over-verify\" never does."
- **C19** — the Retire bold lead becomes "**Retire a mechanism only after its replacement has done
  the job while the old one is still in place.**" and the line wraps to the file's 100 columns. The
  lead absorbs the middle sentence, "When a job moves from an existing mechanism to a new one, the
  new one must demonstrably do that job while the old one is still in place, and only then is the
  old one removed.", which is deleted; "A pure removal, where the job itself goes away, has nothing
  to prove." stands.

**Defect edits.**

- **S1, skill side** — the Dispatch network bullet becomes, in the owner-approved compressed wording
  that holds the render at the 500 cap: "A package whose code calls a network API carries that
  API's usage guidelines in its brief; where none is published, the brief's defaults are 3 seconds
  between calls to the same API and no concurrent calls to it, and retry, backoff, identification
  and a per-run cap are the brief's to set. *Purpose:* the agent writing the code cannot comply with
  limits it was never given."
- **S2** — the `plan-count` sentence says the target prints "the plans landed" since the last
  periodic review, not "the commits landed".
- **S3** — the periodic review's members sentence is clarified: a member is one of the reviews the
  periodic review comprises, each with its own subject and last-run date — the list's one entry is
  the full review of the project documents — and the panel's seats staff a member.
- **S4** — the Dispatchability list's closer moves to the condition register its siblings use: "it
  closes in one commit — the commit that carries its work; a commit that corrects a missing row is
  not a second closing commit." with every rule inside the item kept, and the punctuation before
  each `*Purpose:*` in the list is normalized.
- **S5, skill side** — the *Plan status* section gains the two definitions the SPEC delta removes
  from the leaf, in the section's own list form:

  ```text
  - **dispatch note** — the identifier of the dispatched agent run a package is under, as the
    activity capture records it, written into the package's row when the dispatch returns. The
    row's State cell's note carries it; the form gives it no cell of its own.
  - **identifier** — the id the capture records for a dispatched child: the child session's id
    under opencode, the child agent's id under claude — what the dispatch note names, and what a
    plan reader matches a note's tokens against.
  ```

- **S6** — the Plans Purpose reads "the plan is written by the seat that revises it after its
  review, so one discipline owns the artifact, and what the session approves is that discipline's
  output." It claims no review for the architect and forbids none.
- **S8** — the Design section gains one sentence stating the drafting asymmetry its
  dispatched-design sentence leaves implicit: the session may draft a design itself where the user
  drives the design — as through a settled question-and-answer — while a plan's first draft is the
  architect's to write, its one exception standing as *Plans* states it.

### devpro/definitions/harness_agents_file.py — the agents file's network bullet

The bullet becomes: "…— whether an ad-hoc script or product code; compliance is mandatory. Where an
API publishes none, the brief's defaults are 3 seconds between calls to the same API and no
concurrent calls to it, and retry and backoff, identification and a per-run request cap are the
brief's to set." The blocking-event sentence is deleted. The file's tracked generated output
`AGENTS.md` at the repository root is regenerated in the same change
(`just render-agents-file <harness> <out>`, the harness taken from the recipe and the file's
banner), its diff showing only this bullet's change — owner text after the closing marker and the
title are the output directory's to keep, never the render's to drop.

**Verification.** `just test render` passes and reports the development skill's rendered line
count; `just test docs` reports `links checked: …, broken: 0` and `documents checked: …,
problems: 0`. A test failing on behavior this change does not state it changes is a finding, never
edited to pass.
