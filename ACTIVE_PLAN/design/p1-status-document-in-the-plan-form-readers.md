# P1 Status document in the plan-form readers

Lifetime: shipped. Applies [check-plan](../../ACTIVE_DESIGN/spec-delta/check-plan.md) (all 3 pairs).

Scope: `devpro/doccheck/planform.py`, `devpro/doccheck/plancheck.py`, and their tests
`tests/dicing/test_planform.py`, `tests/dicing/test_plancheck.py`.

Facts it acts on:

- The status-table finder's own docstring, `devpro/doccheck/planform.py:316`: "The first table under
  a `## Status` heading whose headers include Package and State; None" — the reading the entry
  replaces with the status document first, the plan itself where the document is absent.
- The status document is `ACTIVE_PLAN_STATUS.md` at the repository root; where it exists the plan is
  read for its headings and its release line.
- Referencing files of the changed reading, from `git grep -ln planform -- devpro tests devtools`:
  `devpro/doccheck/plancheck.py`, `devpro/kanban/board.py`, `devpro/kanban/server.py`,
  `tests/dicing/test_board.py`, `tests/dicing/test_plancheck.py`, `tests/dicing/test_planform.py`.
  With no status document on disk the reading is unchanged, so the kanban files need no edit here;
  P4 works from the changed reader.

Tests: the added cases fail on a reader that still takes the plan's own table while a status
document exists (it would report the plan rowless), and on a `Dispatch` header refused where the
entry accepts it. `tests/dicing/test_planform.py` and `test_plancheck.py` pin the current reading
and are updated in scope.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the pairs this plan's later packages
apply — a pair no later package applies is a failure.

