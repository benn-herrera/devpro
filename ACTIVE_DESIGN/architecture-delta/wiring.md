# [Wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md)

**As it stands:**

```
carries the profiler's eleven hook entries
beside the guardrail's and the reminder's, each running
```

**Becomes:**

```
carries the profiler's eleven hook entries
beside the reminder's, each running
```

**As it stands:**

```
a `PreToolUse` matcher group of its own beside the guardrail's, `matcher "Agent"`, synchronous —
```

**Becomes:**

```
a `PreToolUse` matcher group of its own, `matcher "Agent"`, synchronous —
```

**As it stands:**

```
The wiring is data in the harness module, not a new mechanism, and no
entry is gated on the install-time probe.
```

**Becomes:**

```
The wiring is data in the harness module, not a new mechanism.
```

