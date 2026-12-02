# B9 Stale Python text goes

Lifetime: shipped. Rating: mechanical. Seat: `devpro:python-coder`. Covers R24's Python half.

Scope:

- `devpro/profiler/read.py:60-63`: the docstring sentence on `ended` and `discovered` records
  becomes "Only an idle fills this map."
- `devpro/profiler/report.py`'s `report` docstring (:29) is restated to what the function does.
- `devpro/kanban/server.py`'s `_report_of` (:120-125): the `taken_at = None` sentinel goes, and the
  `ValueError` and the missing offset each raise the `BadRequest` directly.
- `devpro/kanban/server.py`'s `_alive` (:135-143) keeps its `PermissionError` branch. `os.kill`
  raises `PermissionError` for another user's live process, and without the branch that error
  escapes. The docstring says so.

Facts: `git grep -n 'discovered' -- devpro/profiler/read.py` answers :62-63 alone.

Tests pinning changed behavior: `tests/dashboard/test_board_snapshot.py`'s refusals (B7's case).
Tests added: none.

Done-line: `just test kanban` (about 8s); `just test profiler` (about 9s); `just lint` (unmeasured).

