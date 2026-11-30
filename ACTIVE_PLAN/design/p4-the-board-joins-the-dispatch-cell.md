# P4 The board joins the Dispatch cell

Lifetime: shipped. Applies
[plan-status-form](../../ACTIVE_DESIGN/spec-delta/plan-status-form.md) (all 6 pairs), the
[kanban/index](../../ACTIVE_DESIGN/spec-delta/kanban-index.md) entry (2 pairs), [the plan columns are
read-only](ACTIVE_DESIGN/spec-delta/the-plan-columns-are-read-only.md) (1 pair), and the
ARCHITECTURE delta's [the-agents-column](../../ACTIVE_DESIGN/architecture-delta/the-agents-column.md) entry's
mode pair (the status table read from the status document where one exists).

Scope: `devpro/kanban/server.py`, `devpro/kanban/board.py`, `devpro/profiler/read.py`
(`dispatch_notes` and its call site), tests `tests/dicing/test_board.py`,
`tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`, and one justfile edit,
named as such: the `TEST_SURFACE_MAP` row `tests/dashboard/test_server.py kanban`, inserted between
the `tests/dashboard/test_board_panel.py kanban` row and the `tests/ devpro` row
(justfile:335-336). Without it the file falls to the `tests/ devpro` row and `just test kanban`
never runs the test this package's change pins. `devtools/tests/test_changed_map.py` refuses
out-of-order rows, which fixes the row's placement.

Facts it acts on:

- The join's source today, `devpro/kanban/server.py:206`:
  `replace(pkg, dispatch_colors=dispatch_notes([pkg.note], self._agents) if pkg.state in columns else [])`
  — the State cell's note is what the board reads dispatch notes from; the entry moves the source to
  the row's `Dispatch` cell.
- `devpro/profiler/read.py:303`: `def dispatch_notes(notes: list[str], running: list[Dispatch]) ->
  list[str]` — the helper keeps its shape; its caller passes the Dispatch cell's identifiers.
- The board's mode, `devpro/kanban/board.py:206`, reads the status table through `planform`, so the
  status-document rule P1 landed reaches it without a second implementation.
- Tests pinning the changed behavior: `tests/dashboard/test_server.py:430` (`test_a_running_dispatch_colors_its_packages_dots`)
  and its `dispatch_colors` assertions through line 462 — updating them in scope.

Tests: the moved join's cases fail on a board still reading the State cell's note.

Done-line: `just test kanban` passes (exit 0) — with the new map row it runs
`tests/dashboard/test_server.py`; `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly P5's and P6's pairs.

