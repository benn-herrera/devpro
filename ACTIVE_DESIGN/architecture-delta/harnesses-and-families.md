# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
`mcp__plugin_{plugin}_kbase__` under claude, `mcp_kbase_` under mage and `kbase_` under
opencode, a server tool's offered name being that prefix plus the tool's own, `display_name`, the
harness's name in prose, lowercase (`claude code`, `opencode`, `mage`) and refused otherwise, and
```

**Becomes:**

```
`mcp__plugin_{plugin}_kbase__` under claude, `mcp_kbase_` under mage and `kbase_` under
opencode, a server tool's offered name being that prefix plus the tool's own, and empty under
a0lite, which has no MCP client — the one harness string a harness may leave empty, and a render
under a harness that leaves it so is refused where it turns on the component `harness.KBASE_OWNER`
belongs to, naming the harness and the component —, `display_name`, the
harness's name in prose, lowercase (`claude code`, `opencode`, `mage`, `a0lite`) and refused
otherwise, and
```

**As it stands:**

```
(supplied under mage alone, whose server is started `--project-dir-required`), `reload_rule`
(supplied under claude alone: the sentence a claude install prints and the `guide` skill's
installation reference carries), `tools_reload_rule`
```

**Becomes:**

```
(supplied under mage alone, whose server is started `--project-dir-required`), `tools_reload_rule`
```

**As it stands:**

```
`agents_path` (supplied under claude alone: the sentence the
`development` skill's body carries naming the plugin's agents directory, `.claude/skills/devpro/agents/`
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one),
```

**Becomes:**

```
`agents_path` (supplied under claude and a0lite: the sentence the
`development` skill's body carries naming the plugin's agents directory, `.claude/skills/devpro/agents/`
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one, and under a0lite
`.a0lite/plugins/devpro/devpro/agents/`, which no a0lite surface lists),
```

**As it stands:**

```
`cold_read_rule` (the `development` skill's bullet on how a cold reader is run, supplied under every
harness:
```

**Becomes:**

```
`cold_read_rule` (the `development` skill's bullet on how a cold reader is run, supplied under every
harness but a0lite, which supports no cold read:
```

**As it stands:**

```
before the section's list, supplied under opencode and mage, both as
`harness.READ_BEFORE_EDIT_PARAGRAPH`;
```

**Becomes:**

```
before the section's list, supplied under every harness but claude as
`harness.READ_BEFORE_EDIT_PARAGRAPH`;
```

**As it stands:**

```
supplied under every harness as its own
module's `_DISPATCH_FORM_RULE`: `devpro/harnesses/claude.py`'s, `opencode.py`'s and `mage.py`'s);
```

**Becomes:**

```
supplied under every harness as its own
module's `_DISPATCH_FORM_RULE` in `devpro/harnesses/`, a0lite's giving the command line that starts
a dispatched agent as a child a0lite process — a model the dispatch chooses passed as a0lite's two
config keys, `provider` and `model`, split at the first `/` from the one `<provider>/<model id>`
string the a0lite profile's `model_pattern` accepts — and the sentences two of them hold in common each one
constant of `harness.py`) and `edit_tools_rule` (the agents file's *Coding* bullet that files are
created and changed only with the edit and write tools, its exemptions with it,
`harness.EDIT_TOOLS_RULE`, supplied under every harness but a0lite, whose one tool is its terminal);
```

**As it stands:**

```
the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered
tools list then omits, and a render refuses an agent whose restricted list is left empty), the
```

**Becomes:**

```
the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered
tools list then omits, and a render refuses an agent whose restricted list is left empty; a0lite
spells every `Tool` its terminal reaches as `terminal`, so no agent's list is left empty, and its
frontmatter emitter writes neither a tools line nor a model line), the
```

**As it stands:**

```
fields and document fields between the frontmatter fences (claude, mage),
```

**Becomes:**

```
fields and document fields between the frontmatter fences (every harness but opencode),
```

**As it stands:**

```
renders one registry, `registry.json`, from the same `AgentFields` the claude and mage emitters read,
```

**Becomes:**

```
renders one registry, `registry.json`, from the same `AgentFields` the frontmatter emitters read,
```

**As it stands:**

```
The remaining fields: `guardrail`
```

**Becomes:**

```
The remaining fields: `reload_rule`, the sentence an install prints after writing the plugin
(Install, Renders and copies), supplied under claude and a0lite — under a0lite the one SPEC.md,
Deployed Surfaces, Install destination states — and empty elsewhere; each is a `clauses` constant,
`RELOAD_RULE_CLAUDE` and `RELOAD_RULE_A0LITE`, that the `guide` skill's installation reference
carries as written in every harness's render, so it is no placeholder: one would fill with the
rendering harness's own sentence, and under a0lite repeat the guide's a0lite section; `guardrail`
```

**As it stands:**

```
`harness.PLUGIN_MANIFEST`, one value claude and mage share, version included, and `.mcp.json`;
```

**Becomes:**

```
`harness.PLUGIN_MANIFEST`, one value claude and mage share, version included, and `.mcp.json`;
a0lite's own `plugin.json` (`devpro/harnesses/a0lite.py`), its `name` `devpro/{plugin}` — its
builder refusing a plugin name that is not a lowercase Python identifier, since a0lite imports the
plugin as `plugins.devpro.{plugin}` — with a title, a
description and the version, and no `a0lite` version requirement;
```

**As it stands:**

```
(`skills/{plugin}` under claude, `plugins/{plugin}` under opencode; empty under mage, so its install
directory is the harness directory);
```

**Becomes:**

```
(`skills/{plugin}` under claude, `plugins/{plugin}` under opencode, `plugins/devpro/{plugin}` under
a0lite, whose plugins sit at `plugins/<author>/<repo>/`; empty under mage, so its install
directory is the harness directory);
```

**As it stands:**

```
(`{plugin}:` under claude and mage, `{plugin}-` under opencode);
```

**Becomes:**

```
(`{plugin}:` under claude and mage, `{plugin}-` under opencode and a0lite);
```

**As it stands:**

```
opencode's is `inherit` and mage's is `*=inherit`
```

**Becomes:**

```
opencode's and a0lite's are `inherit` and mage's is `*=inherit`
```

**As it stands:**

```
Whether a harness is a harness-directory plugin is
`Harness.is_harness_dir_plugin`, `user_harness_dir == "."`.
```

**Becomes:**

```
Whether a harness is a harness-directory plugin is
`Harness.is_harness_dir_plugin`, `user_harness_dir == "."`. Three further fields:
`user_level`, false where the harness takes no user-level install, so a home-directory target is
refused for it and neither home detection, own-directory matching nor the user-level plugin refusal
reads its `user_harness_dir`, which stays the prose value naming where the operator's own
instructions sit (`~/.a0lite/config/.a0lite`); `instance_home`, a directory the harness owns that
no install of it writes into (`~/.a0lite`), a harness directory there or below it refused; and
`skill_name_is_reference`, true where the harness's skill listing shows a skill's frontmatter
`name` as its title, so a skill entry file's `name` is its reference rather than its bare name.
```

