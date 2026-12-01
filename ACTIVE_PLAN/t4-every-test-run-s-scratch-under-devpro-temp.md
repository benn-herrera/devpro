# T4 Every test run's scratch under `.devpro-temp/`

Lifetime: persistent. Rating: expert.

Implements [AGENTS.md, Scratch space](../ACTIVE_DESIGN.md#agentsmd-scratch-space).

Scope:

- `devtools/scripts/test.sh`. It creates `.devpro-temp/tmp/` and exports
  `TMPDIR="${PROJECT_ROOT}/.devpro-temp/tmp"` once, before its pytest run and its `bun` surface.
  This package owns that directory and creates it.
- The tests listed under Facts that need a directory with no `.git` above it.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/scratch-for-tests-and-recipes.md`, carried by the
  plan: after its cache paragraph add "A test run's temporary directories sit under it too:
  `test.sh` points `TMPDIR` at `.devpro-temp/tmp/`, where `tmp_path`'s root, `tempfile`'s
  directories and the bun tests' scratch are made, one directory per run or per call."

Facts:

- One variable covers every site:
  - pytest's temporary root is `tempfile.gettempdir()` unless `PYTEST_DEBUG_TEMPROOT` is set
    (`.venv/lib/python*/site-packages/_pytest/tmpdir.py:201-202`), and `gettempdir()` reads
    `TMPDIR`. Under that root pytest makes `pytest-of-<user>/` (:206-208) and numbered per-run
    directories, so concurrent runs neither share nor clear one another's.
  - `devtools/tests/test_render_diff.py:114` makes `tempfile.TemporaryDirectory()` in a
    `unittest.TestCase.setUp`, which takes no `tmp_path`. With `TMPDIR` set, it lands under
    `.devpro-temp/tmp/` unedited.
  - The bun tests' `tmpdir()` (T1) reads `TMPDIR` the same way.
- `git grep -n -E "tempfile|mkdtemp|gettempdir" -- tests devtools/tests` returns that site and
  `tests/install/test_dry_run.py:778`, which sets `tempfile.tempdir` to a scratch path of its own,
  unaffected.
- **A `.git` now sits above every test's temporary directory**: this repository's, since
  `.devpro-temp/` is inside it. Tests that need no project root above their directory then find
  this one:
  - `tests/dicing/test_ticketedit.py:225` `test_no_project_root_exits_2`, which runs from
    `tmp_path / "outside"`;
  - `tests/dicing/test_planform.py:868` `test_find_project_root_without_git`, which asserts
    `find_project_root(str(tmp_path)) is None`.

  Each takes a directory that has no `.git` above it and is only read, never written: the
  filesystem root, `/`. Run the full suite once after the change. Any other test failing because a
  fixture directory now resolves this repository's root is in scope. It gets its own `.git` (a
  nearer root) where it builds a project, or `/` where it only needs a rootless read, and the
  report names each. The change of temporary location is the behavior this package states it
  changes, so those failures are in scope, not interrupts.

Tests pinning it: the two named above, and any the full run names. No test is added.

Done-line: `just test` (126s at base, under the limit in place; it runs the `bun` surface too);
`just lint` (2.3s).

