# B12 The bridge stamps its report first, and the column names its one known limit

Lifetime: shipped. Rating: mechanical. Seat: `devpro:python-coder`. Covers R1, by the owner's
decision, and one comment correction in `devpro/harness.py`.

Implements the R1 pair of
[The agents column (SPEC)](../../ACTIVE_DESIGN/spec-delta/the-agents-column.md). It appends the known
limit after the leaf's last paragraph. It applies 1 pair: deltas-applied reads `landed: 37`.

Scope:

- **`devpro/profiler/cli.py`'s `report` branch (:80-88).** Its first two statements, before
  `silent_stdout()`, the `report` import and the payload read, are
  `from datetime import datetime, timezone` and then
  `taken_at = datetime.now(timezone.utc).isoformat()`.
  - The import stays in the branch, as the branch's comment keeps per-command imports out of the
    module top.
  - The branch passes the stamp as
    `report(rest, read_stdin(), stderr=sys.stderr, taken_at=taken_at)`.
- **`devpro/profiler/report.py`'s `report` (:29).** It takes `taken_at: str` keyword-only, and the
  snapshot carries it (:82) in place of the `datetime.now` it calls today.
- **The leaf** `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`, by the pair.
- **`devpro/harness.py`'s `dispatch_form_rule` field comment (:210).** It reads "the development
  skill's bullet on a claude dispatch's form and a follow-up's header line; "" for none", though all
  three harnesses fill the field. Its replacement, agreeing with the rendering leaf's wording:
  `# the development skill's bullet on the form a dispatched brief and a follow-up take under this harness; "" for none`.
  The field keeps its parenthesized form (:209-211). Once replaced,
  `git grep -n "claude dispatch's form" -- devpro` answers nothing.

Facts:

- `git grep -n 'taken_at\|datetime' devpro/profiler/report.py` answers :15 (the import) and :82
  (the stamp).
- `git grep -n 'report(' -- devpro/profiler/cli.py tests/profiler/test_report.py` gives `report`'s
  callers: `cli.py:86` and the cases in `test_report.py`, whose calls gain the argument.

Tests pinning changed behavior: `tests/profiler/test_report.py`'s cases, which call `report`.

Test added, in `tests/profiler/test_report.py`, beside the bridge's other cases (no test drives
`cli.run` today: `git grep -n 'profiler.cli' -- tests` answers nothing):

- It runs `cli.run`'s `report` branch with `report` replaced by a recorder, and with the stdin read
  stubbed to advance a fake clock (`datetime` patched in the branch's import).
- It asserts that the `taken_at` the recorder received precedes the moment the stubbed read
  returned.
- Defect: the stamp is taken after the import and the payload read, so a slow read reorders two
  turn ends' reports.

Where the import-in-branch makes the clock unpatchable, the executor restates the case as `report`
carrying the `taken_at` it is given (defect: `report` ignores it), and names reading `cli.py` as the
ordering's observation.

Done-line:

- `just test profiler` (about 9s);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 37`, under 1s);
- `just check-links` (under 1s).
