# a0lite dispatch: the launch under *Dispatch*, the agent named by its reference

Under a0lite, the `development` skill states how to start a dispatched agent in its *Dispatch*
section, where a session about to dispatch reads, and keeps the brief's header-line form in
*Plan status* beside every other harness's. A model reading *Dispatch* alone finds the command
line there. An a0lite agent file's frontmatter `name` is the agent's reference, `devpro-<name>`,
the name a dispatch's `"devpro":{"agent":...}` must carry, as a skill's `name` already is. The
claude, opencode and mage renders do not change.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Installed tree](PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)

**As it stands:**

```
`model`. a0lite reads none of them: a dispatch names the agent by its file's name, and its
frontmatter carries `name` and `description` alone.
```

**Becomes:**

```
`model`. a0lite reads none of them: its frontmatter carries `name` and `description` alone, its
`name` the agent's reference, `<plugin>-<name>`, so the name a session reads in the agent's file is
the one its dispatch carries.
```

## ARCHITECTURE delta

### [Harnesses and families](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
operator's own instructions file (Placeholders); the nine
harness-specific paragraphs, typed `OptionalHarnessText`
```

**Becomes:**

```
operator's own instructions file (Placeholders); the ten
harness-specific paragraphs, typed `OptionalHarnessText`
```

**As it stands:**

```
not read, supplies none) and `dispatch_form_rule` (the `development` skill's bullet on the form a
dispatched brief and a follow-up take under that harness, supplied under every harness as its own
module's `_DISPATCH_FORM_RULE` in `devpro/harnesses/`, a0lite's giving the command line that starts
a dispatched agent as a child a0lite process — a model the dispatch chooses passed as a0lite's two
config keys, `provider` and `model`, split at the first `/` of its `<provider>/<model id>` name —
and the sentences two of them hold in common each one
constant of `harness.py`) and `edit_tools_rule`
```

**Becomes:**

```
not read, supplies none), `dispatch_form_rule` (the `development` skill's bullet on the form a
dispatched brief and a follow-up take under that harness, supplied under every harness as its own
module's `_DISPATCH_FORM_RULE` in `devpro/harnesses/`, and each sentence more than one of them
holds one constant of `harness.py`), `dispatch_launch_rule` (the `development` skill's bullet on how
a dispatched agent is started, supplied where no agent tool of the harness's starts one: under
a0lite alone, as `devpro/harnesses/a0lite.py`'s `_DISPATCH_LAUNCH_RULE`, the command line that
starts a dispatched agent as a child a0lite process) and `edit_tools_rule`
```

**As it stands:**

```
The fourth field is
`skill_name_is_reference`, true where the harness's skill listing shows a skill's frontmatter
`name` as its title, so a skill entry file's `name` is its reference rather than its bare name.
```

**Becomes:**

```
The fourth field is
`name_is_reference`, true where a definition's frontmatter `name` is its reference rather than its
bare name, for both kinds whose frontmatter carries a `name`, a skill and an agent: under a0lite,
whose skill listing shows a skill's `name` as its title and whose dispatch names an agent by its
reference, so the name a session reads in an agent file is the one its dispatch carries.
```

### [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**As it stands:**

```
operator's own instructions file), and for the nine harness-specific
```

**Becomes:**

```
operator's own instructions file), and for the ten harness-specific
```

**As it stands:**

```
`tech-writer`'s *Parallel Execution* section), `dispatch_form_rule` (the dispatch form a
dispatched brief and a follow-up take, a whole bullet of its own after the `development` skill's
*Plan status* dispatch-note bullet) and `edit_tools_rule`
```

**Becomes:**

```
`tech-writer`'s *Parallel Execution* section), `dispatch_form_rule` (the dispatch form a
dispatched brief and a follow-up take, a whole bullet of its own after the `development` skill's
*Plan status* dispatch-note bullet), `dispatch_launch_rule` (how a dispatched agent is started
where no agent tool of the harness's starts one, the first bullet of the `development` skill's
*Dispatch* list, after the paragraph `agents_path` fills, so the launch sits in the section a
session about to dispatch reads) and `edit_tools_rule`
```

### [Kinds](PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md)

**As it stands:**

```
the harness's agent fields, the model from `category` through the category map; under a0lite `name` and `description` alone, the model and tools written nowhere;
```

**Becomes:**

```
the harness's agent fields, `name` the agent's reference (`<plugin>-<name>`) where `Harness.name_is_reference` holds, the model from `category` through the category map; under a0lite `name` and `description` alone, the model and tools written nowhere;
```

**As it stands:**

```
`name` the skill's reference (`<plugin>-<name>`) where `Harness.skill_name_is_reference` holds;
```

**Becomes:**

```
`name` the skill's reference (`<plugin>-<name>`) where `Harness.name_is_reference` holds;
```

**As it stands:**

```
under a0lite, where `Harness.skill_name_is_reference` holds, `name` carries the skill's reference.
```

**Becomes:**

```
under a0lite, where `Harness.name_is_reference` holds, `name` carries the skill's reference. An
agent's is chosen the same way: `render.agent_fields` gives the harness's agent emitter the agent's
reference as `AgentFields.name` where that field holds; the frontmatter name is chosen once in
`render`, from the one reference it computes for a definition, and no emitter prefixes a name of
its own.
```

### [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md)

**As it stands:**

```
dispatches through its terminal as the `development` skill's dispatch-form bullet gives the command
line,
```

**Becomes:**

```
dispatches through its terminal as the `development` skill's *Dispatch* section gives the command
line,
```

## Code delta

### [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**CODE:** A new harness-specific paragraph carries a0lite's launch text in *Dispatch*. The
existing one keeps the header-line form in *Plan status*. The change also keeps the field list
in Harnesses and families true.

- `devpro/vocabulary.py`: `OptionalHarnessText` gains `DISPATCH_LAUNCH_RULE = "dispatch_launch_rule"`.
  `devpro/clauses.py` gains `DISPATCH_LAUNCH_RULE = "@!hrn-dispatch-launch-rule!@"` beside
  `DISPATCH_FORM_RULE`.
- `devpro/harness.py`: `Harness` gains `dispatch_launch_rule: str = ""`. Its comment says it is the
  `development` skill's *Dispatch* bullet on how a dispatched agent is started where no agent tool
  of the harness's starts one, after its `- `, and `""` for none.
- `devpro/harnesses/a0lite.py`: `_DISPATCH_FORM_RULE` becomes `DISPATCH_HEADER_SENTENCE`, then a
  newline and two spaces, then `NESTED_DISPATCH_SENTENCE`. That is claude's value without its
  description and follow-up sentences. A new `_DISPATCH_LAUNCH_RULE` holds the rest of the landed
  value. The landed value had `DISPATCH_HEADER_SENTENCE` between "would run as shell." and
  "Then run". That position now holds a pointer to *Plan status*, in the step that writes the
  brief. The text is otherwise unchanged apart from `<agent>`'s gloss, its optional
  `"provider"`/`"model"` keys and its brief-to-a-file step included. After the item's `- `, it
  renders as:

  ```
  An agent is dispatched as a child a0lite process started from the terminal. Write the brief,
    opening with its header line (*Plan status*), to a file in the scratch directory — inline in the
    command, its backticks and `$` would run as shell. Then run
    `$A0LITE --session= --config='{"devpro":{"agent":"<agent>"}}' message --wait "$(cat <brief file>)"`:
    `$A0LITE` the a0lite command the session's terminal carries; `--session=` left empty, so the child
    runs in a session of its own rather than this one; `<agent>` the `name` in the agent file's
    frontmatter, such as `devpro-architect`. Where the dispatch chooses the child's model, the outer JSON object
    holds it beside `"devpro"`, split at the first `/` of its `<provider>/<model id>` name into two keys:
    `{"devpro":{"agent":"<agent>"},"provider":"<provider>","model":"<model id>"}`. The command's
    output is the child's answer; a dispatch the session need not wait on runs with the terminal tool's
    `background` set, its answer arriving as a message when it ends. A dispatch takes no follow-up
    message: further work is a new dispatch whose brief carries what it needs.
  ```

  `HARNESS` sets `dispatch_launch_rule=_DISPATCH_LAUNCH_RULE`.
- `devpro/harnesses/claude.py`, `opencode.py` and `mage.py` are unchanged: none supplies a launch
  rule, and each one's `_DISPATCH_FORM_RULE` stays as it is.
- `devpro/definitions/skills/development/skill.py`: the *Dispatch* list gains
  `- {clauses.DISPATCH_LAUNCH_RULE}` as its first item, after the `{clauses.AGENTS_PATH}` paragraph
  and before the item opening "Rate each dispatch". The *Plan status* item
  `- {clauses.DISPATCH_FORM_RULE}` stays where it is.
- Rendered result under a0lite, in `skills/development/SKILL.md`:
  - The *Plan status* dispatch-form item holds the header-line sentence and the nested-dispatch
    sentence alone.
  - *Dispatch* opens with the agents-path sentence, then the launch item above as its list's first
    item.
- Rendered result under claude, opencode and mage: no change. The new item drops under the
  list-item rule, and every other value is as it was.

**TEST:**

- New `test_each_dispatch_rule_renders_in_its_development_section` in
  `tests/render/test_render.py`.
  - Steps, for each slot in `SLOTS`:
    - Take the slot's harness by `harness_named(SLOTS[slot].harness)`.
    - Take two sections of the slot's rendered `skills/development/SKILL.md`, found with
      `_development_skill`. Each section runs from the line that equals its heading exactly,
      `## Plan status` or `## Dispatch`, to the next line opening with `## `. A prefix match is
      not used: `## Dispatchability` comes before `## Dispatch`, and a prefix match would take it.
    - Assert that the harness's `dispatch_form_rule` value occurs in the `## Plan status` section.
    - Where the harness's `dispatch_launch_rule` is not empty, assert that the value occurs in the
      `## Dispatch` section.
    - Where `SLOTS[slot].harness` is `"a0lite"`, assert that the harness's `dispatch_launch_rule`
      is not empty. `Harness.__post_init__` refuses an `OptionalHarnessText` value that is not a
      string but accepts an empty one (`devpro/harness.py`, its `for part in OptionalHarnessText`
      loop). Without this assertion, an a0lite `HARNESS` missing the `dispatch_launch_rule=` wiring
      would leave the field at its `""` default. The launch item would drop, and the step above
      would be skipped.
    - Where `SLOTS[slot].harness` is in `{"claude", "a0lite"}`, assert that
      `devpro.harness.DISPATCH_HEADER_SENTENCE` and `devpro.harness.NESTED_DISPATCH_SENTENCE` both occur in the
      `## Plan status` section. Slots are selected by harness, not by slot name, because three
      slots render claude.
  - Behavior:
    - ARCHITECTURE.md, Rendering, Placeholders: `dispatch_form_rule` renders in the
      `development` skill's *Plan status* section, and `dispatch_launch_rule` in its *Dispatch*
      section.
    - SPEC.md, Plan Status Form: under claude and under a0lite every dispatched brief opens with a
      header line, and a dispatch made from inside dispatched work takes its own brief's target.
    - SPEC.md, Deployed Surfaces, Shipped files: under a0lite a session dispatches by starting a
      child a0lite process from its terminal.
  - Tier: integration, on the shared renders, which the delivered `dev-render` verb writes.
  - Oracle: the harness profile values, read from `devpro.harnesses` and `devpro.harness` and
    never copied into the test, and the section Placeholders assigns each value to. For a0lite's
    launch rule, the oracle is the rule that a0lite supplies one at all. A check of the value's
    presence alone cannot fail on an empty value, because `""` occurs in every text.
  - Setup: the `shared_renders` fixture. Nothing is faked. The run reads six rendered files and
    adds nothing measurable.
  - It fails on each of these wrong implementations:
    - today's render, with a0lite's launch text in *Plan status*;
    - the form placeholder moved whole to *Dispatch*, which takes claude's, opencode's and mage's
      header-line rules out of *Plan status*;
    - an a0lite form value that drops the header-line sentence or the nested-dispatch sentence;
    - an a0lite `HARNESS` without the `dispatch_launch_rule=` wiring. This one fails on the
      not-empty assertion.

    The existing `test_no_prompt_repeats_a_passage` already fails a launch text left in a0lite's
    form value as well as added to the new field. The text would then render in both sections,
    and its runs are longer than fifteen words.
- No existing test becomes obsolete or changes expectation.

### [Kinds](PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md)

**CODE:** One field says a definition's frontmatter `name` is its reference, for agents as for
skills.

- `devpro/harness.py`: `skill_name_is_reference` is renamed `name_is_reference`. Its comment says a
  skill's and an agent's frontmatter `name` is the definition's reference, not its bare name.
- `devpro/harnesses/a0lite.py` sets `name_is_reference=True`.
- Every code reference to the old name: `git grep -n skill_name_is_reference -- devpro tests`
  returns three lines.
  - `devpro/harness.py:241`
  - `devpro/render.py:132`
  - `devpro/harnesses/a0lite.py:75`

  No test names the field. The ARCHITECTURE delta's Harnesses and families and Kinds entries
  carry the document references.
- `devpro/render.py` computes a definition's reference in one function: the bound harness's
  `reference_prefix`, then the name. `shipped_definitions` reads it for `ShippedDefinition.reference`.
  `_references`, which builds the reference-placeholder values from a prefix and the shipped names,
  is unchanged.
  - The frontmatter name is the reference where `ctx.harness.name_is_reference` holds, else the
    bare name. It is chosen in one place.
  - The skill branch of `_field_lines` reads that choice. So does `agent_fields`, for
    `AgentFields.name`.
  - `AgentFields`' docstring says its `name` is the frontmatter name, which depends on the harness
    as its tool spellings do.
  - No emitter changes: `harness.agent_frontmatter` and a0lite's `_agent_frontmatter` write
    `fields.name` as given.
- Not changed:
  - agent output paths, `agents/<folder>/<name>.md`;
  - the plugin entry `devpro/harnesses/resources/a0lite/extensions/devpro.py`, which maps
    `<plugin>-<name>` to `<name>.md` by file stem and reads no frontmatter `name`;
  - `clauses.ref(...)` references, which already render `<plugin>-<name>` under a0lite.
- Rendered result under a0lite: each agent file's `name:` line becomes `name: devpro-<name>`, for
  example `name: devpro-python-coder`.
- Rendered result elsewhere: no change.
  - claude and mage: the flag is false.
  - opencode: it writes no frontmatter, and its registry reads `ShippedDefinition.reference`, not
    `AgentFields.name`.

**TEST:**

- Changes `test_dispatch_fields_sit_in_frontmatter_or_registry` in `tests/render/test_render.py`.
  - The new expectation: each agent's `name` field is `f"{NAME}-{agent.name}"` for the a0lite slot
    and `agent.name` for claude and mage, as the test's skill loop already expects of skills.
  - Behavior: SPEC.md, Deployed Surfaces, Installed tree: under a0lite an agent's frontmatter
    `name` is its reference, `<plugin>-<name>`.
  - Tier: integration, on the shared renders.
  - Oracle: the shipped definitions' names and the plugin's `NAME`.
  - Setup: unchanged.
  - It fails on each of these wrong implementations:
    - an a0lite agent `name` left bare, as today;
    - a prefix written under claude or mage, as when the flag is read off a non-empty
      `reference_prefix`.
- Changes `test_a_dispatched_child_runs_with_its_agent_section` in
  `tests/install/test_a0lite_entry.py`.
  - The new expectation: the dispatch's `devpro.agent` value is the `name` field of the installed
    `agents/architect.md`'s frontmatter, in place of the literal `"devpro-architect"`.
  - The test reads the field with `frontmatter_fields`, described in the next item.
  - Behavior: SPEC.md, Deployed Surfaces, Installed tree: the name a session reads in the agent's
    file is the one its dispatch carries. Shipped files: a dispatch names `<plugin>-<name>`, and a
    name the plugin holds no agent for fails the child.
  - Tier: integration, under the pinned real a0lite.
  - Oracle: the plugin entry, which raises on a name it holds no single agent file for.
  - Setup: unchanged, with the existing `a0lite` and `provider` fixtures. The model provider is
    the one stand-in.
  - It fails on a frontmatter `name` the plugin entry does not accept as a dispatch name. Today's
    bare `architect` is one: it fails the child before the model is asked anything.
  - Not duplicate coverage: the render test above checks every agent's form under every harness.
    This test checks one agent's name against the real consumer, so it also fails where the render
    and the plugin entry's mapping drift apart.
- Moves the render suite's `_fields` helper, unchanged, from `tests/render/test_render.py` to
  `tests/conftest.py` as the public `frontmatter_fields`, beside `carrier_and_body`. Both suites
  then share one frontmatter reader.
  - Its call sites update to the new name:
    - `test_dispatch_fields_sit_in_frontmatter_or_registry`, twice;
    - `test_no_skill_description_passes_the_cap`, once;
    - `test_a_dispatched_child_runs_with_its_agent_section`, once.
  - `grep -n '_fields(' tests/render/test_render.py` finds the helper's three current calls at
    lines 501, 516 and 542. Line 98 is `agent_fields`, a different function.
  - No expectation changes with the move.
- No existing test becomes obsolete.
