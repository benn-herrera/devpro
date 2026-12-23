# [Placeholders](../../PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**CODE:** `render.filled_text`'s `kept` treats a paragraph whose first line opens with `- ` as a
list: it splits the list into items at the lines that open with `- `, each item holding the lines
after it up to the next, drops each item whose source holds a placeholder in the drop-whole set
(an empty `OptionalHarnessText`, an empty `tun` value, an optional reference that does not ship),
fills the rest, and drops the paragraph only where no item stays. Tables keep their row rule, and a
paragraph that is neither keeps the whole-paragraph rule. Its docstring and
`OptionalHarnessText`'s state the list unit beside the table unit. Every bullet placeholder that
fills empty today is filled under every shipping harness, so every existing harness renders as
before.

**The MCP prefix.** `render.filled_text` refuses, raising `InputError` naming `where` and the
render's harness, a `HarnessText.MCP_TOOL_PREFIX` placeholder whose value fills to the empty string,
whichever definition holds it. `build_render`'s refusal of a selection shipping
`harness.KBASE_OWNER` under a harness whose `mcp_tool_prefix` is empty, and the sentence of its
docstring stating it, are deleted, after the new refusal is shown refusing a definition other than
`kbase`; the `KBASE_OWNER` import in `devpro/context.py` goes if nothing else there reads it. The
docstrings that state the rule — `HarnessText`'s in `devpro/vocabulary.py` and
`Harness.__post_init__`'s in `devpro/harness.py` — say a render naming an MCP tool under a harness
with an empty prefix is refused at the fill. The header comment of
`devtools/scripts/_render-slot.sh`, which turns the kbase component on where `mcp-tool-prefix` is
not empty, says it mirrors that refusal. A render that ships kbase under claude, opencode or mage
renders as before.

**The step-down terms.** Under a harness whose `takes_model_settings` is false (Harnesses and
families entry), the `development` skill's rendered text names no step-down model and no way a
mechanical dispatch gets one.
`TuningText` gains `STEP_DOWN_MODEL_TERM = "step_down_model_term"` and
`STEP_DOWN_APPLICATION_TERM = "step_down_application_term"`, and `clauses` their placeholders,
`STEP_DOWN_MODEL_TERM = "@!tun-step-down-model-term!@"` and
`STEP_DOWN_APPLICATION_TERM = "@!tun-step-down-application-term!@"`. `Render` gains the properties
`step_down_model_term` and `step_down_application_term`, beside `step_down_model`: the words
`step-down model` and `step-down application` where the harness's `takes_model_settings` holds,
and the empty string where it is false; those two properties are the one home of the words the
`development` skill renders.
`render.filled_text` fills each member from the seat's property, as it fills
`TuningText.STEP_DOWN_MODEL`, and its docstring and `TuningText`'s name them. The drop-whole set
already takes every `TuningText` member that fills empty, so `kept` does not change. In
`devpro/definitions/skills/development/skill.py`, `STEP_DOWN_MODEL_TERM` and
`STEP_DOWN_APPLICATION_TERM` take the two placeholders as their values, so every *Bindable terms*
row, list item and paragraph that interpolates either — in `SKILL.md`, and in
`references/project-setup.md`, which imports both — renders the words where the harness takes
model settings and drops where it does not. Four items change so that the drop takes the
step-down text and leaves the harness-independent rule beside it. The *Plan status* `Rating` item
becomes:

```
- Each package's `Rating` cell holds `mechanical` or `expert` alone, rated as *Dispatch* rates its
  dispatch. *Purpose:* whoever reads the table sees which work is settled and which needs judgment.
```

The *Dispatch* rating item becomes two items:

```
- Rate each dispatch mechanical or expert by what it must decide, not how much it types: mechanical
  is every edit enumerated, no design choice, no debugging; anything else is expert.
- A mechanical dispatch runs on the {STEP_DOWN_MODEL_TERM}, through the {STEP_DOWN_APPLICATION_TERM}
  where a dispatch cannot choose its model; an expert one runs on the agent's own model. *Purpose:*
  settled work costs less, and judgment keeps the model it needs.
```

The *Dispatch* plan-model item becomes:

```
- A plan states a package's rating, never its model: the model is resolved when the dispatch is
  made. *Purpose:* a model recorded in a plan is a pin the plan cannot keep current.
```

`references/project-setup.md`'s first item becomes:

```
- **Each term marked — in the *Bindable terms* table in SKILL.md's *Terms*, other than any this
  list names below.** Ask for its value; for a gate, the runner targets by name. Record every answer.
```

The sentence after *Bindable terms* naming the default step-down model drops whole under such a
harness; no other
definition text changes. a0lite's `dispatch_form_rule` names no step-down term and keeps its
sentence on the `"provider"` and `"model"` keys: they carry any model a session's dispatch chooses
for a child, a choice the user may make in the session. The `guide` skill names the step-down
model in its own prose, scoped by harness (Guide and README entry); its step-down default
paragraph holds `{clauses.STEP_DOWN_MODEL}`, which fills empty wherever every map member is
`inherit`, so under a0lite it already drops.

**TEST:**

- New `test_a_definition_naming_an_mcp_tool_needs_an_mcp_client` in `tests/render/test_render.py`:
  a probe skill whose body names `{clauses.MCP_TOOL_PREFIX}query`, filled by `render.filled_body`
  under `build_render(harness="a0lite", components="", family="claude")`, raises `InputError`
  naming `probe` and `a0lite`. Behavior: ARCHITECTURE.md, Rendering, Placeholders — an empty MCP
  tool prefix is refused at the fill, for whichever definition names the tool. Tier: unit, the
  fill's refusal. Oracle: the rule. Setup: a probe definition as
  `test_a_placeholder_drops_its_row_item_or_table_or_is_refused` builds one; that test's cases all
  render under claude, whose prefix fills, so the case stands apart rather than adding a harness
  parameter to every case there. It fails on a refusal keyed to the kbase component, which this
  probe passes, and on a fill that renders the bare tool name.
- `REFUSALS` case `kbase-under-a0lite` stays as it is: its record, now from the fill, names
  `a0lite` and the definition `kbase`.
- New `test_the_step_down_terms_render_only_where_the_harness_takes_model_settings` in
  `tests/render/test_render.py`, over the `development` skill's rendered `SKILL.md` and every file
  under its `references/`: in every slot of `SLOTS` but `a0lite`, the text of `SKILL.md` and its
  `references/`, together, holds both `step-down model` and `step-down application`, since no
  single file need hold both; in the `a0lite` slot, no file holds `step-down`, case-folded; and the
  `a0lite` slot's `SKILL.md` holds the line of the claude slot's `SKILL.md`
  that opens `- Rate each dispatch`, the line that opens ``- Each package's `Rating` cell``, and
  the line that opens `- A plan states a package's rating`, each read from the claude slot's
  render. Behavior: SPEC.md, Rendering — the `development` skill
  rendered for a0lite names no step-down model and no way a mechanical dispatch gets one — and ARCHITECTURE.md,
  Rendering, Placeholders — a step-down term drops its row, item or paragraph under a harness that
  takes no model setting. Tier: integration, on the shared renders. Oracle: SPEC's statement, and
  the claude slot's render for the lines that stay. Setup: the shared renders, no new slot. It
  fails on a fill that renders the words under a0lite; on the flag read the wrong way round, which
  drops them under claude, opencode and mage; and on a rating item that keeps its step-down
  sentence, which drops the rating rule under a0lite with it.
- New `test_the_step_down_terms_follow_takes_model_settings` in `tests/render/test_render.py`: a
  `Render` built with `harness=dataclasses.replace(claude.HARNESS, takes_model_settings=False)`,
  `plugin=selection("")`, the `claude` family and that family's own category map has
  `step_down_model_term == ""` and `step_down_application_term == ""`; the same `Render` built with
  `claude.HARNESS` unmodified has `step_down_model_term == "step-down model"` and
  `step_down_application_term == "step-down application"`. Behavior: ARCHITECTURE.md, Rendering,
  Harnesses and families — the terms are the words where the harness's `takes_model_settings` holds
  and empty where it is false. Tier: unit, two properties of a value. Oracle: the rule. Setup:
  none beyond the `Render` construction. It fails on properties keyed to the harness's name: the
  probe is still named `claude`, so such a property fills the words where the test expects none.

- Changes `test_a_placeholder_drops_its_row_or_table_or_is_refused` in
  `tests/render/test_render.py` (rename to `…_drops_its_row_item_or_table_or_is_refused`), adding three
  cases beside its table cases, all with `optional_reference('kbase')` under a claude render
  without the kbase component:
  - `list-item-drops-the-item`: a list of three items, then a paragraph; the middle item has a
    plain first line, a continuation line, and a nested `  - ` line holding the reference; expected:
    the first and third items and the paragraph, unchanged.
  - `every-item-drops-the-list`: a list whose every item holds the reference, then a paragraph;
    expected: the paragraph alone.
  - `lead-in-paragraph-drops-whole`: a paragraph whose first line is plain text, followed by
    `- ` lines, the reference in the second of them, then a paragraph; expected: the last paragraph
    alone.
  Behavior: ARCHITECTURE.md, Rendering, Placeholders — an item holding an empty-filling placeholder
  on any of its lines is dropped alone, the paragraph going only where every item drops, and a
  paragraph whose first line is no list item keeps the whole-paragraph rule. Tier: unit, tricky
  logic over the fill's paragraph structure. Oracle: the expected text written in the case from
  the rule, not from the function's output. Setup: the test's own probe definition, unchanged. It
  fails on the present whole-paragraph drop (the first case), on an item test that reads only an
  item's first line, on a drop that leaves an item's continuation or nested line behind, on one
  that leaves an empty list standing, and on a list rule applied to a paragraph that only holds
  list lines below a lead-in.

