# B12 The bridge stamps its report first, and the column names its one known limit

Lifetime: shipped. Rating: mechanical. Seat: `devpro:python-coder`. Covers R1, by the owner's
decision.

Implements the R1 pair of
[The agents column (SPEC)](../../ACTIVE_DESIGN/spec-delta/the-agents-column.md). It appends the known
limit after the leaf's last paragraph. It applies 1 pair: deltas-applied reads `landed: 36`.

Scope:

- **`devpro/profiler/cli.py`'s `report` branch (:80-88).** Its first statement, before
  `silent_stdout()`, the import and the payload read, stamps
  `taken_at = datetime.now(timezone.utc).isoformat()`. The branch passes it as
  `report(rest, read_stdin(), stderr=sys.stderr, taken_at=taken_at)`.
- **`devpro/profiler/report.py`'s `report` (:29).** It takes `taken_at: str` keyword-only, and the
  snapshot carries it (:82) in place of the `datetime.now` it calls today.
- **The leaf** `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`, by the pair.

Facts:

- `git grep -n 'taken_at\|datetime' devpro/profiler/report.py` answers :15 (the import) and :82
  (the stamp).
- `git grep -n 'report(' -- devpro/profiler/cli.py tests/profiler/test_report.py` gives `report`'s
  callers: `cli.py:86` and the cases in `test_report.py`, whose calls gain the argument.

Tests pinning changed behavior: `tests/profiler/test_report.py`'s cases, which call `report`.

Test added: in `test_report.py`, `report` given a `taken_at` posts a snapshot carrying exactly that
value. Defect: the stamp is taken after the import and the payload parse, so a slow parse reorders
two turn ends' reports.

Done-line:

- `just test profiler` (about 9s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 36`, under 1s);
- `just check-links` (under 1s).
