# Plan: the agents column shows the harness's own running set

Design: [ACTIVE_DESIGN/entry-point.md](ACTIVE_DESIGN/entry-point.md), diced; each package cites the
entries it implements by link to their leaves and applies each `**As it stands:**`/`**Becomes:**`
pair verbatim, its relative links rebased from the design leaf's directory to the target leaf's.
The design carries 34 pairs, four of them in the two rendering entries added for P3 and P3b;
`just dev-check-design-deltas-applied` read `pairs: 34, landed: 0, pending: 34` once those entries
stood.

**Run order.** Linear: P1, P2, P3, P3b, P4, P5, P6, then PR1, then the burndown. **No two packages run
concurrently**: P1–P5 edit the shipped `devpro` package or the tests one build runs. P6 runs after
P5 because its replacement text describes the code as P4 and P5 leave it. Each package closes in
one commit carrying its work.

- **P1 before P4: retiring the record-derived column.** P4's Precondition names the P1 run that
  shows the replacement doing the job.
- **opencode needs no such proof.** Its column is dropped outright, by the user's decision: P4 and
  P5 remove it, and no package stands up a replacement.
- **P2, P3 and P3b: the gate goes live only with its instructions.** P2 lands the claude dispatch
  gate. P3 adds the per-harness text slot the skill's dispatch form needs, and P3b writes the text
  that tells a dispatcher the form the gate enforces. P3 runs after P2 because P1, P2 and P3 all
  edit `devpro/harnesses/claude.py`. The gate takes effect in this repository at the first
  `just agents` run after P2 lands; until P3b lands, no session runs `just agents`.
- **The gate in force (read this before every dispatch from P4 on).** From the first `just agents`
  run after P3b lands, every `Agent` call in a claude session holding the installed hooks — at
  every depth, a subagent's own dispatches included — must meet three conditions or be refused:
  1. its brief opens with `devpro-dispatch: <target>`;
  2. it sets `run_in_background: true`;
  3. its `description` opens with `[<target>] `.

  `<target>` is the package's ID, `design`, `plan` or `no-doc-or-ticket`. This holds for P4, P5,
  P6, PR1's reviewer dispatches, PB1 and every burndown item: for example, P4's dispatch carries
  `devpro-dispatch: P4` and a description opening `[P4] `. A claude follow-up message carries no
  header line, and it keeps the target its dispatch launched with.

**Gates.** The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)): `just test`,
then `just lint`, then `just sweep-python`. The landing rule there governs the final gate run.

**Every package below:**

- **Verification is proportionate.** Reading the edited file is the default. A test runs only
  where an edit's correctness is genuinely in doubt, and it is the smallest test that could fail.
  The done-line runs once, at the package's end.
- **A package that applies pairs** ends with `just dev-check-design-deltas-applied`
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)),
  reading the landed count the package states. It then searches the doc set for the replaced
  wording
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)).
  Each stale hit is reported, not edited.
- **A failing test** on behavior the package does not state it changes is an interrupt, never
  edited to pass
  ([A failing test is an interrupt](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-failing-test-is-an-interrupt.md#a-failing-test-is-an-interrupt)).
- **A test the package adds** names the defect it fails on, by the coder definitions'
  test-precondition clause.
- **No agent edits the status table.** Scratch goes under `.devpro-temp/` only.
- **Line numbers are at `95aaf93c`.** An earlier package may have moved them; the cited name is the
  locator.
- **Coder dispatches** go to `devpro:python-coder` for P1, P2, P3 and P4, and to
  `devpro:typescript-coder` for P5, which edits TypeScript only.

**Measured costs** (read from the run logs under `.devpro-temp/` from the last plan's runs, not
re-run for this draft):

| Run | Cost |
| --- | --- |
| `just test kanban` | about 8s (`P3-test-kanban.log`: 7.95s) |
| `just test profiler` | about 9s (`P3-test-profiler.log`: 9.28s) |
| `just test bun` | under 1s (`pr1-bun-test.log`: 249ms) |
| `just test`, pytest part | about 60s (`P2-test.log`: 60.03s); the docs and wheel surfaces add an unmeasured amount |
| `just check-links`, `just dev-check-design-deltas-applied`, `just dev-check-plan` | under 1s each |
| `just lint`, `just render`, `just render-diff`, `just regenerate-profiler-fixtures` | unmeasured; the executor reports each figure beside its run |

## P1 The snapshot path: the bridge reports, the board holds and shows

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [the agents column (SPEC)](ACTIVE_DESIGN/spec-delta/the-agents-column.md);
- [live following](ACTIVE_DESIGN/spec-delta/live-following.md);
- [the board stores nothing](ACTIVE_DESIGN/spec-delta/the-board-stores-nothing.md);
- [kanban](ACTIVE_DESIGN/spec-delta/kanban.md);
- [columns and cards](ACTIVE_DESIGN/spec-delta/columns-and-cards.md);
- [serving](ACTIVE_DESIGN/architecture-delta/serving.md), both pairs;
- *The snapshot*, *The panel's hold*, *The column* and *The claude bridge* of the
  [ARCHITECTURE agents-column entry](ACTIVE_DESIGN/architecture-delta/the-agents-column.md);
- the `devpro/kanban/` lines of the
  [agents-column code entry](ACTIVE_DESIGN/code-delta/the-agents-column.md).

It applies 7 pairs: deltas-applied reads `landed: 7`.

The ARCHITECTURE agents-column pair waits for P4. Its becomes passage states that the pages mark
nothing running, and that is true only once P4 lands. Until then the leaf describes the record
derivation the board no longer reads: this breakage is P1's, and P4 resolves it. The SPEC
agents-column passage names the dispatch gate, which P2 lands.

Scope:

- **`devpro/kanban/server.py`**
  - `POST /api/snapshot` joins `_Handler._ACTIONS`.
  - The hold: shape check (`400`), project check (`409`), replace-by-session with the `taken_at`
    ordering, and the pid sweep on each `_poll` pass.
  - The hue assignment, and `_payload`'s `agents` and `dispatch_colors` built from the hold.
  - Deleted: `_store_digest`, `_snapshot`'s directory branch, `_read_stores`, and the imports of
    `running_dispatches` and `dispatch_notes`.
  - `_card` and `_dots` are rewritten over the hold.
  - The file-digest helper `_snapshot` is renamed, so that "snapshot" names one thing in the
    module.
  - The card keeps the keys `devpro/kanban/assets/board.js` reads, so `board.js` is unchanged:
    `id`, `name`, `model`, `session`, `page` (the reporting session's id), `hue` and `plan_target`
    (the snapshot agent's `target`). Evidence: `board.js:327, 333, 355, 372-378`.
- **`devpro/kanban/board.py`**: the store directories leave `watched_files` (:195-208). The
  `DispatchNote` import (:55) and `PackageCard.dispatch_colors`' cell-join comment (:114-116) go.
  The `dispatch_colors` key stays.
- **`devpro/dashboard/server.py`**: the takeover in `serve` and `DashboardServer` (`--port` 0
  takes the file's port where free), the `.dashboard.url` write once listening, and its removal on
  exit where it still names this server. `loopback` (:102) moves to the one home below and is
  imported back.
- **The address file's home**: a module both `devpro/dashboard/server.py` and the bridge import.
  It holds the file's path under the project root and the URL-form predicate, and loads neither
  the server nor the board.
- **`devpro/profiler/report.py`** (new): the claude bridge, as the ARCHITECTURE agents-column
  entry's *The claude bridge* states it, with `source.pid` taken from `--pid` alone.
- **`devpro/profiler/cli.py`**: the `report` subcommand, under the never-block contract `capture`
  has (:70-79). `devpro/profiler/hooks.py`'s `USAGE` (:51-54) names it.
- **`devpro/harnesses/claude.py`**: `_registration_hooks` (:113-137) gains the two `report claude
  --pid "$PPID"` entries on `Stop` and `SubagentStop`, `async: true` and `timeout: 5`.
  `devpro/profiler/hooks.py`'s `merge_hooks`/`hook_entry` (:72-127) write the same two for `init`.
- **Tests**:
  - `tests/dashboard/test_board_snapshot.py` (new);
  - in `tests/dashboard/test_board_panel.py`, the cases the code entry lists for P1's half:
    `test_a_change_to_the_stores_is_followed`,
    `test_the_board_reads_the_discovery_close_and_writes_none`,
    `test_an_opencode_card_names_the_model_the_childs_records_carry`,
    `test_a_claude_card_names_no_model_where_no_record_does`,
    `test_a_store_naming_itself_fills_no_card_of_the_agents_column` and
    `test_an_unreadable_store_keeps_the_last_good_board_and_is_named` are deleted;
  - in the same file, `test_a_running_dispatch_keeps_its_color_as_another_opens`,
    `test_closing_a_dispatch_leaves_the_later_hues_unchanged` and
    `test_more_running_dispatches_than_hues_share_a_color_rather_than_shift` are re-pinned over
    posted snapshots;
  - in `tests/dashboard/test_board_payload.py`, every case from
    `test_a_running_dispatch_colors_its_packages_dots` through
    `test_a_whole_document_dispatch_colors_no_card_s_dot` is deleted, and the dots' outcomes are
    re-pinned over snapshots in the new file;
  - `tests/dashboard/test_board_records.py` is deleted whole;
  - `tests/install/test_staging.py` (:109-118) and `tests/install/conftest.py` (:225) pin the
    registration shape, so they move with it;
  - `tests/profiler/test_init.py` (:46, :122) pins the `init` entries;
  - `tests/dashboard/test_server.py` (:19, :204-215) imports `loopback`.
- **The leaves the pairs name.**

Facts:

- The payload facts the bridge reads come from the probe of claude 2.1.330, quoted.
  - `SubagentStop` at `.devpro-temp/probe/out/1796183369.842528-SubagentStop.json` lists the
    stopping agent itself, `{"id": "a061a9c9216a0fecb", "type": "subagent", "status": "running",
    "description": "Nested background dispatch probe", "agent_type": "general-purpose"}`, beside
    the nested `a46d122e02af7887b`.
  - Entries carry no model and no parent.
  - `background_tasks` also lists `"type": "shell"` entries
    (`.devpro-temp/probe/out/1796183372.976333-SubagentStop.json`).
  - The probe directory is scratch. The test fixtures this package writes restate the shapes they
    need, and cite no scratch path.
- The hook's parent is the claude process: `probe.ppid_ps` reads ` <pid> <ppid> claude` in every
  real hook payload under `.devpro-temp/probe/out/`. The command passes `"$PPID"` down, so the
  bridge never reads its own parent.
- Reference searches, run at `95aaf93c`:
  - `git grep -l 'running_dispatches'`: `devpro/kanban/server.py`, `devpro/profiler/read.py`,
    `tests/dashboard/test_board_panel.py`, `tests/profiler/test_record_fixtures.py`,
    `tests/profiler/test_stores.py`. P1 removes only the server's use; P4 removes the rest.
  - `git grep -l 'dispatch_colors'`: `devpro/kanban/assets/board.js`, `devpro/kanban/board.py`,
    `devpro/kanban/server.py`, `tests/dashboard/test_board_payload.py`.
  - `git grep -n 'loopback'`: `devpro/dashboard/server.py:102` (the definition),
    `tests/dashboard/test_server.py:19, 215`.
  - `git grep -n '_registration_hooks'`: `devpro/harnesses/claude.py` alone (:113, 142, 148).

Tests pinning changed behavior: the six panel cases above, the payload cases, the records file,
`test_staging.py`, `test_init.py` and `test_server.py`'s `loopback` import, each updated as listed.
Tests added, each in `tests/dashboard/test_board_snapshot.py`, each failing before the change:

- **A claude payload reaches the column.** A claude `SubagentStop` payload in the probe's shape,
  run through `profiler report claude --pid <a live pid>` against a served `DashboardServer`,
  yields a card with the entry's id, its `agent_type` without the namespace, and the bracketed
  target, and the target package's `dispatch_colors`. Defect: no harness report reaches the
  agents column.
- **A stale report does not restore an old set.** A snapshot whose `taken_at` is older than the
  one held is dropped. Defect: async hook reports arriving out of order restore a stale running
  set.
- **A dead session drops out.** A snapshot whose `source.pid` names no live process is gone after
  one poll pass. Defect: a dead session's dispatches stand forever.
- **A foreign project is refused.** A snapshot whose `project` resolves elsewhere is answered `409`
  and changes nothing held. Defect: another project's sessions fill this board.
- **The takeover.** A second dashboard posts `/api/stop` to the address `.dashboard.url` names,
  binds that port where free, and rewrites the file; the file is removed on exit. Defect: two
  dashboards each take reports half the time, or a stale address receives them.

Tests added in `tests/profiler/test_report.py` (new), each failing before the bridge exists, on the
bridge's snapshot as posted:

- **The stopping agent is left out.** A `SubagentStop` payload whose `background_tasks` lists the
  stopping agent's own `agent_id` reports it absent. Defect: an agent that stopped stands in its
  own session's report.
- **Background shells are left out.** A `background_tasks` entry whose `type` is `shell` reports
  no agent. Defect: a background shell shows as a dispatch.
- **A bad `--pid` reports nothing.** A `--pid` that is not a pid posts nothing, names the reason
  on stderr, and exits 0. Defect: a snapshot carrying no live process to sweep it by stands until
  the dashboard restarts.

Done-line:

- `just test kanban` (about 8s) and `just test profiler` (about 9s);
- `just test devpro` (unmeasured; it carries `tests/install/`);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 7`, under 1s);
- `just check-links` (under 1s).

P1's report quotes the pass of `test_board_snapshot.py`'s claude-payload case and names its log,
`.devpro-temp/P1-test-kanban.log`.

## P2 The claude dispatch gate, and the note written at the launch

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [Plan Status Form](ACTIVE_DESIGN/spec-delta/plan-status-form.md), its four pairs;
- [shipped files](ACTIVE_DESIGN/spec-delta/shipped-files.md), its first pair, the hook entries;
- [the dispatch note write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md), five
  pairs;
- [wiring](ACTIVE_DESIGN/architecture-delta/wiring.md), two pairs;
- [what `init` writes](ACTIVE_DESIGN/architecture-delta/what-init-writes.md), one pair;
- [repo layout](ACTIVE_DESIGN/architecture-delta/repo-layout.md), its first pair, the subcommands;
- the [dispatch-note-write code entry](ACTIVE_DESIGN/code-delta/the-dispatch-note-write.md).

It applies 14 pairs: deltas-applied reads `landed: 21`.

Scope:

- **`devpro/profiler/gate.py`** (new): the gate, as the dispatch-note-write entry states it.
  - It reads the header line by `capture.py`'s `header_target` (:330), which matches
    `DISPATCH_HEADER` (:321), and the targets by
    `devpro.doccheck.planform`'s `active_document` (:848) and `read_plan` (:471). It writes no
    second parser of the status table.
  - Its refusal text mirrors `profiler.ts`'s `dispatchCheck` message (:764-778): "refused: …
    accepted form: …".
  - A failure of its own exits 2, naming the gate's failure.
- **`devpro/profiler/cli.py`**: the `gate` subcommand. It reads stdin under `PAYLOAD_LIMIT`, writes
  nothing to stdout, and returns 2 on a refusal or its own failure, 0 on a pass. It sits outside
  `capture`'s `except Exception: pass` (:75-78).
- **`devpro/harnesses/claude.py`**: the synchronous `PreToolUse` `Agent` entry (:128-133) runs
  `gate claude` with `timeout: 30`. The eight capture entries keep `timeout: 5`. The `PreToolUse`
  capture goes.
- **`devpro/profiler/hooks.py`**: `hook_entry` (:72-83) and `merge_hooks` (:112-127) write the
  same entries for `init`.
- **`devpro/profiler/values.py`**: `DISPATCH_START_EVENT` (:33) and its member in
  `CAPTURED_EVENTS` (:35) go.
- **`devpro/profiler/capture.py`**:
  - Deleted: `build_dispatch_start_record` (:440-453), `started_target` (:456-490),
    `subagent_metadata` (:161-165), the `PreToolUse` branch of `capture` (:618-619, :627-628),
    `_resumed_child` (:371-378), the `resumes` and `plan_target` record fields (:409, :411), and
    the `SubagentStart` record's `plan_target` (:526).
  - The note write (:634-639) runs only for an `Agent` `PostToolUse` whose
    `tool_response.status` is `LAUNCHED` (`values.py:34`). It reads `agentId` and the header line
    of `tool_input.prompt`.
- **Tests**:
  - in `tests/profiler/test_claude_dispatch_note.py`, these are deleted:
    `test_the_note_is_written_as_the_child_starts`,
    `test_a_resume_s_header_line_targets_its_record_and_writes_its_note` and
    `test_a_resumed_start_carries_no_target`;
  - in `tests/profiler/test_capture.py`, these are deleted:
    `test_a_send_message_records_the_child_it_resumes`,
    `test_an_agent_calls_pre_tool_use_records_its_target_and_opens_nothing`,
    `test_a_subagent_start_opens_the_child_with_its_calls_target`,
    `test_a_subagent_start_whose_lookup_misses_stands_without_a_target` and
    `test_a_pre_tool_use_record_writes_no_note_and_raises_nothing`;
  - `tests/profiler/test_init.py` and `tests/install/test_staging.py`, `tests/install/conftest.py`
    pin the entries, so they move with them;
  - `tests/profiler/test_gate.py` is new.
- **The leaves the pairs name.**

Facts:

- **The refusal reaches the dispatching model.** Exit 2 with stderr reaches the dispatching model
  as text, and no child starts: `.devpro-temp/probe/runs/S1.json`'s `result` quotes
  `PreToolUse:Agent hook error: [...]: PROBE-GATE-REFUSAL: ...`. S3 shows the model repairing the
  brief and redispatching.
- **The note's evidence is in the launch response.** An `Agent` `PostToolUse` launched in the
  background carries `"status": "async_launched"`, `"agentId"` and `"prompt"` in its
  `tool_response` (`.devpro-temp/probe/out/1796183350.619572-PostToolUse.json`).
- **Reference searches, run at `95aaf93c`:**
  - `git grep -l 'started_target'`, `'build_dispatch_start_record'`, `'subagent_metadata'`:
    `devpro/profiler/capture.py` alone.
  - `git grep -l 'DISPATCH_START_EVENT'`: `devpro/profiler/capture.py`,
    `devpro/profiler/hooks.py`, `devpro/profiler/values.py`.
  - `git grep -n 'CAPTURED_EVENTS'`: `capture.py:23, 614`, `hooks.py:31, 118`, `values.py:35`,
    `tests/profiler/test_init.py:10, 46, 122`.
  - `git grep -n '_PROFILER_COMMAND'`: `devpro/harnesses/claude.py:86, 131, 136`,
    `tests/install/conftest.py:225`, `tests/install/test_staging.py:37, 112, 118`.
  - `git grep -n '_resumed_child'`: `devpro/profiler/capture.py:371, 391` alone.

Tests pinning changed behavior: the deleted cases above, and the registration pins in
`test_init.py`, `test_staging.py` and `conftest.py`, updated. Tests added, each in
`tests/profiler/test_gate.py`, each failing before the gate exists:

- **Refusals**, each exiting 2 with its refusal on stderr. Defect: a malformed claude dispatch
  launches. One case each for:
  - no header line;
  - a target naming no row with a plan present;
  - a package target with no plan;
  - a package target where the status document cannot be read, refused as the design's passage
    states;
  - `run_in_background` absent or false;
  - a description with no bracket;
  - a bracket that differs from the header line, where the message names both.
- **The gate's own failure.** The gate's own read raises — `read_plan` patched to raise — and the
  call exits 2, its stderr naming the gate, not the brief. Defect: a failing gate lets the call
  through.
- **A pass.** A well-formed call exits 0 with empty stdout. Defect: a well-formed dispatch is
  refused.

One case in `tests/profiler/test_claude_dispatch_note.py`: an `Agent` `PostToolUse` that did not
launch in the background writes no note. Defect: a foreground call's return writes a second, late
note.

Done-line:

- `just test profiler` (about 9s);
- `just test devpro` (unmeasured);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 21`, under 1s);
- `just check-links` (under 1s).

## P3 A per-harness slot for the skill's dispatch form

Lifetime: shipped. Rating: mechanical.

Adds the code P3b's text fills: a new harness-specific paragraph, `dispatch_form_rule`, supplied
empty under every harness, so the rendered output does not change. Dispatched to
`devpro:python-coder`.

Implements [placeholders](ACTIVE_DESIGN/architecture-delta/placeholders.md): the count becomes "nine", `dispatch_form_rule` joins the member list with its role, and the list's
"and" moves to the new last member. Its text describes the member's role and no harness's supply,
so it is true while every value is empty. It applies 3 pairs: deltas-applied reads `landed: 24`.
The [harnesses and families](ACTIVE_DESIGN/architecture-delta/harnesses-and-families.md) entry
states what each harness supplies, so P3b applies it.

Scope, following the incumbent `cold_read_rule` member in every step:

- `devpro/vocabulary.py`: `OptionalHarnessText` (:91-104) gains
  `DISPATCH_FORM_RULE = "dispatch_form_rule"`.
- `devpro/harness.py`: the `Harness` dataclass gains `dispatch_form_rule: str = ""`, beside
  `cold_read_rule` (:207), with a comment in the field comments' form: the development skill's
  bullet on a claude dispatch's form and a follow-up's header line; "" for none.
  `Harness.text` (:300-302) and `__post_init__`'s check (:226-228) read every member, so neither
  changes.
- `devpro/clauses.py`: `DISPATCH_FORM_RULE = "@!hrn-dispatch-form-rule!@"`, beside
  `COLD_READ_RULE` (:40).
- `devpro/harnesses/claude.py`, `devpro/harnesses/opencode.py`, `devpro/harnesses/mage.py`: each
  gains a module constant `_DISPATCH_FORM_RULE = ""` and passes `dispatch_form_rule=_DISPATCH_FORM_RULE`
  in its `HARNESS`, as `claude.py:170` passes `agents_path=_AGENTS_PATH_RULE`. P3b fills the
  strings.
- `devpro/definitions/skills/development/skill.py`: `{clauses.DISPATCH_FORM_RULE}` on a line of its
  own directly after the *Plan status* dispatch-note bullet (:253-263). This is the place
  `{clauses.COLD_READ_RULE}` holds before its bullet list at `project_documents.py:106`. An empty
  value drops that line whole (`devpro/render.py:192`).
- `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`, the placeholders entry's three pairs.

Facts:

- `git grep -n 'OptionalHarnessText'`:
  - `devpro/vocabulary.py:91, 130, 145`;
  - `devpro/harness.py:32, 212, 217, 226, 300`;
  - `devpro/render.py:30, 182, 192`;
  - `tests/render/conftest.py:34, 245`;
  - `tests/render/test_families.py:24, 268, 280`;
  - `tests/render/test_placeholders.py:25, 79, 81`;
  - the leaves `rendering/harnesses-and-families.md:10`, `rendering/placeholders.md:21` and
    `subsystem-map.md:44`.

  Every code hit iterates the members or names one, so none needs an edit for a new member.
  `test_placeholders.py:79` parametrizes over every member, so it covers the new one's spelling.
  `subsystem-map.md:44` names one member and no count, so it stays true.
- `git grep -n '\.text(' -- devpro`, the read-boundary calls: `devpro/harness.py:222, 227` and
  `devpro/render.py:182`. These are `Harness.text`'s callers, and each reads every member.
- `git grep -n 'cold_read_rule\|COLD_READ_RULE' -- devpro`: `clauses.py:40`, `harness.py:207`,
  `harnesses/claude.py:171`, `harnesses/mage.py:48`, `harnesses/opencode.py:107`, `vocabulary.py:103`,
  and `definitions/skills/development/project_documents.py:106`. These are the incumbent's homes,
  one per step above.

Tests pinning it: `tests/render/test_placeholders.py`'s member parametrization, and the render
references. Tests added: none. The member adds no rendered behavior while every value is empty.

Done-line:

- `just render`, then `just render-diff`: the claude run. `just render p3-opencode --harness=opencode`,
  then `just render-diff reference-opencode p3-opencode`: the opencode run.
  `just render p3-mage --harness=mage`, then `just render-diff reference-mage p3-mage`: the mage
  run. The observation: in none of the three runs does the development skill's `SKILL.md` pair show
  a span from this package. `--harness=mage` is the slot form the reference retake already uses
  (`devtools/scripts/retake-reference.sh:14`, `reference-mage --harness=mage`), read by
  `devtools/scripts/_render-slot.sh:32-33`;
- `just test render` (unmeasured; the logs show 3-5s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 24`, under 1s);
- `just check-links` (under 1s).

## P3b The skill states the claude dispatch form

Lifetime: shipped. Rating: expert.

Implements the [Plan Status Form code entry](ACTIVE_DESIGN/code-delta/plan-status-form.md). The
requirement is the becomes passages of the
[Plan Status Form SPEC entry](ACTIVE_DESIGN/spec-delta/plan-status-form.md), which P2 has applied
to `PROJECT_DOCS/SPEC/plan-status-form.md`: the header-line bullet, the dispatch-note bullet and
the claude dispatch-gate bullet. Dispatched to `devpro:prompt-engineer` as the author of
model-facing text. It runs after P3, whose slot it fills. It edits only string literals: no
signature, field or import changes. It also applies
[harnesses and families](ACTIVE_DESIGN/architecture-delta/harnesses-and-families.md), one pair,
whose text states each harness's supply as this package writes it: deltas-applied reads
`landed: 25`.

Scope:

- `devpro/definitions/skills/development/skill.py`, the *Plan status* dispatch-note bullet
  (:253-263). The follow-up clause leaves the shared bullet: "and so does a follow-up message that
  resumes …", and "or follow-up message" in its closing sentence. The bullet then states the
  header line on a dispatched brief alone, under every harness.
- `devpro/harnesses/claude.py`'s `_DISPATCH_FORM_RULE` (P3's constant) states the claude form, as
  one bullet:
  - the header line on every dispatched brief, `no-doc-or-ticket` where none of the others applies;
  - `run_in_background: true`;
  - the description opening with `[<target>] `;
  - no header line on a follow-up, and the target standing for the dispatch's life.
- `devpro/harnesses/opencode.py`'s and `devpro/harnesses/mage.py`'s `_DISPATCH_FORM_RULE` each
  state the follow-up rule the shared bullet held: a follow-up message that resumes a dispatch to
  work under a package, the whole active design or the whole active plan opens with the header
  line, and any other follow-up message carries none.
- Each value is a whole bullet, `- ` first, as the line P3 placed sits directly after a bullet.
- A harness module cannot read `skill.py`'s `{ACTIVE_DESIGN_TERM}` and `{ACTIVE_PLAN_TERM}`, and
  composed text is never rescanned
  ([Composed text is never rescanned](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md#composed-text-is-never-rescanned)).
  So each value spells the terms out as the rendered skill shows them.

Facts:

- The bullet as it stands, quoted from `skill.py:256-260`: "and so does a follow-up message that
  resumes a dispatch to work under a package, the whole {ACTIVE_DESIGN_TERM} or the whole
  {ACTIVE_PLAN_TERM}: `devpro-dispatch: <target>` as the first line of the brief or follow-up
  message".
- `git grep -n 'devpro-dispatch' -- devpro/definitions` answers `skill.py:258` alone, so no other
  definition carries the form.

Tests pinning it: the render references `just render-diff` compares against
([`render-diff` slots and output](PROJECT_DOCS/CONVENTIONS/planning-and-execution/render-diff-slots-and-output.md#render-diff-slots-and-output)).
Tests added: none.

Done-line:

- `just render`, then `just render-diff`: the claude run;
- `just render p3b-opencode --harness=opencode`, then
  `just render-diff reference-opencode p3b-opencode`: the opencode run;
- `just render p3b-mage --harness=mage`, then `just render-diff reference-mage p3b-mage`: the mage
  run, in the slot form P3's done-line cites;
- the observation: each run's file list includes the development skill's `SKILL.md`, and `diff -u`
  on that pair shows the dispatch-note bullet's change and the new bullet beneath it. Each list
  also carries every change accepted since the last retake, so the report reads only the skill
  pair's spans;
- `just test render` (unmeasured; the logs show 3-5s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 25`, under 1s);
- `just check-links` (under 1s).

**After this package lands, the session runs `just agents`; the gate is then in force for every
later dispatch (Run order).**

## P4 The record-derived running state goes from the column and the pages

Lifetime: shipped. Rating: expert.

Precondition: P1's report quotes the pass of `tests/dashboard/test_board_snapshot.py`'s
claude-payload case from its done-line run, with its log `.devpro-temp/P1-test-kanban.log`. That
run is the snapshot path doing the column's job while the record derivation is still in the tree.
The session dispatching P4 checks the quote, or reads the log, before it dispatches.

Implements, from the design:

- [the ARCHITECTURE agents-column entry](ACTIVE_DESIGN/architecture-delta/the-agents-column.md),
  one pair;
- [the page template and its presentation](ACTIVE_DESIGN/architecture-delta/the-page-template-and-its-presentation.md),
  one pair;
- [shipped files](ACTIVE_DESIGN/spec-delta/shipped-files.md), its second pair, the pages;
- the rest of the [agents-column code entry](ACTIVE_DESIGN/code-delta/the-agents-column.md).

It applies 3 pairs: deltas-applied reads `landed: 28`.

Scope:

- **`devpro/profiler/read.py`**:
  - Deleted: `running_dispatches` (:167-194), `_running` (:197-202), `_ended` (:379-418),
    `_stop_closes` (:421-442), `_reopened` (:445-462), `CLOSES` (:233), `ENDED` (:52),
    `DISCOVERED` (:58), `RESUME` (:47), `_plan_targets` (:357-376), `plan_target` (:155-164),
    `DispatchNote` and `dispatch_notes` (:465-486).
  - Deleted: `joined_session`'s `running` mark and its running-set build (:106-123).
  - Deleted: the `Dispatch` fields only the column read (`name`, `model`, `session`, `page`,
    `plan_target`).
  - `_history`, `_opened`, `_dispatched` and `_children` are cut to what `dispatch_hues` reads;
    `dispatch_hues`' output is unchanged.
  - `joined_session`'s opencode join (:95-125) takes the child's last call record as its end where
    no episode stands.
  - Kept: `child_episodes`, `dispatch_hues`, `DISPATCH_HUES`, `self_naming`, `WHOLE_DOCUMENTS`.
- **`devpro/profiler/pages/session.py`**:
  - Deleted: `RUNNING` (:418), the `running` reads in `format_line` (:493, :499), the page data's
    `running` key (:643), and the docstrings naming the mark (:114-117, :134, :146-150).
  - `with_stop` (:108-128) takes the known end for a dispatch with no stop: the last record whose
    `agent_id` is the child's.
  - `started_call` and the `SubagentStart` row stay.
- **`devpro/profiler/view.html`**: every `c.running` branch (:71, :157, :353, :388, :433).
- **`devpro/profiler/capture.py`**:
  - Deleted: `background_agents` (:514-520).
  - Deleted: the `plan_target` import (:20).
  - `header_target` (:330-342) returns the matched target as it stands. `DISPATCH_HEADER`'s
    `(\S+)` (:321) already admits only a non-empty token with no whitespace, which is everything
    `read.plan_target` checked of a string, so the check lives in the pattern. `header_target` stays
    the one header read P2's note write and gate call.
- **Tests**:
  - in `tests/profiler/test_stamp.py`, `test_the_resume_event_name_is_one_text_both_sides_carry`
    (:33) and its module-level `RESUME` import (:14) are deleted;
  - in `tests/profiler/test_dispatch_note.py`,
    `test_the_whole_document_targets_are_one_text_profiler_ts_and_read_carry`'s docstring (:16-19)
    says `read.py`'s `WHOLE_DOCUMENTS` "decides which ones the board reads from the record". After
    this package, the board reads no record, and the list's readers are `capture.py`'s note write
    and the gate. The docstring's defect is restated to those readers; the assertion is unchanged;
  - in `tests/profiler/test_stores.py`, these are deleted: `test_a_claude_dispatch_ends_at_its_stop`,
    `test_two_claude_dispatches_close_in_opening_order`, `test_a_resumed_claude_dispatch_runs_again`,
    `test_a_dead_claude_run_closes_at_its_sessions_stop`,
    `test_a_claude_dispatch_opens_as_its_child_starts`,
    `test_a_start_whose_lookup_missed_leaves_the_launchs_target`,
    `test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle`,
    `test_a_child_acknowledged_twice_opens_one_dispatch`,
    `test_a_discovery_event_closes_a_dispatch_the_records_close_nothing`,
    `test_the_earliest_close_is_the_one_the_read_takes`,
    `test_an_opencode_dispatch_ends_at_the_captures_ended_record` and
    `test_a_resumed_child_reopens_its_dispatch`;
  - in `tests/profiler/test_tree.py`, these are deleted:
    `test_a_dispatch_whose_child_never_ended_is_running`,
    `test_a_claude_background_launch_still_running_renders_running`,
    `test_a_stopped_claude_background_launch_ends_its_running_state`,
    `test_an_opencode_dispatch_no_close_reaches_is_running`,
    `test_the_page_marks_a_claude_launch_by_the_running_set`,
    `test_a_started_child_with_no_agent_record_is_a_running_call_row`,
    `test_the_join_reads_the_childs_idles_where_a_discovery_close_stands` and
    `test_the_join_reads_the_childs_idles_where_an_ended_close_stands`;
  - in the same file, the `running` element goes from
    `test_a_dispatch_row_reads_the_childs_own_end_and_run`'s assertion;
  - in `tests/profiler/test_record_fixtures.py`,
    `test_the_close_set_tests_each_close_against_its_dispatch_s_resumes` is deleted, and the
    running-set assertions go from `test_the_reader_reads_the_fields_the_capture_writes`;
  - in `tests/profiler/test_capture.py`,
    `test_a_stop_records_the_subagents_its_background_tasks_name` is deleted;
  - the `running` key in `tests/profiler/conftest.py` (:60) goes;
  - the readers' notes on the close-set in `tests/fixtures/__init__.py` (:12) go.
- **The leaves the pairs name.**

Facts:

- Reference searches, run at `95aaf93c`:
  - `git grep -n -w -E 'running_dispatches|_running|_ended|joined_session|dispatch_notes|DispatchNote|background_agents|_reopened|RESUME'`
    lists the sites above. It also hits `devpro/__init__.py:68-69` (`_running`, the Python-version
    message), which is not about this concern and stays. `RESUME`'s hits include
    `tests/profiler/test_stamp.py:14`, a module-level import, so that case goes in this package
    for its collection not to fail.
  - `git grep -n -w 'plan_target' -- 'devpro/*.py'`, function uses only (the `"plan_target"`
    string key excluded): `devpro/profiler/capture.py:20, 342`, `devpro/profiler/read.py:152, 155,
    353, 485`, and a docstring at `devpro/kanban/server.py:272`, which P1 rewrites. After this
    package, the function has no caller.
  - `git grep -n 'joined_session'`: `devpro/dashboard/server.py:55, 188`,
    `devpro/profiler/pages/session.py:31, 761, 772, 775`. Its signature stays.
  - `git grep -n 'dispatch_hues'`: `devpro/dashboard/server.py`, `devpro/profiler/pages/session.py`,
    `devpro/profiler/read.py`, `tests/profiler/test_page_data.py`. These stay.
- Kept, as not about running state: `child_episodes` (the opencode page join), `dispatch_hues` (the
  page hues), `self_naming`, and `started_call` (the page row of a call that never returned), as
  the code entry states.

Tests pinning changed behavior: the cases listed above. Tests added, in
`tests/profiler/test_tree.py`, each failing before the change on the same defect: an unstopped
dispatch's row keeps the launch cost as its duration.

- **claude**: a background launch with no `SubagentStop` and a later call by the child; its row
  ends at that call.
- **opencode**: an acknowledgment whose child's store holds a call and no idle; its row ends at
  that call.

Done-line:

- `just test profiler` (about 9s) and `just test kanban` (about 8s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 28`, under 1s);
- `just check-links` (under 1s).

## P5 The opencode capture writes only what fired

Lifetime: shipped. Rating: mechanical.

Implements, from the design:

- [the opencode capture](ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md), five pairs;
- [repo layout](ACTIVE_DESIGN/architecture-delta/repo-layout.md), its second pair, the tests' line;
- the [opencode-capture code entry](ACTIVE_DESIGN/code-delta/the-opencode-capture.md).

It applies 6 pairs: deltas-applied reads `landed: 34`.

Scope:

- **`devpro/harnesses/resources/opencode/profiler.ts`**:
  - Deleted: `resumed` (:816-825), `RESUME` (:692), `recordFinished`'s resume branch (:944-962),
    the `plan_target` record field, and the dangling `isClose` comment (:1175-1177).
  - A follow-up is recorded as its call. Its note still runs through `recordFinished`'s record
    path.
  - Deleted, having no reader: `writeAddress` (:1016-1040), `serverAddress` (:1001-1010),
    `serverStateFile`, `basicAuth`, `ServerAddress`, `SERVER_FILE`, `SERVER_INFO_TIMEOUT_MS`
    (:982-997), and its `setup` call (:1063-1070).
- **Tests**:
  - in `tests/profiler/opencode-capture.test.ts`, these are deleted: "writes a follow-up to a
    dispatched child as the resume record" (:402), "writes no resume for a follow-up naming the
    dispatching session" (:414), and the `describe("the address file")` block (:675-722);
  - in `tests/profiler/capture-scenario.ts`, the `resume`, `ended` and `discovered` staging
    (:314-336) is deleted;
  - the fixtures under `tests/fixtures/profiler-records/`, the `close-set` set's `ended` and
    `discovered` lines included, are regenerated by `just regenerate-profiler-fixtures`.
- **The leaves the pairs name.**

Facts:

- Reference searches, run at `95aaf93c`:
  - `git grep -n 'writeAddress\|serverAddress\|SERVER_FILE'`: `profiler.ts` alone (:990-1070);
    the tests hit is the address-file block above.
  - `git grep -n 'resumed('`: `profiler.ts:821, 946`, plus `tests/dashboard/test_board_payload.py`'s
    `_resumed` helper, which P1 deleted.
  - `git grep -n 'RESUME'`: `profiler.ts`, `devpro/profiler/read.py` and
    `tests/profiler/test_stamp.py` (both deleted by P4), and the CONVENTIONS leaf P6 rewrites.
- `profiler.ts` holds no resolver (`git grep -n 'zombie\|RESOLVE' -- devpro/harnesses` answers
  nothing), and `the-opencode-capture.md` still describes it. This package's pairs remove
  that text.

Tests pinning changed behavior: the cases listed above; the regenerated fixtures. Tests added:
none; deletion leaves no new behavior to pin.

Done-line:

- `just regenerate-profiler-fixtures` (unmeasured), then `just test bun` (under 1s);
- `just test profiler` (about 9s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 34`, under 1s);
- `just check-links` (under 1s).

## P6 Two CONVENTIONS leaves lose their stale referents

Lifetime: persistent. Rating: expert.

Carries what the design cannot carry: the CONVENTIONS text P4's and P5's removals leave stale.
Dispatched to `devpro:prompt-engineer`.

Scope:

- **`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`**,
  its last paragraph (:22-28). It uses `const RESUME = "resume"`, `read.py`'s `RESUME` and
  `test_the_resume_event_name_is_one_text_both_sides_carry` as its example, and P4 and P5 delete
  all three. The paragraph stays, its subject reworded from "a record-name constant one side writes
  and the other matches" to a token constant both sides carry. Its example becomes
  `WHOLE_DOCUMENTS`: `devpro/profiler/read.py:136` and `profiler.ts:702`, held by
  `tests/profiler/test_dispatch_note.py`'s
  `test_the_whole_document_targets_are_one_text_profiler_ts_and_read_carry`. Its closing
  consequence names what a one-sided change breaks once P4 lands: the two harnesses' captures and
  gates part on which targets write no note, so one harness runs the verb for a target the other
  treats as a whole document.
- **`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`**,
  :15-16.
  - The clause "and the host serves `session.list`, whose held set the resolver's tick reads"
    goes: no code reads `session.list`.
  - "the `background` array the capture's reconciliation reads" stays true of the code:
    `profiler.ts`'s `reconcile` (:1148) reads `idle.background` to stamp its count. But "the
    reconciliation" is no longer the leaf's name for it once P5's pairs land, so the clause
    becomes "the `background` array the capture's idle record stamps".

Facts:

- Each passage, as quoted above.
- `git grep -n 'ctx.session.list\|session\.list(' -- devpro` at `95aaf93c` answers nothing.
- `git grep -n 'reconcil' -- devpro/harnesses/resources/opencode/profiler.ts`: :90, 1123,
  1129-1148 (`reconcileIdle`, `reconcile`), which P5 leaves in place.

Tests pinning it: none. Done-line: `just check-links` (under 1s).

## PR1 Post-plan review

Lifetime: persistent. Rating: expert.

The post-plan review of this plan's changes and their tests, under the `development` skill's
post-plan review reference (`devpro/definitions/skills/development/post_plan_review.py`). The
reviewers are the post-plan reviewers for the domains changed:

- `devpro:python-coder`: the board panel's hold, the bridge, the gate, the capture and read
  deletions, the dashboard takeover, and the tests;
- `devpro:typescript-coder`: `profiler.ts`'s deletions and its `.ts` tests;
- `devpro:architect`: the snapshot boundary, the module homes, and the project documents' claims
  about the code;
- `devpro:prompt-engineer`: the skill and harness text P3b wrote, the applied leaves and the CONVENTIONS
  leaves, which are model-facing text.

**Dispatchable once P6 has landed.** The review's `git diff` base is `95aaf93c`, the design's
commit before the plan's first landing. Under the gate in force, each reviewer's dispatch carries
`devpro-dispatch: PR1` and a description opening `[PR1] `. The review runs as the reference
states it, and lands in the commit that adds `ACTIVE_PLAN_REVIEW.md`.

Done-line: `just check-links` (under 1s); `just dev-check-plan` (under 1s).

## Post-plan burndown

### PB1 Post-plan burndown: draft the items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
