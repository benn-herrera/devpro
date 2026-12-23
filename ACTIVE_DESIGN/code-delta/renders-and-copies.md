# [Renders and copies](../../PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**CODE:** No install code beyond the harness module and the entry entries: the a0lite project
install takes the existing nested-plugin paths — the agents file in the project's `AGENTS.md`, the
runner include line, the scratch directory — and copies `resources/a0lite/` as the resource copy
already copies a harness's tree. The guide skill's and README's statements are their own entry.

**TEST:**

- New `test_a0lite_project_install_writes_its_plugin_folder` in `tests/install/test_install.py`:
  a project holding `.a0lite/`, a justfile, and an `AGENTS.md` of operator text, its bytes recorded;
  `devpro install <project>` exits 0 and:
  `.a0lite/plugins/devpro/devpro/plugin.json` parses, its `name` `devpro/devpro` and its `version`
  `devpro.__version__`;
  `extensions/devpro.py` there is byte-equal to `devpro/harnesses/resources/a0lite/extensions/devpro.py`;
  no `hooks/` and no `guardrail.*` or `profiler.ts` stand in the plugin folder outside its `tools/`
  package copy, which carries every harness's resources; the project's
  `AGENTS.md` holds one agents-file block; the justfile holds the include line
  `import? '.a0lite/plugins/devpro/devpro/tools/runner-snippets/devpro.just'`;
  and stdout holds a0lite's `reload_rule`, read from the harness module. Then
  `devpro uninstall <project>` exits 0, the plugin folder is gone, `.a0lite/` stands, and
  `AGENTS.md` equals its installed text with the block's lines removed (`_without_block`, as
  `test_project_uninstall_removes_the_plugin_and_the_block` reads it), the seeded operator text
  intact in it. Behavior: SPEC.md, Deployed Surfaces —
  Install destination, Shipped files, Plugins, Installed tree, Uninstall — and Agents File, for an
  a0lite project install. Tier: integration, through `install` and `uninstall`. Oracle: SPEC's
  layout and markers; the resource file and the harness's own value for the copied bytes and the
  printed sentence; the seeded text for the agents file; `__version__`, the version's one home.
  The scratch directory's `.gitignore` is
  `test_project_install_prepares_a_self_ignoring_scratch_directory`'s to pin. Setup: a fresh project of its own; `test_opencode_install_includes_its_snippets_in_the_justfile`'s
  project is opencode's and stays so. It fails on a plugin written at `plugins/devpro/`, on a
  missing or unmarked `plugin.json` (which uninstall would then not find), on a guardrail or capture
  copied for a0lite, and on an uninstall that misses the a0lite tree.

