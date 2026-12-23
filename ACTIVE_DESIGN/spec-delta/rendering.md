# [Rendering](../../PROJECT_DOCS/SPEC/rendering.md)

**As it stands:**

```
A harness declares the
  model shape a rendered model must have — a model outside it fails rendering before anything is
  written, naming the category, or the agent and the pin's slot (`primary` or `step-down`), the value, and the settings-file entry, the pin, the
  harness default, or the family that supplied it — and the text `inherit` renders as;
```

**Becomes:**

```
Every harness declares the text `inherit` renders as, and a harness that takes model settings
  also declares the model shape a rendered model must have — a model outside it fails rendering
  before anything is written, naming the category, or the agent and the pin's slot (`primary` or
  `step-down`), the value, and the settings-file entry, the pin, the harness default, or the family
  that supplied it; a harness that takes none declares no model shape, and refuses every setting
  that names a model (below);
```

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

**As it stands:**

```
a0lite reads no model per agent, and a dispatch that chooses one names it on the child's command
  line (SPEC.md, Deployed Surfaces, Shipped files).
```

**Becomes:**

```
a0lite reads no model per agent, and a dispatch that chooses one names it on the child's command
  line (SPEC.md, Deployed Surfaces, Shipped files). Under a0lite no devpro setting names a model:
  a category map holding a member other than `inherit`, and an agent pin holding a value other
  than `inherit` in either slot, `primary` or `step-down`, are refused before anything is written,
  the refusal naming the harness, the value, the category or the agent and the pin's slot, and
  what supplied it. Nor does the `development` skill rendered for a0lite name a step-down model or
  how a mechanical dispatch gets one: under a0lite a dispatch runs on the session's model, or on
  one the session chooses for that dispatch.
```

