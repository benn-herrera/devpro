# B6 The agents card links its session once, encoded

Lifetime: shipped. Rating: expert. Seat: `devpro:web-app-expert`. Covers R18.

Scope:

- `devpro/kanban/server.py`'s `_card` (:343-351) drops `page`, which duplicates `session` unencoded.
- `devpro/kanban/assets/board.js:372` links `/page/${encodeURIComponent(dispatch.session)}`.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`, *The column*, names the card's
  keys.

Facts: `git grep -n 'dispatch.page' -- devpro/kanban/assets` answers `board.js:372` alone.
`git grep -n '"page"' -- devpro/kanban` answers `server.py:351`.

Tests pinning changed behavior: `tests/dashboard/test_board_snapshot.py`'s card-field assertions.
Test added: a session id holding `/` and a space links to its encoded page. Defect: an id needing
encoding links a page that does not exist.

Done-line: `just test kanban` (about 8s); `just lint` (unmeasured); `just check-links` (under 1s).

