# Plan: the dispatch gate and the agents column's live truth — the header line enforced at the
# dispatch

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), returned from `ROADMAP_DESIGNS/` at the owner's
direction; the claude side stays the roadmap ticket's and is no package here. Each package cites
the entries it implements by link. It applies the design's `**As it stands:**`/`**Becomes:**`
pairs verbatim. The design carries 8 pairs — three landed by P1 and P2 (the gate's: the SPEC
vocabulary pair, the SPEC gate-bullet pair, the ARCHITECTURE gate pair), and five pending in the
live-view entries: two in the SPEC delta's The agents column entry and three in the ARCHITECTURE
delta's The agents column — the record-derived derivation retires from display entry, every
pending from-passage sitting in the two agents-column leaves — the SPEC kanban leaf and the
ARCHITECTURE harness-profiler leaf. None carries
a relative link, so the applier rebases nothing. Landed sequence: P1 `landed: 1`; P2 `landed: 3`;
P3 applies no pair — its resource retirement is what makes the retirement entry's text true, and
the pairs land with P4, whose board change completes it; P4 applies the five, and the run reports
`landed: 8`; P5 applies none.

**Run order.** Landed: P1, P2. Remaining, linear: P3, P4, P5, then PR1, then the burndown. **No
two packages run concurrently.** Every package edits the shipped `devpro` package or the tests one
shared build runs. P3 first: its retirement is the resource's, and the address it records is the
poll's premise — P4's panel reads the address P3's capture records, so P4 waits on P3. P5 after
P4: the drive module asserts the poll-joined payload P4 lands, and its assertions apply to P4's
result. PR1 last of the packages: its diff base is the commit before the plan's first landing, and
only a landed tree gives it a stable diff. Each package closes in one commit carrying its work.

**Gates.** The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)): `just test`,
then `just lint`, then `just sweep-python`. The landing rule there governs the final gate run.

**Every package below:**

- **Verification is proportionate.** Reading the edited file is the default. A test runs only
  where an edit's correctness is genuinely in doubt, and it is the smallest test that could fail.
  The done-line runs once, at the package's end. Its measured cost is stated beside it; where this
  draft names no figure, the executor reports it beside the run.
- **A package that applies pairs** ends with `just dev-check-design-deltas-applied`
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)),
  followed by the search for the replaced wording
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)),
  and each stale hit is reported, not edited.
- **A failing test** on behavior the package does not state it changes is an interrupt, never
  edited to pass
  ([A failing test is an interrupt](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-failing-test-is-an-interrupt.md#a-failing-test-is-an-interrupt)).
- **No agent edits the status table.** Scratch goes under `.devpro-temp/` only.
- **A probe's failure is an interrupt.** The probes are gates: no package builds on an API
  contract a live probe has not demonstrated. The gate's two probes ran with P2's landing; the
  live-view's — the server address (P3), the `session.active` population and timing and the
  `session.list` surface (P2) — run first in the package that builds on them, and a failed probe
  stops the package: the owner decides again.

**Measured costs.** Unmeasured at draft; the executor reports each beside its done-line. The
checks measured at the base commit: `just check-links` and the deltas-applied form, under 1s each.

## P1 The vocabulary's literal homes carry `no-doc-or-ticket`, and the documents say so

Lifetime: shipped. Rating: mechanical.

Applies the SPEC delta's
[Plan Status Form](ACTIVE_DESIGN.md#plan-status-form) vocabulary pair — the design's first pair,
the header-line bullet's targets, not the Dispatch-cell gate bullet. After this package lands, the
deltas-applied run reports `landed: 1`.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts`: the `WHOLE_DOCUMENTS` literal (:734) gains
  `no-doc-or-ticket`; the comment above it (:732-733) is adjusted to the target wording — "the
  targets that name no package, so no note is written for them" — which it already reads nearly
  that.
- `devpro/profiler/read.py`: `WHOLE_DOCUMENTS` (:135) gains `no-doc-or-ticket`; its comment
  (:133-134, "the whole documents a dispatched brief's header line can name instead of a package")
  is rewritten to the same wording — a rewrite, the current sentence describing only the two whole
  documents.
- `devpro/definitions/skills/development/skill.py`: the dispatch-note bullet's vocabulary (:259) —
  "where `<target>` is that package's ID, or `design` or `plan`" — gains `no-doc-or-ticket`.
- `PROJECT_DOCS/SPEC/plan-status-form.md`: the vocabulary pair above, applied verbatim.

Facts:

- The three homes, quoted: `skill.py:259` ("`<target>` is that package's ID, or `design` or
  `plan`"); `read.py:135` (`WHOLE_DOCUMENTS = ("design", "plan")`); the resource's
  `const WHOLE_DOCUMENTS = ["design", "plan"]` (:734).
- The one-text pin, quoted from `tests/profiler/test_dispatch_note.py:11-17`: the defect it names
  is a word added to one list alone — "a word added to one alone leaves a dispatch the board reads
  as a whole document refused by the verb, or a package's note never written." Both literals move
  in this package's one commit, so the test passes at its end; `just test profiler` runs it.
- The consumers of the widened list, verified: `capture.py:638` (`target not in WHOLE_DOCUMENTS`
  gates the claude note write — a `no-doc-or-ticket` dispatch writes no note there too, before any
  claude gate exists); the board's dot join reads `plan_target` equal to a package ID, `design` or
  `plan` — `no-doc-or-ticket` joins nothing, as intended. No signature changes; no reference search
  beyond the one-text test's own two files.

Tests pinning it: `tests/profiler/test_dispatch_note.py`'s one-text test. Tests added: none.
Done-line: `just test profiler` (the one-text test); `just render` then `just render-diff` (the
diff shows the skill bullet's edit and nothing else); `just lint`; `just
dev-check-design-deltas-applied` (`landed: 1`, under 1s); `just check-links` (under 1s).

## P2 The gate at the before-hook refuses a malformed dispatch

Lifetime: shipped. Rating: expert.

Applies the SPEC delta's gate-bullet pair (the second) and the ARCHITECTURE delta's
[The dispatch note write](ACTIVE_DESIGN.md#the-dispatch-note-write) pair: after this package lands,
the deltas-applied run reports `landed: 3`.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts`: the `execute.before` hook (:1165-1170) gains
  the gate — for a call whose raw tool is in `SUBAGENT_TOOLS` (:192), the judgment below runs
  before the `started` stamp, and a refused call throws; the trigger check and the status-row read
  it needs; the refusal message.
- `tests/profiler/opencode-capture.test.ts`: the gate's judgment cases (below), staged on scratch
  roots as `resolverRun` stages the resolver's.
- No other file: the trigger and the status-row read use the file system as the hook already does.

Facts:

- **The probes open the package, and both are unmeasured at draft.** (a) Whether a throwing
  before-hook denies the call at runtime: the typings promise it
  (`node_modules/@opencode/plugin/dist/effect/tool.d.ts:49-51` — `ToolFailures["execute.before"]`
  is `Tool.Error`, `execute.after`'s `never`), and the capture's own comment (:1027) names "a
  plugin's failing before-hook" among the causes of a call whose `execute.after` never fires — but
  no test has shown it. The probe: a scratch opencode session (scratch under `.devpro-temp/`)
  whose plugin throws in `execute.before`; the observation distinguishes denial from a swallowed
  throw — the call does not run, the error surfaces to the dispatching agent (not merely into the
  debug sink), and no `started` entry stands with no `execute.after` to pair it. A throw that is
  swallowed is the premise failing, not a pass. **The probes run first inside this package, before
  the gate's edit; a probe that fails is an interrupt: the mechanism's premise failed, the package
  stops, the owner decides again — the gate's implementation is never dispatched on an unmeasured
  premise.**
  (b) Whether the `Agent` call's input at `execute.before` carries its brief field (`input.prompt`)
  at runtime — the typing promises `input: unknown` (`effect/tool.d.ts:28`); `planTarget` (:741-744)
  reads `input.prompt` at `execute.after` today. The probe: the same scratch run logs the input's
  keys at the before-hook. **A probe that fails is an interrupt**: the mechanism's premise failed,
  the package stops, the owner decides again.
- **The gate's placement is a step, not a detail.** The hook's current body (:1166-1170) wraps the
  stamp in `silently`, which swallows any throw from inside its step — a gate left inside the
  existing call would never refuse. The edit: for a subagent call, the judgment runs bare, outside
  `silently`'s step, and the stamp is taken only after the gate passes; a refused call throws
  deliberately, and no `started` entry is stamped for a call that never runs.
- **The tool filter, with the shape.** `SUBAGENT_TOOLS` (:192) maps the raw names —
  `task: "Agent", subagent: "Agent"` — and the dispatching call and the resuming follow-up arrive
  through the same names: opencode's follow-up is a fresh `task`/`subagent` call whose result names
  a child whose store already exists, and the before-hook cannot see that store — the child's id
  comes from the result, which only `execute.after` has (`resumed`, :977-981, reads the store's
  existence at the call's end). The gate therefore judges every such call's brief; no follow-up
  branch exists at this hook. (The design's `SendMessage`-`to`-and-store-existence test is the
  claude call's shape; the claude side is the roadmap ticket's.)
- **The trigger, with the criterion.** The gate applies while the plan under way exists, checked
  the way the tree's readers check it: `ACTIVE_PLAN.md` at the project root, else the
  `ACTIVE_PLAN/` tree's entry point — the plugin reads the file system at the hook, as
  `devpro/profiler/directives.py`'s `PLAN_FILES` (:30) and the state-table reminder's
  file-or-directory test (`devpro/harnesses/resources/claude/hooks/state-table-reminder.sh:43`) do.
  Where it does not exist, the hook judges nothing and records as it does today.
- **The judgment, in order.** For a subagent call while the trigger holds: read the brief's first
  non-blank line (`planTarget`'s parse, :741-744 — `DISPATCH_HEADER` :729); no header line →
  refused; a target that is one of the literals — `design`, `plan`, `no-doc-or-ticket` (P1's
  `WHOLE_DOCUMENTS`) — passes; any other target is a package ID and must name a row of the status
  table: the gate reads `<root>/ACTIVE_PLAN_STATUS.md` and matches a row whose first cell equals
  the target (the status document is a file, never a tree — SPEC's status-document term); no row,
  or no readable status document, → refused. A refused call throws the actionable message — what
  was missing, the accepted form (`devpro-dispatch: <target>` as the first non-blank line), the
  valid targets (the three literals and the status table's package IDs) — and nothing else is read
  of the brief. A passing call is stamped after the gate and recorded as today;
  `no-doc-or-ticket` writes no note (writeNote's `target !== null` path runs the verb only for
  package targets — :756-762), the Dispatch cell left empty.
- **The stderr visibility, unchanged.** A first line opening with the header word and not parsing
  as the form is named on stderr as today (`writeNote` :757); the refused dispatch's message is the
  gate's own visibility. Nothing else is added.

Reference search: `git grep -n "WHOLE_DOCUMENTS" -- devpro tests` returns the resource's literal
and its `planTarget`-side consumer (:734, :749-ish), `read.py:135`, `capture.py:20,638` and
`tests/profiler/test_dispatch_note.py` — the widened list changes no signature; the claude note
write's skip (:638) is the intended behavior for `no-doc-or-ticket` before any claude gate.

Tests pinning it: the bun suite's resolver and acknowledgment cases (the gate must not disturb a
passing call's record); `tests/profiler/test_dispatch_note.py`'s one-text test.

Tests added: the gate's judgment cases through the internals-probe pattern — missing line refused;
malformed line (`devpro-dispatch:` with no target, or with spaces) refused; `no-doc-or-ticket`,
`design` and `plan` recorded; a package ID the staged status document holds recorded; an unknown ID
refused; the status document absent while the plan exists → the package ID refused with the message
naming it; no `ACTIVE_PLAN.md` and no tree → the call judged nothing. The defect each dies on: the
gate lets a malformed dispatch pass, or refuses a valid one.

Done-line: `just test` (the full run: the `bun` surface runs the gate's cases, the `profiler` and
`devpro` surfaces the reader's); `just lint` (the resource type-checks against the host's
declarations); `just dev-check-design-deltas-applied` (`landed: 3`, under 1s); `just check-links`
(under 1s). Surface figures unmeasured; the executor reports.

## P3 The zombie resolver retires, and the capture records the poll's address

Lifetime: shipped. Rating: expert.

Implements the resource half of the ARCHITECTURE delta's
[The agents column — the record-derived derivation retires from display](ACTIVE_DESIGN.md#the-agents-column--the-record-derived-derivation-retires-from-display)
and the Code delta's address recording. It applies no pair: the retirement entry's leaf pairs land
with P4, whose board change completes their truth — the leaf must not outrun the code.

Scope:

- `devpro/harnesses/resources/opencode/profiler.ts` — the resolver retires whole:
  `resolveDiscovered`'s zombie pass, `staleDispatches`, `START_GRACE_MS` (:864), the
  store-less-candidate source, the held-list read (`sessionsHeld`, :329-349), the resolver's timer
  and its registration, and the synthetic `discovered` writes.
- The reconciliation retires to its capture: `reconcileIdle` (:1307-1360) loses the
  closed-children computation and its `ended` writes; the idle record's capture stays — the host's
  own event. `isClose` (:1414-1420) keeps reading the closes historical records carry; `CLOSES` in
  `read.py` (:229) is untouched — historical records keep their reads.
- The setup records the host's server address beside the stores — the well-known file in the store
  directory the panel already watches — from the source the address probe establishes.
- `tests/profiler/opencode-capture.test.ts`: the resolver's cases retire with the machinery they
  die on — the discovery, grace, held-list, self-naming-resolver and faulty-write cases; the
  capture's record cases, the gate's cases and the ladder's cases remain.

Facts:

- The probe opens the package (unmeasured at draft; a gate): what the plugin can read of its own
  server's address — the environment and the context fields the setup probe's domain log names
  (:1168-1178); the typings name none (`host.d.ts`'s `Entrypoints` carries no address). The probe's
  method: the scratch session logging the candidate fields; what it finds is what the address file
  records.
- The retirement's read-set, with the searches: `git grep -n "reconcileIdle\|resolveDiscovered\|
  staleDispatches" -- devpro tests` returns the resource's own sites and the bun suite's — no other
  module imports them; the `ended`/`discovered` readers are `read.py`'s `CLOSES` (:229) — the
  close-set — and the pages' bracket rendering; the analytical readers keep their reads of
  historical records.
- The record's contract, quoted from the design: the records are accurate to the events the
  harness reported; the capture never fabricates, infers or injects; a gap is allowed to be a gap.
  The retirement is the contract's enforcement on the write side.

Tests: the retiring cases listed above; a case added for the address file — given a setup run with
the environment the probe established, the address file lands beside the stores holding the
address; the defect it dies on: the panel's poll has no address to read.

Done-line: `just test` (the `bun` surface runs the resource's suite); `just lint`.

## P4 The column polls the host, and the card rule states in one sentence

Lifetime: shipped. Rating: expert.

Applies the SPEC delta's
[The agents column](ACTIVE_DESIGN.md#the-agents-column) two pairs and the retirement entry's three:
after this package lands, the deltas-applied run reports `landed: 8`.

Scope:

- `devpro/kanban/server.py`: `_read_stores` (:259-263) and the `running_dispatches` import (:43)
  go; the panel's poll thread (:223-245) reads the host's live state at the recorded address and
  joins the poll's session ids to the dispatch records for identity; the failure directions land —
  unattributed for a live session without identity, stale or unavailable for a failed or timed-out
  poll, never absence; the display path carries no record-derived filter and no silent swallowing.
- `devpro/kanban/assets/board.js`: `dispatchCard` (:367-379) renders the identity line the child's,
  the dispatching session named as the dispatching session; whole-document dispatches render as
  cards marked with their target — the header dot stays where a column exists, in addition and
  never instead.
- The probes open the package (unmeasured; gates): (a) `session.active`'s population and timing —
  background subagent sessions present or not, when a session enters the map (the scratch-session
  probe: a backgrounded child dispatched, the map read against it); (b) the `session.list` surface
  for the same sessions — population and registration timing, the verified-contract check the
  resolver's design never made.

Facts:

- The verified client fact, quoted: `session.active` answers `{ [x: string]: SessionActive }`
  (`node_modules/@opencode/client/dist/promise/client.d.ts:233-236`), `SessionActive = { type:
  "running" }` (`generated/types.d.ts:107-109`); the client takes an explicit `baseUrl`
  (`ClientOptions`, `generated/client.d.ts:2-6`) — the address P3's capture records.
- The card rule states in one sentence: a session the poll reports running, whose identity the
  records resolve, rendered — the statability is the requirement, not a complexity claim; the
  identity's fields come from records the reader loads, and the no-record-state claim is the
  display-path sentence's alone, about suppression.
- The behavior list the tests state: given a poll id the records identify, the card; given a poll
  id without identity, unattributed; given a record's close on a live session, the card stands;
  given a poll failure, the stale state; given a whole-document target, the card marked with its
  target; given the host dropping the session, the card drops.
- The boundary: the address file is P3's and this package's contract — the panel reads what the
  capture records.

Reference search: `git grep -n "running_dispatches" -- devpro tests` returns `kanban/server.py:43,263`
(this package retires the board's use), `read.py`'s internal sites (the session page's mark —
stays), and the reader's tests (`test_record_fixtures.py`, `test_stores.py` — stay); the retirement
changes no signature in `read.py`.

Tests pinning it: the board's payload tests (`test_board_panel.py`), rewritten to the behavior
list. Tests added: the panel's cases standing a scratch server that answers the host's map — the
panel pointed at it by the recorded address — with the defects named in the behavior list (the
card dropped = invisible truth; a close suppressing a live card; an empty column on poll failure).

Done-line: `just test kanban`; `just test` (the full run); `just lint`;
`just dev-check-design-deltas-applied` (`landed: 8`, under 1s); `just check-links` (under 1s).

## P5 The drive module asserts the join's half

Lifetime: persistent. Rating: mechanical.

Implements the Code delta entry's test paragraph. Applies no pair.

Scope: `tests/dashboard/test_board_records.py` — the liveness assertions rewritten to the behavior
list: the identity half (a poll id identified → its card; unidentified → unattributed; a record's
close suppressing nothing), the poll's half stated as the owner's pass and P4's probe — P5 runs no
probe of it — the fixture sets' role stated — identity from records, liveness never from them.

Facts:

- The design's behavior list is the assertion list; the module's current tests (:46, :64) asserted
  the record-derived liveness — rewritten.
- The defects: invisible truth (a live agent with no card), a close suppressing a live card, an
  empty column on poll failure.
- The language rule: the assertions state behavior and failure direction — given X, the column
  renders Y — and assert nothing of fixture bytes, record-file layout or output serialization.

Reference search: none — the module's rewrite adds no signature.

Done-line: `just test kanban` (the surface `tests/dashboard/test_board_records.py` runs under); `just lint`.

## PR1 Post-plan review

Lifetime: persistent. Rating: expert.

The post-plan review of this plan's changes and their tests — the gate and the column work — under
[post-plan-review.md](.opencode/plugins/devpro/skills/development/references/post-plan-review.md).
The reviewers are the post-plan reviewers for the domains changed:

- `devpro:typescript-coder` (`profiler.ts` — the gate, the address recording, and the `.ts` test
  cases: the retiring resolver cases' removal and the gate's cases);
- `devpro:python-coder` (`kanban/server.py`'s poll and join, `read.py`'s comment edits keeping the
  historical reading, the drive module, the skill source);
- `devpro:web-app-expert` (`devpro/kanban/assets/board.js` — `dispatchCard`, the card's identity
  line, the whole-document target);
- `devpro:architect` (the derivation's structure, or the project documents' claims about the code);
- `devpro:prompt-engineer` (the rendered skill bullet, the leaves' contract text, the drive
  module's precondition comments, and `read.py`'s reader-boundary docstrings — `_ended`,
  `_reopened`, `CLOSES` — model-facing text).

**Dispatchable once P5 has landed**: the review's `git diff` base is `3b004885`, the commit before
the plan's first landing.

Each reviewer is given the project documents and the design, not the plan, and writes their own
review into `.devpro-temp/`. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
This package lands in the commit that adds that document.

Done-line: `just check-links` (under 1s); `just dev-check-plan` (under 1s).

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the post-plan review PR1 landed.

## PB1 Post-plan burndown: draft the items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
