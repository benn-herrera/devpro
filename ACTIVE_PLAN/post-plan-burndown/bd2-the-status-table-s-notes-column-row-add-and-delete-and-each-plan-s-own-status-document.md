# BD2 The status table's Notes column, row add and delete, and each plan's own status document

Lifetime: shipped. Rating: expert. Applies:

- [plan-status-form](../../ACTIVE_DESIGN/spec-delta/plan-status-form.md): its six pending pairs;
- [check-plan](../../ACTIVE_DESIGN/spec-delta/check-plan.md): its eight pending pairs;
- [PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md](../../ACTIVE_DESIGN/spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md):
  the fenced whole text, written byte for byte as the new leaf, its `# edit-plan-ticket` title
  included;
- [PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md](../../ACTIVE_DESIGN/spec-delta/project-docs-spec-deployed-surfaces-edit-plan-ticket-md.md):
  removes the old leaf;
- the [dicing-and-checks/index](../../ACTIVE_DESIGN/spec-delta/dicing-and-checks-index.md) entry (1 pair);
- the [SPEC](../../ACTIVE_DESIGN/spec-delta/spec.md) entry-point entry (1 pair).

Covers owner decisions 1 (the verb half), 4, 5 (its SPEC half: plan-status-form's header-line
bullet) and 6; A4; Python N8 (a write failure reported as `cannot read`); H1; H5's first and third
items (the status document used before it is defined, and the leaf filed under Deployed Surfaces).

Scope: `devpro/doccheck/ticketedit.py`, `devpro/doccheck/planform.py`,
`devpro/doccheck/plancheck.py`, `devpro/doccheck/cli.py` (the verb's options);
`tests/dicing/test_ticketedit.py`, `tests/dicing/test_planform.py`,
`tests/dicing/test_plancheck.py`, the fixtures under `tests/dicing/data/` that carry a State-cell
note, and any test in `tests/dicing/test_board.py` or `tests/dashboard/test_server.py` that asserts a
State cell's note as read. Six SPEC leaves:

- `PROJECT_DOCS/SPEC/plan-status-form.md`;
- `PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md`;
- `PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md` (new);
- `PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md` (removed);
- `PROJECT_DOCS/SPEC/dicing-and-checks/index.md`;
- `PROJECT_DOCS/SPEC/entry-point.md`.

Beside them, one line is removed from `PROJECT_DOCS/SPEC/deployed-surfaces/index.md`:
`- [Edit-plan-ticket](edit-plan-ticket.md)`, which no pair carries.

Facts it acts on:

- Decision 6. A State cell holds its word alone, a Rating cell its word alone, and a row's note is
  its `Notes` cell. `WorkPackage.note` (`planform.py:117`, "the State cell after its state word")
  becomes the Notes cell's text. `rating_note` (`:120`) goes: `git grep -n 'rating_note' -- devpro
  tests` (ran) returns `planform.py:120,497,499,520` and `tests/dicing/test_planform.py:219` only.
  `git grep -n '\.note\b' -- devpro tests` (ran) returns `devpro/doccheck/ticketedit.py:98,121,225,258,259`,
  `tests/dicing/test_planform.py:152` and `tests/dicing/test_ticketedit.py:213`: no board or server
  use. So the board's cards are unchanged: a State cell holding text after its word still opens
  with that word.
- The new check-plan breaches report a cell holding text after its word. Fixtures and tests that
  carry such text: `git grep -ln 'in progress: \|landed: ' -- tests` (ran) returns
  `tests/dashboard/test_server.py`, `tests/dicing/data/check-plan-conforming-monolith/expected/tree/plan.md`,
  `tests/dicing/data/check-plan-conforming-monolith/input/plan.md`, `tests/dicing/test_board.py`,
  `tests/dicing/test_plancheck.py` and `tests/dicing/test_planform.py`. A conforming fixture moves
  its note to a `Notes` column. A board test whose State-cell text is incidental is left alone.
- Decision 4. `plancheck.py:310-315` `_read_plan_with` looks for a named plan's status document in
  `os.path.dirname(path)`, through `active_plan_status` (`planform.py:810-818`). That lookup misses
  the root's `ACTIVE_PLAN_STATUS.md` for `ACTIVE_PLAN/entry-point.md`, and misses
  `<topic>_PLAN_STATUS.md` for `<topic>_PLAN.md`. The entry's rule is the plan's name with
  `_STATUS.md` appended, beside the monolith or the tree's directory. That is one planform function
  of the plan's path. `active_plan_status` and `_read_plan_with` both use it. Reference search
  `git grep -n 'active_plan_status' -- devpro tests` (ran) returns `plancheck.py:24,315,330`,
  `ticketedit.py:31,146`, `kanban/board.py:45,178`, `tests/dicing/test_board.py:12,159` and
  `tests/dicing/test_planform.py:17,271,281`.
- Decision 1, the verb half. The entry adds `--rating`, `--lifetime`, `--add-row` and
  `--delete-row`. The verb gains `--rating` because a row added without a rating word breaches
  check-plan. It gains `--lifetime` because this plan's table carries a `Lifetime` column, which the
  board shows. `--set-state` and `--note` stay, `--note` now writing the Notes cell.
- A4. `ticketedit.py:256-257` returns a State cell with no state word unchanged, and the run exits
  0 and prints `edited`. Under the entry, `--set-state` writes the whole cell, so the edit is real
  and names its before and after. The silent no-op is gone without a refusal. The entry's exit table
  adds the two refusals the review found missing. One is the no-column refusal at `:229`. The other,
  `:279`'s "row is not the table's own", has no condition left once BD1 reads the row once, inside
  the lock: delete it.
- Python N8. `ticketedit.py:167-170` reports a `replace_lines` failure as `_Unreadable`, which
  prints `cannot read`. It becomes the entry's `cannot write: <file>`.
- No real status table carries a note today: every State cell in `ACTIVE_PLAN_STATUS.md` is a bare
  state word (read this session). The session adds the `Notes` header, its delimiter cell and an
  empty cell in each row to `ACTIVE_PLAN_STATUS.md`, in BD2's closing commit. That is a one-time
  migration of the table's shape, which the verb cannot perform. Once BD2 lands, every row write
  goes through the verb.
- Links: `git grep -n 'edit-plan-ticket.md' -- PROJECT_DOCS` (ran) returns only
  `deployed-surfaces/index.md:10`.

Tests:

- each new refusal in the entry's exit table, each case failing without its refusal: `no status
  table`, `package exists`, `package ID holds a space`, `not a rating`, the no-column refusal,
  `cannot write`, and the usage errors for `--add-row` without both `--set-state` and `--rating` and
  for `--delete-row` with another option;
- `--add-row` appends a row after the last that `check-plan` reads with no breach (fails on a verb
  with no row add);
- `--delete-row` leaves every other line of the file unchanged (fails on a verb with no row delete);
- `--note` writes the Notes cell and leaves the State cell alone (fails on today's State-cell note);
- `check-plan <topic>_PLAN.md` reads `<topic>_PLAN_STATUS.md` beside it, and `check-plan
  ACTIVE_PLAN/entry-point.md` reads the root's `ACTIVE_PLAN_STATUS.md` (each fails on today's
  directory lookup);
- the two new breaches, each a cell with text after its word (each fails on today's reader, which
  takes the text as a note).

The tests and fixtures that pin a State-cell note are updated in scope.

Done-line:

- `just test devpro` passes (exit 0).
- `just test docs` reports `broken: 0` and no orphan.
- `just dev-check-plan` reports no problem.
- `just dev-check-design-deltas-applied` reports `pairs: 50, landed: 41, pending: 9, drifted: 0,
  conflicting: 0, problems: 0`.
- `command ls PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md` prints the path, and
  `command ls PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md` reports
  `No such file or directory`.

Reinstall step, after those runs pass: run `just agents`. Then
`.claude/skills/devpro/tools/devpro.sh edit-plan-ticket --help | grep -c -- '--add-row'` returns `1`.
The report gives the count. `.claude/` is untracked, so the step changes no file the commit carries.

The breakage this item leaves: the development skill still describes a note after the state word,
and status-table writes made by hand, until BD3.

