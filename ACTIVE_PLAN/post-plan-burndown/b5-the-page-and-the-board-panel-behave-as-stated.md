# B5 The page and the board panel behave as stated

Lifetime: shipped. Rating: expert. Seat: `devpro:python-coder`. Covers R17, R20, R21.

Scope:

- **R17, a known end from tool calls only.** `devpro/profiler/pages/session.py`'s `lasts` (:154)
  takes the last record with any `agent_id`, so a child with no calls ends at its own
  `SubagentStart`. It takes the last record carrying a `tool`, as `read._last_calls` (:106-113)
  does.
- **R20, the version moves only on a change.** `devpro/kanban/server.py`'s `KanbanServer.snapshot`
  (:231-245) calls `_held_changed` (:292) on every accepted snapshot. It calls it only where the
  held agents differ from the replaced report's.
- **R21, keyword-only parameters.** `session.py`'s `with_stop` (:108) takes `stop`, `handback`
  and `last` keyword-only, with no default. Its one caller (:173) names them.

Facts: `git grep -n 'with_stop('` answers `session.py:108, 173`.
`git grep -n '_held_changed'` answers `server.py:243, 290, 292`.

Tests pinning changed behavior: `tests/profiler/test_tree.py`'s known-end cases, and
`tests/dashboard/test_board_snapshot.py`. Tests added, each failing before:

- in `test_tree.py`, a claude child with a `SubagentStart` and no calls: its row's end is its launch
  record's. Defect: its row ends at its own start (R17);
- in `test_board_snapshot.py`, an unchanged snapshot reposted leaves the payload's `version`
  unchanged. Defect: every turn end wakes every open page (R20).

Done-line: `just test profiler` (about 9s); `just test kanban` (about 8s); `just lint` (unmeasured).

