# Active plan — the opencode bridge and the agent-state rename

From the accepted design
([the opencode bridge](ACTIVE_DESIGN.md#the-opencode-bridge)): an opencode session reports its
running dispatches to the board panel through a bridge beside the capture's hooks, and the
endpoint and the held unit then take the names they carry — `POST /api/agent-state`, the session's
agent state. Each package below cites the design entries it implements by link; the package that
implements an entry applies it to its target leaf verbatim, its relative links rebased to the
destination.

The owner's sequencing rules the order: the bridge packages first, the rename — the design's two
rename entries — as the final package, so the bridge is proven against the interface as it stands
(`/api/snapshot`, the held snapshot) before the interface changes name. Every package below ships
to a user through the install except the two review packages, which are tracked repository work.

## Order

R10 → R11 → R13, last. R11 lands after R10: its `just lint` run type-checks R10's `bridge.ts`
through the import R11 adds — and R13 is gated on both. The burndown runs R16 → R17 → R18 → R19,
R19 gated on R17: R19's edits quote the sentences R17 rewords and split the report paragraph R17
edits.

## Packages

### R10 — the opencode bridge module `bridge.ts`, and the agents column's bridge section

- **Entries**:
  [a bridge beside the claude bridge (new section)](ACTIVE_DESIGN.md#the-agents-column--a-bridge-beside-the-claude-bridge-new-section)
  and
  [the opening's bridge definition, and the address one-home rule](ACTIVE_DESIGN.md#the-agents-column--the-openings-bridge-definition-and-the-address-one-home-rule) —
  both applied to `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`: the first
  adds the new *The opencode bridge* section after *The claude bridge*; the second replaces the
  opening's bridge definition and the claude section's one-home sentence.
- **Scope**: the new `devpro/harnesses/resources/opencode/bridge.ts`, written to the section the
  first entry adds — in-process beside the capture's hooks, no hook registration of its own. The
  module exports one constructor, the shape a hook can serve: `create(ctx, models)`, taking the
  `ctx` the capture's setup receives and the capture's one accumulation of `model.request` — the
  map at `devpro/harnesses/resources/opencode/profiler.ts:332`, quoted:
  `const models = new Map<string, Reported>()`;
  `git grep -n "model.request" -- devpro/harnesses/resources/opencode` names the one registration
  (:839) among comment lines alone, so that map is the accumulation the section shares — passed
  at creation, shared not duplicated, no second registration of the hook, and no edit to
  `profiler.ts` in R10. The created object carries the section's two calls,
  `pairing(sessionID, note)` and `report(idle)`, and resolves the project root once, at creation,
  from `ctx.location.project.directory` — the section's "project root it resolved". The
  constructor's map parameter takes the shape `profiler.ts:331` declares, stated structurally:
  `Map<string, { model: string | null; agent: string | null }>`.
  The reads at one idle stand in no stated order: the host admits the idle hook to other
  registrations beside the capture's, and the capture's own reconciliation may clear the
  session's entry before or after the bridge's read — where the map still names the session's
  child, the bridge takes the child's model from it; where it no longer does, the bridge takes
  the model it last reported for that agent under its own pairing, the section's fallback — so
  the read never depends on the order. The clear itself stands where it stands today: the
  capture's reconciliation deletes the session's entry at an idle whose `background` array is
  empty (`profiler.ts:893`, unchanged) — the reconcile/model-clear boundary is the capture's, and
  R10 edits none of it; the bridge's own last-reported-per-agent memory is R10's to write.
  The address file and post-path rules stand in-process: the TypeScript bridge states the
  address file's name, the loopback form and the post path as its own constants, each beside a
  comment naming `devpro/profiler/address.py` as the Python home (`ADDRESS_FILE`, `loopback(url)`,
  `SNAPSHOT_PATH`) — the three facts R11's agreement
  probe reads on both sides. Failures are named on stderr by the
  plugin's own log and never raised out of a hook: the report never rejects — every failure is
  caught, named and dropped.
  The package also edits `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`, the two rows the tracked
  `bridge.ts` falsifies: the `harnesses/resources/` row names `opencode/bridge.ts` beside the
  three files it lists today, and the `profiler/` row's "ships no harness resource" states the
  one the capture now ships beside it.
- **Reach of the new file** — how it lands in an install: the design section states the copy rule
  ("copied wherever the capture is copied"), and `just check-wheel` proves the wheel carries every
  tracked non-`.py` file under `devpro/`, so a tracked `bridge.ts` ships by the same proof. No
  referencing file needs the entry: `git grep -n bridge -- devpro/harnesses/resources` returns no
  match (exit 1), and R11 adds the one import.
- **Lifetime**: shipped — the bridge reaches a user through the install.
- **Rating**: expert — the bridge module's shape, its pairing store and its report timing are the
  design choice the section states but does not type.
- **Done**: `just lint` (~2 s — the shipped resources' program type-checks `bridge.ts` against
  `@opencode/plugin`'s published declarations) and `just check-links` (~0.3 s — the agents-column
  leaf and the repo-layout leaf), run once, at the package's end; and the shape check the compiler
  cannot make: every export and constant initialiser in `bridge.ts` enumerated from source, each
  line quoted and checked against the section the first entry adds — the section states the
  bridge's shape but types none of it, so the quotes hold R10 to it where a drifted signature
  would otherwise pass the type-check unseen.

### R11 — the wiring: the capture hands off each dispatch's pairing and calls each idle's report

- **Entries**:
  [the capture hands the bridge each dispatch's pairing, and its idle hook calls the bridge's report](ACTIVE_DESIGN.md#the-capture-and-the-hook-surface--the-capture-hands-the-bridge-each-dispatchs-pairing-and-its-idle-hook-calls-the-bridges-report)
  and
  [how an opencode session reports, and the target it reports](ACTIVE_DESIGN.md#the-agents-column--how-an-opencode-session-reports-and-the-target-it-reports) —
  the Code delta entry applied to the code, the SPEC delta entry applied to
  `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md` (its two quoted pairs).
- **Scope**: `devpro/harnesses/resources/opencode/profiler.ts`, two registration sites and the
  creation between them, both registrations quoted as they stand:
  `sed -n '827,833p' -- devpro/harnesses/resources/opencode/profiler.ts` prints the
  `execute.after` hook —
  `await ctx.tool.hook("execute.after", async (call) => { let note: Note | undefined; try { note =
  recordFinished(root, call) } catch {}; if (note !== undefined) await writeNote(root, note) })` —
  and `sed -n '859,863p' -- devpro/harnesses/resources/opencode/profiler.ts` the
  `experimental.idle` hook —
  `await ctx.session.hook("experimental.idle", (idle) => { silently(() => { void reconcileIdle(ctx,
  root, idle) }) })`. The wiring applies the entry's quotes with the one change this plan settles:
  the bridge's calls take no `root` — the bridge resolves the project root from the `ctx` its
  creation takes — so the capture imports `create` from `./bridge` and creates the bridge once at
  setup, after `root` is derived: `const bridge = create(ctx, models)`; at the dispatch's return
  the capture fires `bridge.pairing(call.sessionID, note)` inside the `note !== undefined` branch,
  inside `silently(...)`, not awaited; at the idle it fires `bridge.report(idle)` beside its own
  reconciliation. No hook registration is added, and no site outside these two hook bodies, the
  import of `create` from `./bridge`, and the one creation line `const bridge = create(ctx, models)`
  after `root` is derived.
- **The idle hook's guard**: nothing propagates out of it — `silently(...)` catches the
  synchronous step's throws, `reconcileIdle` catches its own (its `debug` line names the
  failure), and the bridge's `report` never rejects, its failures named on the plugin's own log.
  The host swallows a throw from an async idle hook; no failure is left for it to swallow.
- **Behavior change, tests pinning it**: none pin it — `git grep -in profiler -- tests
  devtools/tests` returns no match (exit 1): the suite's placeholders (`743ff709`/`6e7e8421`)
  keep the category directories and assert nothing.
- **Referencing files for the changed file**: `profiler.ts`'s references are
  `git grep -n "profiler" -- devpro/harnesses/resources/opencode/index.ts devpro/harnesses/resources/opencode/guardrail.ts`:
  `index.ts:48,170` dynamic-imports its `default.setup` (unchanged — no signature change), and
  `guardrail.ts:15` a comment (unchanged). R10 makes no `profiler.ts` edit — the map is R11's
  creation call to pass; R11 adds the `create` import and the creation call, no signature change.
- **Lifetime**: shipped — the wired capture and bridge reach a user through the install.
- **Rating**: expert — the handoff's placement against the awaited note write and the
  not-awaited report is the judgment the entry states but does not type.
- **Precondition**: R10 `landed` — the wiring imports R10's `bridge.ts`, and R11's agreement probe
  reads its three constants.
- **Done**: the agreement probe — a throwaway script at `.devpro-temp/agreement-probe.ts`, run once
  with bun, reading `devpro/profiler/address.py` and
  `devpro/harnesses/resources/opencode/bridge.ts` (the file R10's reach proves ships), extracting
  each side's address-file name, loopback URL form and `SNAPSHOT_PATH` value, asserting the two
  sides equal on all three, and reporting the evidence — both sides' extracted values — in R11's
  report; the probe writes nothing outside `.devpro-temp/` and is R11's only test-shaped step.
  Then `just lint` (~2 s — the wired `profiler.ts` and the bridge its import resolves type-check
  against the host's declarations) and `just check-links` (~0.3 s — the SPEC leaf), run once, at
  the package's end.

### R13 — the rename: `/api/snapshot` → `/api/agent-state`, the held snapshot → the agent state

- **Entries**:
  [the endpoint and the held unit name what they carry: `agent-state` (the rename, the design's last piece)](ACTIVE_DESIGN.md#the-agents-column--the-endpoint-and-the-held-unit-name-what-they-carry-agent-state-the-rename-the-designs-last-piece)
  and
  [the endpoint names what it carries: `agent-state` (the rename, the design's last piece)](ACTIVE_DESIGN.md#serving--the-endpoint-names-what-it-carries-agent-state-the-rename-the-designs-last-piece) —
  applied to their target leaves `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`
  and `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md` verbatim, as one package as the
  first entry states. The design states the rename twice — the agents-column entry and the
  serving entry, each leaf's quoted Becomes stating `POST /api/agent-state`; the plan merges the
  two into one order, R13, as the agents-column entry's last paragraph directs, and applies both
  leaves' quoted pairs verbatim in it. The scope question the review records — renaming the
  held-unit identifiers (`KanbanServer.snapshot`, `SnapshotRefused`, `report.snapshot`) with the
  endpoint and prose, or the endpoint and prose only — is the session's call: the plan states the
  full scope, the identifiers included.
- **Scope** — the reach, every fact with its command and answer, all re-run at execution. The
  files, enumerated by `git grep -il snapshot -- devpro`: run today it names eight —
  `profiler/address.py`, `kanban/server.py`, `profiler/report.py`, `dashboard/server.py`, and the
  four unrelated below; after R10–R11 it names `bridge.ts` besides, which this package reaches:
  - `devpro/profiler/address.py:16` — quoted: `SNAPSHOT_PATH = "/api/snapshot"` — the value
    becomes `"/api/agent-state"`. The constant's **name stands**: the design's one-home entry names
    the path `SNAPSHOT_PATH` in its "becomes" text, and R11's agreement probe reads it by that
    name on both sides.
  - `devpro/kanban/server.py` — `git grep -in snapshot -- devpro/kanban/server.py` returns 20
    lines (2, 28, 49, 92–93, 98, 100, 105, 110–111, 155, 174, 232–233, 236, 240, 288, 347, 429,
    477): every one written under the new name — the endpoint path (:28), the held unit's name in
    docstrings and comments, the held-unit identifiers `KanbanServer.snapshot` → `agent_state`
    (:232, and the route handoff at :429) and `SnapshotRefused` → `AgentStateRefused` (its
    definition :92 and its three uses, :236, :240, :477). The exceptions spelled `SNAPSHOT_PATH` —
    the import at :49 and the route handoff at :429 — keep their name.
  - `devpro/profiler/report.py` — `git grep -in snapshot -- devpro/profiler/report.py` returns 9
    lines (1, 17, 27, 40, 53, 55, 58–59, 87): the claude bridge's builder
    `def snapshot(...) → def agent_state(...)` (:58) and its call (:40); the import (:17) and the
    post call (:53) keep the name `SNAPSHOT_PATH` they read; the docstrings and message
    (:1, :27, :55, :59, :87) under the new name.
  - `devpro/dashboard/server.py` — `git grep -in snapshot -- devpro/dashboard/server.py` names
    :32 alone: the route handoff's docstring line, under the new name. `just lint` checks none of
    a docstring's wording — the read is this site's check.
  - The TypeScript side this plan landed: `bridge.ts`'s declared post path and the comment naming
    `SNAPSHOT_PATH` take the new value.
    `git grep -in snapshot -- devpro/harnesses/resources`: no match today (exit 1), `bridge.ts`
    alone after R10–R11 land — this package reaches it.
  - **Unrelated occurrences, untouched** — the same `git grep -il snapshot -- devpro` names
    `typescript_coder.py:121` (heap snapshots), `web_app_expert.py:115` (DOM snapshots),
    `kbase.py:182` and `preflight.py:274` (unrelated senses): none is this held unit.
- **Lifetime**: shipped — the endpoint, the panel and both bridges reach users.
- **Rating**: mechanical — every edit above is enumerated; the leaf pairs are quoted verbatim.
- **Precondition**: R10 and R11 `landed` — after R10–R11 land, `bridge.ts` is the only
  `snapshot` site under `devpro/harnesses/resources`, and R13 renames it.
- **Done**: `just lint` (~2 s — mypy over `devpro/` observes the renamed symbols: every stale
  reference to the old names fails resolution), `just check-links` (~0.3 s — the two leaves) and
  R11's agreement probe re-run — the same `.devpro-temp/agreement-probe.ts` R11 wrote, reading the
  renamed sources and asserting the two sides still agree on the `SNAPSHOT_PATH` value, and that
  `ADDRESS_FILE` and `loopback(url)` are unchanged from the values R11's report recorded — run
  once, at the package's end.
  `just check-wheel` is not in the battery: the wheel is a build product rebuilt from the same
  tracked files the battery checks.

### R14 — Post-plan review of packages R10–R13

- **Reviewers**: the seats for the domains R10–R13 changed substantively:
  `devpro-typescript-coder` — the TypeScript: the bridge (R10) and the wiring (R11);
  `devpro-python-coder` — the Python: the rename (R13's four files); `devpro-architect` —
  the documents' claims about the code: the leaves R10, R11 and R13 edit;
  `devpro-prompt-engineer` — the documents themselves: the same leaves. Each writes their own review in
  `.devpro-temp/`; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`, one entry per defect,
  without waiting for an approval between the last report and the write-up.
- **Scope**: the changes R10–R13 landed, judged against the project documents and the design —
  not against this plan's account of itself. R14 dispatches once R10–R13 are all `landed`.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: the findings replies return and the synthesis is in `ACTIVE_PLAN_REVIEW.md`; the seats
  leave no tree change outside `.devpro-temp/`
  (`git status --porcelain -- . ':!.devpro-temp'` carries nothing they wrote).

## Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md`, R14's post-plan review of R10–R13: the findings P1–P14,
grouped by root cause — the pairing's account against the code (R16), the leaf claims the code
resolves (R17), the SPEC contract's empty-idle sentence (R18), and the leaves' consistency and
clarity (R19). Each package below cites the finding IDs it fixes and closes in one commit.

### R15 — Post-plan burndown: draft R14's items

- **Seat**: `devpro-architect`, plan drafting. The work: draft the section's items from the review
  document — packages under this section, one per root-cause group, each with its own ID, status
  row, rating and one-commit close — then one `devpro-prompt-engineer` usability review over the
  drafted items together, the `devpro-architect` revision applied, and each item's row set by its
  state.
- **Scope**: `ACTIVE_PLAN_REVIEW.md` and this plan's package list.
- **Lifetime**: persistent — the drafted items are tracked work.
- **Rating**: expert — the drafting decides the burndown's package boundaries, sequencing and
  one-commit closes from the review's findings; nothing in it is enumerated.
- **Done**: the drafted items are in this plan and `just dev-check-plan` passes over it.

### R16 — the pairing: the leaf's promise narrowed to the code, and the pairing call's guard named where it lives

- **Findings**: P1 and P14 (`typescript-coder`) — the leaf promises a pairing for "each dispatch"
  (its pairing sentence) and a held target drawn from it (its target clause), where the code pairs
  only a dispatch whose child `childSessionOf` read (the note `profiler.ts`'s dispatch return
  builds) and drops a held pairing when its reporting session's next idle omits the child, never
  when the child idles under its own id (`bridge.ts`'s `state` held prune); P13
  (`typescript-coder`) — the capture writes `void bridge.pairing(...)` where `pairing` returns
  void, and the throw-guard the call relies on, the capture's `silently`, is named nowhere a
  reader of `bridge.ts` can see.
- **Scope**: `devpro/harnesses/resources/opencode/profiler.ts`,
  `devpro/harnesses/resources/opencode/bridge.ts`, and the pairing sentences of
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` (*The opencode bridge*). Of
  the review's two fixes — prune by child id across all held maps, or state the narrower truth —
  the leaf's truth is taken: nothing wrong is posted, the held entry only decorates an agent still
  in the parent's `background`, it leaves with the parent's own idle; the session map's
  `MAX_PAIRINGS` eviction (`bridge.ts:113-114`) bounds reporting sessions, not one session's held
  entries — the held map's own prune is `state`'s held loop (`bridge.ts:153-158`) — and a prune
  would add behavior for a wart the column never shows. The edits, enumerated:
  1. `profiler.ts:841` — `void bridge.pairing(call.sessionID, note)` becomes
     `bridge.pairing(call.sessionID, note)`: the call returns void; the `void` reads as a
     floating promise there is none.
  2. `bridge.ts`, beside `pairing`'s definition (:106): a comment line stating the capture fires
     the call inside its `silently` — that step is the throw-guard the call relies on.
  3. The leaf's pairing sentence, placed by its quoted pre-image —
     `git grep -nF 'the one read the note write already makes' -- PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`
     answers one line (the sentence's close) — "The capture's `execute.after` hands it each
     dispatch's pairing — the reporting session, the child's id as `childSessionOf` read it, and
     the target the brief's header line names, the one read the note write already makes —"
     becomes "The capture's `execute.after` hands it each dispatch's pairing whose child
     `childSessionOf` read — the reporting session, the child's id, and the target the brief's
     header line names, the one read the note write already makes —".
  4. The paragraph the pairing sentence closes gains the drop rule, placed by its anchor quote
     "the capture-only-appends contract binds it as it binds the capture's hooks"
     (`git grep -nF 'capture-only-appends contract binds it' -- PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`
     answers one line, the paragraph's end): after it, the sentence "A held pairing is dropped
     when its reporting session's next idle omits the child, not when the child idles under its
     own id." — `git grep -nF 'A held pairing is dropped' -- PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`
     answers no match (exit 1) before the edit, one line after it.
- **Lifetime**: shipped — the wired capture and the leaf it accounts for reach users.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just lint` (~1.6 s — the type-check observes edit 1, the package's one code edit;
  edits 2–4, a comment and two leaf sentences, are invisible to it) and `just check-links`
  (~0.3 s — the agents-column leaf), run once, at the package's end. The comment's and the leaf
  edits' only observation is the diff against their quoted pairs.

### R17 — the leaf claims the code resolves: the namespace drop, the map's name, the stamp's moment, the project root

- **Findings**: P2 (`typescript-coder`) — the leaf's stamp clause, "stamped `taken_at` the moment
  the hook read the account", names a hook-time reading the code does not have: the bridge
  receives the idle object and stamps inside `state()` (`bridge.ts`); P3 (`typescript-coder`,
  `prompt-engineer`) — the leaf attributes the bridge's prefix drop to `rendered_name`, which
  drops the prefix only for `tool == "Agent"` (`read.py`'s `rendered_name`) and spells the
  namespace `devpro-` or `devpro:` (`read.py`'s `AGENT_PREFIX`), an equivalence asserted by
  comment only; P4 (`prompt-engineer`) — `rendered_name` and "the capture's map" have no home a
  reader can reach; P12 (`architect`) — the leaf's `project` sentence implies the value is the
  capture's, where the bridge reports its realpath (`bridge.ts`'s `realRoot` and the `root` its
  `create` derives).
- **Scope**: `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` and two comments in
  `devpro/harnesses/resources/opencode/bridge.ts`, six edits enumerated:
  1. The stamp (:77) — "stamped `taken_at` the moment the hook read the account" becomes "stamped
     `taken_at` the moment the report is made".
  2. The name clause (:80-81) — "the plugin's `devpro-` prefix dropped when present, as
     `rendered_name` drops it at the render" becomes "the plugin's namespace dropped" — the
     phrasing the SPEC leaf's card sentence puts it. The `rendered_name` citation leaves, which
     closes P4's homeless-citation half with it: no home is named because none is cited.
  3. The bridge comment (`bridge.ts:25-26`) — "`devpro/profiler/read.py`'s `AGENT_PREFIX`, the
     namespace the render drops from an agent's name." becomes "The plugin's namespace,
     `devpro-` or `devpro:`, dropped from an agent's name." — the bridge's own rule, the
     equivalence claim gone rather than probed.
  4. The map clause (:85) — "the map keyed by session that the capture keeps" becomes "the
     `models` map of `devpro/harnesses/resources/opencode/profiler.ts`".
  5. The `project` clause (:96-97) — "`project` is the project root the capture resolved,
     `ctx.location.project.directory`, under which the bridge reads the address file" becomes
     "`project` is the root the bridge resolves from `ctx.location.project.directory`, as the
     panel resolves its own, under which the bridge reads the address file".
  6. The address comment (`bridge.ts:13-16`) — its closing sentence "The two sides' agreement is
     proven by the wiring package's probe and re-run at the rename's." becomes "The two sides'
     agreement is verified by a throwaway probe under `.devpro-temp/`, not by a tracked test." —
     the probe's role stated once, the execution history out, matching the sentence R19's P9 edit
     leaves in the leaf.
- **Lifetime**: shipped — a contract leaf and the bridge it describes.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just check-links` (~0.3 s — the agents-column leaf), run once, at the package's end:
  the dangling-reference budget, the check that would catch the citation edit 2 drops left
  dangling anywhere the leaf's links reach. `just lint` is not in the battery — every `bridge.ts`
  edit is comment-only, invisible to the type-check. What places each edit is its quoted pair,
  with a `git diff --stat` over the package's two files,
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` and
  `devpro/harnesses/resources/opencode/bridge.ts`, showing both touched.

### R18 — the SPEC contract's empty-idle sentence

- **Findings**: P11 (`architect`) — SPEC's "an idle that names no background work reports nothing
  and the column shows the last report that did" is falsified by the empty-`background`-array
  idle the same documents contemplate: that idle **reports** (`bridge.ts`'s `state` returns only
  on a missing array; an empty array builds an agent state with `agents: []` and posts) and the
  column **clears** (`kanban/server.py`'s report hold, an accepted report replacing the held
  one). The ARCHITECTURE leaf draws the distinction; read plainly, SPEC's sentence makes a
  column-keeps-last-report implementation conforming.
- **Scope**: `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md:21-22`, one
  sentence — "an idle that names no background work reports nothing" becomes "an idle that
  carries no background listing reports nothing" — the empty listing then reporting and clearing
  as the code and the ARCHITECTURE leaf have it. The code already matches the ARCHITECTURE leaf:
  the SPEC leaf's sentence is the whole change.
- **Lifetime**: shipped — a contract leaf.
- **Rating**: mechanical — one sentence, enumerated.
- **Done**: `just check-links` (~0.3 s — the SPEC leaf), run once, at the package's end. The
  behavioral observation runs with it, once, at the package's end: a throwaway two-idle probe
  under `.devpro-temp/` — one idle carrying an empty `background` array, one carrying none —
  asserting the first posts an agent state with `agents: []` and the second posts nothing (the
  same probe R14's TypeScript seat ran as `.devpro-temp/R10-probe.ts`). A tracked test asserts
  none of it: the throwaway probe is the named verification.

### R19 — the leaves' consistency and clarity pass

- **Findings**: P5 (`prompt-engineer`) — SPEC's "the line the dispatch gate holds valid" (the
  SPEC leaf's target clause) presumes a standing gate check the opencode gate runs only where a
  plan file stands (`profiler.ts`'s `execute.before` guard), and `the-dispatch-gate.md` states no
  such scope for the line's validity; P6 (`prompt-engineer`) — "the board panel's payload" (the
  ARCH leaf's opening sentence) names neither body: the board payload of `GET /api/board` carries
  `agents` (`kanban/server.py`), and `/api/state` answers `{"state": "live"}`
  (`dashboard/server.py`), carrying none; P7 (`prompt-engineer`) — the last-reported-model memory
  (the ARCH leaf's memory clause) reads as a display-side fallback against SPEC's "that report's
  answer and nothing else's"; P8 (`prompt-engineer`) — the address one-home rule is stated twice
  (the claude section's closing sentence and the opencode section's report paragraph) with drift
  ("the bridge"/"the bridges", "its URL form"/the path); P9 (`prompt-engineer`) — the
  agreement-probe clause (the report paragraph's end) carries execution history: which landing
  verified it, what it read; P10 (`prompt-engineer`) — the opencode section's report block (the
  three-paragraph stretch the edits below split) carries three concerns in one block.
- **Scope**: `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md` and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`, six edits enumerated:
  1. P5 — the SPEC sentence's trailing clause drops: "under opencode it is the one the dispatched
     brief's header line names, the line the dispatch gate holds valid." becomes "under opencode
     it is the one the dispatched brief's header line names."
  2. P6 — the opening's "The board panel's payload carries `agents`" becomes "The board panel's
     `GET /api/board` payload carries `agents`" — the body that carries the column's data, named
     — and the opening paragraph closes with the shape it carries: "`agents` is the held cards in
     hue order, one per agent (`kanban/server.py`'s `_agents` and its `_card`), not the
     agent-state's `agents`; `/api/state`'s answer carries no board — its shape is `{"state":
     ...}`." (`kanban/server.py:312` builds `_agents` in hue order, one per agent, each a
     `_card`'s fields at `:346-355`, served as the board payload's `agents` at `:276`;
     `dashboard/server.py:28` is `/api/state`'s `{"state": "live"}`.)
  3. P7 — the memory clause (:86-88) — "and the model it last reported for that agent where the
     map no longer holds one" becomes "and the model the bridge's own last report for that agent
     carried where the map no longer holds one" — the memory's model is a report's answer. The
     pick: the ARCH leaf's shape statement carries the fallback, and SPEC's "that report's answer
     and nothing else's" is read at dispatch-run level — the owner may revisit SPEC separately.
     This edit does not claim the concern is addressed, only that the shape text now states the
     fallback.
  4. P8 — the claude one-home sentence (:60-63) corrected to the opencode site's statement
     (:107-110): "The address file's name (`ADDRESS_FILE`), the loopback form (`loopback(url)`)
     and the path the bridges post to (`SNAPSHOT_PATH`) have one home in Python —
     `devpro/profiler/address.py`, which the dashboard's server and the claude bridge both import
     and which loads neither the server nor the board; the opencode bridge states the same three
     beside its own, each naming the other."
  5. P9 — the probe clause (:111-116): everything from "; the two languages' agreement is
     verified at the wiring package's landing" to the paragraph's end becomes "; no tracked test
     asserts the two sides' agreement; it holds by review."
  6. P10 — the report block (:76-99) splits into three paragraphs at "The model:" and at
     "`source` is the idling session" — the clause quoted, not the later `source.pid` one.
- **Lifetime**: shipped — contract leaves.
- **Rating**: mechanical — every edit above is enumerated, the two picks the review left open
  (P6's payload, P7's shape) made here.
- **Precondition**: R17 `landed` — this package's quotes assume the sentences R17 rewords, so
  each pre-image is found by the `git grep` of its quote, not by the line numbers beside them.
- **Done**: `just check-links` (~0.3 s — both leaves), run once, at the package's end. Placement:
  every quoted pre-image `git grep`'d in its leaf, one match each, with each grep's answer as of
  this revision (R17's landing moves them; the greps are re-run and must each answer one line) —
  P5's "the line the dispatch gate holds valid" answers the SPEC leaf's :41; P6's "The board
  panel" the ARCH leaf's :3; P7's "the model it last reported for that agent" the ARCH leaf's
  :87; P8's "its URL form" the ARCH leaf's :60; P9's "agreement is verified at the wiring
  package" the ARCH leaf's :111; P10's anchors "The model:" the ARCH leaf's :84 and "is the
  idling session" its :94, where the clause "`source` is the idling session" opens. The diff of
  the two leaves against the quoted pairs places each edit.
