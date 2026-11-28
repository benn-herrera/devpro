# Active plan review — the resolver-home amendment

Synthesized from the three seats' independent reviews — coder, architect, prompt-engineer — of
commit `1e098045` (the resolver-home amendment: the host-side plugin resolver, the board server's
revert to a pure reader, `resolver.py`'s removal, the two pairs' application), each reviewed
against the project documents and `ACTIVE_DESIGN.md` without the plan. Each seat wrote its own
file under `.devpro-temp/` (review-r1-coder.md, review-r1-architect.md,
review-r1-prompt-engineer.md); this document deduplicates and reconciles them. Gates green at
review time: `just test profiler` (75), `just test kanban` (158 + 1 skip), `just lint`,
`just lint-runner-typescript`, `just dev-check-links` (471 links), `just
dev-check-design-deltas-applied` (pairs: 2, landed: 2, drifted: 0).

## Critical

### C-1 — the digest skip gates the map comparison on store changes — coder and architect, one defect

`profiler.ts:691-692`: the scan adopts every store file's digest into `scanned`, not only the
candidates it decided, and the digest skip then gates the *map comparison* on store-file changes. A
zombie condition is a divergence between store records and the active map; the digest tracks only
the first. A child the map named at its last tick — or killed more than one `RESOLVE_MS` after its
last store write — is never re-consulted: the ghost survives until a host restart, against the
leaf's "the cadence is the bound" (`the-opencode-capture.md:72-74`) and its own "stays discoverable
until the day a close reaches it" (`:77-79`). The coder seat probed it empirically (tick-1 named,
tick-2 omitted, tick-3 no discovery); the owner confirmed it live — the zombie card persists
across a reinstall and a fresh server. The mechanism as designed is unsound: the design's cost
mitigation ("only changed stores rescanned") is the defect.

**Fix shape** (both seats agree): the active map is consulted for every open store each tick; the
digest caches `open()`'s read only — a store's digest is adopted where the pass *decided* (a
discovery written, or the store already closed). Stores skipped because the map names their child
stay unstamped. Mechanism change: leaf and code together — the leaf sentence and the design's
mitigation fact correct with it. The code half ran as an expedited fix pass under this finding —
commit `48e235ef`, failing-before verified against `HEAD`'s `profiler.ts` (the probed sequence:
tick-1 named, tick-2 omitted, tick-3 discovers — without the fix, tick 3 writes nothing); the leaf
and design-fact half is a burndown item.

## Warnings

- **W-1 — the plugin's `isClose` is narrower than the reader's close-set** (coder, architect,
  prompt-engineer): the plugin counts ENDED/DISCOVERED; the reader's close-set also closes on the
  idle-empty-background and last-record-idle rules (`read.py`). A store the reader already closes
  can receive a false `discovered` record. The idle-only case the old suite held was dropped in the
  move. Fix: the plugin's guard consults the reader's close rules or the tests pin the divergence
  as intended.
- **W-2 — candidates are all open stores, parents' included** (architect): the leaf says "the
  children acknowledged"; a dispatcher's own open store is a discovery candidate keyed to its id.
- **W-3 — the discovery-close sentence reads over both harnesses** (architect): `the-agents-column`
  states the discovery close without the opencode scoping; a claude dispatch whose records close
  nothing has no discovery coming — the design's deliberate scoping, but the leaf doesn't carry it.
- **W-4 — each leaf describes the other mechanism** (prompt-engineer): `the-agents-column.md:26-27`
  has the reader computing a "candidate set" it doesn't compute; `the-opencode-capture.md:76-77`
  has the plugin excluding by running-set subtraction where it excludes by digest cache. Smallest
  fixes named in the seat's review.

## Notes

- **N-1 — "the stores' only writer"** (prompt-engineer): `the-opencode-capture.md:70-71` is
  contradicted by the leaf's own `:105-111` and `capture.py`; removal is the fix.
- **N-2 — `open()` predicates three ways** (prompt-engineer): "acknowledged" / "stores hold
  records" / `records.length > 0` — one predicate, named once; plus `isClose`'s DISCOVERED branch
  carries no comment on the reconciliation suppression.
- **N-3 — the self-healing guarantee is stronger than the mechanism** (prompt-engineer): "a missed
  tick is caught on the next" is not what an unref'd `setInterval` gives.
- **N-4 — "one resolver cycle" defined nowhere** (prompt-engineer): its two clauses don't decompose.
- **N-5 — wording set** (prompt-engineer, coder): three spellings of "the comparison's moment"; the
  `scanned` comment naming a false fact (subsumed by C-1's fix); `sessionsEnded`'s comment missing
  its second caller; "zombie resolver" named three ways in `read.py`; the "digest trick" coinage
  resolving nowhere — name `_snapshot` (architect N2); `ACTIVE_DESIGN.md:171-179`'s `profiler.ts`
  line ranges stale at the pin; `test_tree.py:192` vs `test_stores.py:204` pinning different limbs
  of one join path.
- **N-6 — the test-clock hook dropped** (coder): `now()` is a one-call alias; the test asserts the
  `at` shape only. Parameterise or drop the design's stand-in-clock implication.
- **N-7 — the interval value unnamed** (prompt-engineer): no leaf names `RESOLVE_MS`; a behavioural
  probe would settle what the cadence bound actually is.

## Verified good

Both pairs landed verbatim (substring-checked by two seats); `server.py` a clean pure reader;
`resolver.py` gone with zero dangling references; the reader side untouched as designed; the record
schema consistent with `values.py` across the close-read; the store-root scoping making claude
unreachable by construction; the suites green.

## Unsettled — owner or host observation

- The host's `session.active()` drop timing (idle vs reaping): decides whether W-1/W-2 surface as
  spurious writes or silent skips, and whether a host restart makes tick 1 discover every child the
  old process held. Needs a host observation or a leaf sentence.
- Whether the plugin's guard should match the reader's close rules exactly (W-1's fix form) or the
  divergence is intended with a pin — the owner's call.

## Where the findings move

C-1's code half ran as the expedited fix pass; its leaf and design-fact half, W-1 through W-4 and
the notes are the burndown items R2 drafts from this document. The host-observation question joins
the standing owner items (the record coinages, the SPEC second-writer clause, the capture leaf's
trigger sentence) for the next sprint.
