# [what-init-writes](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/what-init-writes.md#what-init-writes)

**As it stands:**

```text
`.claude/settings.json`, merging the six entries through `hooks.merge_hooks`:
```

**Becomes:**

```text
`.claude/settings.json`, merging the nine entries through `hooks.merge_hooks` — the `PreToolUse`
one `matcher "Agent"` with no `async`, as the plugin's is, the other eight `matcher "*"` and
`async: true`:
```

