# Active plan review — the map-read amendment

Synthesized from the three seats' independent reviews — coder, architect, prompt-engineer — of
commit `9f87c849` (B10: the map read's deletion; the idle reconciliation reading the idle event's
own `background` array; the resolver reading the host's held list with the `post-hoc`/`in-session`
bracket classes; the startup pass; the two pairs' application), each reviewed against the project
documents and `ACTIVE_DESIGN.md` without the plan. Each seat wrote its own file under
`.devpro-temp/` (review-r1b-coder.md, review-r1b-architect.md, review-r1b-prompt-engineer.md);
this document deduplicates and reconciles them. Gates green at review time: `just test profiler`
(81), `just lint-runner-typescript`, `just dev-check-design-deltas-applied` (pairs: 2, landed: 2,
drifted: 0), `just dev-check-links` (471 links).

## Critical

### C-1 — the resolver is still silent-dead on the live host, and the evidence contradicts every candidate explanation — coder and prompt-engineer, one defect

`.devpro-temp/resolver-debug.jsonl` holds 147 lines through the review: 78 `no-active-on-ctx`, 69
`map-unread`/`list-unread`, **zero `sessionsHeld` lines** — and the live keys capture (the debug
sink's own testimony) shows `list` present on the runtime object. Three facts cannot all be true of
one loaded plugin: the running code's `sessionsHeld` writes a line on each of its three null exits;
the sink shows no such line; and the sink's `list-unread`/`no-pass` lines require a `held === null`
return. The resolution is one of two, and both are findings: either B10's `sessionsHeld` rewrite
left a null exit unvoiced (a silent path the plan's own rule forbids), or the host's loaded copy is
stale by one install (the install the owner ran predates B10, and nothing since re-installed).
Until one is settled, step 3 of the expected sequence — "compares open sessions per the store
against actual running sessions now" — has still never once worked live, for either mechanism that
depends on it. **Fix**: voice every exit of `sessionsHeld` (and audit the file's other silent
paths), settle the install/load question, and read the sink again — the sequence is proved only
when the sink shows a `pass` line and the stores show a discovery.

## High

- **H-1 — the `post-hoc`/`in-session` classes have three readings across the record** (prompt-engineer;
  the coder's W-1 is its cousin): the two applied leaves, the design summary and the commit state
  three diverging readings of what the bracket class means — and the `c8`/`c6` fixture case is
  exactly where they diverge. The design states the mapping once; the leaves carry it consistently;
  the record's `in-session` has no write site, no reader and no test (`profiler.ts` writes
  `post-hoc` for every omission; the `ended` record carries no `discovery` field). The class's
  semantics is the owner's to settle; the leaves and code then state one reading.
- **H-2 — the leaf states a precedence rule the reader does not compute** (coder):
  `the-agents-column.md:32-34` says the close-set "reads the earliest" and a newer `ended` loses to
  a discovery; `read.py:262-270` has no `at` comparison — only the resume-skip. The commit's
  amendment replaced a timing statement with a precedence rule no test pins. Fix: the leaf states
  the rule the reader implements, or the reader implements the stated rule, and a test pins it.
- **H-3 — the CONVENTIONS version-claims leaf earns the floor by a deleted read** (architect;
  prompt-engineer A9): `a-harness-resource-s-version-claims-testing.md:14` still names "the session
  status the capture's reconciliation reads" — the read this plan deleted. Contract doc
  invalidated; the clause re-earns the floor on a read that exists.

## Warnings

- **W-1 — the reconciliation lost its only diagnostic voice** (architect): `reconcileIdle`'s catch
  swallows silently; the debug sink has no reconciliation lines — against "every silent path keeps
  its voice". One sink line per pass plus one in the catch.
- **W-2 — the double-write safety statement inverts `open()`'s sense** (prompt-engineer A10):
  `ACTIVE_DESIGN.md:196-198` vs `profiler.ts:906-908` — the safe direction is the opposite of the
  stated one; the design sentence is corrected.
- **W-3 — the installed copies still run the deleted code** (architect W3, prompt-engineer A4's
  root): the git-ignored installs under `.opencode/plugins/` and `.claude/skills/devpro/` carry the
  pre-amendment resolver — the sink's `no-active-on-ctx` lines are theirs. Install refresh + the
  sink's reading is the verification package; the sink's post-change `pass` line is the evidence.
- **W-4 — the unobserved nested case** (architect): no fixture covers a parent idle whose array
  names only a grandchild while the child runs (the declaration's "listed for information only"
  clause) — a runner case, and the descendant-work question stays with the owner.

## Notes

- **N-1 — wording set** (prompt-engineer): duplicate-word rules; stale mechanism wording; a test
  docstring contradicting its own assertion; two fixture comments naming a list the fixture never
  sets; the plan's witness sentence ("no `map-unread` sibling") contradicted by the sink.
- **N-2 — stale line references** (coder, architect): the runner's comment at `:384-386` names the
  wrong mechanism for the pad; `ACTIVE_DESIGN.md`'s Code-delta line cites are pre-commit numbers.
- **N-3 — the sink's comment over-claims** (prompt-engineer A4): "one line per decision" vs the
  counts it actually writes; the ids it decided are the useful content.

## Verified good

Both pairs landed verbatim (substring-checked, two seats); `sessionsEnded` gone with no dangling
caller; the array rule matches the leaf (the idle's own session's acknowledged children, the
grandchild exclusion); the held-list discriminator matches `SessionDomain`'s declared `list`;
`server.py` untouched as a pure reader; the suites green (81 profiler, 158 kanban).

## Could not settle — owner or host observation

- The class's semantics: what `in-session`/`post-hoc` mean once the map read is gone — no fixture
  separates the readings; the owner decides, the leaves follow.
- Whether descendant work reaches a parent's `background` array at runtime (the grandchild case's
  live behavior); whether `session.list` pages by default (`types.d.ts:4322`); whether `read.py` is
  meant to read the `discovery` field at all.

## Where the findings move

C-1's fix (voice the unvoiced exit, settle the install/load) and W-3's install-refresh verification
are one package — the sink's `pass` line plus a discovery in the stores is its proof. H-1's class
semantics is the owner's; H-2 and H-3 are leaf/design/CONVENTIONS corrections routed as the
findings state; W-1, W-2, W-4 and the notes are the smaller items R2 drafts. The standing owner
items (the record coinages, the SPEC second-writer clause, the capture leaf's trigger sentence) stay
held.
