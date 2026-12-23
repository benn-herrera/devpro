# [Surfaces and layout](../../PROJECT_DOCS/SPEC/deployed-surfaces/surfaces-and-layout.md)

**As it stands:**

```
The supported harnesses are `claude` (Claude Code), `opencode` and `mage` (Mage, an agent harness);
`--harness` takes these names.
```

**Becomes:**

```
The supported harnesses are `claude` (Claude Code), `opencode`, `mage` (Mage, an agent harness) and
`a0lite` (Agent Zero Lite); `--harness` takes these names.
```

**As it stands:**

```
Under claude and mage a skill entry file's frontmatter is `name` and
`description`, the two fields every harness reads;
```

**Becomes:**

```
Under every harness but opencode a skill entry file's frontmatter is `name` and
`description`, the two fields every harness reads — under a0lite its `name` is the skill's
reference, `<plugin>-<name>`, since a0lite's skill listing shows that field as the skill's title;
```

**As it stands:**

```
probe, succeeds; under opencode `registry.json` (Shipped
files).
```

**Becomes:**

```
probe, succeeds; under opencode `registry.json`; under a0lite `plugin.json`, a0lite's plugin
manifest (Shipped
files).
```

