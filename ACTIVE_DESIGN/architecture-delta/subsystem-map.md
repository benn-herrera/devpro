# [Subsystem Map](../../PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```
  and replaces the install directory wholesale; `install_base.py` holds what the install modules share (the package and checkout
  paths, the kb-tools package paths, the path checks, UTF-8 text reading and the report of what an
```

**Becomes:**

```
  and replaces the install directory wholesale; `install_base.py` holds what the install modules share and nothing outside them
  reads (the kb-tools package paths, UTF-8 text reading and the report of what an
```
