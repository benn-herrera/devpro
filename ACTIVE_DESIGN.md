# Direct agent model pinning — design

Direct agent model pinning gives the devpro settings file a second table per harness,
`[<harness>.agent-pins]`, by which an operator pins a specific model — primary, step-down, or both —
to a specific agent definition by name, globbed as the category map is, without touching the six
categories. It is for anyone tuning one or a few agents off their category's model: today that
requires re-addressing whole categories, and a pin addresses one definition. The pins apply after
the category map, tune exactly as a category-set member would — family and model overlays reach
them — and are recorded in the per-install tuning table, so the set stays readable alone. The
change also unifies the inherit word: `inherit` is every harness's one word for "use the session's
model", and opencode's `default` synonym — which implies a default model there is not — is retired.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Rendering — the agent pins](PROJECT_DOCS/SPEC/rendering.md#rendering)

**As it stands:**

```
An entry matching no category is refused, and a table leaving a category unnamed at its end is
refused, with no fallback to the family.
```

**Becomes:**

```
An entry matching no category is refused, and a table leaving a category unnamed at its end is
refused, with no fallback to the family.

  The settings file may also carry `[<harness>.agent-pins]` for the harness, the **agent pins**:
  one `"<glob>" = "<value>"` entry, each glob matched against every agent definition's declared
  name — the name it declares, with no plugin's namespace (`"*"` names every agent;
  `"*-coder"` names every coder) — and its value assigned to every agent it matches, the last
  entry matching an agent replacing every earlier one whole. The value is a model — the
  **primary pin** — or a table naming `primary` or `step-down` or both; a string value is the
  primary alone. A pinned agent's primary is the model it renders with and its member for tuning —
  family-wide and member-scoped tuning text reach it exactly as if the category member had been set
  to it. The
  `step-down` value, where the entry names one, is the model the agent's base text names for its
  discipline's mechanical category, in place of that category's member; a slot the entry names
  nothing for falls back to the category map, never to an earlier entry, so a string value's step-down is the discipline's
  mechanical member and a table naming only `step-down` leaves the primary the category member's.
  `inherit` is legal in either slot and renders as the inherit text. An entry whose value is no
  model and no such table is refused when the file is read, naming the table, the entry and what
  makes it no pin: for a value that is neither a string nor a table, its type; for a table, its
  emptiness, a key naming neither slot, or a slot holding no string. An entry matching no agent is
  refused, naming the glob, and a pinned value outside the harness's model shape is refused as any
  model outside it is (below). Agents
  a pin matches that the render does not ship are untouched by that render, and the pins its
  shipped agents carry are what the tuning table records.
```

### [Rendering — the settings file's tables](PROJECT_DOCS/SPEC/rendering.md#rendering)

**As it stands:**

```
`[<harness>.model-map]` carries its model map. A table that is neither a supported harness's
`[<harness>]` nor its `[<harness>.model-map]` is refused, naming the table and the supported
harnesses;
```

**Becomes:**

```
`[<harness>.model-map]` carries its model map, and `[<harness>.agent-pins]` its agent pins. A
table that is neither a supported harness's `[<harness>]` nor one of those two subtables is
refused, naming the table and the supported harnesses;
```

### [Rendering — the model shape and its refusals](PROJECT_DOCS/SPEC/rendering.md#rendering)

**As it stands:**

```
a file that does not
parse is refused before anything is written, naming the file and the line. A harness declares the
model shape a rendered model must have — a model outside it fails rendering before anything is
written, naming the category, the value, and the settings-file entry, the harness default, or the
family that supplied it — and the text each of
its inherit words renders as, `inherit` among them; an empty rendering leaves the definition
without a model line.
```

**Becomes:**

```
a file that does not
parse is refused before anything is written, naming the file and the line. A harness declares the
model shape a rendered model must have — a model outside it fails rendering before anything is
written, naming the category, or the agent and the pin's slot (`primary` or `step-down`), the value, and the settings-file entry, the pin, the
harness default, or the family that supplied it — and the text `inherit` renders as; an empty
rendering leaves the definition without a model line.
```

### [Rendering — the inherit word](PROJECT_DOCS/SPEC/rendering.md#rendering)

**As it stands:**

```
A side whose member renders as the harness's **inherit text** — what the harness renders for
`inherit` or a synonym it declares (an **inherit word**), which tells the harness to use the
session's own model — is omitted, and where every side is, the step-down model appears nowhere. No
family tuning text reaches it.
```

**Becomes:**

```
A side whose member renders as the harness's **inherit text** — what the harness renders for
`inherit`, its one **inherit word**, which tells the harness to use the session's own model — is
omitted, and where every side is, the step-down model appears nowhere. No family tuning text
reaches it.
```

### [Rendering — the tuning table records the pins](PROJECT_DOCS/SPEC/rendering.md#rendering)

**As it stands:**

```
The rendered set's tuning table, one per install under the install directory, beside the rendered
definitions, records the
family's name, the effective category map, the full category list in `CATEGORIES` order,
comma-joined, `none` when empty (as `stock=`), and the harness it was rendered for, so what the set
is tuned for and what it dispatches on is readable from the set alone.
```

**Becomes:**

```
The rendered set's tuning table, one per install under the install directory, beside the rendered
definitions, records the
family's name, the effective category map, the full category list in `CATEGORIES` order,
comma-joined, `none` when empty (as `stock=`), the pins the shipped agents carry — one line the
primary pins, as `pins=`, one the step-down pins, as `step-down-pins=`, each line its `name=model`
entries in the agents' name order, comma-joined, `none` when empty — and the harness it was rendered for, so
what the set is tuned for and what it dispatches on is readable from the set alone.
```

## ARCHITECTURE delta

### [Harnesses and Families — the pins apply at the seat](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md#harnesses-and-families)

**As it stands:**

```
1. the devpro settings file's `[<harness>.model-map]` table for the harness — its keys, one
   `"<glob>" = "<model>"` entry each under the grammar; read and validated by
   `devpro/context.py` with `tomllib`.
2. the harness's `default_category_spec` — the bare reading's remaining home (a non-empty value
   holding neither `=` nor `,` is the whole map where the harness reads it so), where the harness
   declares one.
3. the family's own map.
```

**Becomes:**

```
1. the devpro settings file's `[<harness>.model-map]` table for the harness — its keys, one
   `"<glob>" = "<model>"` entry each under the grammar; read and validated by
   `devpro/context.py` with `tomllib`, beside the harness's `[<harness>.agent-pins]` table, whose
   entries the same read validates: each value a model string, promoted to `{ primary = <model> }`,
   or an inline table naming `primary` or `step-down` or both.
2. the harness's `default_category_spec` — the bare reading's remaining home (a non-empty value
   holding neither `=` nor `,` is the whole map where the harness reads it so), where the harness
   declares one.
3. the family's own map.

The pins apply after the category map is resolved — from any of the three suppliers: each pin's
glob is matched against the discovered agent definitions'
names, and the values a render's agents carry are resolved per definition at the seat — the render
seated for a definition holds that definition's pins, so its model is the `primary` pin's rendered
text — the harness's inherit text where the pin is `inherit` — and its tuning member the
`primary` pin's value, and its `step_down_model` the `step-down` pin's rendered text, each falling
back to the category map's member where the entry names none. A pinned value counts as reachable
for the family's member-scoped tuning: the reachability check's reachable set is the family's
members, the category map's and the pins'.
```

### [Harnesses and Families — one inherit word](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md#harnesses-and-families)

**As it stands:**

```
the model shape it accepts, the text `inherit` renders as
(`inherit_text`) with the further `inherit_synonyms` rendering that same text, whether a bare
category spec is the whole map (`bare_category_spec_is_all`), and `definition_form`, where a
definition's
```

**Becomes:**

```
the model shape it accepts, the text `inherit` renders as (`inherit_text`), whether a bare
category spec is the whole map (`bare_category_spec_is_all`), and `definition_form`, where a
definition's
```

**As it stands:**

```
(`None`: the family's map; opencode's is `default` and mage's is `*=inherit`, read by
`build_render`);
```

**Becomes:**

```
(`None`: the family's map; opencode's is `inherit` and mage's is `*=inherit`, read by
`build_render`);
```

**As it stands:**

```
`inherit_synonyms` and `bare_category_spec_is_all` differ between claude and
opencode, as the harness strings above do: opencode holds
`("default",)` and `True`, with `inherit_text` empty; claude holds `()` and `False`,
`inherit_text` `inherit`, and refuses a bare category spec as no `<glob>=<model>` entry.
```

**Becomes:**

```
`bare_category_spec_is_all` differs between claude and
opencode, as the harness strings above do: opencode holds `True`,
with `inherit_text` empty; claude holds `False`,
`inherit_text` `inherit`, and refuses a bare category spec as no `<glob>=<model>` entry.
```

### [Placeholders — the tun placeholder reads the seat's pins](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md#placeholders)

**As it stands:**

```
A body of any kind may carry `@!tun-<key>!@` for a derived value, one computed from the `Render`'s
category map and harness rather than supplied by either: `TuningText`'s one member, `step_down_model`,
which is `Render.step_down_model` (Harnesses and Families).
```

**Becomes:**

```
A body of any kind may carry `@!tun-<key>!@` for a derived value, one computed from the `Render`'s
category map and harness rather than supplied by either: `TuningText`'s one member, `step_down_model`,
which is `Render.step_down_model` — the seated definition's `step-down` pin where one is set, the
discipline's mechanical member's rendered text where none is (Harnesses and Families).
```

### [Placeholders — the overlay reads the effective member](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md#placeholders)

**As it stands:**

```
`Render.overlay` gives an anchor's text: the family's text for
the definition's category-mapped member, else the family-wide text, else nothing (`family.py` states
the rules for authoring one).
```

**Becomes:**

```
`Render.overlay` gives an anchor's text: the family's text for
the definition's effective member — its `primary` pin where one is set, the category-mapped member
where none is — else the family-wide text, else nothing (`family.py` states
the rules for authoring one).
```

## Code delta

### [Rendering — the guide skill's settings text](PROJECT_DOCS/SPEC/rendering.md#rendering)

The guide skill's settings text (`devpro/definitions/skills/guide.py`) is held to the leaf in two
places: the settings-file bullet's opening — a claude install pins its family's members, an
opencode or mage install none, unless the file carries entries for the harness — which "pins none"
the agent pins make false where a pins table names an agent; and the bullet naming
`[<harness>.model-map]` alone and its one `"<glob>" = "<model>"` entry form. Once the SPEC delta
lands the agent pins, that text breaks the leaf's statement of the tables: it gains the
`[<harness>.agent-pins]` table as the model map's sibling, its value forms and its refusal of an
entry matching no agent, in the paragraph's own voice.

### [Harnesses and Families — code naming the retired word](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md#harnesses-and-families)

The retired word outlives itself in code a reader or a refusal meets: `devpro/context.py`'s
`Render.model` docstring reads `"inherit" and the harness's inherit synonyms render
harness.inherit_text`, and `_bare_category_spec_expanded`'s reads "so `default` but not
`default,stem-*=omlx/X`"; `devpro/harnesses/opencode.py`'s `model_shape` reads "or inherit, also
spelled default", `devpro/harness.py`'s `inherit_synonyms` comment ends "model_pattern accepts
them", and opencode's model pattern carries a `default` alternation. With the synonym machinery
gone and opencode's spec `inherit`, each names or accepts a word nothing declares: the docstrings
read as above with `inherit`, the shape wording and the comment lose the synonym they name, and
the alternation goes with them. `tests/render/test_render_refusals.py` pins a `default` value
rendering empty — updating it is the landing package's scope.
