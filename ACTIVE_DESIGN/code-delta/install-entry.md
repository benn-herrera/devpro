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

