# BD0 check-design reads a diced design as it reads the monolith

Lifetime: shipped. Rating: expert — the cause is established before any fix. No design entry is
expected: the fix is expected to bring the code to what SPEC's `check-design` leaf already states, a
design being "a monolith or a diced tree given by its `entry-point.md`"
(`PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md:12-13`). That expectation rests on a premise
SPEC may not carry. SPEC defines a delta heading as "a level-2 heading" (`check-design.md:26-28`),
and has every diced file but a document's own head hold its section's top heading at level 1
(`the-diced-tree/file-content.md:6-13`). Neither leaf states how a reader maps a diced file's
heading levels back to the source's. Where the fix needs SPEC to state that mapping, stop and report
it, with the SPEC sentence the fix would need. `PROJECT_DOCS/` is out of scope.

Scope: `devpro/doccheck/planform.py` and/or `devpro/doccheck/plancheck.py`, and their tests in
`tests/dicing/` (`test_planform.py`, `test_plancheck.py`, and fixtures under `tests/dicing/data/`).
`devpro/dicing/` is out of scope: where the cause is the dicer's output rather than the reader, stop
and report it, since the tree's form is SPEC's `the-diced-tree/file-content.md`. Where the fix
changes `read_layout`, `design_files` or `design_from_files`, these are their referencing files:
`git grep -n 'read_layout(\|design_files(\|design_from_files(' -- devpro tests` (ran, 12 hits)
returns `devpro/doccheck/planform.py:228,571,632,749,752,757`, `devpro/kanban/board.py:368,376`,
and `tests/dicing/test_planform.py:590,723,784,804`. `devpro/kanban/board.py` is in scope only
for a caller-side change those signatures force; its behavior is not this package's to change.

`ACTIVE_DESIGN.md` stays beside `ACTIVE_DESIGN/` until BD0 lands, because `check-design` cannot read
the tree until then. That departs from the skill's rule that a diced design keeps no monolith beside
its tree, and only for this window.

The defect, observed at `1937ad19` and again after BD1 at `1e548d36`, unchanged. BD1's
`planform.py` hunks (`git diff 1937ad19 1e548d36 -- devpro/doccheck/planform.py | grep '^@@'`)
start at old lines 63, 278, 308, 329, 423, 442, 453 and 484. None reaches `design_files`,
`read_layout` or the design readers, and BD1 changed neither `plancheck.py` nor `ACTIVE_DESIGN/`
(`git diff 1937ad19 1e548d36 --stat`):

- `just dev-devpro check-design ACTIVE_DESIGN/entry-point.md` reports
  `ACTIVE_DESIGN/entry-point.md:1: design has no delta` and
  `design checked: ACTIVE_DESIGN/entry-point.md, entries: 0, problems: 1`.
- With `--deltas-applied` it reports
  `design checked: ACTIVE_DESIGN/entry-point.md, pairs: 0, landed: 0, pending: 0, drifted: 0,
  conflicting: 0, problems: 1`.
- The same design as the monolith gives
  `design checked: ACTIVE_DESIGN.md, entries: 18, problems: 12`. Each of the 12 problems is a
  `from not found` (`just dev-devpro check-design ACTIVE_DESIGN.md 2>&1 | grep -c 'from not found'`
  returns `12`). With `--deltas-applied`, it gives
  `design checked: ACTIVE_DESIGN.md, pairs: 40, landed: 15, pending: 25, drifted: 0, conflicting:
  0, problems: 0`. Both monolith runs exit 1.
- `read_design` (`planform.py:745`) states it reads "a monolith or a diced tree's entry point",
  through `design_from_files` (`:752`) and `read_layout(files, cut=...)` (`:571`, called at `:757`).

The first act is establishing the cause, and the report states it with the commands that showed it.
These are the candidates and the facts that bear on them:

- **Candidate 1: the status-table breakout.** `95a4eaec` (2026-11-29, "P1: the plan-form
  readers take the status table from the status document") changed `planform.py` (43 lines) and
  `plancheck.py` (24 lines), per `git show 95a4eaec --stat`. Check whether it touched
  `design_files`, `read_layout` or `design_from_files`: run
  `git show 95a4eaec -- devpro/doccheck/planform.py devpro/doccheck/plancheck.py`, and
  `git log -L '/^def design_from_files/,+30:devpro/doccheck/planform.py'`, and the same `-L` form
  for `design_files` (`:228`) and `read_layout`. The `planform.py` history
  (`git log --oneline -- devpro/doccheck/planform.py`) runs `1e548d36` (BD1, 67 lines of
  `planform.py` per `git show 1e548d36 --stat`), `c5c4d089`, `95a4eaec`, `0b922ced`, `e667853e`,
  `278d229b`, `04d6121d`.
- **Candidate 2: the dicer's heading re-base.** `9b0f8df4` (2026-11-25, "P1: the dicer
  writes a section's heading ladder re-based to an H1 top") made each diced file's top heading
  level 1 (SPEC `the-diced-tree/file-content.md:6-13`). In `ACTIVE_DESIGN/`,
  `head -1 ACTIVE_DESIGN/spec-delta/index.md` returns `# SPEC delta`, and
  `head -1 ACTIVE_DESIGN/spec-delta/plan-status-form.md` returns `# [plan-status-form](…)`. Yet
  `check-design` recognizes a delta only at a level-2 heading (SPEC `check-design.md:26-28`).
- **Whether a diced design was ever read correctly.** The search
  `git grep -ln 'entry-point.md' -- tests/dicing` (ran) names the fixture
  `tests/dicing/data/check-design-conforming-diced/`, driven by `tests/dicing/test_dicer.py` over
  `TESTDATA` (`:31`, `:47`). The search
  `git grep -n 'def test.*diced.*design\|def test.*design.*diced' -- tests` (ran) names
  `tests/dicing/test_planform.py:693` (`test_design_parts_of_a_diced_design`) and `:709`
  (`test_delta_content_in_a_later_file_of_a_diced_design`), `tests/dicing/test_board.py:862`,
  `:975`, `:1081`, `:1089` and `:1100`, and `tests/dashboard/test_board_panel.py:296` and `:711`.
  Every one of these feeds hand-written trees at source levels:
  - the fixture's `expected/tree/design/spec-delta/index.md` opens `## SPEC delta`, and its leaves
    `### …`;
  - `test_planform.py:693` writes `"## SPEC delta"` and `"### a"`;
  - `test_board.py`'s diced trees hold `## Goals` and `## Drafts` heads, and the board's move into
    a diced design is expected to write its leaf at source level (`test_board.py:883`,
    `"drafts/2-fast.md": "### 2 Fast\n\nquick\n"`).

  So no test feeds the reader a tree as the dicer writes it today. The fixture's history
  (`git log --oneline -- tests/dicing/data/check-design-conforming-diced/`) is one commit,
  `a8c5004c` (2026-11-20, "P2: docdicer absorbed …"), before `9b0f8df4`. Confirm or refute this,
  and say whether a diced design was ever read correctly after `9b0f8df4`.

Fix: once the cause is established, the reader reads a tree as the dicer writes it, giving the
entries, pairs and breaches the monolith gives. Its lines and files stay the tree's own, so a breach
is still reported at its leaf's line. `planform.py:23` already imports
`from ..dicing.reassemble import own_end` from the dicer's reassembly. Where a hand-written
source-level tree, as in the existing tests, is still valid input, it keeps reading as it does now.
Where it is not, say so: those tests are updated in scope only if the cause shows their form is no
longer one the dicer produces or SPEC admits. The board's source-level writes into a diced design
(`test_board.py:883`) are not this package's to change; where the fix stops the reader taking
them, stop and report it.

Tests: a fixture monolith with `## SPEC delta` and `## ARCHITECTURE delta` entries, each holding
`**As it stands:**` / `**Becomes:**` pairs, diced at `--split-level 3` with the repository's own
dicer. Build it in the test through the dicer's function, or commit its output as a fixture
generated by `just dice`. `check-design` over the tree's `entry-point.md` reports the same entries
and pairs, and with `--deltas-applied` the same states, as over the monolith. It fails today, on
`design has no delta` and `entries: 0`.

Done-line:

- `just test devpro` passes (exit 0), and `just lint` exits 0.
- `just dev-devpro check-design ACTIVE_DESIGN/entry-point.md` ends with
  `design checked: ACTIVE_DESIGN/entry-point.md, entries: 18, problems: 12`, every problem a
  `from not found`, the same 12 the monolith gives for the pairs already landed, and exits 1.
- `just dev-devpro check-design --deltas-applied ACTIVE_DESIGN/entry-point.md` ends with
  `design checked: ACTIVE_DESIGN/entry-point.md, pairs: 40, landed: 15, pending: 25, drifted: 0,
  conflicting: 0, problems: 0`, the counts the monolith gives before BD2, and exits 1.

Exit 1 from both `check-design` runs is expected, and not a breakage: the monolith gives the same
exit for the same output today, as *The defect* above records.

The session deletes `ACTIVE_DESIGN.md` in BD0's closing commit, after the done-line passes, and the
tree is the design. From then on, BD2 onward's no-argument `just dev-check-design` and
`just dev-check-design-deltas-applied` read the tree through `ACTIVE_DESIGN/entry-point.md`. While
both forms exist those recipes refuse with `both forms of the active design exist` (exit 2), which
is why BD0's done-line names the tree explicitly.

