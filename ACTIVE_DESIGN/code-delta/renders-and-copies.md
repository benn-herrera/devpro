# [Renders and copies](../../PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

Refactor, in `devpro/install/install.py` and `devpro/preflight.py`. What the leaf says of the
install's renders, copies, guardrail probe, scratch directory, re-entry pass-over and store rename,
and of its preflight's managed set, scratch copy, run, comparison, outcome and obstacles, stays true.

In `install`:

1. **`guardrail` is assigned once.** The first `guardrail = _guardrail_in_play(...)`, beside
   `resource_files`, is overwritten before any read; it goes.
2. **The nested-install decision is read, not recomputed.** The `followed` agents-file decision is
   gated on `nested_project_install`, not on a fresh `_is_project_install_of_a_nested_plugin` call.
3. **One `if nested_project_install:` block.** `install_include_lines` and
   `prepare_scratch_directory` sit under one test. The comment now between them stays only where it
   says something the merged block does not.
4. **`registers_the_hook` goes.** Its one read, `guardrail is not None and not registers_the_hook`, is
   `guardrail_skipped is not None`, since `guardrail_skipped` is set only where `guardrail` is.
5. **`root / DEVPRO_COPY` is named once, as `copy_dir`,** before the replacement; the version read and
   the re-entry pass-over read it.
6. **`store_migration` is a required parameter of `install`.** Its one caller, the lambda in
   `preflighted_install`, always passes it, so `store_migration or _one_project_renamed_once(project)`
   in `install` never takes its right-hand side. The default branch goes, with the docstring sentences
   and the comment above the call ("Called straight, with no migration passed, …") that describe it,
   and `_one_project_renamed_once`'s docstring stops describing `install` calling it.
   `preflighted_install` computes `store_migration or _one_project_renamed_once(project)` once, before
   the lambda. The scratch run and the real run then share one closure, which renames as today: only a
   call on the real project sets the closure's once-state, and a call on a scratch copy always
   renames, whatever that state holds.

In `_install_managed_paths`:

7. **The nested-install decision is taken once.** It gates both the runner-file names and the
   followed agents file from one call to `_is_project_install_of_a_nested_plugin`.

In `preflighted_install`:

8. **`prepared_directories` is a plain conditional.** `(scratch := project / clauses.PROJECT_TEMP_DIR)`
   is a `Path`, always true, and serves only to bind the name. The scratch directory is named outright,
   and the condition reads the nested-install decision, taken once in the function.

In `devpro/preflight.py`:

9. **`_copy_managed` loses its wildcard branch.** No caller hands it a pattern: the managed sets
   `install._install_managed_paths` and `agents_file.preflighted_agents_file_install` build name fixed
   paths, or, for the install directory, `_every_entry_below`'s entries, which exist. The
   `glob.has_magic(relative)` branch therefore runs only on a real name holding `*`, `?` or `[`, which
   it globs instead of copying, and it copies a symlinked match as its target, against the function's
   own "a symlink as the link it is". The branch, its docstring sentence and the `glob` import go
   (CONVENTIONS.md, Obviated code is deleted, not parked).
10. **The outermost-obstacle search has a name.** The `next(...)` assigned to `obstacle`, under
    `if real.parent.is_dir(): … else:`, becomes a helper named for what it returns: the outermost file
    standing in place of a parent directory.
11. **The per-base comparison is a function of its own.** `preflight` stages the managed paths, runs
    the install into the copy and maps its errors to real paths; the comparison of each outermost
    scratch base with its real base moves out of it. The new function takes a real base, its scratch
    base and that base's `before` entry, `(prior, prior_directories)`, and returns that base's created,
    changed and removed paths, files and directories; `preflight` concatenates its results over the
    outermost bases. The set computations that feed one another — `moves`, the paths a move took away,
    `removed_at`, `removed_directories`, `left_empty`, `created` — stay together in that one function.
    `left` takes a name that says it holds the paths a move took away, and a comment stays only where
    the name cannot carry the point.

`install` is not split into a plan and an apply step, nor split further: what remains is a linear
sequence of checks, writes and reports, which already runs every check before its first write. What
every install writes, removes and prints — project, user-level and mage installs, re-entry runs,
passing and failing guardrail probes — what `--dry-run` predicts, the up-to-date report, every
`Difference` `preflight` returns, its error mapping, and the semantics of `_tree` and `_moves` are
unchanged.

