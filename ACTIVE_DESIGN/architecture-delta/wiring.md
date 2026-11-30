# [wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)

**As it stands:**

```text
`harnesses/claude.py`'s `_registration_hooks` carries the profiler's six hook entries
beside the guardrail's and the reminder's: `PostToolUse`, `PostToolUseFailure`, `PreCompact`,
`PostCompact`, `SessionStart` and `SubagentStop`,
```

**Becomes:**

```text
`harnesses/claude.py`'s `_registration_hooks` carries the profiler's eight hook entries
beside the guardrail's and the reminder's: `PostToolUse`, `PostToolUseFailure`, `PreCompact`,
`PostCompact`, `SessionStart`, `Stop`, `SubagentStart` and `SubagentStop`,
```

