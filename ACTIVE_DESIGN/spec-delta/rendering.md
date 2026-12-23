# [Rendering](../../PROJECT_DOCS/SPEC/rendering.md)

**As it stands:**

```
rendering leaves the definition without a model line.
```

**Becomes:**

```
rendering leaves the definition without a model line, and under a0lite no definition carries one:
  a0lite reads no model per agent, and a dispatch that chooses one names it on the child's command
  line (SPEC.md, Deployed Surfaces, Shipped files).
```

**As it stands:**

```
mage `<plugin>:<name>` for an agent, a command or a skill, and under opencode `<plugin>-<name>`.
```

**Becomes:**

```
mage `<plugin>:<name>` for an agent, a command or a skill, and under opencode and a0lite
`<plugin>-<name>`.
```

