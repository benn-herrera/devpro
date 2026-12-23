# [Uninstall](../../PROJECT_DOCS/ARCHITECTURE/install/uninstall.md)

**As it stands:**

```
Where the target is the home directory, a
harness whose `user_level` is false is not resolved, since it has no installed tree there and
resolving it would refuse; with `--harness` naming it the run reports
`not installed: <target> — nothing removed`.
```

**Becomes:**

```
A harness that `install_target.takes_install_at` refuses at the
target (Install entry) is not resolved, since it has no installed tree there and resolving it
would refuse, and the run goes on to the other harnesses' trees; with `--harness` naming it the run
reports `not installed: <target> — nothing removed`.
```
