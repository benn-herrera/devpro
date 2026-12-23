# Rendering

A **model family** (`--family`) is a named group of models that assigns a model to each category and
may add tuning text at anchors (below). A **category map** assigns one model, the category's
**member**, to each of six **categories** — `stem-architect`, `stem-expert`, `stem-mechanical`,
`comm-architect`, `comm-expert`, `comm-mechanical` — the kind of work an agent does, `stem` (science,
technology, engineering, math) or `comm` (communication), joined with the difficulty of the work,
`architect`, `expert` or `mechanical`.

A definition's **base text** is its untuned text. An **anchor** is a named place in it where a
model family may add **tuning text**. Family-wide tuning text applies at every category. Member-scoped
tuning text applies only where the definition's member is the one it names: the member its category
resolves to, or a pinned agent's primary pin (below).

Every rendering of the definitions in the deployed surfaces has five observable properties:

- **Single-sourcing.** Text shared across two or more definitions has exactly one source. Wherever
  a rendered definition shares text with another, that text is identical.
- **Kind membership.** Every definition of a kind carries the clauses that kind carries. An omission
  is admitted only where the definition is named with its reason, and a stale exemption is a defect.
- **No passage twice in one prompt.** A prompt is one rendered file's text after its banner
  carrier — the frontmatter block, or under opencode and for a supporting file the banner comment
  and the blank line after it — a definition's own file or a skill's supporting file alike — taken
  together with the installed agents file, and for a command or skill
  also every rendered definition reached from it through `@<path>` lines, following on from each
  reached command or skill (an agent or supporting file reached loads nothing further). An
  `@<path>` line reaches the rendered definition whose rendered path its path ends in. The agents
  file's own rendered definition is a prompt alone, never taken together with itself. No prompt
  repeats a passage: with the prompt's text case-folded, every character that is not a letter or a
  digit read as a space, and each run of whitespace read as one space, no run of 15 consecutive
  words occurs twice in it. The whole rendered text counts: a family's tuning text and every value
  a rendering fills in are held to the rule as the base text is.
- **Additive-only tuning text.** A model family's tuning text may extend a definition's base text at
  anchors; it can never replace, suppress, or fork that text. A definition whose anchors the loaded
  family does not fill is byte-identical, below its banner, to its base text rendered under the same
  harness and category map. Base text may itself carry the step-down model: for an agent, its
  `step-down` pin where one is set (below), else the model its own discipline's mechanical category
  renders with — `stem-mechanical` for an agent whose
  category begins `stem-`, `comm-mechanical` for one whose category begins `comm-`; for a definition
  that declares no category, both disciplines' as `stem-mechanical=<model>, comm-mechanical=<model>`.
  A side whose member renders as the harness's **inherit text** — what the harness renders for
  `inherit`, its one **inherit word**, which tells the harness to use the model it gives a dispatch
  by default, the session's own except under a0lite (below) — is
  omitted, and where every side is, the step-down model appears nowhere. No family tuning text
  reaches it.
- **Tuning by category, recorded once per install.** Every agent definition declares a
  category, and the effective category map resolves it: the category's member is both what the
  definition is tuned against and the model it renders with, except where an agent pin (below) sets
  another. An agent no pin matches renders with that member, whatever the harness's pin tables
  state: on a harness whose settings file carries no `[<harness>.agent-pins]` table, every
  agent renders with its category map's member. The
  category map comes from one of: the family; a harness's default category spec where it declares
  one; or whole from the **devpro settings file**'s `[<harness>.model-map]` table for the harness
  being rendered — a **category spec**, the text form of a category map, written in that table
  as one `"<glob>" = "<model>"` entry: each glob matched against the six category names and its
  `<model>` assigned to every category it matches, later entries silently overwriting earlier
  ones (`"*"` names all six; `"*-architect"` names both architect categories; a full
  category name names one). An
  entry matching no category is refused, and a table leaving a category unnamed at its end is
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

  The devpro settings file is `~/.config/devpro/devpro.toml`, or the file `--config-file` names;
  the path is taken as given — there is no search, the default path or the one named — and the
  default file's absence is no config at all, while an explicitly named file that does not exist
  is refused, naming the path. Its tables are named per harness: `[<harness>]` carries the
  harness's settings, its `install` (SPEC.md, Install destination) and `components` (SPEC.md,
  Deployed Surfaces, Plugins) values among them;
  `[<harness>.model-map]` carries its model map, and `[<harness>.agent-pins]` its agent pins. A
  table that is neither a supported harness's `[<harness>]` nor one of those two subtables is
  refused, naming the table and the supported harnesses; a key in a settings table that is no setting of it is refused, naming the model-map
  and agent-pins tables an entry belongs in; a file that does not
  parse is refused before anything is written, naming the file and the line. Every harness declares the text `inherit` renders as, and a harness that takes model settings
  also declares the model shape a rendered model must have — a model outside it fails rendering
  before anything is written, naming the category, or the agent and the pin's slot (`primary` or
  `step-down`), the value, and the settings-file entry, the pin, the harness default, or the family
  that supplied it; a harness that takes none declares no model shape, and refuses every setting
  that names a model (below); an empty
  rendering leaves the definition without a model line, and under a0lite no definition carries one:
    a0lite reads no model per agent, and a dispatch on a model the user names names it in the `dispatch`
  tool's model argument (SPEC.md, Deployed Surfaces, Shipped files). Under a0lite no devpro setting names a model:
  a category map holding a member other than `inherit`, and an agent pin holding a value other
  than `inherit` in either slot, `primary` or `step-down`, are refused before anything is written,
  the refusal naming the harness, the value, the category or the agent and the pin's slot, and
  what supplied it. Nor does the `development` skill rendered for a0lite name a step-down model or
  how a mechanical dispatch gets one: under a0lite a dispatch runs on the model a0lite's saved
  settings name, or on one the user names for that dispatch. A session started on a chosen
  model, as a dispatched child can be, does not pass that model on to its own dispatches. The rendered set's tuning table, one per install under the install directory, beside the rendered definitions, records the
  family's name, the effective category map, the full category list in `CATEGORIES` order,
  comma-joined, `none` when empty (as `stock=`), the pins the shipped agents carry — one line the
  primary pins, as `pins=`, one the step-down pins, as `step-down-pins=`, each line its `name=model`
  entries in the agents' name order, comma-joined, `none` when empty — and the harness it was rendered for, so
  what the set is tuned for and what it dispatches on is readable from the set alone. A definition's category and
  member appear nowhere in the rendered output: the member is the model the definition renders with,
  which the dispatch fields the coordinator reads already carry, and the category map is recorded in
  the tuning table, once per install, rather than in any definition. Documents, commands
  and skills declare no category and stand outside this resolution; family-wide tuning text still
  fills their anchors. A family whose member-scoped tuning text names a member nothing reaches
  — neither its own category map, the effective category map, nor a shipped agent's primary pin — is
  refused before anything is rendered.

A cross-definition reference renders with the plugin's namespace under the harness: under claude and
mage `<plugin>:<name>` for an agent, a command or a skill, and under opencode and a0lite
`<plugin>-<name>`.
Apart from the namespace, text differs between installs only
by an optional reference's paragraph, or table row, being present or absent.

References close within the shipped set, the definitions the render carries — the plugin's set with
its components on. A render in
which a definition refers to one outside that set is refused,
naming the definition that refers and the one it refers to, and nothing is written. An **optional
reference** is the one exception: where its referent does not ship, the paragraph holding it is
dropped whole — or, where it stands in a table's body row, that row alone — and the rest of the
definition is unchanged.

An install renders the definitions under the tuning arguments it was given and the devpro settings
file, where it supplies entries; Generated files, below, holds whatever they are.
