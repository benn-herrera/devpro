# Placeholders

Rendering is string formatting with named placeholders: a body's placeholders are filled per
harness and model family, and the result is written to one file per output path (Install, Renders
and copies). It departs from plain formatting in three places.

- Filled text is not rescanned, so a family's tuning text or a harness string cannot introduce a
  further placeholder.
- A placeholder standing as its own paragraph and filled with nothing leaves no empty paragraph, so
  the dropped paragraph leaves no gap in the rendered file.
- The spelling is `@!<namespace>-<key>!@`, not Python's `{name}`. The `@!…!@` spelling predates the
  bodies being plain Python strings; it was chosen so a placeholder cannot collide with
  format-string braces or inlined JSON.

The renderer fills one closed set of placeholders, spelled by `vocabulary.hole`: `@!hrn-<key>!@`
for the seven harness strings, the `HarnessText` members, which every harness supplies (agents file
name, project harness directory, display name — the harness's name in prose, which the `development`
skill's attribution postscript names — user harness directory, MCP tool prefix, `scratch_rule`, the
agents file's rule for where scratch goes, and `memory_file`, the agents file's name for the
operator's own instructions file), and for the ten harness-specific
paragraphs, the `OptionalHarnessText` members, each
a whole rule: `recipe_rule` (the rule a dispatched agent follows running recipes),
`kbase_project_rule` (how a kbase session locates its project where the server serves many),
`tools_reload_rule` (what to do when an install's `kbase`
tools are not offered, in its own paragraph of the `kbase` skill entry file and installation
reference), `side_by_side_rule` (what to do where a claude install of any plugin the devpro project
ships also reaches an opencode session, in its own paragraph of that reference), `agents_path` (where
the plugin's agents files sit, under a project install and for the user, in the `development` skill's
`Dispatch` section), `cold_read_rule` (how a cold
reader is run, a whole bullet of the `development` skill's project-documents reference, naming
the `development` skill's script), `read_before_edit_rule` (that a file is read before it is
edited, a paragraph of its own before the list of the coder and platform-expert groups' and
`tech-writer`'s *Parallel Execution* section), `dispatch_form_rule` (the dispatch form a
dispatched brief and a follow-up take, a whole bullet of its own after the `development` skill's
*Plan status* dispatch-note bullet), `dispatch_launch_rule` (how a dispatched agent is started
under a harness whose dispatch is a command its session runs, the first bullet of the `development` skill's
*Dispatch* list, after the paragraph `agents_path` fills, so the launch sits in the section a
session about to dispatch reads) and `edit_tools_rule` (that files are created and changed only
with the edit and write tools, a whole bullet of the agents file's *Coding* list with its nested
exemptions), which a
harness supplies as text or as the empty string, an empty one dropping the paragraph it stands in —
and `@!fam-<anchor>!@` for an anchor, an `Anchor` member (`ask-vs-stipulate`, the one a definition
exposes today).
A body of any kind may carry `@!plg-name!@` (`PluginText.NAME`, filled from `ctx.plugin.name`) where
the text must spell the plugin's name, such as the mage install directory the `guide` skill's
installation reference names. It may carry `@!plg-project-wrapper!@` (`PluginText.PROJECT_WRAPPER`, filled from
`ctx.bound_harness.project_wrapper`) where the text must spell the path, relative to the project
root, of the wrapper the plugin's project install under the render's harness writes — claude's
`.claude/skills/devpro/tools/devpro.sh`.
The agents file alone also carries `@!agf-<key>!@` for its scope name and the package version. A
body of any kind may carry `@!tun-<key>!@` for a derived value, one computed from the `Render`'s
category map, the seated definition's pin and the harness rather than supplied by any of them:
`TuningText`'s members: `step_down_model`, which is `Render.step_down_model`, and
`step_down_model_term` and `step_down_application_term`, which are `Render`'s properties of those
names — the process's two step-down terms, or the empty string under a harness whose
`takes_model_settings` is false (Harnesses and Families). The `development` skill's two
step-down term constants hold those two placeholders, so under such a harness every *Bindable
terms* row, list item and paragraph naming either term drops. A body or description may carry
`@!ref-<name>!@`, spelled by `vocabulary.reference` and written in definitions as
`clauses.ref(name=…)`, for a reference to another definition. Its closed set is the shipped set,
the definitions the render's plugin carries, each filled with
`Harness.reference_prefix` followed by the name; the prefix is `{plugin}:` under claude and mage and
`{plugin}-` under opencode and a0lite, bound to the render's plugin, so a reference renders as `<plugin>:<name>` or
`<plugin>-<name>`. The map is built once per prefix and shipped set (`render._references`), not on
every fill. A plain reference to a definition outside the shipped set refuses the render, naming the
citing definition and the referent.

An **optional reference**, `@!opt-<name>!@`, spelled by `vocabulary.optional_reference` and written
`clauses.optional_ref(name=…)`, fills exactly as a plain one does where the referent ships. Where it
does not, it fills to nothing and its paragraph is dropped whole, with its blank line, as the
`tun` rule below drops one: the site is explicit, so no paragraph vanishes because of a plain
reference. It stands in a paragraph of its own, or in a table's body row, so the drop takes a
bullet or a row and not the heading or the table beside it. No definition text contains `@!` except as a placeholder.

`render.filled_text` fills a body in one pass over its paragraphs and does not rescan what it
filled, so a family's tuning text or a harness string cannot introduce a further placeholder;
`render.filled_body` runs that fill over a definition's own body, and `render.filled_description`
over its description, so the frontmatter an agent or skill renders carries the same fills (the
description is filled in `agent_fields` and `_field_lines`). A placeholder-shaped span naming no
key, a reference to an undiscovered name included, is refused, naming the definition and the span.
So is `HarnessText.MCP_TOOL_PREFIX` filling to the empty string — an MCP tool named under a harness
with no MCP client —, naming the definition and the harness: the refusal holds for whichever
definition names the tool, and is the one place a render acts on an empty prefix.
Each of four fills may leave nothing: an anchor the family does not fill, an `OptionalHarnessText`
member the harness supplies as the empty string, a derived value that is empty
(`step_down_model` where every side of it is omitted, and each step-down term under a harness that
takes no model setting, Harnesses and Families), and an
optional
reference to a definition the render does not ship. `filled_text`
drops a paragraph that fills to nothing, with its blank line. It drops a paragraph whose source
holds a `tun` placeholder that fills to nothing, an `OptionalHarnessText` placeholder that fills to
the empty string, or an optional reference that fills to nothing,
whatever else the paragraph says, so a sentence that cites the value goes with it. A table and a list are the
two units finer than a paragraph, for every placeholder that drops its paragraph whole: a paragraph every line of
which opens with `|` is a table, and where such a placeholder stands in a body row — a line below
the delimiter row — that row alone is dropped and the table stands; one in the header or the
delimiter row drops the table whole. A paragraph whose first line opens with `- ` is a list, and
its items are its lines that open with `- `, each with the lines after it up to the next; where such
a placeholder stands in an item, that item alone is dropped, its continuation and nested lines
with it, and the list stands, the paragraph going whole only where every item drops. `Render.overlay` gives an anchor's text: the family's text for
the definition's effective member — its `primary` pin where one is set, the category-mapped member
where none is — else the family-wide text, else nothing (`family.py` states
the rules for authoring one).

