# [Uninstall](../../PROJECT_DOCS/ARCHITECTURE/install/uninstall.md)

**CODE:** `uninstall._installed_trees` does not resolve a harness whose `user_level` is false where
the target is the home directory; where `--harness` names such a harness there, the run reports
`not installed: <target> — nothing removed` and exits 0.

**One predicate.** `_installed_trees` resolves only the harnesses
`install_target.takes_install_at` admits at the target with the run's `--subdir` (Install entry),
and `uninstall_target`'s `not installed` branch resolves a `--harness` it names only where the
predicate admits it, reporting the target otherwise. Neither tests `user_level` or the home
directory itself. So an uninstall whose target puts a0lite's harness directory at or inside
`~/.a0lite` uninstalls the other harnesses' trees there instead of refusing at a0lite.

**TEST:**

- New `test_a_home_uninstall_passes_over_a0lite`: the scratch `HOME` holding a user-level claude
  install, made by `devpro install <home> --harness=claude`, whose user-level shadowing warning
  naming `~/.claude/skills/devpro` the test expects, and a planted
  `~/.a0lite/plugins/devpro/devpro/plugin.json` holding the marker `"name": "devpro/devpro"`, with
  `~/.a0lite` snapshotted; `devpro uninstall <home>` exits 0 and removes `~/.claude/skills/devpro/`;
  then `devpro uninstall <home> --harness=a0lite` exits 0, prints
  `not installed: <home> — nothing removed` and changes nothing; `~/.a0lite` equals its snapshot
  after both runs. Behavior: SPEC.md, Deployed Surfaces, Uninstall. Tier: integration, through
  `uninstall`. Oracle: SPEC's report line; the snapshot. Setup: the suite's scratch `HOME`;
  `test_user_level_uninstall_follows_a_project_uninstall_beside_it` covers a home uninstall beside a
  project one and is left as it is. It fails on an uninstall that resolves a0lite at home, which
  refuses the whole run, and on one that removes the marked tree below `~/.a0lite`.
- New `test_an_uninstall_under_the_a0lite_home_runs_the_other_harness`: below the scratch `HOME`,
  a project at `.a0lite/work/project` holding a claude project install, made by `devpro install
  <project> --harness=claude`; `devpro uninstall <project>` with no `--harness` exits 0 and removes
  `<project>/.claude/skills/devpro/`. Behavior: SPEC.md, Deployed Surfaces, Uninstall — an
  uninstall whose target would put a0lite's harness directory inside `~/.a0lite` finds no a0lite
  tree there and uninstalls the other harnesses' trees. Tier: integration, through `install` and
  `uninstall`. Oracle: SPEC's statement; the tree's absence after the run. Setup: the suite's
  scratch `HOME`, as `test_a_home_uninstall_passes_over_a0lite` uses it. It fails on a tree search
  that passes over a0lite at the home directory alone, which resolves a0lite there, refuses naming
  it, and leaves claude's tree standing.

