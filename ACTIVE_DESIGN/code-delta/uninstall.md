# [Uninstall](../../PROJECT_DOCS/ARCHITECTURE/install/uninstall.md)

**CODE:** `uninstall._installed_trees` does not resolve a harness whose `user_level` is false where
the target is the home directory; where `--harness` names such a harness there, the run reports
`not installed: <target> — nothing removed` and exits 0.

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

