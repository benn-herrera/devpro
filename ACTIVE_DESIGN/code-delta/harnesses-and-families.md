# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**CODE:** A new harness module, `devpro/harnesses/a0lite.py`, defining `HARNESS`, and the `Harness`
changes it needs in `devpro/harness.py`.

- `Harness` gains three fields with defaults that leave every existing harness as it is:
  `user_level: bool = True`, `instance_home: str = ""` and `skill_name_is_reference: bool = False`.
  `__post_init__` exempts `mcp_tool_prefix` alone from the non-empty `HarnessText` check; a render
  that names an MCP tool under a harness whose prefix is empty is refused at the fill (Placeholders
  entry).
- `OptionalHarnessText` gains `EDIT_TOOLS_RULE = "edit_tools_rule"`, `Harness` its field, and
  `clauses` its placeholder. The agents file's *Coding* bullet "Create or change files only with
  the edit and write tools", with its two nested exemptions, moves verbatim into
  `harness.EDIT_TOOLS_RULE`, all but its opening `- ` marker, and
  `devpro/definitions/harness_agents_file.py` carries `- ` and the placeholder in its place, so the
  placeholder opens its own list item and drops that item alone. Every harness but a0lite supplies the constant, so the other harnesses'
  rendered agents files are byte-identical to today's.
- The sentence "A dispatch an agent makes from inside its own dispatched work takes the target its
  own brief's header line names." and claude's opening sentence "Every dispatched brief opens with
  the header line, its target `no-doc-or-ticket` where the brief works under no package and attends
  neither the whole active design nor the whole active plan." each become one constant of
  `harness.py`, which the dispatch-form values that carry them join.
- `HARNESS` for a0lite: `name="a0lite"`; `agents_file="AGENTS.md"`; `project_harness_dir=".a0lite"`;
  `display_name="a0lite"`; `user_harness_dir="~/.a0lite/config/.a0lite"`, the global config root
  whose `AGENTS.md` a0lite reads for every folder;
  `memory_file` the user harness directory's agents file in backticks, built as claude's and
  opencode's are, so it holds `` `~/.a0lite/config/.a0lite/AGENTS.md` ``;
  `user_level=False`; `instance_home="~/.a0lite"`; `skill_name_is_reference=True`;
  `plugin_dir="plugins/devpro/{plugin}"`; `reference_prefix="{plugin}-"`; `entry_resource=""`;
  `mcp_tool_prefix=""`; `scratch_rule=scratch_rule()`; `recipe_rule=FOREGROUND_RECIPE_RULE`;
  `read_before_edit_rule=READ_BEFORE_EDIT_PARAGRAPH`; `kbase_project_rule`, `tools_reload_rule`,
  `side_by_side_rule` and `edit_tools_rule` empty; `takes_model_settings=False`; `default_category_spec="inherit"`,
  `inherit_text=""` and `bare_category_spec_is_all=True`, and no `model_pattern` or `model_shape`
  (**Model settings under a0lite**, below); `guardrail=None`; `tools` mapping
  `READ`, `GREP`, `GLOB`, `EDIT`, `WRITE`, `BASH`, `WEBFETCH` and `AGENT` to `("terminal",)` and
  `LSP` and `WEBSEARCH` to `()`; `definition_form=FrontmatterForm(agent=<its emitter>, document=())`,
  the emitter writing `name` and the quoted `description` only; and
  `rendered_files=(<plugin.json>,)`, a `HarnessFile` at `plugin.json` whose builder writes `name`
  `devpro/<plugin>`, `title`, `description` and `version` with `json.dumps`, and whose marker is
  `"name": "devpro/{plugin}"`. The builder takes the plugin name as given and checks nothing of it:
  the one name an install delivers is `components.NAME`, `devpro`. `a0lite.py`'s `_PLUGIN_NAME`,
  the builder's refusal, the docstring sentence stating it, and each import only that refusal used
  are deleted.
- The sentence an install prints after writing the plugin is a `clauses` constant per harness that
  has one, which the harness's `reload_rule` takes and the `guide` skill's installation reference
  carries as written, in every harness's render (Guide and README entry):
  `clauses.RELOAD_RULE_CLAUDE`, holding claude's `_RELOAD_RULE` text unchanged, its comment moving
  with it, and `clauses.RELOAD_RULE_A0LITE`, holding exactly "a0lite reads this project's `.a0lite`
  only once the folder is trusted — `/trust` in a session, or `a0lite trust` run in the folder — and
  loads the plugin at its next start or `/reload`." `reload_rule` stops being a placeholder:
  `OptionalHarnessText.RELOAD_RULE` and `clauses.RELOAD_RULE` are deleted, `Harness.reload_rule`
  stays a plain field the install prints, and `guide.py`'s `{clauses.RELOAD_RULE}` paragraph becomes
  `{clauses.RELOAD_RULE_CLAUDE}`. Under claude the guide renders as before. Under opencode and
  mage it gains claude's sentence, which SPEC.md, Guide and README already lists for every harness's
  installation reference.
- a0lite's harness paragraphs, each a module constant holding exactly this text; the two that are
  list items render as shown, and their constants hold the text after the item's opening `- `
  (**Item markers**, below):
  - `agents_path`: "The plugin's agents files sit in `.a0lite/plugins/devpro/devpro/agents/`."
  - `cold_read_rule`, rendering as:
    ```
    - Under a0lite no cold read runs: a dispatched reader is an a0lite process started in this
      repository, which loads the project's instruction files, so it cannot read cold. Skip the reads
      this section gives, and where a step calls for a cold read, report the document as not
      cold-read.
    ```
  - `dispatch_form_rule`, `{DISPATCH_HEADER_SENTENCE}` and `{NESTED_DISPATCH_SENTENCE}` standing for
    the shared constants of `harness.py` that the module interpolates, rendering as:
    ```
    - An agent is dispatched as a child a0lite process started from the terminal. Write the brief
      to a file in the scratch directory — inline in the command, its backticks and `$` would run as
      shell. {DISPATCH_HEADER_SENTENCE} Then run
      `$A0LITE --session= --config='{"devpro":{"agent":"<agent>"}}' message --wait "$(cat <brief file>)"`:
      `$A0LITE` the a0lite command the session's terminal carries; `--session=` left empty, so the child
      runs in a session of its own rather than this one; `<agent>` the agent's name as this skill spells
      it, such as `devpro-architect`. Where the dispatch chooses the child's model, the outer JSON object
      holds it beside `"devpro"`, split at the first `/` of its `<provider>/<model id>` name into two keys:
      `{"devpro":{"agent":"<agent>"},"provider":"<provider>","model":"<model id>"}`. The command's
      output is the child's answer; a dispatch the session need not wait on runs with the terminal tool's
      `background` set, its answer arriving as a message when it ends. A dispatch takes no follow-up
      message: further work is a new dispatch whose brief carries what it needs.
      {NESTED_DISPATCH_SENTENCE}
    ```
- **Item markers.** In the `development` skill's source, `{clauses.DISPATCH_FORM_RULE}`
  (`skill.py`) and `{clauses.COLD_READ_RULE}` (`project_documents.py`) each stand after `- `, as
  `- {clauses.EDIT_TOOLS_RULE}` does in the agents file, so each placeholder opens its own list item
  and a harness supplying it empty drops that item alone. Every harness's value for the two fields
  loses its opening `- `: claude's, opencode's, mage's and a0lite's `_DISPATCH_FORM_RULE`,
  `harness.COLD_READ_SCRIPT_RULE` (claude's value, and opencode's with its own sentence appended),
  mage's `cold_read_rule` value and a0lite's. `COLD_READ_SCRIPT_RULE`'s docstring and the two
  fields' comments on `Harness` say the value is the bullet after its `- `, as `EDIT_TOOLS_RULE`'s
  docstring does. Claude, opencode and mage render byte-identical to before.
- **Model settings under a0lite.** `Harness` gains `takes_model_settings: bool = True`, whose
  comment says false is a harness under which no devpro setting may name a model; a0lite sets it
  false. `build_render`, once `render` is built, refuses under a harness whose
  `takes_model_settings` is false every category map member other than `inherit`, naming the
  harness, the value, the category and the map's supplier, and every shipped agent's pin other than
  `inherit`, in either slot, naming the harness, the value, the agent, the slot (`primary` or
  `step-down`), the pins' supplier and the matching entry's glob, as the `model_pattern` pin
  refusal names them. The check reads the field, never the harness's name. The field's second
  reader is the step-down terms' fill (Placeholders entry).
  `model_pattern` and `model_shape` become optional: `model_pattern: re.Pattern[str] | None = None`
  and `model_shape: str | None = None`, each with its comment saying None is a harness that takes
  no model settings, and each moved below the fields that have no default, as the dataclass's field
  order requires; every harness passes its fields by keyword, so no call site changes. a0lite's
  profile omits both, and `a0lite.py`'s `re` import goes if nothing else there reads it.
  `Harness.__post_init__` requires a non-None `model_pattern` and a non-empty `model_shape` only of
  a harness whose `takes_model_settings` holds, and its docstring says so; claude, opencode and mage
  give both as now. `build_render`'s `model_pattern` checks run only for a harness whose
  `takes_model_settings` holds, so under a0lite they never run. Under the guard both fields are
  typed optional; the type checker's narrowing there is the coder's call, short of
  `# type: ignore` or an `if` that tests either field. `build_render`'s docstring states the refusal and that guard.

**TEST:**

- Changes `tests/render/conftest.py`'s `SLOTS`: a new slot `"a0lite": Slot("a0lite", "")`.
  `test_no_prompt_repeats_a_passage` reads every slot and takes it as it stands; the fixed slot
  tuples of `test_every_banner_names_its_source` and `test_no_rendered_definition_passes_the_line_cap`
  each gain `"a0lite"`; and `test_references_carry_the_harness_namespace`'s loop gains
  `("a0lite", "-")`. Those tests then hold a0lite's render to the rendering properties SPEC.md,
  Rendering states. Tier: integration, through the `dev-render` and `render-agents-file` verbs as
  the fixture already runs them. Oracle: the rules those tests already hold. Setup: as the
  fixture's other slots; one more render adds about what one slot costs now. It fails on a tools
  table that leaves a read-only agent's list empty (the fixture's render refuses and every test in
  the module errors), on an a0lite render whose references take `:`, and on a definition whose
  a0lite render passes the line cap or carries a banner naming no source.
- Deletes `test_the_a0lite_plugin_json_builder_takes_only_a_plain_plugin_name`
  (`tests/render/test_render.py`): the refusal it pins is deleted, and its `devpro` case repeats
  what `test_a0lite_project_install_writes_its_plugin_folder` asserts of the installed
  `plugin.json`.
- `test_an_a0lite_harness_needs_every_text_but_its_tool_prefix` in `tests/render/test_render.py`:
  `dataclasses.replace(a0lite.HARNESS, display_name="")` raises `InputError` naming `a0lite`. The
  test makes no unmodified `dataclasses.replace(a0lite.HARNESS)`: the module's import already
  constructs a0lite's `HARNESS`, and that line is deleted. Behavior: ARCHITECTURE.md, Rendering,
  Harnesses and families — `__post_init__` exempts `mcp_tool_prefix` alone from the non-empty
  `HarnessText` check. Tier: unit, a constructor's validation. Oracle: the rule. Setup: none. It
  fails on an exemption that lets every `HarnessText` field be empty, and on a check that still
  refuses an empty `mcp_tool_prefix`.
- New case `kbase-under-a0lite` in `REFUSALS` for `test_render_refusals_write_nothing`: the change
  `["--harness=a0lite", "--components=kbase"]`, the record naming `a0lite` and `kbase`. Behavior:
  SPEC.md, Deployed Surfaces, Plugins — an a0lite render turning the kbase component on is refused
  with nothing written. Tier: integration, through `dev-render`. Oracle: SPEC's refusal. Setup: the
  test's own, unchanged. It fails on an implementation that renders the kbase skill under a0lite
  with an empty tool prefix, or refuses without naming the harness.
- New `test_the_edit_tools_rule_renders_only_where_the_harness_has_edit_tools` in
  `tests/render/test_render.py`: the shared claude agents file holds `harness.EDIT_TOOLS_RULE`'s
  text, read from the constant; the shared a0lite agents file holds none of its lines and still
  holds the *Coding* bullet that follows it, its first line read from claude's agents file, and the
  bullet that precedes it, its last line read from claude's agents file the same way. Behavior:
  ARCHITECTURE.md, Rendering, Harnesses and families — `edit_tools_rule` supplied under claude, none
  under a0lite — and Placeholders — an empty fill drops its item alone. Tier: integration, on the
  shared renders. Oracle: the constant and claude's own render. It fails on an a0lite render that
  keeps the rule, and on a list marker moved back inside `EDIT_TOOLS_RULE`, which makes the
  placeholder a continuation of the preceding item and drops that item under a0lite.
- New `test_the_cold_read_list_renders_under_every_harness` in `tests/render/test_render.py`: in
  every slot of `SLOTS`, the `development` skill's rendered `references/project-documents.md` holds
  the first line of each list item that follows the cold-read rule's item in the claude slot's
  rendering of that file, read from it. Behavior: ARCHITECTURE.md, Rendering, Placeholders — an
  `OptionalHarnessText` placeholder drops its own list item alone, never its neighbors — and
  Harnesses and families — `cold_read_rule` supplied under every harness. Tier: integration, on
  the shared renders. Oracle: the claude slot's render. Setup: the shared renders, no new slot. It
  fails on a harness value that leaves the cold-read list's first item empty while the
  placeholder stands outside a `- ` item, which drops the whole list — the a0lite render before
  this change.
- Changes `REFUSALS` for `test_render_refusals_write_nothing`, adding four cases, each with
  `["--harness=a0lite"]` as its change:
  - `a0lite-map-names-a-model`: settings `[a0lite.model-map]` with `"*" = "imp/q"`; the record
    names `a0lite`, `imp/q` and the settings file, and one of the six categories.
  - `a0lite-pin-names-a-model`: settings `[a0lite.agent-pins]` with `"architect" = "imp/q"`, a
    string pin, which the pin parser reads as the `primary` slot; the record names `a0lite`,
    `architect`, `primary`, `imp/q` and the settings file.
  - `a0lite-step-down-pin-names-a-model`: settings `[a0lite.agent-pins]` with
    `"architect" = { step-down = "imp/q" }`; the record names `a0lite`, `architect`, `step-down`,
    `imp/q` and the settings file.
  - `a0lite-map-names-a-misshapen-model`: settings `[a0lite.model-map]` with `"*" = "sonnet"`, a
    value no `provider/model` pattern admits; the record names `a0lite` and `sonnet`, and does not
    contain `a model for this harness is`, the clause with which both `model_pattern` refusals in
    `build_render` offer a harness's model shape. The record is the `takes_model_settings`
    refusal, never a shape refusal.
  The last case needs a check the test does not make today: `_refusal` gains a keyword
  `names_none_of: tuple[str, ...] = ()`, beside `names_one_of`, passed through to
  `test_render_refusals_write_nothing` as a further parameter, and the test asserts that the record
  contains none of its strings. Every existing case leaves it empty and is otherwise unchanged. The
  parameter keeps the case in `REFUSALS`, so it is held to writing nothing as the others are.
  Behavior: SPEC.md, Rendering — under a0lite a category map member or an agent pin, in either
  slot, other than `inherit` is refused with nothing written; and ARCHITECTURE.md, Rendering,
  Harnesses and families — a harness that takes no model settings has no model shape, and its
  `model_pattern` checks never run. Tier: integration, through `dev-render`. Oracle: SPEC's
  refusal, and for the fourth case the shape refusals' own clause, read from `build_render`'s two
  messages. Setup: the test's own, gaining `names_none_of`. The first three fail on an a0lite
  render that accepts the model and writes definitions that carry none, and the third also fails
  on a check that reads the `primary` slot alone. The fourth fails on a profile that keeps a0lite's
  model pattern and lets its shape refusal answer first. `model_pattern` checks left unguarded
  meet a0lite's unset pattern on every a0lite render, so the shared fixture's a0lite slot ends with
  an error other than a refusal and every test in the module errors. No test holds the refusal to
  reading `takes_model_settings` rather than the harness's name: `build_render` takes a harness
  name and looks the harness up, so no test hands it a modified harness, and review alone holds
  that.
- Changes `tests/render/conftest.py`'s `SETTINGS_TEXT`: it gains `[a0lite.model-map]` with
  `"*" = "inherit"` and `[a0lite.agent-pins]` with
  `"python-coder" = { primary = "inherit", step-down = "inherit" }`. Behavior: SPEC.md, Rendering —
  `inherit` is accepted under a0lite as a map member and in either pin slot. Oracle: the fixture's
  own setup, which fails on a refusal. It fails on a check that refuses every a0lite setting rather
  than every non-`inherit` one: the shared render's setup fails and every test in the module
  errors.
- The reload sentences take no new test. The constant each harness's `reload_rule` and the guide
  share is what keeps the printed sentence and the guide's from parting, and a test comparing the
  two would pin the constant to itself. `test_no_prompt_repeats_a_passage`, over the a0lite slot,
  fails where the guide carries a0lite's sentence twice. Renders and copies' install test reads
  a0lite's printed sentence from the harness module.

