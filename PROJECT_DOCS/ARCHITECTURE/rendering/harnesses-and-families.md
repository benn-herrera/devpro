# Harnesses and families

A harness is a `Harness` dataclass (`devpro/harness.py`) holding everything that differs between
harnesses: the seven harness strings, typed `HarnessText` — `HarnessText.MCP_TOOL_PREFIX` among
them, `mcp__plugin_{plugin}_kbase__` under claude, `mcp_kbase_` under mage and `kbase_` under
opencode, a server tool's offered name being that prefix plus the tool's own, and empty under
a0lite, which has no MCP client — the one harness string a harness may leave empty, and a render
under a harness that leaves it so is refused where a definition it ships names an MCP tool, the
fill refusing, naming the definition and the harness (Placeholders) —, `display_name`, the
harness's name in prose, lowercase (`claude code`, `opencode`, `mage`, `a0lite`) and refused
otherwise, and
`scratch_rule` and `memory_file`, the agents file's rule for where scratch goes and its name for the
operator's own instructions file (Placeholders); the ten
harness-specific paragraphs, typed `OptionalHarnessText` — `recipe_rule`, `kbase_project_rule`
(supplied under mage alone, whose server is started `--project-dir-required`), `tools_reload_rule` (supplied under claude alone: the sentence the
`kbase` skill entry file and installation reference carry),
`side_by_side_rule` (supplied under opencode alone, in its own
paragraph of that reference), `agents_path` (supplied under claude and a0lite: the sentence the
`development` skill's body carries naming the plugin's agents directory, `.claude/skills/devpro/agents/`
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one, and under a0lite
`.a0lite/plugins/devpro/devpro/agents/`, which no a0lite surface lists),
`cold_read_rule` (the `development` skill's bullet on how a cold reader is run, supplied under every
harness, a0lite's stating that no cold read runs there and the section's reads are skipped: claude's is `harness.COLD_READ_SCRIPT_RULE`, the bullet for a harness whose install runs
`cold-read.sh`, opencode's that constant with a sentence of its own appended, and mage's its own
value in `devpro/harnesses/mage.py`), `read_before_edit_rule` (the *Parallel Execution* paragraph
before the section's list, supplied under every harness but claude as
`harness.READ_BEFORE_EDIT_PARAGRAPH`; claude, whose edit tools refuse to edit a file the session has
not read, supplies none), `dispatch_form_rule` (the `development` skill's bullet on the form a
dispatched brief and a follow-up take under that harness, supplied under every harness as its own
module's `_DISPATCH_FORM_RULE` in `devpro/harnesses/`, and each sentence more than one of them
holds one constant of `harness.py`), `dispatch_launch_rule` (the `development` skill's bullet on how
a dispatched agent is started, supplied under a harness whose dispatch is a command its session
runs: under
a0lite alone, as `devpro/harnesses/a0lite.py`'s `_DISPATCH_LAUNCH_RULE`, the command line that
starts a dispatched agent as a child a0lite process) and `edit_tools_rule` (the agents file's *Coding* bullet that files are
created and changed only with the edit and write tools, its exemptions with it,
`harness.EDIT_TOOLS_RULE`, supplied under every harness with edit and write tools of its own);
the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered
tools list then omits, and a render refuses an agent whose restricted list is left empty; a0lite
spells every `Tool` its terminal reaches as `terminal`, so no agent's list is left empty, and its
frontmatter emitter writes neither a tools line nor a model line), the
model shape it accepts where it takes model settings (`model_pattern` and `model_shape`), the text
`inherit` renders as (`inherit_text`), whether a bare category
spec is the whole map (`bare_category_spec_is_all`), and `definition_form`, where a definition's
metadata goes. `definition_form` is exactly one of two values, so a harness with both or neither is
not representable and nothing checks for one: a `FrontmatterForm`, the emitter of the agent
fields and document fields between the frontmatter fences (every harness but opencode), or a `HarnessFile`, the
registry builder (opencode). Under opencode a definition's metadata is not frontmatter: the harness
renders one registry, `registry.json`, from the same `AgentFields` the frontmatter emitters read,
and a copied entry, `index.ts`, registers the plugin's bodies from it at run time. Opencode has no
directory layout that holds a plugin in one directory under prefixed names; an opencode plugin module's transforms
do. The registry's layout is `devpro/harnesses/opencode.py`'s, the wire format it owns, and the
entry parses nothing but JSON; `render.py` hands the builder a general-form list of what it
rendered (`ShippedDefinition`: name, reference, kind, output path, filled
description, and `AgentFields` for an agent) and shapes no harness's wire format. Under opencode
`render._comment_banner` replaces the frontmatter for every output, a definition's own included.

A harness's `kbase` MCP entry is a builder (`McpEntryBuilder`) that takes the command. Claude and mage hand theirs to `harness.mcp_json`, which
makes `.mcp.json`, a `HarnessFile` owned by `kbase`; opencode's registry builder calls its own for
the record `registry.json` carries (Install, Plugins).

The remaining fields: `reload_rule`, the sentence an install prints after writing the plugin
(Install, Renders and copies), supplied under claude and a0lite — under a0lite the one SPEC.md,
Deployed Surfaces, Install destination states — and empty elsewhere; each is a `clauses` constant,
`RELOAD_RULE_CLAUDE` and `RELOAD_RULE_A0LITE`, that the `guide` skill's installation reference
carries as written in every harness's render, so it is no placeholder: one would fill with the
rendering harness's own sentence, and under a0lite repeat the guide's a0lite section; `guardrail`
(`GuardrailHook` or `None`), the hook script and the registration file beside it that a claude
install writes (Install); `rendered_files` (`HarnessFile`), the harness-rendered files beside the
definitions, each with a `marker` and an optional `owner` — the plugin manifest,
`harness.PLUGIN_MANIFEST`, one value claude and mage share, version included, and `.mcp.json`;
a0lite's own `plugin.json` (`devpro/harnesses/a0lite.py`), its `name` `devpro/{plugin}`, with a
title, a description and the version, and no `a0lite` version requirement;
`plugin_dir`, the path below the harness directory the install product is written into
(`skills/{plugin}` under claude, `plugins/{plugin}` under opencode, `plugins/devpro/{plugin}` under
a0lite, whose plugins sit at `plugins/<author>/<repo>/`; empty under mage, so its install
directory is the harness directory); `reference_prefix`, put before a definition's name wherever
definition text names it (`{plugin}:` under claude and mage, `{plugin}-` under opencode and a0lite);
`project_harness_dir` (`{plugin}` under mage); `entry_resource`, the resource that registers the plugin
and is copied at user level too (opencode's `index.ts`; empty elsewhere); `user_plugin_shadows`,
whether a user-level install's plugin loads in place of a project's of its name (claude alone); `default_category_spec`, the default category spec, used when the devpro settings file
supplies none (`None`: the family's map; opencode's and a0lite's are `inherit` and mage's is `*=inherit`, read by
`build_render`); and
`plugin_parent_dir`, a harness-directory plugin's trailing path of the directory its plugins sit in (`Mage/Skills`;
empty otherwise), by which install target detection knows a target that is such a
plugin's harness directory. Whether a harness is a harness-directory plugin is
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
`name_is_reference`, true where a definition's frontmatter `name` is its reference rather than its
bare name, for both kinds whose frontmatter carries a `name`, a skill and an agent: under a0lite,
whose skill listing shows a skill's `name` as its title and whose dispatch names an agent by its
reference, so the name a session reads in an agent file is the one its dispatch carries.

The values that vary by plugin are templates over `{plugin}`: `plugin_dir`,
`reference_prefix`, `mcp_tool_prefix`, and each rendered file's and the registry's `marker`; mage's
`project_harness_dir` is the constant `devpro`.
`Harness.bound(plugin_name)` fills them once with `str.replace`, not `str.format`, and takes the name
as a string, so a harness stays a value that knows no member lists and `harness.py` never
imports `components.py`. `Render.harness` is the harness as given, templates unfilled;
`Render.bound_harness`, a `functools.cached_property`, is that harness bound to the render's plugin,
and a reader that needs a bound value reads it there. Binding again starts from the templates, so a
bound harness never holds another binding's values. Harness detection
(`install_target._detected_harness`) reads only plugin-independent values, so it runs before
binding. The manifest's `name`, both prefixes, the install directory and the MCP prefix are each derived from the
plugin's name. `bare_category_spec_is_all` differs between claude and
opencode, as the harness strings above do: opencode holds `True`,
with `inherit_text` empty; claude holds `False`,
`inherit_text` `inherit`, and refuses a bare category spec as no `<glob>=<model>` entry. Mage reads the shared
frontmatter emitter (`agent_frontmatter`) and recipe rule (`FOREGROUND_RECIPE_RULE`) from
`harness.py`, and holds claude's other assumed values (model pattern, aliases, tool spellings) as
copies it may revise independently.

**Plugins.** The selection is one module, `devpro/components.py`: the member lists of the optional
components and the required set — every discovered definition no component names — with `ships(name)`.
`selection()` validates a list against `discover()`, as a family is against its categories, and
`build_render` calls it for every render. It is imported by `context` beside `harness.py` and
`family.py`. The selection is a selection of definitions and no profile of its own.

A family is a
`Family` dataclass (`devpro/family.py`) holding the category map and the tuning text by anchor. An
instance is one module, in `devpro/harnesses/` or `devpro/families/`,
defining `HARNESS` or `FAMILY`, with no class in it. A harness or family is registered by its module existing, with no
list to keep: a registry that could fall out of step with the modules is not representable.
`loading.load` reads the modules of a package in name order and
keys each by its module name with `_` read as `-` (`gemma_4.py` is `gemma-4`). The constructor is
the validator: an instance missing a field, or a family not staffing exactly the six categories,
fails at import. The `Render` record (`devpro/context.py`) carries the harness, the selection, the family,
the invocation's category map and the pins its shipped agents carry, and, seated for a definition,
that definition's category and pin. It resolves a category to its rendered model text, the seated
definition to its model and tuning member, and an anchor to its tuning text: a category whose text
is `inherit` becomes `inherit_text`. The
map's suppliers, in the order `build_render` applies them:

1. the devpro settings file's `[<harness>.model-map]` table for the harness — its keys, one
   `"<glob>" = "<model>"` entry each under the grammar; read and validated by
   `devpro/context.py` with `tomllib`.
2. the harness's `default_category_spec` — the bare reading's remaining home (a non-empty value
   holding neither `=` nor `,` is the whole map where the harness reads it so), where the harness
   declares one.
3. the family's own map.

The read that validates the `[<harness>.model-map]` table also validates the harness's
`[<harness>.agent-pins]` table, which supplies no map: each value a model string,
promoted to `{ primary = <model> }`, or an inline table naming `primary` or `step-down` or both.
The pins apply after the category map is resolved — from any of the three suppliers: each pin's
glob is matched against the discovered agent definitions'
names, and the values a render's agents carry are resolved per definition at the seat — the render
seated for a definition holds that definition's pins, so its model is the `primary` pin's rendered
text — the harness's inherit text where the pin is `inherit` — and its tuning member the
`primary` pin's value, each falling back to the category map's member where the entry names none;
its step-down model is `Render.step_down_model` (below). A `primary` pin counts as reachable
for the family's member-scoped tuning: the reachability check's reachable set is the family's
members, the category map's and the `primary` pins'.

`Render` carries the selection — the plugin and the components turned on — and `Render.bound_harness`
binds the harness to the plugin, so the bound values a render reads are always its own and no
mismatch is representable. `build_render(…, components=)` validates
every member name against `discover()`, because a misspelled
member would otherwise drop out of the contents SPEC states and nothing else would
notice. The selection's `ships(name)` is the one filter.
`Render.step_down_model` is the step-down model text: for a definition that declares a category, its
`step-down` pin's rendered text where its pin names one, else its own discipline's mechanical
member's rendered text — `stem-mechanical` for a category beginning `stem-`, `comm-mechanical` for
one beginning `comm-`; for a definition that declares none, both disciplines' as
`stem-mechanical=<text>, comm-mechanical=<text>`. A side whose text is the harness's `inherit_text`
— a `step-down` pin of `inherit` included — is omitted, and the value is empty — the placeholder's paragraph drops —
where every side is. It is one of three values behind the `tun` placeholders (Placeholders). The
other two are `Render.step_down_model_term` and `Render.step_down_application_term`, the words
`step-down model` and `step-down application` where the harness's `takes_model_settings` holds and
the empty string where it is false; those two properties are the one home of the words the
`development` skill renders.
