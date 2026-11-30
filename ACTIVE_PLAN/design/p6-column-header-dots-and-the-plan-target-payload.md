# P6 Column header dots and the plan_target payload

Lifetime: shipped. Applies
[columns-and-cards](../../ACTIVE_DESIGN/spec-delta/columns-and-cards.md) (2 pairs), the SPEC delta's
[the-agents-column](../../ACTIVE_DESIGN/spec-delta/the-agents-column.md) entry's join pair, and the
ARCHITECTURE delta's [the-agents-column](../../ACTIVE_DESIGN/architecture-delta/the-agents-column.md)
entry's payload pair. With this package's run, `just dev-check-design-deltas-applied` reports
nothing.

Scope: `devpro/profiler/read.py` (each agents entry carries the dispatch's `plan_target`),
`devpro/kanban/server.py` (the board panel's header-dot payload), `devpro/kanban/assets/board.js`
(the Design and Drafted column headers' dots; a card's dot never names a whole-document dispatch),
`devpro/kanban/assets/board.css` (the applied pair's text states the dots' right-justified
placement in the header cell, which `board.js` alone cannot exhibit),
tests `tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`.

Facts it acts on:

- `devpro/kanban/server.py:218`: `"agents": [_card(dispatch) for dispatch in self._agents]` — the
  payload the entries' targets extend with the dispatch's target.
- `git grep -n plan_target` returns hits only after P3 lands them (nothing today, ran); P6 threads
  the field from the stores' records through read.py's derivation to the panel payload.
- A dispatch whose brief's line names `design` or `plan` joins no row: its dot sits in the column
  header while it runs; a card's dot names a dispatch working under that one package only.

Tests: the header-dot and card-dot cases fail on a card carrying a whole-document dispatch's dot, or
on a header missing the dot of a running `plan`-targeted dispatch.

Done-line: `just test kanban` passes (exit 0); `just test profiler` passes (exit 0); `just test
docs` reports `broken: 0` and no orphan; `just dev-check-design-deltas-applied` reports
`pairs: 24, landed: 23, pending: 1, drifted: 0, conflicting: 0, problems: 0` — every pair landed but
the Code delta pair P9 applies.

