# [shipped-files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md#shipped-files)

**As it stands:**

```text
Six hook entries, one per
event (`PostToolUse`, `PostToolUseFailure`, `PreCompact`, `PostCompact`, `SessionStart`,
`SubagentStop`), are written into `hooks/hooks.json` on every claude project install;
```

**Becomes:**

```text
Eight hook entries, one per
event (`PostToolUse`, `PostToolUseFailure`, `PreCompact`, `PostCompact`, `SessionStart`, `Stop`,
`SubagentStart`, `SubagentStop`), are written into `hooks/hooks.json` on every claude project install;
```

