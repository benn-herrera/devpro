# [Repo Layout](../../PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```
and the four `reference*` slots, one per harness plus gemma, `render-diff` compares against
```

**Becomes:**

```
and the `reference*` slots, one per harness plus gemma, `render-diff` compares against
```

**As it stands:**

```
and `claude/hooks/guardrail.pl` and `claude/hooks/state-table-reminder.sh`, and no `__init__.py`,
```

**Becomes:**

```
and `claude/hooks/guardrail.pl` and `claude/hooks/state-table-reminder.sh`, and
`a0lite/extensions/devpro.py` (the plugin entry, Install, a0lite entry), and no `__init__.py`,
```
