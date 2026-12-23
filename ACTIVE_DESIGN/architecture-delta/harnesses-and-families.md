# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
a0lite, which has no MCP client — the one harness string a harness may leave empty, and a render
under a harness that leaves it so is refused where it turns on the component `harness.KBASE_OWNER`
belongs to, naming the harness and the component —,
```

**Becomes:**

```
a0lite, which has no MCP client — the one harness string a harness may leave empty, and a render
under a harness that leaves it so is refused where a definition it ships names an MCP tool, the
fill refusing, naming the definition and the harness (Placeholders) —,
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
harness but a0lite, which supports no cold read:
```

**Becomes:**

```
`cold_read_rule` (the `development` skill's bullet on how a cold reader is run, supplied under every
harness, a0lite's stating that no cold read runs there and the section's reads are skipped:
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
`harness.EDIT_TOOLS_RULE`, supplied under every harness but a0lite, whose one tool is its terminal);
```

**Becomes:**

```
`harness.EDIT_TOOLS_RULE`, supplied under every harness with edit and write tools of its own);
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
a0lite's own `plugin.json` (`devpro/harnesses/a0lite.py`), its `name` `devpro/{plugin}` — its
builder refusing a plugin name that is not a lowercase Python identifier, since a0lite imports the
plugin as `plugins.devpro.{plugin}` — with a title, a
description and the version, and no `a0lite` version requirement;
```

**Becomes:**

```
a0lite's own `plugin.json` (`devpro/harnesses/a0lite.py`), its `name` `devpro/{plugin}`, with a
title, a description and the version, and no `a0lite` version requirement;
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
`Harness.is_harness_dir_plugin`, `user_harness_dir == "."`. Three further fields:
`user_level`, false where the harness takes no user-level install, so a home-directory target is
refused for it and neither home detection, own-directory matching nor the user-level plugin refusal
reads its `user_harness_dir`, which stays the prose value naming where the operator's own
instructions sit (`~/.a0lite/config/.a0lite`); `instance_home`, a directory the harness owns that
no install of it writes into (`~/.a0lite`), a harness directory there or below it refused; and
```

**Becomes:**

```
`Harness.is_harness_dir_plugin`, `user_harness_dir == "."`. Four further fields follow.
`user_level` is false where the harness takes no user-level install, and `instance_home` is a
directory the harness owns that no install of it writes into (`~/.a0lite`); they are the two
values `install_target.takes_install_at` reads (Install, Install entry). A harness whose
`user_level` is false runs no user-level plugin refusal, and its `user_harness_dir` is only the
prose value naming where the operator's own instructions sit (`~/.a0lite/config/.a0lite`).
`takes_model_settings` is false where no devpro setting may name a model under the harness
(a0lite), and it has two readers. `build_render`, before anything is written, refuses under it a
category map member or an agent pin, in either slot, other than `inherit`, naming the harness, the
value, the category or the agent and slot, and what supplied it. And the two step-down terms fill
empty under it, dropping every row, item and paragraph that names either (Placeholders). Such a
harness has no model shape: `model_pattern` and `model_shape` are optional, a0lite gives neither,
`Harness.__post_init__` requires both only of a harness whose `takes_model_settings` holds, and
`build_render`'s `model_pattern` checks run only for such a harness. The fourth field is
```

**As it stands:**

```
a dispatched agent as a child a0lite process — a model the dispatch chooses passed as a0lite's two
config keys, `provider` and `model`, split at the first `/` from the one `<provider>/<model id>`
string the a0lite profile's `model_pattern` accepts — and the sentences two of them hold in common each one
```

**Becomes:**

```
a dispatched agent as a child a0lite process — a model the dispatch chooses passed as a0lite's two
config keys, `provider` and `model`, split at the first `/` of its `<provider>/<model id>` name —
and the sentences two of them hold in common each one
```

**As it stands:**

```
model shape it accepts, the text `inherit` renders as (`inherit_text`), whether a bare category
```

**Becomes:**

```
model shape it accepts where it takes model settings (`model_pattern` and `model_shape`), the text
`inherit` renders as (`inherit_text`), whether a bare category
```

**As it stands:**

```
where every side is. It is the one value behind the `tun` placeholder (Placeholders).
```

**Becomes:**

```
where every side is. It is one of three values behind the `tun` placeholders (Placeholders). The
other two are `Render.step_down_model_term` and `Render.step_down_application_term`, the words
`step-down model` and `step-down application` where the harness's `takes_model_settings` holds and
the empty string where it is false; those two properties are the one home of the words the
`development` skill renders.
```

