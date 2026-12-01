# S3 The dashboard server's tests split along the server's seams

Lifetime: persistent. Rating: expert.

Implements [The gates](../ACTIVE_DESIGN.md#the-gates). It applies no pairs.

Scope:

- `tests/dashboard/test_server.py` splits into three files:
  - `tests/dashboard/test_board_payload.py`: the board payload's tests.
  - `tests/dashboard/test_profiler_view.py`: the profiler view's tests (the traces feed and the
    pages).
  - `tests/dashboard/test_server.py`: keeps the server's own tests (routes, host guard, headers,
    the `dashboard` verb).
- `tests/dashboard/conftest.py`, the home of the helpers more than one file reads.
- The justfile's `TEST_SURFACE_MAP` (row `tests/dashboard/test_server.py kanban`).
- `devtools/scripts/test.sh:39-40`, the `profiler` and `kanban` surface lists.

Facts:

- `grep -n "^def test_" tests/dashboard/test_server.py` lists 54 tests. By their start lines, and
  their subjects as their names state them:
  - **Board payload (14):** :317, :334, :371, :397, :430, :469, :505, :527, :558, :626, :650,
    :834, :850, :1595.
  - **Profiler view (25):** :88, :119, :199, :240, :274, :748, :771, :799, :810, :900, :944, :967,
    :1001, :1023, :1061, :1102, :1153, :1209, :1269, :1350, :1414, :1470, :1486, :1521, :1545.
  - **Server (15):** :58, :72, :591, :681, :694, :730, :821, :863, :1579, :1701, :1717, :1759,
    :1788, :1808, :1828.

  Where a test's body reads code of another seam than its name suggests, it goes to the seam of the
  code its assertions read. Each such move is named in the report.
- The module-level helpers, by the tests that read them (`grep -n "\b<name>\b" tests/dashboard/test_server.py`):
  - `ASSETS` (:48): read at :69 and :879 (server tests) and at :330, :405, :418 and :844 (board
    tests). It goes to `tests/dashboard/conftest.py`.
  - `LAYER_LINK` (:51): read at :786 (profiler view) and :830 (server). It goes to
    `tests/dashboard/conftest.py`.
  - `_tool_call` (:54): read by profiler-view tests (:94 through :1561) and server tests (:874,
    :1723-1724). It goes to `tests/dashboard/conftest.py`, named without the leading underscore
    as the conftest's other shared helpers are (`record`, `store`).
  - `_unreadable` (:300): read only at :1836 (server). It stays in `test_server.py`.
  - `_serve_the_command` (:1676) and its `Served` record: read only at :1710 (server). They stay
    in `test_server.py`.

  The conftest gains helpers and no test
  ([A conftest holds no test](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-conftest-holds-no-test.md#a-conftest-holds-no-test)).
- Surfaces:
  - `test_profiler_view.py` joins the `profiler` surface: `test.sh:39` becomes
    `profiler) dirs=(tests/profiler tests/dashboard/test_profiler_view.py) ;;`, with a
    `TEST_SURFACE_MAP` row `tests/dashboard/test_profiler_view.py profiler`.
  - `test_board_payload.py` joins `kanban`: `test.sh:40` names it in place of `test_server.py`,
    with the row `tests/dashboard/test_board_payload.py kanban` replacing
    `tests/dashboard/test_server.py kanban`.
  - `test_server.py` then matches only the `tests/ devpro` row.

  `devtools/tests/test_changed_map.py` refuses a broader row above a narrower one.
- Checksum tests among the moved ones are deleted, or loosened to the behavior they stand for (the
  Repo Layout leaf's checksum definition). Joining tests is T3's.

Tests pinning it: the moved tests themselves. Each deletion or loosening is named in the package's
report with the reason. No test is added.

Done-line: `just test kanban` (about 58s); `just test profiler` (about 16s);
`just test devpro tests/dashboard/test_server.py` (the server file's tests, a narrowed run);
`just test dupe_sweep` (under 1s, runs `test_changed_map.py`); `just lint` (2.3s).

