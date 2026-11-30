# BD3 The development skill directs status-table writes through the verb

Lifetime: shipped. Rating: expert — model-facing text written to the stated rules. Applies:

- the Code delta [The development skill's *Plan status*
  section](ACTIVE_DESIGN/code-delta/the-development-skill-s-plan-status-section.md) entry, its one pair now
  carrying the final dispatch-note bullet and dropping the status-document bullet;
- [subsystem-map](../../ACTIVE_DESIGN/architecture-delta/subsystem-map.md) (2 pairs).

Covers decision 1 (the skill half), decision 5, decision 6 (the skill half), G1–G5, and H5's
fourth item (the hand-counted skill files).

Scope: `devpro/definitions/skills/development.py`, `devpro/definitions/skills/guide.py`,
`devpro/definitions/skills/docdicer.py` (its verbs paragraph), `devpro/definitions/agents/architect.py`
(its *Seats* list), `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

Facts it acts on. Each line number below is from `git grep -n` run this session; re-derive each
with the quoted text.

- Decision 1. *Plan status* (`development.py:244` onward) describes the verb and directs every
  status-table write a session makes through it: `--set-state`, `--rating`, `--lifetime`, `--note`,
  `--add-row` and `--delete-row`. No row is edited freehand. The *Terms* row of `devpro:docdicer`
  verbs (rendered `SKILL.md:37`) gains `edit-plan-ticket`. `docdicer.py:86-88` ("Dice, undice and
  check through the dicing verbs …") names it beside the check verbs. The skill states that the
  dispatching session creates the status document, its `## Status` heading and the table's header
  row, `| Package | State | Rating | Lifetime | Dispatch | Notes |`, with its delimiter row. That is
  creation, not a row write. Every row is then added through `--add-row`, and every later write goes
  through the verb.
- Decision 6. `development.py:254-255`, "anything after the word is a note (`landed: inventory
  49`)", and the Rating bullet's "anything after the word is a note" become "holds the word alone".
  The table's columns (`:249-250`) gain `Notes`. The bullet "A note states the condition…" stays and
  names the `Notes` cell.
- Decision 5. The Code delta's pair narrows the header line to plan work. *Dispatch*
  (`development.py:364`, "A dispatched brief opens with the header line that definition states")
  follows it: a brief opens with the header line only where the dispatch-note definition gives it
  one.
- G1. `development.py:353`: "At the dispatch's return, a dispatch of a plan package names the
  package and sets its `State` cell". Make it: in the turn the dispatch is made, through the verb.
- G2. The landing bullet (`development.py:201`, "On landing, the plan is replaced by the next plan,
  or deleted.") takes the status document with the plan. *Dispatch* names its creator: the
  dispatching session, when the plan's first draft returns. The guide's *Landing* bullet
  (`guide.py:395`) adds `ACTIVE_PLAN_STATUS.md`.
- G3. `git grep -n 'ACTIVE_PLAN_STATUS' -- devpro/definitions` (ran) returns `development.py:270`,
  `guide.py:328` and `guide.py:496`. The status document gets a `STATUS_DOCUMENT_TERM =
  "status document"` constant beside `REVIEW_DOCUMENT_TERM` (`development.py:23`), interpolated at
  every mention in `development.py`, and a *Terms* fixed-term row in the table's three columns:
  Term `{STATUS_DOCUMENT_TERM}`; Fixed as "`ACTIVE_PLAN_STATUS.md` at the repository root"; What it
  is "the {ACTIVE_PLAN_TERM}'s status table, under a `## Status` heading". The row replaces the
  Code delta's dropped status-document bullet. The fallback sentence (":271-272", "Where the status
  document is absent, …") is deleted: SPEC states reader behavior. `guide.py` imports no development
  term (`git grep -n '_TERM' -- devpro/definitions/skills/guide.py` returns nothing), so its two
  literals stay. `tests/render/test_structural_rules.py:294`
  (`test_development_bodies_spell_each_term_through_its_constant`) pins the interpolation.
- G4. The *Route* row `development.py:58` ("a plan holding a shipped package reaches its end")
  triggers when such a plan is written too. `architect.py:65-66` cites *Post-plan review* and
  *Periodic review*, which are now stubs. Point them at `references/post-plan-review.md` and
  `references/periodic-review.md`.
- G5, each to its site:
  - F8: the Dispatch cell's writer is stated once, in the dispatch-note bullet. The *Dispatch*
    bullet (`development.py:360-366`) cites it, and "by hand" goes.
  - F10: `development.py:132`, "the asymmetry is deliberate". Name it: the session may draft a
    design, but not a plan.
  - F11: `development.py:151`, "and on any entry added before the design lands", moves to the
    *Design* bullet on requirements found while the plan runs.
  - F12: `development.py:205`, "the files and citations it names", becomes the files the plan names
    and its citations of them. Restore "a plan cites a diced design through its `entry-point.md`",
    which SPEC's plan-status-form states.
  - F13: the periodic trigger is stated in the *Periodic review* stub and in
    `references/periodic-review.md`. Keep it in the stub, and have the leaf cite it.
  - F15: `references/post-plan-review.md`'s bullets go in execution order: reviewers, reviews,
    synthesis, the drafting ticket's body, drafting, items, deletion, user-flow audit.
  - F14: the guide's `references/using.md` (`guide.py:229` onward). Each *Section* pointer names a
    section the cited file holds. The `ACTIVE_PLAN.md` bullet (`guide.py:496`) stops listing the
    status document inside the plan, and the status document gets a bullet of its own.
- H5's fourth item. `development.py:6`, "every mention in the skill's nine files", drops the count,
  as the subsystem-map pairs do.

Tests: no case is added. The rendered body's line cap,
`tests/render/test_prose.py::test_no_rendered_definition_exceeds_the_line_cap` (500 lines;
`SKILL.md` is 430 today), and the term-spelling test above pin the edges.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 50, landed: 44, pending: 6, drifted: 0, conflicting: 0, problems: 0`.

Reinstall step, after those runs pass: run `just agents`. Then
`grep -c 'landed: inventory 49' .claude/skills/devpro/skills/development/SKILL.md` returns `0`, and
`grep -c 'edit-plan-ticket' .claude/skills/devpro/skills/development/SKILL.md` returns a count above
`0`. The report gives both counts.

