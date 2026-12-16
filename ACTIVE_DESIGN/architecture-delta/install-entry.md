# [Install entry](../../PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**As it stands:**

```
install is user-level; `cli.py` passes the harness directory to `install`, which computes
```

**Becomes:**

```
install is user-level. Both routes into the install call one per-harness step in `install.py`:
`install_selected`'s loop over the harnesses the settings file names, and `cli.py`'s single-harness
path, the resolution above. The step is given the harness's name, or none where
`resolve_install_target` infers it; the harness's settings entry, absent where no settings file names
the harness; and the caller's render builder, a callable taking the harness's name, its settings
entry and its component list, since the render is tuned from the command's own arguments, which
`cli.py` holds. The step resolves the target, chooses the component list, has the builder build the
render and runs `preflighted_install`. `install_selected` alone names the harness in a refusal,
as `harness '<name>':`, and hands every harness installing into one project root the same store
rename, so a run renames a project's stores once. The step passes the harness directory to
`install`, which computes
```

