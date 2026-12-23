# [Plugins](../../PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md)

**As it stands:**

```
Every harness carries every
definition of the plugin's set, the named components included.
```

**Becomes:**

```
Every harness carries every
definition of the plugin's set, the named components included, with one exception: a0lite has no
MCP client, so an install or render under a0lite that turns the kbase component on is refused with
nothing written, the refusal naming the harness and the component.
```

**As it stands:**

```
nests in the project (claude, opencode) writes one;
```

**Becomes:**

```
nests in the project writes one;
```

**As it stands:**

```
`.claude/skills/devpro/skills/kbase/kb-tools/runner-snippets/`; under opencode, the same below
`.opencode/plugins/devpro/`).
```

**Becomes:**

```
`.claude/skills/devpro/skills/kbase/kb-tools/runner-snippets/`; under opencode, the same below
`.opencode/plugins/devpro/`; under a0lite, below `.a0lite/plugins/devpro/devpro/`).
```

