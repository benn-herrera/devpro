# Separate staging from comparison in the preflight, and delete its unreached glob branch (devpro/preflight.py)

Findings: `COMP-b2a7485e6edf` (`preflight`) and `COMP-090bb4d4f514` (`_copy_managed`), merged here.
Both concern one file and are one package of work.

## What to change

### `_copy_managed`: the wildcard branch is unreached and can misread a real name

- No caller hands `_copy_managed` a wildcard. It has two callers, by way of `preflight` and
  `run_preflighted`:
  - `install._install_managed_paths` names fixed paths: `JUSTFILE_NAMES`, `MAKEFILE_NAMES`,
    `.gitignore`, the stores' rename pairs built from `OLD_STORES`, and the agents-file decisions'
    `paths`. For ROOT it names `_every_entry_below(root)`, which lists entries that exist.
  - `agents_file.preflighted_agents_file_install` names `checked_agents_file(...).paths`.
- So the `glob.has_magic(relative)` branch never runs on a pattern. It can still run on an entry
  `_every_entry_below` lists whose real file name holds `*`, `?` or `[`. That entry is then globbed
  instead of copied, which stages the wrong file or nothing.
- The branch also copies a symlinked match as what it points at, not as the link. That contradicts the
  function's own docstring, "a symlink as the link it is".

Do this:

- Delete the branch, the docstring sentence about wildcards and the `glob` import. This follows
  CONVENTIONS, "Obviated code is deleted, not parked".
- Name the search for the outermost file standing in place of a parent directory. It is the
  `next(...)` assigned to `obstacle` under `if real.parent.is_dir(): ... else:`. Make it a helper whose
  name says what it returns. The function's remaining nesting comes from that search.

### `preflight`: give the comparison its own function

`preflight` does two jobs:

1. It stages the managed paths, runs the install into the copy and maps its errors to real terms.
2. It compares each outermost scratch base with its real base: moves, created, changed and removed,
   files and directories.

The comparison's set computations depend on one another (`moves` → `left` → `removed_at` →
`removed_directories`; `moves` → `left_empty` → `created`). They stay together. What changes is that
they leave the staging and running code:

- Move the loop body into one function that takes a real base, its scratch base and the `before`
  snapshot. It returns that base's created, changed and removed paths, files and directories.
  `preflight` concatenates the results over the outermost bases.
- `left` names the paths a move took away; the comment above it says that. Give it a name that says
  it, and keep a comment only where the name cannot carry the point.

The comparison then needs no install callable, so it can be exercised on two trees.

### Module docstring

The docstring names "the tests' `_assert_dry_run_predicts`" as what holds `_install_managed_paths` and
the install together. The test suite was reset on 2026-12-02 (commit `cfacc9d1`), and that helper is
gone. Remove the clause. A docstring should not name a holder that does not exist.

## Not to do

- Do not split the comparison's set algebra across functions. Its steps feed one another, and readers
  need to see them together.

## Keep unchanged

- Every `Difference` `preflight` returns, for every managed set its two callers build.
- The error mapping to real paths.
- The `_tree` and `_moves` semantics.

## Done when

- `_copy_managed` has no wildcard handling.
- The outermost-obstacle search has a name.
- The per-base comparison is a function of its own, called by `preflight`.
- The module docstring names no helper that does not exist.

## Verification

- `just test` and `just lint` pass. `just test` includes `check-wheel`, which runs an install, and
  every install goes through the preflight.
- Run `just render pre-b2a74` before the change and `just render post-b2a74` after it. Then
  `just render-diff pre-b2a74 post-b2a74` should list no pair outside the slot's installed copy of the
  package, the `tools/devpro/` tree. That copy carries the edited source, so it differs by design.
