# [Installed tree](../../PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)

**As it stands:**

```
`.mcp.json` under claude and mage, `registry.json` under opencode, and under claude the guardrail
registration — carries no banner;
```

**Becomes:**

```
`.mcp.json` under claude and mage, `registry.json` under opencode, `plugin.json` under a0lite, and
under claude the guardrail registration — carries no banner;
```

**As it stands:**

```
`"plugin": "devpro"` in `registry.json`, and `no readable script at` in
`hooks/hooks.json`.
```

**Becomes:**

```
`"plugin": "devpro"` in `registry.json`, `"name": "devpro/devpro"` in a0lite's `plugin.json`, and
`no readable script at` in `hooks/hooks.json`.
```

**As it stands:**

```
A project install of a nested plugin — claude's, or opencode's — prepares it:
```

**Becomes:**

```
A project install of a nested plugin prepares it:
```

**As it stands:**

```
skill, and under opencode `<plugin>-<name>`, the id the registry registers it under;
```

**Becomes:**

```
skill, under opencode `<plugin>-<name>`, the id the registry registers it under, and under a0lite
`<plugin>-<name>`, the title its skill listing shows and the name its agent is dispatched by;
```

**As it stands:**

```
A project's agents file is named `AGENTS.md` under claude and
opencode, and `CLAUDE.md` under mage
```

**Becomes:**

```
A project's agents file is named `AGENTS.md` under every
harness but mage, and `CLAUDE.md` under mage
```

**As it stands:**

```
Under claude and mage every file directly under `agents/` matching `*.md` whose definition is an
agent is a dispatchable agent definition, without exception. Its frontmatter carries the dispatch
fields the harness reads, each in that harness's spelling: `name`, `description` and, unless its
model renders empty, `model`.
```

**Becomes:**

```
Under every harness but opencode every file directly under `agents/` matching `*.md` whose
definition is an agent is a dispatchable agent definition, without exception, under a0lite
dispatched as Shipped files states. Its frontmatter carries the dispatch fields the harness reads,
each in that harness's spelling: `name`, `description` and, unless its model renders empty,
`model`; under a0lite `name` and `description` alone.
```

