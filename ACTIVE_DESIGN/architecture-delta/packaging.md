# [Packaging](../../PROJECT_DOCS/ARCHITECTURE/packaging.md)

**As it stands:**

```
clone, a file in a worktree. `devpro/install/install_base.py`'s `checkout_root` tests for it
```

**Becomes:**

```
clone, a file in a worktree. `devpro/identity.py`'s `checkout_root` tests for it
```

**As it stands:**

```
defined in `devpro/install/install_base.py` alone.
```

**Becomes:**

```
defined in `devpro/identity.py` alone.
```
