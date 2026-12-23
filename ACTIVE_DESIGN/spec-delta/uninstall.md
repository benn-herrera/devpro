# [Uninstall](../../PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md)

**As it stands:**

```
under claude and mage, `registry.json` under opencode — or where its install directory is a
symlink, which is refused below.
```

**Becomes:**

```
under claude and mage, `registry.json` under opencode, `plugin.json` under a0lite — or where its
install directory is a symlink, which is refused below.
```

**As it stands:**

```
`--harness` narrows the
run to that harness. An uninstall whose target is the home directory finds no a0lite tree there,
a0lite having no user-level install; with `--harness=a0lite` it reports
`not installed: <target> — nothing removed`.
```

**Becomes:**

```
`--harness` narrows the
run to that harness. An uninstall whose target is the home directory, or would put a0lite's
harness directory at or inside `~/.a0lite`, finds no a0lite tree there, a0lite taking no install
there, and uninstalls the other harnesses' trees it finds; with `--harness=a0lite` it reports
`not installed: <target> — nothing removed`.
```

**As it stands:**

```
`AGENTS.md` on a claude or opencode project install,
```

**Becomes:**

```
`AGENTS.md` on a project install of a nested plugin,
```

**As it stands:**

```
project's `AGENTS.md` that claude and opencode project installs share
```

**Becomes:**

```
project's `AGENTS.md` that every project install of a nested plugin shares
```

