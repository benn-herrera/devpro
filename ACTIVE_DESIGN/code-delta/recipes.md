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

**TEST:** none. `just lint` is the check: it passes once the entry type-checks with its relative
imports resolved, and fails on the blocker where the layout is wrong.
