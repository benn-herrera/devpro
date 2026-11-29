# Plan: the development skill's concision and term homes

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its SPEC delta's one entry is applied to its target
verbatim except relative links (the pair carries none). Its two Code delta entries have no pairs —
the packages that land them name the sites and the verification. Each package closes in exactly one
commit.

Run order is linear, P1 through P3 then PR1 and PB1; every package shares the build tree. The
parked-design amendment lands in the same commit as the SPEC pair's application (P2), so the parked
design's citations never dangle. The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)); the landing
rule there governs the final gate run.

Edit discipline, every package below: re-read the edited region after each edit — the edit tool can
report success on a corrupted result; on a twice-wrong result, stop and report. A made-for-verification
render goes only into `.devpro-temp/`, never a path that resolves inside the repository root.

Out of scope, everywhere below: the parked plan's status-table rows and parking citations
(`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`, its `## Status` table and its citation lines) are
untouched; no package edits `ROADMAP.md`.

## Status

| Package | State | Rating | Lifetime | Dispatch |
|---|---|---|---|---|
| P1 | landed | expert | shipped | ses_dd729cb5affeISmoYkcxWNUdZG |
| P2 | landed | expert | persistent | ses_dd7240d16ffeGesjuiy09ZCNwz |
| P3 | landed | mechanical | shipped | ses_dd7127206ffe29T65sja6tSeNZ |
| PR1 | landed | expert | persistent | ses_dd7088ac7ffe2lLNoI7snuRZie |
| PB1 | landed | expert | persistent | ses_dd7048733ffedqWwqIZDuGOfLl |
| B1 | landed | mechanical | persistent | ses_dd6fe2742ffeLX8xS89eEP0uCc |
| B2 | landed | mechanical | shipped | ses_dd6fd3142ffeLeImh9i60O4JbY |
| B3 | landed | mechanical | shipped | ses_dd6fc9952ffe9x49cCfxOmB44G |
| B4 | landed | mechanical | shipped | ses_dd6fc25abffeOwd1uPRZ0hfMu6 |
| B5 | landed | mechanical | shipped | ses_dd6fb1868ffec2Ez04rMM2Tezp |
| B6 | landed | mechanical | persistent | ses_dd6fa07a6ffe2ZYhIzheTPhzk9 |
| B7 | landed | expert | persistent | ses_dd6f999a9ffeCs4tbcOpEKYa1f |

## Design

[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its three entries are cited by link in each package's *Applies*
line below, never carried.

### P1 The skill source's concision and defect edits

Lifetime: shipped. Applies
[the development skill's text](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy--the-development-skills-text) —
the concision edits C1–C2 and C4–C19 (C3 dropped) and the defect edits S2, S3, S4, S6 and S8. S1
lands with P3, S5 with P2; the entry's remaining edits are this package's.

Scope: `devpro/definitions/skills/development.py`, `devpro/clauses.py`. No other file.

Facts it acts on (anchors at HEAD; P1 runs first, so they are current when P1 runs):

- Section anchors in `devpro/definitions/skills/development.py` (986 lines at HEAD):
  `## Terms` :60, `## Design` :119, `## Plans` :172, `## Plan status` :249, `## Dispatchability`
  :306, `## Dispatch` :342, `## Post-plan review` :452, `## Periodic review` :494. Each edit's site
  is the rendered text's; the source maps by the quoted text (the design's rule), the section
  anchors above being the map's first key.
- C1's five stray blank lines between the `## Plans` list's bullets: lines 220, 225, 231, 235, 239
  (`awk 'NR>=174 && NR<=247 && $0=="" {print NR}'` over the file returned exactly those five).
- C19's site is not `development.py`: the Retire bold lead's text has one home,
  `devpro/clauses.py:87` `PROVE_REPLACEMENT_RULE`, interpolated into `development.py:198` and
  `clauses.py:89` `PROVE_REPLACEMENT_FIRST_CHANGE` (`grep -rn PROVE_REPLACEMENT_RULE devpro/definitions
  devpro/clauses.py` returns exactly those; no other interpolator). The rendering consequence fixes
  the rewrite's source form: the constant's value must render as one line, as it does today — the
  renderer never reflows an interpolation — so the rewrite is an implicit-concatenation literal,
  its source lines wrapped at the file's 100 columns and its value holding no newline; the
  100-column wrap is the design's edit, source line width itself being unenforced
  ([Source line width is not enforced](PROJECT_DOCS/CONVENTIONS/planning-and-execution/source-line-width-is-not-enforced.md#source-line-width-is-not-enforced)).
  The tail's fate is the design's C19 as amended: the lead absorbs the middle sentence, which is
  deleted, and "A pure removal, where the job itself goes away, has nothing to prove." stands.
- C8's four sites, each found by its quoted text (HEAD line numbers; their forms differ, so a
  one-line pattern does not map them): the *Design* check-design closer, a two-line parenthetical
  whose `(on its` opener sits at :145 and whose `…skill) and fix` closer at :146; the *Plans* dicing
  bullet :222, carrying `(the `{docdicer}` skill), and dispatches cite its leaves` complete on its
  line; the *Plan status* check-plan closer, the same two-line form, :286-287; the *Roadmap tickets*
  check-roadmap closer :303-304, two-line with its `(the` opener at :303's end. The row replaces
  those four and no others: the two further sites of the same parenthetical stand at
  `devpro/definitions/skills/development.py` :645 and :742 — the `references/project-documents.md`
  body, which lives in this module, no `references/` directory existing in the source tree — and
  are reported in the package's report, not edited; extending the edit there is the session's call.
- C14 and S2 edit the same sentence (`development.py:505-508`): the `plan-count` sentence takes
  C14's new opening and S2's "the plans landed" — composed, not applied as rivals.
- The rendered baseline: the development skill renders at 515 lines after the banner at HEAD —
  a verification render measured 521 lines total, 6 of them frontmatter/banner
  (`.devpro-temp/render-verify/`), against `RENDERED_DEFINITION_LINE_CAP = 500`
  (`tests/render/conftest.py:424`, checked by `tests/render/test_prose.py:61`) — `just test render`
  fails on the cap test at HEAD; the edits bring the render under the cap.

Verification: `just test render` passes (exit 0) — the cap test prints nothing on pass, so the
development skill's rendered line count is read from a direct verification render into
`.devpro-temp/`, the number the run's passing implies being under the cap;
`just lint` passes (exit 0) — `clauses.py` and `development.py` are both in its
paths. A test failing on behavior this change does not state it changes is a finding, never edited
to pass.

Done-line: `just test render` passes (exit 0); `just lint` passes (exit 0).

### P2 The term home: the SPEC pair, the skill's definitions, the parked amendment

Lifetime: persistent — the SPEC leaf and the parked documents are tracked and never reach a user;
the skill-source edit below (S5) is shipped text riding in this package's commit, covered by this
package's render run.

Applies [plan-status-form](ACTIVE_DESIGN.md#plan-status-form) (the one pair, verbatim; no links to
rebase) and
[the development skill's text](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy--the-development-skills-text)'s
S5.

Scope: `PROJECT_DOCS/SPEC/plan-status-form.md`, `devpro/definitions/skills/development.py`,
`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md`,
`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`. No other file.

Facts it acts on:

- The leaf's Terms block is `PROJECT_DOCS/SPEC/plan-status-form.md:24-47` at HEAD; the design's pair
  quotes it verbatim.
- The S5 insertion site: the skill's `## Plan status` section's bulleted list (locate the section by
  heading — P1's edits have moved the line numbers). The two definitions go in as list items, text
  verbatim from the design's S5 block.
- The pair application ends verified
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)):
  `just dev-check-design-deltas-applied` before the commit.
- The parked design's dangling pair:
  `ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md:51-73` — its `plan-status-form` entry's third
  pair quotes the leaf's `dispatch note` definition bullet as its As-it-stands, the text this
  package's leaf edit deletes. The amendment, in this package's commit:
  - remove that pair from the `plan-status-form` entry (the entry keeps its other six pairs);
  - add the `## Code delta` section last of the three — the design form's fixed order is
    `## SPEC delta`, `## ARCHITECTURE delta`, `## Code delta`, which `planform.py` enforces —
    holding one entry whose heading links the skill source,
    `### [The development skill's *Plan status* section](../devpro/definitions/skills/development.py)`,
    whose As-it-stands quotes the two definitions verbatim as the S5 insertion of this package leaves
    them (read the landed `development.py` and quote it), and whose Becomes is the removed pair's
    Becomes text verbatim;
  - the deltas-applied check counts a pair whose entry heading carries a link target
    (`devpro/doccheck/plancheck.py:273` `_design_report` over every entry's pairs); the link check
    accepts a relative link to an existing non-`.md` file with no fragment
    (`devpro/dicing/linkcheck.py:84-92`), so the machine check holds at the parked plan's take-up.
- The parked plan's matching touches (`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`):
  - the header's entry counts (:6): "Its 8 SPEC delta and 5 ARCHITECTURE delta entries" becomes
    "Its 8 SPEC delta, 1 Code delta and 5 ARCHITECTURE delta entries" — counted against the design's
    entry headings, eight SPEC at :15, :134, :186, :220, :258, :305, :323, :357 and five
    ARCHITECTURE at :374, :408, :423, :482, :510;
  - P4's *Applies*: "(all 7 pairs)" becomes "(all 6 pairs)" — the entry's seven counted pairs less
    the moved one;
  - P6's done-line: "reports every pair landed" becomes the aggregate the check prints, with the
    numbers the amended design holds — `pairs: 24, landed: 23, pending: 1, drifted: 0, conflicting:
    0, problems: 0` — every pair landed but the Code delta pair P9 applies (24 As-it-stands blocks
    counted over the whole design; the moved pair keeps its link target, so it stays counted);
  - P9's *Applies*: "Applies no entry" becomes applying the amended Code delta entry, cited by its
    anchor; P9's done-line gains the deltas-applied run reporting `pairs: 24, landed: 24, pending:
    0, drifted: 0, conflicting: 0, problems: 0`;
  - P9's line-number facts (:333 `development.py:245`, :337 `:356-360`, :341 `:201`) — stale at HEAD
    already and moved by this change's edits — are re-derived against the skill source as this
    package leaves it, each restated as the search command and its answer
    (e.g. `git grep -n "## Plan status" -- devpro/definitions/skills/development.py`) rather than a
    bare line number, so the next reader re-runs rather than trusts.
- The doc-set search the application ends with
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)):
  `git grep -ln "the id the capture records" -- PROJECT_DOCS` returns the leaf and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — the latter's :8 is that leaf's
  own sentence about dispatch identity, still true after the move, no edit; the parked design's quote
  is resolved by this package's amendment in the same commit.

Verification: `just dev-check-design-deltas-applied` reports the SPEC pair landed (pairs: 1,
landed: 1, problems: 0); `just test render` passes (exit 0); `just test docs` reports
`links checked: …, broken: 0` and `documents checked: …, problems: 0`.

Done-line: `just dev-check-design-deltas-applied` reports the pair landed; `just test docs` reports
`broken: 0` and `problems: 0`.

### P3 The network-API defaults: the agents file's bullet and the skill's twin

Lifetime: shipped. Applies
[the agents file's network bullet](ACTIVE_DESIGN.md#devprodefinitionsharness_agents_filepy--the-agents-files-network-bullet)
whole and
[the development skill's text](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy--the-development-skills-text)'s
S1. One behavior change, one commit: the skill-side bullet and the agents-file bullet teach the same
defaults, and landing them apart leaves the set contradicting itself between commits.

Scope: `devpro/definitions/harness_agents_file.py`, `devpro/definitions/skills/development.py`
(the S1 bullet only), and `AGENTS.md` regenerated. No other file.

Facts it acts on:

- The agents-file bullet's site: `devpro/definitions/harness_agents_file.py:138-144` — the bullet
  ending "…reports it as a Blocker." (:143). The bullet becomes the design's text; the blocking-event
  sentence is deleted.
- S1's site: `devpro/definitions/skills/development.py:400-402` at HEAD (the Dispatch section's
  network bullet; locate by the quoted text — P1 has moved lines). The bullet becomes the design's
  S1 text.
- The two resulting sentences share their rule but not their bytes — the skill's reads "…in its
  brief; where the API publishes none…", the agents file's "…compliance is mandatory. Where an API
  publishes none…" — so no shared-constant obligation arises
  ([Shared text is one constant](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shared-text-is-one-constant.md#shared-text-is-one-constant):
  byte for byte); a later wording change to one is the edit that changes both. Named here so the
  post-plan review sees it was considered, not missed.
- `AGENTS.md` at the repository root is the tracked generated output of the agents-file definition:
  the standing render's banner reads `devpro 0.18.1` and the generator's version is 0.18.1
  (`devpro/__init__.py:72`), so a regeneration diffs clean of version drift. The bullet's change is
  applied to `AGENTS.md` in place with the edit tools, and its equivalence to the generator's output
  is verified by rendering fresh into `.devpro-temp/` (`just render-agents-file opencode
  .devpro-temp/<scratch-path>`) and diffing the file's marker block against the fresh block: a fresh
  render never writes into the repository root — `render-agents-file` writes a fresh file (its own
  title, nothing past the closing marker), which would truncate this one. opencode is the harness
  whose agents file is named `AGENTS.md` (`devpro/harnesses/opencode.py:24`).

Verification: `git diff AGENTS.md` shows only the bullet's change; `just test render` passes
(exit 0); `just test docs` reports `broken: 0` and `problems: 0`. A test failing on behavior this
change does not state it changes is a finding, never edited to pass.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and
`problems: 0`.

### PR1 Post-plan review

Lifetime: persistent. The reviewers are given the project documents and
[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), not this plan. The domains the plan changed substantively are
model-facing text — the development skill's and the agents file's rendered text — and the project
documents: the SPEC leaf, the parked design and plan; both domains are `devpro-prompt-engineer`'s,
so the panel is that one seat. The changed Python is text constants only: `just lint` and
`just test render` check it, and no behavior change escapes those two runs — a run that shows
otherwise adds the code seat. The reviewer writes their own review in `.devpro-temp/`,
independently; the session synthesizes it into `ACTIVE_PLAN_REVIEW.md`. The review document is never
diced; this row is `landed` in the commit that adds it; the review document is deleted in the commit
that lands the plan, not before.

Done-line: `just test docs` reports `broken: 0` and `problems: 0`.

### PB1 Post-plan burndown

Lifetime: persistent.

Done-line: `just dev-check-plan` reports no problem.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md` — the post-plan review PR1's findings,
reconciled to R1–R8, one item per root-cause group; F4, F5 and F7 are recorded there for the owner
and are no items. They take one `devpro-prompt-engineer` usability review together, the revision
applied, and each item's row set by its state. Run order stays linear, B1 through B7: B7 re-takes
its quoted block from the skill source B2, B4 and B5 leave, so it runs after them.

The items move through the states individually, and the plan lands once the last item's row is
`landed`; this ticket stays `landed` throughout.

### B1 The SPEC leaf's term pointer (review R1)

Lifetime: persistent. Fixes review R1: the leaf's pointer promises its destination defines every
term the rules below use, where it defines only the two that moved; *status table* is used
undefined; and the pointer names a section, never a file, so it is unresolvable outside the skill's
own install.

Scope: `PROJECT_DOCS/SPEC/plan-status-form.md`, and `ACTIVE_DESIGN.md`'s plan-status-form pair (its
Becomes block only). No other file; the skill source is untouched by this item.

Facts it acts on (line numbers at drafting; re-derive each by search):

- The pointer sentence, `git grep -n "the terms the rules below use" -- PROJECT_DOCS/SPEC/plan-status-form.md`
  → :43-44, reads:

  ```text
  The terms the rules below use that this list does not define, the `development` skill's *Plan
  status* section defines.
  ```

  It becomes:

  ```text
  **dispatch note** and **identifier** the `development` skill's *Plan status* section defines
  (`skills/development/SKILL.md` in the install); the other terms here are this form's.
  ```

- The Terms list runs :26-41, its **rating** bullet at :38-39 and its **plan size limit** bullet at
  :40-41. Between those two the list gains:

  ```text
  - **status table** — the one table under a plan's `## Status` heading whose headers include
    `Package`, `State` and `Rating`, one row per work package.
  ```

- The design's one pair (`ACTIVE_DESIGN.md`, `git grep -n "plan-status-form" -- ACTIVE_DESIGN.md` →
  :15, Becomes at :51) states the leaf as applied: its Becomes Terms list gains the same
  **status table** bullet in the same place and its pointer sentence is replaced by the same new
  sentence — the same bytes, so the pair keeps stating the leaf as applied. Left as it stands, the
  deltas-applied check reports the pair drifted from this commit until the plan lands. The leaf edit
  goes first, the pair's Becomes amendment second, so the deltas-applied run at this package's end
  reports the pair landed.

Pin: `just dev-check-design-deltas-applied` is the check this item keeps true — it confirms the
pair's Becomes occurs in its target.

Done-line: `just dev-check-design-deltas-applied` reports the pair landed (pairs: 1, landed: 1,
problems: 0); `just test docs` reports `broken: 0` and `problems: 0`. check-design is not this
item's check: since P2's application the pair's As-it-stands no longer occurs in its target, and
the deltas-applied run is what holds a landed pair.

### B2 The run-order sentence scoped to the last condition (review R2)

Lifetime: shipped. Fixes review R2 with the reviewer's fix (a), scoped in place: the sentence as it
stands is unconditional, where the *Plans* precondition rule has run order withhold a package whose
condition is another package's done-line run, and states a guarantee no tool carries.

Scope: `devpro/definitions/skills/development.py`, the *Plan status* State-cell bullet only.

Fact it acts on: `git grep -n "Run order neither makes" -- devpro/definitions/skills/development.py`
→ :260-261 at drafting, inside the State-cell bullet, reads:

```text
Run order neither makes a package dispatchable nor withholds the state, and
a wait for run order is not a note's condition.
```

It becomes:

```text
Run order above the last condition neither makes a package dispatchable nor
withholds the state, and a wait for run order above it is not a note's
condition.
```

Pin: the render cap — `RENDERED_DEFINITION_LINE_CAP = 500` (`tests/render/conftest.py:424`, checked
by `tests/render/test_prose.py:61`); the render sits about three lines under the cap after P1, and
this edit adds six words to one bullet. A test failing on behavior this change does not state it
changes is a finding, never edited to pass.

Done-line: `just test render` passes (exit 0); `just lint` passes (exit 0).

### B3 The architect definition carries its drafting and revision facts (review R3)

Lifetime: shipped. Fixes review R3: two facts the skill holds are unknown to the architect, their
only acting reader — that a user-driven design may be drafted by the session, and that it revises
from a prompt-engineer review rather than owing one.

Scope: `devpro/definitions/agents/architect.py`, the Seats list's **Plan drafting** and **Revision**
bullets only. No other file.

Facts it acts on (re-derive: `git grep -n "Plan drafting" -- devpro/definitions/agents/architect.py`
→ :65; `git grep -n '"Revision"' -- devpro/definitions/agents/architect.py` → :68):

- The Plan drafting bullet reads:

  ```text
  - **Plan drafting**: a plan's first draft — the skill's *Plans*, *Plan status* and
    *Dispatchability*, with *Post-plan review* for a burndown section's items and *Periodic review*
    for a periodic review's plan.
  ```

  It gains, as its second sentence: "A design the user drives may be drafted by the session; a
  plan's first draft is yours."

- The Revision bullet reads:

  ```text
  - **Revision**: a plan or a design revised to a `{clauses.ref(name="prompt-engineer")}` review's
    findings — the skill's *Plans*, and the sections that state the revised artifact's form.
  ```

  It gains, as its second sentence: "The review is that seat's to run; the revision is yours."

Pin: the render cap (B2), plus this item's own: `devpro/definitions/` maps to the render surface in
the justfile's `TEST_SURFACE_MAP` (:325). A test failing on behavior this change does not state it
changes is a finding, never edited to pass.

Done-line: `just test render` passes (exit 0); `just lint` passes (exit 0).

### B4 The docdicer verbs row carries the skill's name (review R4)

Lifetime: shipped. Fixes review R4: the six `(*Terms*)` pointers resolve to the `{docdicer} verbs`
row, whose cell kept the entry-point rule and dropped the parenthetical's skill name — a reader of
the citing sentences learns the verbs and not which skill loads them.

Scope: `devpro/definitions/skills/development.py`, the Terms table's `{docdicer} verbs` row only.
The six citing sites are untouched.

Fact it acts on: `git grep -n "diced document, a check runs on its" -- devpro/definitions/skills/development.py`
→ :74 at drafting; the row's What-it-is cell reads `run on a diced document, a check runs on its
`entry-point.md``. The cell becomes:

```text
the verbs the `{clauses.optional_ref(name="docdicer")}` skill loads; run on a diced document, a
check runs on its `entry-point.md`
```

— the skill name spelled through the same interpolation the row's Term cell already uses.

Pin: the render cap (B2), plus this item's own: the interpolated skill name renders in the cell as
it does in the row's Term cell. A test failing on behavior this change does not state it changes is
a finding, never edited to pass.

Done-line: `just test render` passes (exit 0); `just lint` passes (exit 0).

### B5 The dispatch-note prohibition's one home in the skill (review R8)

Lifetime: shipped. Fixes review R8's skill half: the prohibition ("never inferred") lives in the
leaf and the *Dispatch* return bullet but not in the skill's own definition of the note — the
definition carries no source rule, and the return bullet restates the rule a third time. The leaf
keeps its form sentence; it is untouched by this item.

Scope: `devpro/definitions/skills/development.py`, the **dispatch note** definition bullet and the
*Dispatch* return bullet only. The State-cell bullet is B2's (disjoint); both items re-derive by
quoted text.

Facts it acts on:

- The definition bullet, `git grep -n "the identifier of the dispatched agent run" -- devpro/definitions/skills/development.py`
  → :266-268 at drafting, reads:

  ```text
  - **dispatch note** — the identifier of the dispatched agent run a package is under, as the activity
    capture records it, written into the package's row when the dispatch returns. The row's State
    cell's note carries it; the form gives it no cell of its own.
  ```

  It becomes:

  ```text
  - **dispatch note** — the identifier of the dispatched agent run a package is under, as the activity
    capture records it, written into the package's row when the dispatch returns. The row's State
    cell's note carries it; the form gives it no cell of its own; it is never inferred from brief or
    message text.
  ```

- The return bullet, `git grep -n "the capture's record of the dispatch" -- devpro/definitions/skills/development.py`
  → :355-358 at drafting, reads:

  ```text
  - At the dispatch's return, a dispatch of a plan package names the package, sets its `State` cell — the
    value the state *Plan status* defines for a dispatch — and writes its dispatch note into the row:
    the capture's record of the dispatch is the identifier's source — never inferred. *Purpose:* the
    board is read mid-run for what is under way, and a cell set at landing answers after the fact.
  ```

  It becomes:

  ```text
  - At the dispatch's return, a dispatch of a plan package names the package, sets its `State` cell — the
    value the state *Plan status* defines for a dispatch — and writes its dispatch note into the row,
    the dispatch-note definition in *Plan status* carrying its source rule. *Purpose:* the board is
    read mid-run for what is under way, and a cell set at landing answers after the fact.
  ```

Both replacements wrap at the file's 100 columns; the review's 98-column reading is a floor, not a
fix.

Pin: the render cap as B2 states it — the two edits' word counts nearly cancel. A test failing on
behavior this change does not state it changes is a finding, never edited to pass.

Done-line: `just test render` passes (exit 0); `just lint` passes (exit 0).

### B6 The active design's narration sentences deleted (review R7)

Lifetime: persistent. Fixes review R7: two narrations of the landing in `ACTIVE_DESIGN.md` are
decision history in a document that outlives the run; the commit body carries both.

Scope: `ACTIVE_DESIGN.md`, the development-skill Code delta entry's C8 and S1 bullets only. No
other file.

Facts it acts on (re-derive: `git grep -n "reserved call" -- ACTIVE_DESIGN.md` → :121;
`git grep -n "owner-approved compressed" -- ACTIVE_DESIGN.md` → :158-159):

- C8's bullet carries: "At the landing the session's reserved call was exercised: the same
  parenthetical's two further sites, in the `references/project-documents.md` and
  `references/new-project.md` bodies, get the same `(*Terms*)` replacement — six sites in all." The
  narration clause "At the landing the session's reserved call was exercised:" is deleted and the
  remainder stands as its own sentence ("The parenthetical's two further sites, ... — six sites in
  all."): the clause is the landing's history; the six-site statement is the edit's scope, which the
  entry still states.
- S1's bullet reads "the Dispatch network bullet becomes, in the owner-approved compressed wording
  that holds the render at the 500 cap: ...". The phrase ", in the owner-approved compressed
  wording that holds the render at the 500 cap," is deleted — "owner-approved" is the decision
  history and the cap is rationale, both outside the final form; the cap itself is stated in the
  entry's opening and enforced by the render cap test. The bullet reads "the Dispatch network
  bullet becomes: ..." — the colon stands where the removed phrase was.

Pin: none — these entries carry no pairs, so the deltas-applied count is unchanged, and check-design
is not this item's check: the entries it edits hold no pair for the pair checks to read, and the
render run is what pins the skill text they quote.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and
`problems: 0`.

### B7 The parked design's provenance and moment (reviews R5 + R6)

Lifetime: persistent. Fixes reviews R5 and R6, one commit: the parked design's Code delta
As-it-stands block is a hand-re-wrapped copy of the skill source's lines, a derived view held true
by nothing; and its dispatch-note entries state the note's moment as when the capture records the
dispatch's opening, which the design's own ARCHITECTURE entry contradicts — a synchronous claude
dispatch's note is written at the child's end.

Scope: `ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md`. No other file. Runs after B2, B4 and
B5: the re-take below quotes the skill source those items leave.

Facts it acts on (line numbers at drafting; re-derive each by search):

- (R6) The moment's three sites, `git grep -n "dispatch's opening" -- ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md`
  → :75, :274 and :521 at drafting: the plan-status-form pair's Becomes, the joined-dispatch pair's
  Becomes and the Code delta pair's Becomes. At each, the losing phrase becomes "once the capture
  holds the dispatch's record" — the moment the leaves can hold, harness-neutral ("when the capture
  records the dispatch's opening" at the plan-status-form and Code delta pairs; "when it recorded
  the dispatch's opening" at the joined-dispatch pair, whose explicit result reads "written there
  once the capture holds the dispatch's record"). The harnesses' timing stays in the ARCHITECTURE
  entry the dispatch note write, `git grep -n "The harnesses differ in one respect" -- ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md`
  → :391 at drafting, which already carries it and takes no edit.
- (R5) The Code delta entry's As-it-stands block re-wraps the two definition bullets the S5
  insertion left in `devpro/definitions/skills/development.py` as B5 leaves them. Re-take the block
  from the landed file: run the search below and read the two definition bullets it locates,
  replace the block's text with them verbatim, and quote in a sentence directly above the block the
  search command actually run, noting the span is re-derived at take-up. No check holds a
  transcribed block to the span it quotes — that tool gap is routed to the owner's ledger, not
  prescribed here; the locator is the search command, running through the identifier bullet's last
  line ("note's tokens against."):

  ```text
  git grep -n "the identifier of the dispatched agent run" -- devpro/definitions/skills/development.py
  ```

Pin: the parked plan's take-up applies the Code delta pair (`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`
P9), and its deltas-applied run then compares the pair's As-it-stands to the source it meets — the
command quoted here is what makes that comparison a re-run rather than a trust. The pair count is
unchanged: the parked plan's P6 aggregate stays pairs: 24.

Done-line: `just dev-devpro check-design ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md` reports
no problem; `just dev-devpro check-design --deltas-applied ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md`
reports `pairs: 24, landed: 0, pending: 24, drifted: 0, conflicting: 0, problems: 0` and exits 1 —
the parked plan not yet taken up; the pass condition is the aggregate's reading, not the exit code.
