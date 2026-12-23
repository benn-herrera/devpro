# [Renders and copies](../../PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**CODE:** `Harness.harness_files`' docstring states the set the user-level plugin refusal reads:
the files every install renders, which leave out the hook registration. The property's code does
not change, and the leaf's *The user-level plugin refusal* stays true.

- `devpro/harness.py`, `harness_files`' docstring becomes:

  ```
  """Every file this harness renders beside the definitions on every install of the plugin, a
  user-level one included: its `rendered_files`, then its registry where its definition form is
  one. The hook registration, a project install's alone, is not among them."""
  ```

**TEST:** none for the docstring. Two existing tests in `tests/install/test_install.py` read each
path from its one home and keep every expectation:

- `test_opencode_user_level_install_copies_its_entry_alone` reads the user harness directory from
  `USER_HARNESS_DIRS["opencode"]`, the plugin directory from `USER_PLUGIN_DIRS["opencode"]`, and the
  resource tree from `PACKAGE_ROOT / HARNESS_RESOURCES_SOURCE`. Those three spell them today as
  `".config" / "opencode"`, `".config" / "opencode" / "plugins" / "devpro"` and
  `"harnesses" / "resources"`. The comment opening "Each harness's user harness directory" and the
  three dictionaries below it, `USER_HARNESS_DIRS`, `USER_PLUGIN_DIRS` and `PROJECT_HARNESS_DIRS`,
  move unchanged to sit above this test, so each constant stands before its first use.
- `test_a0lite_project_install_writes_its_plugin_folder` reads the resource tree from
  `PACKAGE_ROOT / HARNESS_RESOURCES_SOURCE`, in its `shipped` and its `resources` assignments.

`HARNESS_RESOURCES_SOURCE` is `devpro.install.install`'s. The two tests' diff shows path spellings
alone changed, every expected value the same; the done-line run shows they pass.
