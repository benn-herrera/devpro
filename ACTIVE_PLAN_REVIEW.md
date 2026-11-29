# ACTIVE_PLAN_REVIEW — the development skill's concision and term homes

The post-plan review (PR1): one reviewer, `devpro-prompt-engineer`, judged the shipped changes
(`76a88e9d`, `78ef0353`, `14f466a1`) against the project documents and `ACTIVE_DESIGN.md`. Its
findings, as reported, reconciled into one account; one entry per defect. The full review text is
the reviewer's report of this session; scratch renders and check logs under `.devpro-temp/`.

## Findings

- **R1 (review F1 + F9, one defect: the leaf's term pointer)** —
  `PROJECT_DOCS/SPEC/plan-status-form.md:43-44`. The pointer promises the skill's *Plan status*
  defines "the terms the rules below use that this list does not define", but the destination
  defines only dispatch note and identifier; *status table* is used undefined (a `check-plan`
  term), and the pointer names a section, never a file, so it is unresolvable outside the skill's
  own install. Smallest fix: narrow the pointer to what moved ("dispatch note and identifier are
  the `development` skill's to define (*Plan status*); the other terms here are this form's"), add
  a *status table* entry to the leaf's Terms list, and name the file beside the section
  ("`skills/development/SKILL.md` in the install"). Seat: `devpro-prompt-engineer` (leaf), the
  skill side untouched by this item.

- **R2 (review F2 + F6, one defect: the run-order sentence's home and strength)** — the skill's
  *Plan status* `State` cell bullet carries "Run order neither makes a package dispatchable nor
  withholds the state…" unconditional, where it collides with the *Plans* precondition rule (a
  package whose condition is another's done-line run *is* withheld by run order, and *Plans* makes
  naming that the precondition's text) and states in prose a guarantee no tool carries. Smallest
  fix: scope it where it stands — "Run order above the last condition neither makes a package
  dispatchable nor withholds the state, and a wait for run order above it is not a note's
  condition" — or cut it, leaving the precondition in *Plans* and *Dispatchability*. Seat:
  `devpro-prompt-engineer`.

- **R3 (review F3)** — `devpro/definitions/agents/architect.py:65`. S8's asymmetry and S6's
  revision-only Purpose moved facts into the skill that the architect — their only acting reader —
  does not carry: nothing in its definition says the user-driven design drafting is the session's,
  or that it revises from a prompt-engineer review rather than owing one. Smallest fix: one clause
  in "Plan drafting" ("a design the user drives may be drafted by the session; a plan's first draft
  is yours"), one in "Revision" naming the review it revises from. Seat: `devpro-prompt-engineer`
  (the architect definition is model-facing text).

- **R4 (review F8)** — the six `(*Terms*)` pointers resolve to the `docdicer verbs` row, which
  keeps the entry-point rule but drops the parenthetical's *skill name* for the citing sentences —
  a reader of the *Design*/*Plans* sentences learns the verbs and not which skill loads them.
  Smallest fix: extend the row's "What it is" cell by "the `devpro:docdicer` skill's verbs" and
  leave the six sites alone. Seat: `devpro-prompt-engineer`.

- **R5 (review F10)** — the parked design's Code delta block re-wraps the skill source's lines —
  a derived view held true by nothing. Smallest fix: quote beside the block the command it was
  taken from and re-take it. Seat: the design's owner's seat (`devpro-architect`).

- **R6 (review F11)** — the parked design's own SPEC entry ("a dispatch note is written when the
  capture records the dispatch's opening") contradicts its ARCHITECTURE entry (under claude a
  synchronous dispatch's note is written at the child's end; `design`/`plan` targets write none).
  Smallest fix: state the moment the leaves can hold ("once the capture holds the dispatch's
  record"), the ARCHITECTURE entry carrying the harnesses' timing. Seat: `devpro-architect`.

- **R7 (review F12)** — `ACTIVE_DESIGN.md`'s C8 and S1 entries narrate the landing ("the session's
  reserved call was exercised", "owner-approved compression") — decision history in a document
  that outlives the run; the commit body carries both. Smallest fix: delete the two sentences.
  Seat: `devpro-architect`.

- **R8 (review F13)** — the dispatch-note rule is one rule at two strengths: the leaf keeps the
  "never inferred" prohibition and names no cell; the skill's definition names the cell and loses
  the prohibition; the *Dispatch* return rule restates a third time. Smallest fix: the skill's
  definition gains the prohibition as its last clause; the *Dispatch* return rule cites it rather
  than restating it. Seat: `devpro-prompt-engineer`.

## Recorded, owner-routed — not burndown items

- **Review F4** — the network-API rule now lives twice (agents file and skill), near-identical,
  with the blocking-event enforcer gone from both. The plan anticipated and accepted the two-home
  shape ("a later wording change to one is the edit that changes both. Named here so the post-plan
  review sees it was considered, not missed"), and the blocking-event deletion is the owner's
  ruling. The reviewer's single-home counter-proposal is recorded for the owner; reopening is the
  owner's call, not a burndown item's.
- **Review F5** — a Dissent against the S8 bullet (intent presented as a control; its operative
  clause belongs in the architect's definition, R3 carries that half). The S8 direction was the
  owner's; deletion is the owner's call.
- **Review F7** — a discipline gap (defaults introduced without naming the observation that set
  them — the 3-seconds default included). A process-level suggestion for the owner's ledger, not a
  defect in a sentence this plan shipped.

## Checked and found clean

The reviewer's clean list is part of the account: every other deletion traced to its surviving
references; a direct render confirms all fourteen section titles the cross-references name; the
docdicer row renders through its constant; C16, C13, S2, S3, S4, S6 verified; the leaf's remaining
terms resolve; the parked design (`check-design`: 14 entries, problems 0; deltas-applied: 24 pairs,
all pending — correct for a parked plan) and parked plan (`check-plan`: 11 packages) pass; the
re-targeted citations resolve; the six `(*Terms*)` sites render clean; `check-links`: 477 links,
0 broken, 151 documents, 0 problems. Unverified behavioral probes (five, one per contested
reading) are listed in the reviewer's report as needing a live run; none blocks a burndown item.
