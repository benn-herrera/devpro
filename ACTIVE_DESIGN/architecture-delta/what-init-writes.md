# [What `init` writes](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/what-init-writes.md)

**As it stands:**

```
`init claude` writes the repository's rendered skill and its
`.claude/settings.json`, merging the nine entries through `hooks.merge_hooks` — the `PreToolUse`
one `matcher "Agent"` with no `async`, as the plugin's is, the other eight `matcher "*"` and
`async: true`: each command runs
`profiler capture claude` on the committed wrapper, `hooks.HOOK_COMMAND`.
```

**Becomes:**

```
`init claude` writes the repository's rendered skill and its
`.claude/settings.json`, merging the eleven entries through `hooks.merge_hooks`, each as the
plugin registers it ([wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)) and
each command run on the committed wrapper — `hooks.HOOK_COMMAND` for the eight captures.
```

