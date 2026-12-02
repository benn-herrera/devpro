# P1 The snapshot path: the bridge reports, the board holds and shows

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [the agents column (SPEC)](../ACTIVE_DESIGN/spec-delta/the-agents-column.md);
- [live following](../ACTIVE_DESIGN/spec-delta/live-following.md);
- [the board stores nothing](../ACTIVE_DESIGN/spec-delta/the-board-stores-nothing.md);
- [kanban](../ACTIVE_DESIGN/spec-delta/kanban.md);
- [columns and cards](../ACTIVE_DESIGN/spec-delta/columns-and-cards.md);
- [serving](../ACTIVE_DESIGN/architecture-delta/serving.md), both pairs;
- *The snapshot*, *The panel's hold*, *The column* and *The claude bridge* of the
  [ARCHITECTURE agents-column entry](../ACTIVE_DESIGN/architecture-delta/the-agents-column.md);
- the `devpro/kanban/` lines of the
  [agents-column code entry](../ACTIVE_DESIGN/code-delta/the-agents-column.md).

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

