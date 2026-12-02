# B9 Stale Python text goes

Lifetime: shipped. Rating: mechanical. Seat: `devpro:python-coder`. Covers R24's Python half, and
R25's module map.

Scope, each edit given:

- **`devpro/profiler/read.py:60-63`.** The docstring sentence on `ended` and `discovered` records
  becomes "Only an idle fills this map."
- **`devpro/profiler/report.py`'s `report` docstring (:30-32)** becomes:

  > Post one snapshot of the claude session the hook payload `text` names, to the dashboard the
  > project's address file names: the payload's `background_tasks` entries of `type` `subagent`,
  > less the stopping agent's own, with `source.pid` from argv's `--pid`. Post nothing, naming the
  > reason on stderr, where argv names no pid, the payload is no JSON object or carries no
  > `background_tasks` list, or the address file names no loopback URL.
- **`devpro/kanban/server.py`'s `_report_of` (:120-125).** The `taken_at = None` sentinel goes:
  - the `ValueError` handler raises `BadRequest("taken_at must be an ISO 8601 moment with its
    offset")` directly;
  - the offset check raises the same after it.
- **`devpro/kanban/server.py`'s `_alive` (:135-143) keeps its `PermissionError` branch.**
  `os.kill(pid, 0)` raises `PermissionError` (`EPERM`, kill(2)) for a live process the caller may
  not signal. The only other handler, `except ProcessLookupError` (:139), does not catch it, so
  without the branch the error escapes `_alive` into the poll. The docstring becomes "Whether pid
  names a live process: signal 0 finds it, or is refused permission to signal it, which only a live
  process refuses."
- **`devpro/profiler/__init__.py`'s module map (:4-11)** adds, after `report`: "`gate` the claude
  dispatch gate, which refuses a dispatch out of form".

Facts:

- `git grep -n 'discovered' -- devpro/profiler/read.py` answers :62-63 alone.
- `git grep -n 'except' devpro/kanban/server.py` around :135-143 shows `ProcessLookupError` and
  `PermissionError` as `_alive`'s only handlers.
- `git grep -n '`report`' -- devpro/profiler/__init__.py` answers :8, where `gate` is absent.

Tests pinning changed behavior: `tests/dashboard/test_board_snapshot.py`'s refusals (B7's case).
Tests added: none.

Done-line: `just test kanban` (about 8s); `just test profiler` (about 9s); `just lint` (unmeasured).
