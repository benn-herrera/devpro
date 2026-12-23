# a0lite dispatch: the launch under *Dispatch*, the agent named by its reference

Under a0lite, the `development` skill states how to start a dispatched agent in its *Dispatch*
section, where a session about to dispatch reads, and keeps the brief's header-line form in
*Plan status* beside every other harness's. A model reading *Dispatch* alone finds the command
line there. An a0lite agent file's frontmatter `name` is the agent's reference, `devpro-<name>`,
the name a dispatch's `"devpro":{"agent":...}` must carry, as a skill's `name` already is. Under
mage too, a dispatch made from inside dispatched work takes its own brief's target. An a0lite
dispatch runs on the model a0lite's saved settings name unless the dispatch chooses one, and the
`guide` skill says so.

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

### [Rendering](PROJECT_DOCS/SPEC/rendering.md)

**As it stands:**

```
`inherit`, its one **inherit word**, which tells the harness to use the session's own model — is
omitted,
```

**Becomes:**

```
`inherit`, its one **inherit word**, which tells the harness to use the model it gives a dispatch
by default, the session's own except under a0lite (below) — is
omitted,
```

**As it stands:**

```
how a mechanical dispatch gets one: under a0lite a dispatch runs on the session's model, or on
one the session chooses for that dispatch.
```

**Becomes:**

```
how a mechanical dispatch gets one: under a0lite a dispatch runs on the model a0lite's saved
settings name, or on one the session chooses for that dispatch. A session started on a chosen
model, as a dispatched child can be, does not pass that model on to its own dispatches.
```

### [Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md)

**As it stands:**

```
holding a non-whitespace character, `<target>` the package's ID, `design`, `plan` or
`no-doc-or-ticket`.
```

**Becomes:**

```
holding a non-whitespace character, `<target>` the package's ID, `design` or `plan`.
```

## ARCHITECTURE delta

### [Harnesses and families](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
harnesses: the seven harness strings, typed `HarnessText`
```

**Becomes:**

```
harnesses: the harness strings, typed `HarnessText`
```

**As it stands:**

```
operator's own instructions file (Placeholders); the ten
harness-specific paragraphs, typed `OptionalHarnessText`
```

**Becomes:**

```
operator's own instructions file (Placeholders); the
harness-specific paragraphs, typed `OptionalHarnessText`
```

**As it stands:**

```
a dispatched agent is started, supplied where no agent tool of the harness's starts one: under
a0lite alone,
```

**Becomes:**

```
a dispatched agent is started, supplied under a harness whose dispatch is a command its session
runs: under a0lite alone,
```

**As it stands:**

```
whose skill listing shows a skill's `name` as its title and whose dispatch names an agent by its
reference, so the name a session reads in an agent file is the one its dispatch carries.
```

**Becomes:**

```
whose skill listing shows a skill's `name` as its title and whose dispatch names an agent by its
reference (SPEC.md, Deployed Surfaces, Installed tree).
```

### [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**As it stands:**

```
for the seven harness strings, the `HarnessText` members
```

**Becomes:**

```
for the harness strings, the `HarnessText` members
```

**As it stands:**

```
operator's own instructions file), and for the ten harness-specific
```

**Becomes:**

```
operator's own instructions file), and for the harness-specific
```

**As it stands:**

```
`dispatch_launch_rule` (how a dispatched agent is started
where no agent tool of the harness's starts one, the first bullet
```

**Becomes:**

```
`dispatch_launch_rule` (how a dispatched agent is started
under a harness whose dispatch is a command its session runs, the first bullet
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
  `development` skill's *Dispatch* bullet on how a dispatched agent is started under a harness whose
  dispatch is a command its session runs, after its `- `, and `""` for none.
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
- `devpro/harnesses/claude.py`, `opencode.py` and `mage.py` supply no launch rule. The Plan Status
  Form entry below changes mage's and opencode's `_DISPATCH_FORM_RULE`.
- `devpro/definitions/skills/development/skill.py`: the *Dispatch* list gains
  `- {clauses.DISPATCH_LAUNCH_RULE}` as its first item, after the `{clauses.AGENTS_PATH}` paragraph
  and before the item opening "Rate each dispatch". The *Plan status* item
  `- {clauses.DISPATCH_FORM_RULE}` stays where it is.
- Rendered result under a0lite, in `skills/development/SKILL.md`:
  - The *Plan status* dispatch-form item holds the header-line sentence and the nested-dispatch
    sentence alone.
  - *Dispatch* opens with the agents-path sentence, then the launch item above as its list's first
    item.
- Rendered result under claude, opencode and mage: the new item drops under the list-item rule.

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
      slots render claude. The Plan Status Form entry below widens the
      `NESTED_DISPATCH_SENTENCE` assertion to every slot.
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
- Every code reference to the old name: before P1, `git grep -n skill_name_is_reference -- devpro tests`
  returned three lines.
  - `devpro/harness.py:241`
  - `devpro/render.py:132`
  - `devpro/harnesses/a0lite.py:75`

  No test names the field. The ARCHITECTURE delta's Harnesses and families and Kinds entries
  carry the document references.
- `devpro/render.py` spells a definition's reference in one function of a prefix and a name,
  `_definition_reference(prefix, name)`: the prefix, then the name. Its docstring says every
  reference a render spells is built through it. Its three callers:
  - `shipped_definitions` passes the bound harness's `reference_prefix` and the definition's name,
    for `ShippedDefinition.reference`;
  - the frontmatter-name choice below passes the same two;
  - `_references` builds each reference-placeholder value through it from its own `prefix` and the
    shipped name, its signature and its cache on the prefix and the shipped set unchanged.

  The frontmatter name and the body references are then one spelling, and a change to it changes
  both.
  - The frontmatter name is the reference where `ctx.harness.name_is_reference` holds, else the
    bare name. It is chosen in one place.
  - The skill branch of `_field_lines` reads that choice. So does `agent_fields`, for
    `AgentFields.name`.
  - `AgentFields`' docstring lists no field as harness-dependent, and its text between the quotes
    is:

    ```
    One agent's frontmatter values, computed by `render` for the render's harness, in the one form every emitter reads.
    ```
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
  - Before P1, `grep -n '_fields(' tests/render/test_render.py` found the helper's three calls at
    lines 501, 516 and 542. Line 98 is `agent_fields`, a different function.
  - No expectation changes with the move.
- No existing test becomes obsolete.
- The one reference function keeps behavior: it adds no test, and no existing test is expected to
  break. The done-line run confirms it, and an unchanged render shows it.
- Changes `test_dispatch_fields_sit_in_frontmatter_or_registry` again, keeping every expectation.
  Its slot loop computes the expected name's prefix once: `f"{NAME}-"` for the a0lite slot, `""`
  for the others. The agent assertion and the skill assertion each compare `fields["name"]` with
  that prefix followed by the definition's name, in place of the two conditional expressions that
  each spell the a0lite rule.
- Changes one comment in `test_a_dispatched_child_runs_with_its_agent_section`: the JSON object the
  test builds is "The launch rule's object", in place of "The dispatch rule's object". No
  expectation changes.

### [Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md)

**CODE:** Under every harness the `development` skill's *Plan status* states the nested-dispatch
rule, which SPEC states wherever a dispatched brief carries a header line. A sentence two
dispatch-form values hold in common is one constant, which keeps Harnesses and families true: each
sentence more than one `_DISPATCH_FORM_RULE` holds is one constant of `harness.py`.

- `devpro/harness.py` gains `RESUMED_DISPATCH_SENTENCE` after `NESTED_DISPATCH_SENTENCE`, in the
  form of the two constants before it: a parenthesized string, then a docstring. Its text:

  ```
  A follow-up message that resumes a dispatch to work under a package, the whole active design or the whole active plan opens with the header line too.
  ```

  Its docstring:

  ```
  The development skill's dispatch-form sentence on a follow-up that resumes a dispatch, in the
  dispatch-form rules that state it.
  ```

- `devpro/harnesses/mage.py`: `_DISPATCH_FORM_RULE` is an f-string: `RESUMED_DISPATCH_SENTENCE`, a
  space, the text `Any other brief or follow-up message carries none.`, a newline and two spaces,
  then `NESTED_DISPATCH_SENTENCE`. The module's import from `devpro.harness` gains both constants.
- `devpro/harnesses/opencode.py`: `_DISPATCH_FORM_RULE` is `RESUMED_DISPATCH_SENTENCE`, a space,
  the text ``Any other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`, whether or not an active plan exists.``,
  a newline and two spaces, then `NESTED_DISPATCH_SENTENCE`. The module's import gains
  `RESUMED_DISPATCH_SENTENCE`.
- A value's own text may wrap. Each line after a value's first opens with two spaces, as those
  values' lines do now.
- Rendered under mage and opencode, the follow-up sentence ends in a period, and "Any other brief or
  follow-up message" opens a sentence of its own, where a semicolon joins them now. Mage's item
  gains the nested-dispatch sentence as its last.
- claude's and a0lite's `_DISPATCH_FORM_RULE` are unchanged.
- `devpro/definitions/skills/development/skill.py`, two edits:
  - The *Plan status* dispatch-note bullet names only the targets its own scope reaches. Its
    "where `<target>` is that package's ID, or `design`, `plan` or `no-doc-or-ticket`." becomes
    "where `<target>` is that package's ID, or `design` or `plan`." Each dispatch-form item that
    gives a brief `no-doc-or-ticket` introduces it itself: claude's and a0lite's through
    `DISPATCH_HEADER_SENTENCE`, opencode's in its own text.
  - The *Dispatch* bullet on who writes the status table loses the sentence "A brief or follow-up
    message opens with a header line only where *Plan status* gives it one." Each harness's
    dispatch-form item settles that. The sentence before it, "The `Dispatch` cell is the one
    exception, written as the dispatch-note definition in *Plan status* states.", is then followed
    by the bullet's *Purpose:*.

**TEST:**

- Changes `test_each_dispatch_rule_renders_in_its_development_section` in
  `tests/render/test_render.py`, and the module's import from `devpro.harness`, which gains
  `RESUMED_DISPATCH_SENTENCE`.
  - The new expectations, each in the slot's `## Plan status` section:
    - `devpro.harness.NESTED_DISPATCH_SENTENCE` occurs in every slot in `SLOTS`;
    - `devpro.harness.RESUMED_DISPATCH_SENTENCE` occurs wherever `SLOTS[slot].harness` is in
      `{"mage", "opencode"}`;
    - the bare token `no-doc-or-ticket` occurs wherever `SLOTS[slot].harness` is `"opencode"`. It
      is matched bare, not as `devpro-dispatch: no-doc-or-ticket`, because a value may wrap after
      the colon.

    `DISPATCH_HEADER_SENTENCE` is still asserted only where `SLOTS[slot].harness` is in
    `{"claude", "a0lite"}`.
  - Behavior: SPEC.md, Plan Status Form.
    - Wherever a dispatched brief carries a header line, a dispatch an agent makes from inside its
      own dispatched work takes the target its own brief's header line names. Under every harness
      the dispatch-note bullet gives a header line to a brief under a package, or attending the
      whole design or the whole plan.
    - Under opencode a follow-up message that resumes a dispatch to work under a package, the whole
      design or the whole plan opens with a header line, and any other brief or follow-up message
      opens with `devpro-dispatch: no-doc-or-ticket`.
  - Tier: integration, on the shared renders.
  - Oracle: SPEC's statements above. Mage's follow-up sentence is one SPEC does not state, and its
    oracle is this entry's **CODE:** part. The constants are read from `devpro.harness`, never
    copied into the test.
  - Setup: unchanged, the `shared_renders` fixture.
  - It fails on each of these wrong implementations:
    - a harness whose dispatch-form value leaves out the nested-dispatch sentence, as mage's does
      now;
    - a mage or opencode value that keeps its own copy of the follow-up sentence, as both do now;
    - an opencode value that loses its `no-doc-or-ticket` sentence, dropped or swapped for mage's.
- The dispatch-note bullet's targets and the deleted sentence change wording that no test pins:
  `git grep -n -e 'only where \*Plan status\*' -e 'no-doc-or-ticket' -- tests` returns nothing.
  They add no test beyond the assertions above, and the render footprint shows them.
- No existing test becomes obsolete.

### [Rendering](PROJECT_DOCS/SPEC/rendering.md)

**CODE:** The `guide` skill states the a0lite dispatch's model as SPEC's Rendering does. In
`devpro/definitions/skills/guide.py`, the `references/using.md` body's *Running the plan* item
"**What the user sees:**" holds the sentence "under a0lite devpro names no step-down model, and a
dispatch runs on the session's model, or on one the session chooses for that dispatch." That
sentence becomes "under a0lite devpro names no step-down model, and a dispatch runs on the model
a0lite's saved settings name, or on one the session chooses for that dispatch." Nothing else in the
guide changes. The `development` skill states no default model for an a0lite dispatch, and a0lite's
`_DISPATCH_LAUNCH_RULE` is unchanged.

**TEST:** none. The sentence states a0lite's behavior, which devpro does not own, and no test
pins the guide's wording: `git grep -n "session's model" -- tests` returns nothing.
`test_no_prompt_repeats_a_passage` and the render footprint hold the guide's render.
