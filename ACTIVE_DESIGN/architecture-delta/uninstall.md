# [Uninstall](../../PROJECT_DOCS/ARCHITECTURE/install/uninstall.md)

**As it stands:**

```
tree; `--harness` narrows those to the one it names.
```

**Becomes:**

```
tree; `--harness` narrows those to the one it names. Where the target is the home directory, a
harness whose `user_level` is false is not resolved, since it has no installed tree there and
resolving it would refuse; with `--harness` naming it the run reports
`not installed: <target> — nothing removed`.
```

