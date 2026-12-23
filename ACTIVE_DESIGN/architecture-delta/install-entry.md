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
It adds the unexpanded-`~` hint to the target refusal
where the target's first component is `~`.
```

**Becomes:**

```
It adds the unexpanded-`~` hint to the target refusal
where the target's first component is `~`. For a harness whose `user_level` is false (a0lite) it
refuses, naming the harness, a target that is the home directory and a harness directory that is
the harness's `instance_home` or lies inside it; `_dir_inside` and `_own_dir_names` read no such
harness's `user_harness_dir`, so a home directory holding `~/.a0lite/config/.a0lite` selects no
harness for a0lite, under detection and the `detect` setting alike.
```

