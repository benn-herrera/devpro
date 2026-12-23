# [Placeholders](../../PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**As it stands:**

```
`kbase_project_rule` (how a kbase session locates its project where the server serves many),
`reload_rule` (what to do when an install's agents are not offered, in its own paragraph of the
`guide` skill's installation reference), `tools_reload_rule` (what to do when an install's `kbase`
```

**Becomes:**

```
`kbase_project_rule` (how a kbase session locates its project where the server serves many),
`tools_reload_rule` (what to do when an install's `kbase`
```

**As it stands:**

```
`tech-writer`'s *Parallel Execution* section) and `dispatch_form_rule` (the dispatch form a
```

**Becomes:**

```
`tech-writer`'s *Parallel Execution* section), `dispatch_form_rule` (the dispatch form a
```

**As it stands:**

```
*Plan status* dispatch-note bullet), which a
harness supplies as text or as the empty string,
```

**Becomes:**

```
*Plan status* dispatch-note bullet) and `edit_tools_rule` (that files are created and changed only
with the edit and write tools, a whole bullet of the agents file's *Coding* list with its nested
exemptions), which a
harness supplies as text or as the empty string,
```

**As it stands:**

```
`Harness.reference_prefix` followed by the name; the prefix is `{plugin}:` under claude and mage and
`{plugin}-` under opencode, bound to the render's plugin,
```

**Becomes:**

```
`Harness.reference_prefix` followed by the name; the prefix is `{plugin}:` under claude and mage and
`{plugin}-` under opencode and a0lite, bound to the render's plugin,
```

**As it stands:**

```
key, a reference to an undiscovered name included, is refused, naming the definition and the span.
```

**Becomes:**

```
key, a reference to an undiscovered name included, is refused, naming the definition and the span.
So is `HarnessText.MCP_TOOL_PREFIX` filling to the empty string — an MCP tool named under a harness
with no MCP client —, naming the definition and the harness: the refusal holds for whichever
definition names the tool, and is the one place a render acts on an empty prefix.
```

**As it stands:**

```
A table is the
one unit finer than a paragraph, for every placeholder that drops its paragraph whole: a paragraph every line of
which opens with `|` is a table, and where such a placeholder stands in a body row — a line below
the delimiter row — that row alone is dropped and the table stands; one in the header or the
delimiter row drops the table whole.
```

**Becomes:**

```
A table and a list are the
two units finer than a paragraph, for every placeholder that drops its paragraph whole: a paragraph every line of
which opens with `|` is a table, and where such a placeholder stands in a body row — a line below
the delimiter row — that row alone is dropped and the table stands; one in the header or the
delimiter row drops the table whole. A paragraph whose first line opens with `- ` is a list, and
its items are its lines that open with `- `, each with the lines after it up to the next; where such
a placeholder stands in an item, that item alone is dropped, its continuation and nested lines
with it, and the list stands, the paragraph going whole only where every item drops.
```

**As it stands:**

```
`TuningText`'s one member, `step_down_model`, which is `Render.step_down_model` (Harnesses and
Families).
```

**Becomes:**

```
`TuningText`'s members: `step_down_model`, which is `Render.step_down_model`, and
`step_down_model_term` and `step_down_application_term`, which are `Render`'s properties of those
names — the process's two step-down terms, or the empty string under a harness whose
`takes_model_settings` is false (Harnesses and Families). The `development` skill's two
step-down term constants hold those two placeholders, so under such a harness every *Bindable
terms* row, list item and paragraph naming either term drops.
```

**As it stands:**

```
(`step_down_model` where every side of it is omitted, Harnesses and Families), and an
```

**Becomes:**

```
(`step_down_model` where every side of it is omitted, and each step-down term under a harness that
takes no model setting, Harnesses and Families), and an
```

