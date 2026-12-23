# [Write Safety](../../PROJECT_DOCS/SPEC/write-safety.md)

**As it stands:**

```
No install writes `.claude/settings*`, `opencode.json` or `opencode.jsonc`.
```

**Becomes:**

```
No install writes a harness's own settings or configuration files, at project or user level.
```

