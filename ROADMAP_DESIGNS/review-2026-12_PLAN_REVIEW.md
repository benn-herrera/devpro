# Active plan review — the December 2026 periodic review

Synthesis of the eight review seats (R1–R8) over the aperture `bde40ff6..HEAD`. One ID and one
entry per defect, naming every seat that reported it; the burndown packages R9 drafts cite these
IDs, grouped by root cause — the grouping below is that grouping.

## The owner's question — answered

**The agents column and the agents-to-cards dot association are still functional after the
capture-only-appends rework.** R7's throwaway probe (`.devpro-temp/r7-probe/`, scratch, deleted
when the review lands): a dashboard board panel rooted at a scratch project, snapshots POSTed to
`/api/snapshot`, the served board read back by payload and by a live Chrome page —
**payload 17/17, page 10/10**. Held: an agent's card in the agents column with its hue, the hue
stable across polls and re-posts, `dispatch_colors` on the package card whose ID is the target,
dots on the Design and Drafted headers for `design`/`plan` targets, an empty `agents` list
emptying the column, and a snapshot whose pid dies dropping at the next pass. R7's consistency
check also matched `the-agents-column.md`'s boundary claims (400 shape, 409 project, later
`taken_at` drop, dead-pid sweep, hue assignment) against `devpro/kanban/server.py` line for line.

*Relayed caveat (R7-4)*: the probe used deliberately long-lived pids to demonstrate the
machinery. The real-world guarantee is claude's own wiring — the hook shell's `$PPID` is the
claude process, which outlives every dispatch — and no other harness reports today. The plan's
pid prescription ("your shell's `$PPID` or the scratch server's") proves nothing about claude's
real wiring and would mislead a repeat run.

*Correction this synthesis applied to the plan*: R3 found the plan's aperture counts stale
("7 SPEC leaves"); verified against `git diff --name-only bde40ff6..HEAD` — 22 SPEC, 32
ARCHITECTURE (13 harness-profiler) — and corrected in `review-2026-12_PLAN.md` before the seats read it.

## Findings

**Ruled by the owner during the go-over:** the nit class is dropped — a finding whose fix is a
style, naming or structure preference is not work, because fixing it only inverts into the next
reviewer's preference. **Dropped:** C4, D2, E4, E7–E12, F2, F4, F6–F12, G4, G5.
**Taken:** A1–A8, B1, B2, C1–C3, D1, D3, E1–E3, E5, E6, E13, F1, F3, F5, G2, G3 — twenty-six
findings for R9 to draft from, the code-internal docstring staleness (A5–A7) kept by the
owner's later ruling. G1 is rejected by the owner (recorded at its entry); G3's disposition is
recorded at its entry.

### A — stale text the capture-only-appends rework left

- **A1** — *R4-F1.* The profiler skill states the dispatch gate refuses a dispatch whose brief
  "does not run in the background" (`devpro/definitions/skills/profiler.py:41`); the gate stopped
  checking that at `0e278a7d` (`devpro/profiler/gate.py` has no background check). A claude
  session reading the skill believes conforming dispatches are refused. Fix: delete the clause.
- **A2** — *R1-N1.* `wiring.md:12-13` cites the dispatch **note write** leaf for the dispatch
  **gate**; the referent is `the-dispatch-gate.md`.
- **A3** — *R2-N3.* `wiring.md:24-25` states both captures "read nothing of the store"; the
  opencode capture stats every store before each append (`the-opencode-capture.md:19-25`). Reword
  to except the stat.
- **A4** — *R1-W4.* `the-code-belongs-to-devpro.md:14` lists the profiler subcommands as
  `capture`, `tree`, `init` — `gate` and `report` are missing, as are their modules (lines 5-8),
  against the aperture's own leaves and `repo-layout.md`.
- **A5** — *R7-5.* `devpro/harness.py:1-17`'s docstring still lists "the guardrail hook it
  registers" as a `Harness` field; claude's registration now carries the profiler's eleven
  entries and the dispatch gate the docstring does not know.
- **A6** — *R8-10.* `devtools/dupe_sweep/python_corpus.py:1-5` still says the exclusion of
  `devtools/tests/`; `55716c38` removed it. The commit said comments citing deleted tests go.
- **A7** — *R8-5.* `devpro/profiler/directives.py:5-8` claims the two captures hash "by the same
  construction"; `cecd4f88` made the manifest-writing guards differ (TS writes `{}` manifests on
  a null check the Python guard subsumes). Extend or narrow the claim.
- **A8** — *R7-6.* `board.js:224`'s comment half-describes the click behavior its own next sentence
  corrects.
  *The entry's first half — the "empty parked card" — is dropped at synthesis verification: the
  reporting seat read `parkedCard(card, { kind: "parked", card })` as if the object literal were
  the destructured argument, but the function's signature is
  `parkedCard({ title, paths, hrefs, href }, info)` (`board.js:275`) — the card is the first
  argument and the literal is `info`, the drag payload. The call is correct as written;
  `parkedCard` is unchanged since its introduction (`bb90a6b0`, the only commit carrying the
  function). R9 held the half out of R10 accordingly.*

### B — the status-document move is not fully propagated

- **B1** — *R1-W3.* `SPEC/dicing-and-checks/kanban/live-following.md:5-9`'s watched-files list
  omits the active plan's **status document**, which the aperture made the board's source of cards
  and mode; the code watches it (`devpro/kanban/board.py:205`). A status edit does not live-follow.
- **B2** — *R3-F5.* `columns-and-cards.md:7-8` reads "the active plan's status table" without
  saying which table — the plan's or the status document's — where `check-plan.md:15-16` names
  the document first. Six words fix it.

### C — one side of a contract wider than the other

- **C1** — *R1-W1.* SPEC's dispatch-note rule is unconditional
  (`plan-status-form.md:82-87`); the note is written only for a background launch
  (`the-dispatch-note-write.md:19-23`, `capture.py:337-340`). SPEC gains the qualifier.
- **C2** — *R1-W2.* ARCHITECTURE's user-level resource-copy sentence
  (`install/renders-and-copies.md:99-102`) is unscoped and, read for claude, contradicts SPEC's
  "copies no claude resource" (`shipped-files.md:186`). Scope it to opencode, as
  `guardrail-registration.md:24-25` already agrees.
- **C3** — *R3-F2.* `SPEC/rendering.md` never states which model an **unpinned** agent renders
  with on a harness that pins nothing by default; the reference behavior answers it
  (`harnesses-and-families.md:123-124`). One clarifying clause.
- **C4** — *R3-F4.* The Dispatch cell has two stated non-session writers — the capture
  (`plan-status-form.md:85-87`) and the verb (`edit-plan-ticket.md:27-30`) — and neither passage
  names the other. Two words reconcile them.

### D — the board payload's shape has drifted from its description

- **D1** — *R2-W3.* The snapshot shape's `parent` field is validated, held and documented
  (`kanban/server.py:106`, the ARCHITECTURE leaf) but produced by no bridge and read by no
  consumer. Drop it until a bridge reports it.
- **D2** — *R7-1.* `serving.md:167` states every package card carries `dispatch_colors`; the code
  guards on the card's state being a plan column (`kanban/server.py:265`) — latent today, but the
  stated shape is not what the code emits.
- **D3** — *R7-2.* `serving.md:165-167` and `server.py:11-15` omit the payload's `project` key,
  which `board.js` reads for the title and SPEC requires.

### E — the README against its own install (and SPEC's coverage of it)

- **E1** — *R5-3, R6-F2.* `8d8b9730` removed the requirements the install still enforces or
  needs: the Python 3.11 floor (R5's probe: install under `/usr/bin/python3` 3.9.6 refuses with a
  message the README never warns of), the `just` 1.33.0 floor, and `perl` with `JSON::PP` (R6:
  without it the claude guardrail is silently "neither installed nor registered"). SPEC's
  guide-and-readme leaf still lists `just` and `perl` — the README is the one human-facing text
  that does not.
- **E2** — *R5-4.* `f8aad90a` left the pipx update instruction as bare `pipx install --force` —
  a usage error. Name the same install line the Installation section gives.
- **E3** — *R6-F1.* The dry-run safety sentence (`README.md:114-119`) holds only in the update
  state: R6's probes establish that in a **first** install the dry run's removals list omits a
  planted hand-written file while the real run deletes it silently; with an install already
  present (probe 7) the dry run *does* name it. Synthesized per the probes — R6's finding text
  labelled the silent case as the update state; its own evidence shows the reverse. The README
  sentence needs the condition stated.
- **E4** — *R6-F3.* The `renamed <old> → <new>` sentence reads as every install naming every
  rename; a run finding nothing prints none, and the reader cannot read silence.
- **E5** — *R6-F4.* The web-session sentence blames "no plugin's hooks" on the profiler alone;
  `init` restores the capture, the claude bridge **and the dispatch gate** (`hooks.py:3-8`).
- **E6** — *R5-2, R6-F5.* The port sentence fuses the `--port` and port-less cases: the
  earlier-port fallback applies only when no port is passed (`server.py:152-184`); a named busy
  port is refused, and `dashboard/cli.py`'s help states the default as the rule for every run.
- **E7** — *R5-5.* The Next section frames the board as the guide's business and never links
  forward to The dashboard section that names `devpro dashboard` as a top-level command.
- **E8** — *R5-6.* The 264-line README carries no TOC or section index.
- **E9** — *R5-7.* The platform sentence covers the product once and leaves the mage install's
  not-exercised-on-either-platform status implicit.
- **E10** — *R5-8.* The "3X gain" claim is unverifiable as stated and no SPEC surface authorizes
  a multiplier; state how it was measured or drop the figure.
- **E11** — *R6-F6.* Two guarantees nothing enforces ("open a new shell" so devpro is on PATH;
  the `.gitignore` line "once, to the one directory of that name") — phrase as intentions or name
  the check.
- **E12** — *R6-F7.* The Requirements list mixes capabilities, flag grammar and prerequisites;
  the last section is headed "Acknowledgments" where the fixed anchor is Third Party
  Acknowledgments.
- **E13** — *R5-1.* SPEC's *Guide and README* itemization does not cover the README's dashboard,
  profiler and Updating sections (all rewritten in the aperture) — the coverage is an intention
  nothing detects. Either name the sections or state plainly that the README also covers them.

### F — code the aperture added, by its own criteria

- **F1** — *R2-W1.* `dispatcher_of` (`read.py:438-480`) re-derives the hierarchy per call via a
  recursion plus a loop over the same chain — O(2^depth) self-calls, no cycle protection in the
  recursive path — contradicting the `Depth` docstring's "nothing rebuilt per render". Single-pass
  iterative walk on the caller's parent map.
- **F2** — *R2-W2.* The hook timeout has two homes (`claude.py:101` `_PROFILER_TIMEOUT`,
  `profiler/hooks.py:42` `HOOK_TIMEOUT_S`) and claude.py now imports from `profiler.hooks`
  anyway. One home.
- **F3** — *R8-1.* The WAL reader trusts writer shape: a torn-write `null` line raises
  `TypeError` in `first_stamp` (`read.py:37`, `values.py:161-165`); and the stamp fields diverge —
  `plan` is masked and clipped, `directives` passes through unmasked (`capture.py:293-300`).
  Type guard in `read_trace`; make the asymmetry deliberate or symmetric.
- **F4** — *R8-2.* `session_stamp`'s broad `except Exception` logs a code bug as a missing-root
  failure. Narrow to `(OSError, ValueError)`; the CLI's refusal path already handles the rest.
- **F5** — *R8-4.* The dashboard's page path rebuilds the session join per request
  (`server.py:237`); `joined_sessions` exists for exactly this and the index feed uses it.
- **F6** — *R8-3, R8-8.* The "stamp" shape is a dict whose keys are convention across two
  producers and two consumers. Introduce one `Stamp` TypedDict across
  `capture.session_stamp`, `values.first_stamp`, `read_stamp`.
- **F7** — *R2-N1.* `profiler_page` is a pass-through with one caller.
- **F8** — *R2-N4.* `values.py`'s underscore-named helpers are imported across the package;
  drop the underscore for the ones other modules import.
- **F9** — *R2-N5.* Two import-time reads of `deco.js` (`dashboard/server.py:77`,
  `pages/session.py:80`); one shared owner.
- **F10** — *R8-6.* `presentation.py:149-155`'s `names` is a `str | bool` three-way truthiness.
  Name the boolean.
- **F11** — *R8-7.* `index.py:27`'s `joined` dict shadows the `joined_sessions` verb it holds.
  Rename `by_id`.
- **F12** — *R2-N2, R7-3.* The panel's guard is transplanted by class-attribute assignment
  (`kanban/server.py:182-183`, `dashboard/server.py:402-403`); a `KanbanServer` constructed any
  other way raises `AttributeError`. Inject as constructor parameters or narrow the documented
  claim to the one composing path.

### G — model-facing text: the documents and definitions

- **G1** — *R3-F1.* THESIS is incomplete against SPEC: the per-agent model-pinning layer
  (`agent-pins`, with its own tuning-membership rule) is absent from the thesis's two
  model-source statements (`entry-point.md:18-19, 62-63` vs `rendering.md:54-78`). One clause in
  the thesis leaf.
  **Rejected by the owner.** The thesis should not carry an agent-pins layer — that is SPEC's.
  The thesis's altitude already covers it ("unless the harness or the operator supplies
  another", `entry-point.md:19`); the pinning layer's granularity and its tuning-membership rule
  are stated in `SPEC/rendering.md` and belong nowhere else. No change.
- **G2** — *R4-F2.* `prose_architect.py:43` renders the code-severity ladder into prose audits
  (`22cfc235`), naming code nouns (`as shipped`) against a seat whose role forbids code, and
  buries a bold lead in a bullet. Give the seat its own one-line bracket definitions.
- **G3** — *R4-F3.* The periodic-review trigger is "a coherent set of functionality"
  (`skill.py:448`), "a coherent boundary" (`skill.py:43`), "a coherent feature boundary"
  (guide, CONVENTIONS) — one criterion, three names. Settle on CONVENTIONS' phrase.
  **Ruled by the owner: the leaf is over-specified — the trigger is said four times.** The
  skill's *Periodic review* section owns the one statement; the Route row takes its wording from
  that statement; the guide points instead of paraphrasing; the CONVENTIONS leaf drops the
  restated trigger. One statement, the rest pointers.
- **G4** — *R4-F4.* The shared `clauses.DISSENT` paragraph heads "## Directives" in coders and
  experts, "## Dissent" in reviewers — one rule, two section names. One name.
- **G5** — *R4-F5.* `the-package-lifetime-scale.md` restates the skill's lifetime scale with no
  mechanical check holding it to the definitions. Make it a pointer or add the check.

## Unsettled, for the architect (R3's one-liners, not investigated)

1. `SPEC/package-and-command.md:4-5` claims a third install source "the README's line" —
   `README.md:63` carries the unpinned URL (lookup only).
2. `SPEC/dicing-and-checks/edit-plan-ticket.md` documents the verb's seven flags; the parser at
   `devpro/doccheck/cli.py:63-89` names exactly those seven (names looked up, behaviour not).
3. Whether a re-entry run preserves the wrapper's recorded interpreter
   (`install.py:226-228`) is behaviour, unsettled.

## Probes this review kept (scratch, deleted when the review lands)

`r3-*.log`, `R4-render*`/`R4-pointers.py`/`R4-skillptr.py`/`R4-rendered/`, `r5-probe/`,
`R6-preflight*` + `R6-preflight-probe*.py`, `r7-probe/` (run.sh, probe.py, serve.py,
page-probe.mjs, pid-probe.py, run.log), `r8-probe/` (empty — R8 deleted its own probes).
