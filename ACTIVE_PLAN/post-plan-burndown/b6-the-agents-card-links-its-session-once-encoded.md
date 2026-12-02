# B6 The agents card links its session once, encoded

Lifetime: shipped. Rating: expert. Seat: `devpro:web-app-expert`. Covers R18.

Scope:

- `devpro/kanban/server.py`'s `_card` (:343-351) drops `page`, which duplicates `session` unencoded.
- `devpro/kanban/assets/board.js:372` links `/page/${encodeURIComponent(dispatch.session)}`.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`, *The column*, names the card's
  keys.

Facts: `git grep -n 'dispatch.page' -- devpro/kanban/assets` answers `board.js:372` alone.
`git grep -n '"page"' -- devpro/kanban` answers `server.py:351`.

Tests pinning changed behavior: `tests/dashboard/test_board_snapshot.py`'s card-field assertions,
which no longer find `page`.

Tests added, each failing before the change:

- In `tests/dashboard/test_board_panel.py`, a case reading `board.js`'s source, as that file's
  `HEADER_TARGET` case does (:558-562), since the script runs in no page under pytest. It asserts
  that the card link is built as `` `/page/${encodeURIComponent(dispatch.session)}` ``. Defect: a
  session id holding `/` or a space links a page that does not exist.
- In `tests/dashboard/test_board_snapshot.py`, a card carries no `page` key. Defect: the card
  carries the session id twice, and the copy goes unencoded.

Done-line: `just test kanban` (about 8s); `just lint` (unmeasured); `just check-links` (under 1s).

