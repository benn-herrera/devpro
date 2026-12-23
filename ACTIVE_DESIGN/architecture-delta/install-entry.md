# [Install entry](../../PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**As it stands:**

```
A
claude or opencode project install writes it in the project root (Agents File).
```

**Becomes:**

```
A
project install of a nested plugin writes it in the project root (Agents File).
```

**As it stands:**

```
For a harness whose `user_level` is false (a0lite) it
refuses, naming the harness, a target that is the home directory and a harness directory that is
the harness's `instance_home` or lies inside it; `_dir_inside` and `_own_dir_names` read no such
harness's `user_harness_dir`, so a home directory holding `~/.a0lite/config/.a0lite` selects no
harness for a0lite, under detection and the `detect` setting alike.
```

**Becomes:**

```
Whether a harness takes an install at a target is one predicate,
`install_target.takes_install_at`: false, for a harness whose `user_level` is false (a0lite), at a
target that is the home directory and at one whose harness directory, as `resolve_install_target`
resolves it, is the harness's `instance_home` or lies inside it, the two compared resolved.
`resolve_install_target` refuses where it is false, naming the harness. The settings-file loop
(`install.install_selected`), the uninstall's search for installed trees and detection in the home
directory read it and pass over the harness there instead, so a home directory holding
`~/.a0lite/config/.a0lite` selects no harness for a0lite, under detection and the `detect` setting
alike, and no other site tests `user_level` for this.
```

