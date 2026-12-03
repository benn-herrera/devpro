# Active plan review — R14, the post-plan review of the opencode-bridge plan

Synthesis of R14's four seats over the changes `686dad52` (R10), `78523a72` (R11) and
`d543fca8` (R13) landed. One ID and one entry per defect, naming every seat that reported it;
R15's burndown items cite these IDs, grouped by root cause.

## Clean bills

The Python seat found nothing: the rename is exact (the surviving `snapshot` count equals the
kept `SNAPSHOT_PATH` count per file), the 409 path renamed together and live-tested (200 held,
409 renamed, old path 404, the real claude bridge landing in the panel), `mypy` holds every
renamed symbol. The architect seat verified the bridge section, panel reads, one-home rule and
copy rule against source line for line, and confirmed both R10-flagged readings landed
correctly — no change owed. The TypeScript seat verified the wiring against the Code delta on
all six asks and every bridge behavior against the section's claims by probe.

## Findings

### The pairing model

- **P1** — *typescript-coder.* The leaves promise a pairing for "each dispatch"
  (`the-agents-column.md:74-78, 88-90`), but `profiler.ts:782, 834-842` hands one only where
  `childSessionOf` read the child, and a **nested** dispatch never prunes its held pairing — the
  child idles under its own id, the pairing sits under the parent's, and `held` grows unbounded
  within a session (`bridge.ts:128, 148-152`). Fix: prune by child id across all held maps, or
  state the narrower truth in the leaf.
- **P2** — *typescript-coder.* `taken_at` is stamped when the unawaited report enters `state()`
  (`bridge.ts:162`), ticking unboundedly later than "the moment the hook read the account"
  (`the-agents-column.md:83-84`). Fix: stamp synchronously at the top of `report`, or reword the
  leaf to "when the report is made".
- **P13** — *typescript-coder.* `profiler.ts:840-842` writes `void bridge.pairing(...)` where
  `pairing` already returns void, and its only throw-guard is the capture's `silently` —
  `profiler.ts:867-869`'s "both steps catch their own" is true of `report` and `reconcileIdle`,
  not `pairing`. Fix: drop the `void`, state where the guard lives.

### The prefix-drop claim and its citations

- **P3** — *typescript-coder, prompt-engineer.* `the-agents-column.md:79-81` — "as
  `rendered_name` drops it at the render" is false of its referent: `read.py:229` drops the
  prefix only for `tool == "Agent"`, and the namespace is `devpro-` *or* `devpro:`
  (`read.py:217-218`); the bridge's own equivalence is asserted by comment only
  (`bridge.ts:25-26, 136`), with no probe row holding it. Fix: state "the plugin's namespace
  dropped" as `read.py:46` and the SPEC/serving leaves put it; add the prefix row to the
  agreement probe or stop claiming the equivalence.
- **P4** — *prompt-engineer.* `rendered_name` (leaf :80) and "the capture's map" (:84-85) have
  no home a document reader can reach, unlike every other code citation in the paragraph. Fix:
  name `devpro/profiler/read.py` and `profiler.ts`'s `models`.

### The SPEC contract and the empty-idle case

- **P11** — *architect.* `SPEC/dicing-and-checks/kanban/the-agents-column.md:21-22` — "an idle
  that names no background work reports nothing and the column shows the last report that did"
  is falsified by the empty-`background`-array idle the same documents contemplate: that idle
  **reports** (`bridge.ts:126` returns only on a missing array; an empty array builds an agent
  state with `agents: []` and posts) and the column **clears** (`server.py:243-246`). The
  ARCHITECTURE leaf draws the distinction (`the-agents-column.md:90-92`); SPEC's sentence, read
  plainly, makes a column-keeps-last-report implementation conforming. SPEC change: "an idle
  that carries no background listing reports nothing…" — or name the empty case explicitly at
  SPEC level.

### The leaves' consistency and clarity

- **P5** — *prompt-engineer.* SPEC leaf :40-41 — "the line the dispatch gate holds valid"
  presumes a gate check the opencode gate runs only where a plan file stands (`profiler.ts:821`);
  `the-dispatch-gate.md` states no such scope. Fix: drop the gate attribution or add the scope.
- **P6** — *prompt-engineer.* ARCH leaf :3 — "the board panel's payload" names neither body that
  carries `agents` (`GET /api/board`, `GET /api/state`), two referents across the leaves. Fix:
  the architect picks the payload; one line follows.
- **P7** — *prompt-engineer.* ARCH leaf :84-90 — the last-reported-model memory is stated only
  in the opencode section while the SPEC leaf says the column shows "that report's answer and
  nothing else's". Fix: the shape or the SPEC sentence moves.
- **P8** — *prompt-engineer.* The address one-home rule is stated twice in the ARCH leaf
  (:60-63, :107-110) with drift ("the bridge"/"the bridges", "in Python"/the path). Fix: keep
  the opencode site, correct the claude one.
- **P9** — *prompt-engineer.* The agreement-probe clause (:110-116) carries execution history —
  which landing verified it, what it read. Fix: "no tracked test asserts the two sides'
  agreement; it holds by review."
- **P10** — *prompt-engineer.* The opencode section's first paragraph (:76-99) carries three
  concerns in one 24-line block. Fix: split at "The model:" and "`source` is".
- **P12** — *architect.* `the-agents-column.md:96-97` — "`project` is the project root the
  capture resolved" is not what the bridge reports: the capture holds
  `ctx.location.project.directory` verbatim (`profiler.ts:796`), the bridge reports its
  **realpath** (`bridge.ts:62-68, 99`). The panel compares by realpath either way, so nothing
  breaks — but the leaf implies the value is the capture's. Fix: "the root the bridge resolves
  from `ctx.location.project.directory`, as the panel resolves its own".

### The wiring's comment

- **P14** — *typescript-coder.* Where P1 lands, the leaf text changes with the code; if the
  narrower truth is stated, the `each dispatch` sentences change with it. (Merged into P1's
  decision — listed separately so the burndown cites both seats' IDs: *typescript-coder*.)

### Recorded, no defect

- **A-N2** — *architect.* A follow-up naming a different valid header line moves the child's
  target under opencode (`bridge.ts:106-118`), where the SPEC's "a follow-up … leaving it as
  launched" states it cannot. The same slack predates this plan under claude; the leaves state
  the mechanic faithfully; the gate would have to change to pin it — a design question if the
  owner wants one, not a burndown item.
- The design's stale "as it stands" blocks (`ACTIVE_DESIGN.md` quoting `**The snapshot.**` and
  `/api/snapshot`) — *prompt-engineer* — self-resolve when this plan lands: the landing commit
  deletes the active design with its tree.
- Host-behavior sentences the seats could not check from this repository (`agent:
  Schema.String`, the idle admission, the dead child's account) — accepted as designed; a
  one-off host probe would settle all three if a later plan touches the capture.

## Probes R14 kept (scratch, deleted when the plan lands)

`R14-typescript-review.md`, `R14-python-review.md` (+ logs), `R14-architect-review.md`,
`R14-prompt-engineer-review.md`, `R14-agreement.log`, the re-run R10 probes.
