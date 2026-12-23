# [Install entry](../../PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**CODE:** `install_target`: `_dir_inside` returns `None` at home and `_own_dir_names` leaves out the
in-home user directory for a harness whose `user_level` is false. `resolve_install_target` refuses,
with nothing written and naming the harness, a harness whose `user_level` is false where the target
is the home directory, and where the harness directory it resolves equals the expanded
`instance_home` or lies inside it, both compared resolved. `_refuse_beside_user_level_plugin` runs
only for a harness whose `user_level` holds. `devpro/install/install.py`'s settings-file loop skips
a harness whose `user_level` is false where the target is the home directory, whatever its
`install` setting, reporting the skip through `report_left_alone`, a `warning` record naming the
harness, before `install_for_harness` would refuse it.

**One predicate.** This paragraph supersedes the **CODE:** paragraph's sentences on `_dir_inside`,
`_own_dir_names` and the settings-file loop. `devpro/install/install_target.py` gains the public predicate
`takes_install_at(harness, target, *, subdir)`: true at once for a harness whose `user_level`
holds; for one whose `user_level` is false, false where the target is the home directory and where
the harness directory the target resolves to with `subdir` — resolved as `resolve_install_target`
resolves it, through one helper both read, never a second copy of that resolution — is the expanded
`instance_home` or lies inside it, both compared resolved. Its docstring states the rule, and
`Harness.user_level`'s comment in `devpro/harness.py` stops claiming the field refuses a target,
pointing at the predicate instead. `resolve_install_target` refuses, naming the harness, where the
predicate is false, with the two messages `_refuse_home_install` gives now. The settings-file loop
in `install_selected` passes over a harness the predicate refuses at the target, reporting it
through `report_left_alone`, after it has passed over a `never` setting, so `never` passes silently
as for any harness. Detection at the home directory admits only harnesses the predicate admits
there, and `_dir_inside`'s and `_own_dir_names`' own `user_level` tests are deleted: a0lite's
in-home path `.a0lite/config/.a0lite` ends in its project harness directory, `.a0lite`, which
`_own_dir_names` already holds, so own-directory matching is unchanged. No site but the predicate
tests `user_level` to decide whether a harness takes an install at a target.

**TEST:**

- New cases in `REFUSAL_CASES` for `test_install_and_uninstall_refusals_write_nothing`, install
  only. Each case function finds the scratch `HOME` through `Path.home()`, which the autouse
  `scratch_home` fixture has pointed at the test's own directory, and creates the directories it
  names below it:
  - `a0lite-home`: `install <home> --harness=a0lite`, the scratch `HOME` holding
    `.a0lite/config/.a0lite/`; the record names `a0lite`.
  - `a0lite-instance-home-itself`: `install <home>/.a0lite --harness=a0lite`, whose harness
    directory is `<home>/.a0lite/.a0lite`; the record names `a0lite`.
  - `a0lite-instance-home`: `install <home>/.a0lite/config --harness=a0lite`, whose harness
    directory is `<home>/.a0lite/config/.a0lite`; the record names `a0lite`.
  - `a0lite-instance-home-via-link`: `install <tmp_path>/link --harness=a0lite`, `link` a symbolic
    link in `tmp_path` to `<home>/.a0lite/config`; the record names `a0lite`.
  Behavior: SPEC.md, Deployed Surfaces, Install destination — the home directory and a harness
  directory at or below `~/.a0lite` refused for a0lite with nothing written. Tier: integration,
  through the `install` verb. Oracle: SPEC's refusal; the test's snapshots of the target and of
  `HOME`. Setup: the test's own. It fails on an install that writes a user-level a0lite plugin into
  `~/.a0lite/config/.a0lite/plugins/`, or a project plugin at or below `~/.a0lite/`; on a
  containment check that admits the instance home itself; and on one that compares unresolved
  paths, which the linked target passes.
- New `test_a_home_target_detects_no_a0lite`: the scratch `HOME` holds `.claude/` and
  `.a0lite/config/.a0lite/`; `devpro install <home>` with no `--harness` exits 0, writes
  `~/.claude/skills/devpro/`, and leaves `~/.a0lite` as its snapshot found it; the test expects
  claude's user-level shadowing warning, naming `~/.claude/skills/devpro`, which the `logged`
  fixture otherwise fails at teardown. Behavior: SPEC.md,
  Install destination — an install whose target is the home directory never detects a0lite.
  Tier: integration, through `install`. Oracle: SPEC's statement. Setup: the suite's scratch `HOME`.
  It fails on detection that reads a0lite's user harness directory, which refuses the run as two
  harnesses matched.
- New `test_settings_file_passes_over_a0lite_at_home`: the scratch `HOME` holds `.claude/`; a
  settings file with `[a0lite] install = always` and `[claude] install = always`; `devpro install
  <home>` with no `--harness` exits 0, writes `~/.claude/skills/devpro/`, writes nothing under
  `~/.a0lite`, and logs the skip as one `warning` record naming `a0lite`; the test also expects
  claude's user-level shadowing warning, naming `~/.claude/skills/devpro`. Behavior: SPEC.md,
  Install destination — the
  settings-file loop passes over a0lite at the home directory and the harnesses after it still
  install. Tier: integration, through `install`. Oracle: SPEC's statement. Setup: the suite's
  scratch `HOME`. It fails on a loop that refuses at a0lite, which sorts first and stops claude.
- Changes `test_settings_file_passes_over_a0lite_at_home`, parametrizing a0lite's `install`
  setting: `always` expects the skip's `warning` record naming `a0lite`, as now; `never` expects no
  record naming `a0lite`, the `logged` fixture failing on any it did not consume. Claude's install
  and its shadowing warning are expected in both. Behavior: SPEC.md, Install destination — `never`
  passes over a0lite silently, as it does any harness. It fails on a loop that judges the home
  directory before the `never` setting.
- New `test_settings_file_passes_over_a0lite_under_its_home`: below the scratch `HOME`, a project
  at `.a0lite/work/project` holding `.claude/`; a settings file with `[a0lite] install = always`
  and `[claude] install = always`; `devpro install <project>` with no `--harness` exits 0, writes
  the claude project install at `<project>/.claude/skills/devpro/`, writes no `<project>/.a0lite`,
  and logs the skip as one `warning` record naming `a0lite`. Behavior: SPEC.md, Install
  destination — the loop passes over a0lite where its harness directory would be inside
  `~/.a0lite`, and the harnesses after it still install. Tier: integration, through `install`.
  Oracle: SPEC's statement. Setup: the suite's scratch `HOME`, as the test above. It fails on a
  loop that passes over a0lite at the home directory alone: a0lite, sorting first, refuses and
  stops the run before claude installs.
- `REFUSAL_CASES`' four `a0lite-*` cases and `test_a_home_target_detects_no_a0lite` stay as they
  are and pass unchanged: the predicate keeps every refusal message and the home detection they
  pin.

