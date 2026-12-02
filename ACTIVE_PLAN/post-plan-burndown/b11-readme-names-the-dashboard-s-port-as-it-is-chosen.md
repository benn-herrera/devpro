# B11 README names the dashboard's port as it is chosen

Lifetime: shipped. Rating: mechanical. Seat: `devpro:tech-writer`. Covers R25's README part.

Scope: `README.md:178`. "the system picks a free one unless `--port` names one" becomes the order
the dashboard follows:

1. the port `--port` names;
2. else the port the project's earlier dashboard held, where it comes free within a short wait after
   that dashboard is asked to stop;
3. else a free one the system picks.

Facts:

- `git grep -n 'picks a free one' -- README.md` answers :178 alone.
- The order is the code's, in `devpro/dashboard/server.py`'s `DashboardServer._bind` (:169-184):
  `if port == 0 and previous is not None` retries the earlier dashboard's port until
  `TAKEOVER_SECONDS` pass, then falls back to the system's free port (`_listen(0)`). A `--port` other than 0 binds that port directly, at `_listen(port)`.

Tests pinning it: none. Done-line: `just check-links` (under 1s).
