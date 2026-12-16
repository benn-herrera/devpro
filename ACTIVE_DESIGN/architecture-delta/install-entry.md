# [Install entry](../../PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**As it stands:**

```
install is user-level; `cli.py` passes the harness directory to `install`, which computes
```

**Becomes:**

```
install is user-level. Both routes into the install call one per-harness step,
`install.install_for_harness`: `install_selected`'s loop over the harnesses the settings file names,
and `cli.py`'s single-harness path, the resolution above. The render builder is the caller's, since
the render is tuned from the command's own arguments. The step resolves the target, chooses the
component list, has the builder build the render and runs `preflighted_install`. `install_selected`
alone names the harness in a refusal, as `harness '<name>':`, and hands every harness installing
into one project root the same store rename, so a run renames a project's stores once. The step
passes the harness directory to `preflighted_install`, whose scratch run hands `install` the scratch
copy to write and the real harness directory as `real_harness_dir`. `install` computes
```
