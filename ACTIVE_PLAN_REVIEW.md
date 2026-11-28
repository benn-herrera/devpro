# Active plan review

Synthesized from the three seats' independent reviews — coder, architect, prompt-engineer — of the
mini-sprint's landed changes, commits `c7090990` (P1), `4ba60bcb` (P5) and `063128fd` (P2), each
reviewed against the project documents and `ACTIVE_DESIGN.md` without the plan. Each seat wrote
its own file under `.devpro-temp/` (review-coder.md, review-architect.md,
review-prompt-engineer.md); this document deduplicates and reconciles them. All gates green at
review time: `just test profiler` (69 passed), `just test kanban` (157 passed, 1 skipped), `just
lint`, `just lint-runner-typescript` (coder seat, extra — P2 touched the runner), `just
dev-check-links`, `just dev-check-design-deltas-applied` (pairs: 7, landed: 7, pending: 0,
drifted: 0).

## Critical findings

### C-1 The capture leaf's trigger statement is false — all three seats

`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md:62-66` says a close is written
"where the status for a child is the `idle` one, the `SessionStatus` whose `type` is `idle`".
The pin (`package.json:6`) declares `SessionActive = { type: "running" }` — no `idle` member
exists on any reachable surface — and the code
(`devpro/harnesses/resources/opencode/profiler.ts:260-281`) ends a dispatch by **absence from the
`session.active()` map**, never reading a type. The coder seat went beyond reading: it ran the
contract runner on a copy with the predicate changed to the leaf's rule and **no `ended` record is
written** — the tests pin absence semantics, so the leaf's rule is not imprecise, it closes
nothing. The prompt-engineer seat adds that the landed text is the design block verbatim
(`ACTIVE_DESIGN.md:118-130`), so the defect is upstream: the design's pair and the leaf need the
correction together. Owner decision (a) governs the route; the coder's empirical test sharpens it
— the absence rule is the behavior the fixtures pin, so the leaf's correction is not awaiting the
live probe's answer to be *possible*, only the owner's word to be *taken*.

### C-2 The dispatching-session's idle close is stated in two leaves and implemented nowhere — architect

`the-agents-column.md:22-26` and `the-opencode-capture.md:68-71` state the fallback close (the
dispatching session's idle whose background count is empty ends the dispatch), but
`devpro/profiler/read.py:249-272` implements only child-side closes and no test pins the fallback.
An acknowledged-never-started child therefore runs on the board forever, against SPEC's "one card
per dispatch of an agent that is working now". The plan's close-set scope named the fallback as
the last resort; the executor's run left it unpinned and unimplemented.

## Warnings

- **W-1 — the leaf omits the candidate set's union** (all three seats). The code reconciles the
  idle's background array **union every acknowledged child without an ended close**
  (`profiler.ts:877-883`); the leaf says "every child that array names" only. Related: the coder
  notes a child's restart between episodes is closed on parent-idle absence, and the probe's case
  set should include "child idled, then received a follow-up".
- **W-2 — the duration join now reads the `ended` record** (architect). `read.py:74-77` joins the
  reconciled `ended` into the episode map unconditionally: a reconciled child loses the
  idle-stamped agent/model (falling back to the acknowledgment's guess and the parent's model)
  and gains duration to the status-read moment, contradicting the leaf's "the duration join reads
  the child's idles alone" (`the-opencode-capture.md:67`); the unconditional overwrite also lets
  an older `ended` beat a reopened run's later idle. A code fix, scope the design never stated.
- **W-3 — the hue rank shifts a running dispatch on a second acknowledgment** (coder).
  `read.py:152-156` collapses to the earliest acknowledgment's `at`; where a second acknowledgment
  removes a dispatch from mid-order, later-opened still-running dispatches shift rank — against
  the-agents-column's "stable while the dispatch runs". The leaf's rule reads the rank from the
  dispatch's opening; every joined acknowledgment would rank there.
- **W-4 — the bare-id `_ended` keying now bites** (coder). The plan's owner-decision (b)
  recommended no change when the keys were read-only histories; with `ENDED` closes, an opencode
  child's close flattens from the `(harness, id)`-keyed episodes into the bare-id set and can end
  a claude dispatch that shares its id (`read.py:154-156, 249-272`). The decision's premise is
  gone; the keying needs revisiting or a keyed close-set.
- **W-5 — one stale citation P1's scope boundary excluded** (architect).
  `PROJECT_DOCS/ARCHITECTURE/composed-text-is-never-rescanned.md:6` still names
  `tests/test_devpro.py`; the test lives at `tests/render/test_families.py:358`. The plan's scope
  boundary deliberately excluded it (P1's report named it as left); it is a burndown item, not a
  P1 miss.

## Notes

- **N-1 — the record keeps P5's retired coinages** (prompt-engineer M6/M7, coder 4):
  `the-package-lifetime-scale.md:16` ("re-rated") and
  `a-delta-application-ends-verified.md:3-4,10` (from-text/becomes-text) now oppose the shipped
  skill text. Owner decision (d), unanswered.
- **N-2 — `child_episodes`' docstring over-claims** (coder): the parenthetical names the
  last-record rule's safety as its own; `_reopened` is what makes it safe.
- **N-3 — leaf wording set** (prompt-engineer M1–M5): `close-set` is a coinage with one
  occurrence in the tree; "its `harness` the store's" describes a derivation the code never
  makes; "the array" names two arrays in adjacent sentences; the-agents-column presents its three
  closes unordered where `read.py:67-77` orders them; the substituted deltas-applied sentence
  leaves a bare `` `becomes` block `` in its first half.
- **N-4 — P1 reflowed the edited leaves' paragraphs** (coder): whitespace-normalized reflows at
  `the-operational-context-stamp.md:42-44`, `packaging.md:31-32`,
  `why-there-is-no-verification-verb.md:30-38`; no rule breaks, the prose degrades.
- **N-5 — the host's `session.active()` return shape is unverified** (architect): bare map vs
  `{data}` envelope cannot be caught by the contract runner, which models the assumption.
- **N-6 — two citation checks partly hold** (prompt-engineer): `packaging.md:31`'s "five modules"
  omits the wiring carve-out; `the-operational-context-stamp.md:43` names `test_capture.py`,
  which pins no `SCHEMA_VERSION`.
- **N-7 — plan-side stale citation** (prompt-engineer's owner-intent trace): the plan cites "the
  design's `## Drafts`", a section the design no longer holds — the plan's own citation to fix.

## What is clean

The architect seat verified P1 and P5 end to end — every re-pointed citation reaches the test and
property it names today, both CONVENTIONS re-points hold, the design pairs read consistent. The
prompt-engineer opened and checked all P1/P2 citations (its table in its file), and the commit's
AGENTS.md-unchanged claim checks out.

## Where the findings move

C-1 and the coinage routing (N-1) are the owner decisions (a) and (d) at approval, now sharpened
by review; the leaf corrections pair with the design's pairs through design entries as decision
(a)'s letter routes them. W-2, W-3, W-4 and C-2 are code-side fixes the design never stated —
burndown items drafted under the plan's Post-plan burndown section. W-5, N-2 through N-7 are the
smaller corrections the burndown sweeps. The host-shape question (N-5) feeds the ROADMAP
live-dispatch ticket the owner's decision (a) may widen.
