# [Install entry](../../PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**As it stands:**

```
and skips the packages, guardrail and the runner include lines, and the harness resources but the
entry that registers the plugin and the guardrail resource beside it (Install, Renders and copies).
```

**Becomes:**

```
and skips the packages, the hook registration and the runner include lines, and the harness
resources but the entry that registers the plugin (Install, Renders and copies).
```

