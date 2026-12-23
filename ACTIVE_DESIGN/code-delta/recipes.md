# [Recipes](../../PROJECT_DOCS/ARCHITECTURE/recipes.md)

**CODE:** The `justfile`'s `lint` recipe's a0lite mypy line becomes the pass the leaf states: it
(re)creates the two symbolic links under `.devpro-temp/a0lite-lint/plugins/devpro/devpro/`, then
runs mypy with its present flags plus `--explicit-package-bases`, `MYPYPATH` holding the
`.devpro-temp/a0lite-lint` root and a0lite's folder, over
`.devpro-temp/a0lite-lint/plugins/devpro/devpro/extensions/devpro.py`. The recipe's comment above
it says why the layout is built. The entry's relative import lines carry no `# type: ignore`: mypy
raises the relative import beyond a top-level module as a blocker (`mypy/build.py`'s "No parent
module -- cannot perform relative import", `blocker=True`), and `mypy/errors.py`'s
`is_ignored_error` returns False for every blocker. That mypy follows the links and maps the
namespace packages so is unverified here: the package's `just lint` run settles it, and a failure
is reported as a finding, never silenced.

A test that waits out a host harness's time limit runs on request, as a browser test does
(CONVENTIONS, Slow tests run on request; Browser tests run on request until the plan's C1). `pyproject.toml`'s
`[tool.pytest.ini_options]` registers the marker `slow` under `markers`, with a line saying what
it marks, and its `addopts` gains `-m "not slow"`, so every pytest run the recipes start —
`just test`, `just test-durations` and `just test-changed` through it — deselects a marked test, and
pytest's summary line counts it deselected. A new recipe, `test-slow`, runs pytest alone over
`tests/` with `-m slow`, which, given after `addopts`, takes its place, and forwards its arguments
to pytest. It depends on `_venv` alone and runs under the environment `test.sh` gives pytest:
`PYTHONPATH` at the repository root and `TMPDIR` at `.devpro-temp/tmp/`. Its doc attribute and the
comment above it say it runs only the marked tests and that no gate runs it. `test`'s comment says
it leaves marked tests out. A body longer than three command lines goes in
`devtools/scripts/test-slow.sh`, beside `test.sh`.

**TEST:** none. `just lint` is the check of the pass: it passes once the entry type-checks with its
relative imports resolved, and fails on the blocker where the layout is wrong. The marker is
checked by a temporary probe, a test marked `slow` that the package adds and then deletes:
`just test` with the probe standing reports it deselected, and `just test-slow` runs it alone. Once
the a0lite entry's test 4 stands, the same check repeats from the real test: the `just test` log
counts it deselected, and `just test-slow` runs it alone.
