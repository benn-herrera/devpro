# Remove the recomputed decisions from install (devpro/install/install.py)

Finding `COMP-5c53bc3bedcc` (complexity/function). The analyzer flagged `install` for its branch
count. The count is not the target: `install` holds decisions it computes twice, a branch no caller
reaches, and a second copy of `install_selected`'s loop body in `devpro/cli.py`. Removing those is the
work, and the count follows.

## What to change

In `install`:

1. **`guardrail` is assigned twice.** The first `guardrail = _guardrail_in_play(ctx.bound_harness, ...)`,
   the one beside `resource_files`, is dead: the second overwrites it before any read. Delete the
   first.
2. **The nested-install decision is recomputed.** `followed` is gated on a fresh
   `_is_project_install_of_a_nested_plugin(ctx.harness, user_level=user_level)` call, although
   `nested_project_install` already holds that result. Gate it on `nested_project_install`.
3. **Two adjacent `if nested_project_install:` blocks.** `install_include_lines` and
   `prepare_scratch_directory` each sit under their own copy of the test. Merge them into one block.
   The comment between them explains why the preparation belongs to the install. Keep it only if it
   still says something the merged block cannot.
4. **`registers_the_hook` restates the probe result.** It is only read in
   `if guardrail is not None and not registers_the_hook`. `guardrail_skipped` is non-None only where
   `guardrail` is, so that test is `if guardrail_skipped is not None:`. Delete `registers_the_hook`
   and test `guardrail_skipped` directly.
5. **The real harness directory is spelled twice.** `harness_dir if real_harness_dir is None else
   real_harness_dir` appears in the `user_level` line and again in `real_root`. Name it once.
6. **`root / DEVPRO_COPY` is spelled three times**: the version read, the re-entry pass-over and
   `copy_dir`. Name it once, before the replacement.
7. **The `store_migration` default cannot be reached.** `install` has one caller, the lambda in
   `preflighted_install`, and that lambda always passes `store_migration`. So
   `store_migration or _one_project_renamed_once(project)` in `install` never takes its right-hand
   side.
   - Make `install`'s `store_migration` a required parameter.
   - Drop the default branch and the docstring sentences that describe it.
   - In `preflighted_install`, compute `store_migration or _one_project_renamed_once(project)` once,
     before the lambda. Today the lambda builds a fresh closure on each call, so the scratch run and
     the real run never share the closure's once-state.
   - Revise `_one_project_renamed_once`'s docstring wherever it describes `install` calling it.

Across `install`, `preflighted_install` and `_install_managed_paths`:

8. **The project and user-level decisions are written twice.**
   `_lexical(harness_dir if project_root is None else Path(project_root))` and
   `ctx.harness.name in user_dir_harnesses(...)` appear in both `install` and `preflighted_install`.
   Give them one home, a helper both call.
9. **`_is_project_install_of_a_nested_plugin` is called twice in `_install_managed_paths`.** One call
   gates the runner-file names, the other the followed agents file. Compute it once.
10. **`preflighted_install`'s `prepared_directories` uses a walrus as a truthiness test.**
    `(scratch := project / clauses.PROJECT_TEMP_DIR)` is a `Path`, which is always true, so the walrus
    serves only to bind the name. Write it as a plain conditional on the nested-install decision,
    taken once in that function.

Between `install_selected` and `devpro/cli.py`:

11. **The single-harness path in `cli._run`'s `install` branch is a hand-kept copy of
    `install_selected`'s loop body.** Its own comment says so: "the two paths install the same way, so
    a change to either belongs in both". Both resolve the target, look up the settings entry, choose
    the components with `components_value`, build the render and call `preflighted_install`.
    - Move that body into one function in `install.py`. Both `install_selected`'s loop and the cli
      branch call it.
    - The cli comment goes with the copy.
    - The shared function takes the harness name, or None where `resolve_install_target` infers it.
    - It must let `install_selected` keep supplying one store migration per project root across its
      loop, through the `store_migrations` mapping it has today.
    - Keep `install_selected` as the place that adds the `harness '<name>':` prefix to a refusal. The
      single-harness path does not add it today.

## Not to do

- **No plan/apply split of `install`.** `install` already runs every check before its first write,
  and its docstring states that ordering. Splitting it would need a record of about fourteen fields —
  the renders, package and resource copies, re-entry, the agents-file and followed writes, the
  guardrail outcome, the snippet sets and the report inputs — and that record would have one
  consumer, `install`'s own write phase.
  - The candidate second consumer is `_install_managed_paths`, and it cannot use the record. It runs
    on the real tree before the scratch copy exists. It treats the commit state as clean and every
    decision the run alone knows as the one that writes more; its docstring says so.
  - Revisit the split when a test or the prediction needs the decisions as a value.
- **Do not split `install` further** to lower its branch count. What remains after the changes above
  is a linear sequence of checks, writes and reports.

## Keep unchanged

- What every install writes, removes and prints, across project, user-level and mage installs,
  re-entry runs, and guardrail probes that pass or fail.
- What `--dry-run` predicts, and the up-to-date report.
- One rename of a project's stores per run, across every harness `install_selected` drives.

## Done when

- Each decision named above is computed once and read from that name everywhere it is used.
- `install` has no unreachable default.
- `devpro/cli.py` holds no copy of `install_selected`'s per-harness body.

## Verification

- `just test` and `just lint` pass. `just test` includes `check-wheel`, which installs the built
  wheel into a project and compares the result byte for byte.
- The pytest suite holds placeholders only, so also check the change with rendered slots, one pair
  per harness:
  1. Before editing, run `just render pre-c5c53 --harness=claude`, and the same with `opencode` and
     `mage` into `pre-c5c53-opencode` and `pre-c5c53-mage`.
  2. After the change, run the same three commands into the `post-c5c53*` slugs.
  3. Run `just render-diff pre-c5c53 post-c5c53`, and the same for the opencode and mage pairs. Each
     should list no pair outside the slot's installed copy of the package, the `tools/devpro/` tree.
     That copy carries the edited source, so it differs by design.
