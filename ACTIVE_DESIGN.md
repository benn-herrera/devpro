# Render integration tests, a checkable no-repeat rule, and an anchor in its own paragraph

A maintainer or agent who changes the definitions, a harness, a family or the renderer learns
from `just test` when a rendering outcome SPEC.md states breaks: the namespace on a reference, a
model line, a component that changes more than it adds, tuning text that replaces base text, a
body that cannot stand without its carrier, a prompt that repeats a passage, a rendered
definition over the line cap, or a settings-file refusal that writes first. An integration suite
runs the `dev-render` and `render-agents-file` maintainer verbs in-process, through
`devpro.cli.main`, renders each harness once for the whole module, and takes its signal from the
log. SPEC.md states the no-repeat rule as a count of repeated 15-word runs, so it can be checked
directly. The `applied-mathematician` anchor moves to a paragraph of its own, so a family that
leaves it unfilled renders the base text. No runtime check is added. The profiler gets its suite
later, and nothing here constrains it.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The
summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Rendering](PROJECT_DOCS/SPEC/rendering.md)

**As it stands:**

```markdown
- **No shared clause twice in one prompt.** No prompt delivers one shared clause, paragraph or list
  item twice. A prompt is one rendered definition taken together with the installed agents file, and
  for a command or skill also every rendered definition reached from it through `@<path>` lines,
  following on from each reached command or skill (an agent or supporting file reached loads
  nothing further); the agents file's own rendered definition is a prompt alone. The property covers a
  definition's base text; tuning text and the values a rendering or a clause fills into a definition
  — a directory name, a tool spelling, the agents-file name — are not held to it.
```

**Becomes:**

```markdown
- **No passage twice in one prompt.** A prompt is one rendered file's text after its banner
  carrier — a definition's own file or a skill's supporting file alike — taken together with the
  installed agents file, and for a command or skill also every rendered definition reached from it
  through `@<path>` lines, following on from each reached command or skill (an agent or supporting
  file reached loads nothing further). No prompt repeats a passage: with the prompt's text
  case-folded, every character that is not a letter or a digit read as a space, and each run of
  whitespace read as one space, no run of 15 consecutive words occurs twice in it. The whole
  rendered text counts: a family's tuning text and every value a rendering fills in are held to the
  rule as the base text is.
```

## ARCHITECTURE delta

### [Agents File](PROJECT_DOCS/ARCHITECTURE/agents-file.md)

**As it stands:**

```markdown
because both load into one session and no shared clause appears twice in one prompt (SPEC.md,
Rendering).
```

**Becomes:**

```markdown
because both load into one session and no passage appears twice in one prompt (SPEC.md,
Rendering).
```

### [Structural rules](PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md)

**As it stands:**

```markdown
- **No shared clause twice in one prompt.**
  - A prompt is one rendered definition taken together with the installed agents file; the agents
    file's own rendered definition is a prompt alone. A command or a skill entry file also takes
    each rendered definition an `@<path>` line in its text names, and follows the `@` lines of each
    such rendered definition that is itself a command or a skill entry file, transitively; a
    skill's supporting file does not load what it names. A line names a rendered definition when
    its path ends in that definition's rendered path.
  - Each shared clause is reached once, counted through the clauses that compose it. A clause passed
    to a text function counts once for each time the function interpolates it.
  - Each paragraph or list item appears once across every rendered definition in the prompt.
  - A `clauses.py` constant carrying a value rather than a clause is not a shared clause;
    `clauses.VALUE_CONSTANTS` declares the set, and a new value constant is added there.
```

**Becomes:**

```markdown
- **A shared clause is reached once per prompt.** The rule serves SPEC.md's *No passage twice in
  one prompt*, and reads its prompt as that statement gives it. The render suite checks that outcome
  over the rendered text; this rule is how a definition's source is written to meet it.
  - Each shared clause is reached once, counted through the clauses that compose it. A clause passed
    to a text function counts once for each time the function interpolates it.
  - A `clauses.py` constant carrying a value rather than a clause is not a shared clause;
    `clauses.VALUE_CONSTANTS` declares the set, and a new value constant is added there.
```

## Code delta

### [Rendering](PROJECT_DOCS/SPEC/rendering.md)

**CODE:** Three fixes, all held to this leaf, which allows one entry. The first is held to its
byte-identical statement. The second and third are held to its *No passage twice in one prompt*
bullet, as this design's SPEC delta gives it.

**1. The anchor in its own paragraph.** Its oracle is SPEC.md, Rendering: "A definition whose anchors the loaded family
does not fill is byte-identical, below its banner, to its base text". `applied_mathematician.py`
writes `@!fam-ask-vs-stipulate!@` on a line of its own inside the *Ask for what you need* list.
`render.filled_text` drops only a whole paragraph that fills to nothing, so under every family but
gemma-4 the anchor fills to an empty line inside that list paragraph. The anchor moves to a
paragraph of its own: a blank line before it, after the *Ask for what you need* bullet, and a blank
line after it, before the *Cooperative critique* bullet. The existing paragraph drop then removes it
with its blank line where it fills to nothing. The renderer does not change.
- Under a family that leaves the anchor unfilled, the rendered bytes are unchanged: the dropped
  paragraph leaves `close.`, one blank line, then the next bullet, the bytes the empty line gives
  today.
- Under gemma-4, the tuning text moves from a lazy continuation line of the bullet to its own
  paragraph between the two parts of the list. It opens "The ask above extends to functional forms
  and boundary conditions", and still reads correctly there, extending the bullet directly above.
- The comment above the overlay in `devpro/families/gemma_4.py` becomes, exactly:

  ```text
  # ask-vs-stipulate: observed behavior — silently filling axiom gaps with textbook
  # conventions; model — Gemma 4 31B-it, probe data 2026-04-29. The anchor renders as its own
  # paragraph after the "Ask for what you need" bullet, so the text opens by extending that ask;
  # its source is applied_mathematician.py, the interactive seat, the only one with a channel to
  # ask on.
  ```

The `reference-gemma` slot and `just render-diff` show the change, and `just retake-reference`
follows its acceptance (CONVENTIONS.md, *Reference retakes follow acceptance*). That the claude,
opencode and mage renders stay byte-identical rests on `just render-diff` against their reference
slots at the retake, not on a gating test. Its test is `test_tuning_text_only_adds_at_anchors`.

**2. The network-API defaults stated once.** The `development` skill's *Dispatch* bullet in
`devpro/definitions/skills/development/skill.py` restates the 21-word defaults sentence of the
agents file's network-API rule (`harness_agents_file.py`). Both load into one prompt, so the
prompt repeats a passage. The bullet keeps its own point and its *Purpose*, and refers to the
agents file's rule for the defaults. Its source text becomes, exactly:

```text
- A package whose code calls a network API carries that API's usage guidelines in its brief; where
  none is published, its brief carries the defaults the rule *Code that calls a network API
  follows the usage guidelines provided for it* sets. *Purpose:* the agent writing the code cannot
  comply with limits it was never given.
```

The bullet names the rule by its bold lead, which `harness_agents_file.py` writes as plain text,
the same under every harness, and names no file: under claude the project's `CLAUDE.md` is a
redirect to `AGENTS.md`, so a file name would point a reader at the wrong file. The agents file
is unchanged.

**3. The prompt-engineer intro names its findings.** In
`devpro/definitions/agents/prompt_engineer.py`, the *Doc review* section's opening paragraph spells
out "a claim about the
owner's intent, permission or practice that the owner's own words do not authorize". The
*Dangling reference* list item under *Definitions, commands and skills* says the same, so the prompt
repeats 19 words. The text is the module's own, not a `devpro.clauses` constant, so no other
definition changes. The paragraph's last sentence becomes, exactly:

```text
Two findings under *Definitions, commands and skills* apply to every document this seat reviews,
at the severity that list gives them: the owner-intent half of *Dangling reference* (*Owner intent
traces to the owner*), and *Two-dimensional structure or an unchecked derived view*.
```

Fixes 2 and 3 change the rendered `development` `SKILL.md` and `prompt-engineer.md` under every
harness and family. The four reference slots and `just render-diff` show them, and
`just retake-reference` follows their acceptance. Their test is `test_no_prompt_repeats_a_passage`
at a run length of 15. It fails on today's text, on these two prompts alone, and passes once both
fixes land.

**TEST:**

Setup common to every entry of this delta:

- **Where the tests sit.** Every new test is in `tests/render/test_render.py`, beside the existing
  `test_restricted_tools_rendering_empty_is_refused`. The shared fixture and its settings text sit
  in a new `tests/render/conftest.py`.
- **`expect_one`.** `tests/install/conftest.py`'s `expect_one` moves to `tests/logcheck.py`, beside
  `Logged`, and loses nothing. It finds the one record of a level whose message contains each given
  value, expects it, and returns it. Given no values, it finds the one record of that level.
  `tests/install/conftest.py` and `tests/install/test_install.py` import it from there. The render
  suite needs the same find, and importing one suite's conftest from another would tie the suites
  together.
- **The settings file.** One TOML text, a constant in `tests/render/conftest.py`, the test's own:

  ```toml
  [claude.model-map]
  "*" = "sonnet"

  [claude.agent-pins]
  "*-coder" = "haiku"
  "python-coder" = { step-down = "fable" }

  [mage.model-map]
  "*" = "inherit"
  "stem-mechanical" = "haiku"
  ```

  It names no opencode table, so opencode renders with its default category spec, `inherit`, whose
  text is empty.
- **The shared renders.** One module-scoped fixture, `shared_renders`, in `tests/render/conftest.py`
  renders every slot the read-only tests read, once, and checks the log. It follows
  `tests/install/conftest.py`'s `shared_install` pattern:
  - It writes the settings file under a `tmp_path_factory` directory. Under its own scratch `HOME`,
    its own `DEVPRO_LOG` file and `DEVPRO_DEV=1`, all set with `pytest.MonkeyPatch.context()`, it
    runs these through `tests/conftest.py`'s `cli_status`. Each `--out` directory is made empty first.
    - `claude`: `dev-render --out <dir> --harness=claude --components=kbase --config-file=<file>`;
    - `claude-no-kbase`: the same without `--components`;
    - `claude-gemma-4`: the `claude` argv with `--family=gemma-4`;
    - `opencode`: the `claude` argv with `--harness=opencode`;
    - `mage`: the `claude` argv with `--harness=mage`;
    - for each of `claude`, `opencode` and `mage`, `render-agents-file --components=kbase <harness>
      <dir>/agents-file.md`, into a directory of its own.
  - Its setup fails where any run's status is not 0, or where the log, reconciled with
    `tests/logcheck.py`'s `Logged` and `reconcile`, holds any warning-or-above record. That is the
    positive half of the Package and Command entry's test: under `DEVPRO_DEV=1` the verbs run.
  - It yields each slot's output root by slot name, and each harness's agents file path.

  A test reads the slots in place and writes nothing in them. It uses none of `run_verb`, `logged`
  or `shared_install`. The function-scoped tests below pass `--config-file` on every run that gets
  past argument parsing, so none reads the operator's settings file (CONVENTIONS.md, *Scratch for
  tests and recipes*), and none needs a scratch `HOME`.
- **Shared names.** Two helpers in `tests/render/test_render.py` serve several tests:
  - `rendered_definitions(root)` lists every `.md` file under `root`'s `agents/`, `commands/` and
    `skills/`, each marked as a supporting file or not. A file under `skills/<name>/` other than
    `SKILL.md` is a supporting file. Harness-rendered files, such as `.mcp.json`,
    `.claude-plugin/plugin.json` and `registry.json`, carry no banner and are never among them.
    Every test below that reads rendered files iterates over this list.
  - `carrier_and_body(text)` splits a rendered definition into its banner carrier and its body. A
    file whose first line is `---` has as its carrier every line through the next `---`, and its
    body is the rest. Any other file has as its carrier its leading lines through the one that
    closes an HTML comment, then the blank line after it, and its body is the rest. A file that
    fits neither form fails the test that reads it.
  - The agents a slot ships, and each one's category, are taken from
    `devpro.definitions.discover()`: the definitions whose kind is `Kind.AGENT`. That is the
    definitions' own declaration, read rather than copied.
- **Added run time.** About 0.8 s in all, estimated, beside today's 3.2 s pytest run. The package
  that lands the suite reports the measured figures from `just test-durations` in its report.

Tests, in `tests/render/test_render.py`:

- **`test_render_refusals_write_nothing`** — new; integration; parametrized. Shows: a refusal of
  the operator's input comes "before anything is written", and the maintainer verbs exit 2 on a
  refusal, printing `error: <message>` (Package and Command). Setup: `DEVPRO_DEV=1` set with
  `monkeypatch`. Each case writes its own settings text to a file under `tmp_path`, or an empty
  file where the case names none. It runs `dev-render --out <tmp_path>/out --harness=claude
  --config-file=<file>` and the case's change through `run_verb`; `<tmp_path>/out` exists and is
  empty. Nothing is faked. Each case lists the values its error record must name, from the
  SPEC.md statement that is its oracle. The harness names come from `devpro.context.harnesses()`
  and the category names from `devpro.vocabulary.CATEGORIES`, both read from the package. The
  cases:
  - `--config-file` naming a file that does not exist: the path ("an explicitly named file that
    does not exist is refused, naming the path");
  - a file holding `[claude` alone: the path, and `line 1` ("naming the file and the line");
  - `[vscode]`: `vscode`, and each name `harnesses()` gives ("naming the table and the supported
    harnesses");
  - `[claude]` holding `model = "opus"`: `model-map` and `agent-pins` ("naming the model-map and
    agent-pins tables an entry belongs in");
  - `[claude.model-map]` holding `"nope-*" = "opus"`: the path ("An entry matching no category is
    refused");
  - `[claude.model-map]` holding `"stem-*" = "opus"`: the path ("a table leaving a category
    unnamed at its end is refused, with no fallback to the family");
  - `[claude.model-map]` holding `"*" = "gpt-4"`: `gpt-4`, the path, and one of the `CATEGORIES`
    ("naming the category ... the value, and the settings-file entry ... that supplied it");
  - `[claude.agent-pins]` holding `"architect" = 3`: `[claude.agent-pins]`, `architect` and `int`
    ("naming the table, the entry and what makes it no pin: for a value that is neither a string
    nor a table, its type");
  - `[claude.agent-pins]` holding `"architect" = { primary = "opus", fallback = "haiku" }`:
    `fallback` ("a key naming neither slot");
  - `[claude.agent-pins]` holding `"nobody" = "opus"`: `nobody` ("An entry matching no agent is
    refused, naming the glob");
  - `[claude.agent-pins]` holding `"architect" = { step-down = "gpt-4" }`: `architect`,
    `step-down`, `gpt-4` and the path ("naming ... the agent and the pin's slot ..., the value,
    and the settings-file entry");
  - `--components=nope`: `kbase` ("refused, naming the optional components"; Plugins);
  - `--family=nope`: no value, since SPEC.md states only that `--family` takes the family names;
  - `--harness=vscode`: no value, since SPEC.md states only that `--harness` takes the harness
    names;
  - `--out` naming `<tmp_path>/missing`, which does not exist: no value ("`<dir>`, an existing
    directory"; Surfaces and layout).

  Each case asserts exit 2, and finds and expects its one `error` record through `expect_one`.
  Each asserts `<tmp_path>/out` is still empty, and the `--out` case that `<tmp_path>/missing`
  still does not exist. Fails on:
  - a settings check moved after `write_renders` starts writing; today `render_all` builds every
    text before `write_renders` writes any, so this test guards that order;
  - a refusal reported as a warning with exit 0;
  - a refusal that falls back to the family's map;
  - an output root created where it is missing;
  - a pin merged with an earlier entry instead of refused.

  Setup cost: no case renders; about 0.1 s for all.
- **`test_step_down_model_omits_each_inherit_side`** — new; integration. Shows: a definition that
  declares no category carries the step-down model "as `stem-mechanical=<model>,
  comm-mechanical=<model>`"; "A side whose member renders as the harness's inherit text ... is
  omitted, and where every side is, the step-down model appears nowhere." Oracle: those statements,
  with the models the settings file sets. Setup: the `claude`, `mage` and `opencode` slots, read
  only. Each slot's files are those `rendered_definitions` lists. Asserts some file in `claude`
  contains `stem-mechanical=sonnet, comm-mechanical=sonnet`. Asserts some file in `mage` contains
  `stem-mechanical=haiku`, and none contains `comm-mechanical=`. Asserts no file in `opencode`
  contains `stem-mechanical=` or `comm-mechanical=`. Fails on: an inherit side rendered as
  `comm-mechanical=inherit`, or as `comm-mechanical=` with an empty model; the step-down model
  taken from the family instead of the effective map. Adds no render.
- **`test_references_carry_the_harness_namespace`** — new; integration. Shows: "A
  cross-definition reference renders with the plugin's namespace under the harness: under claude
  and mage `<plugin>:<name>` ..., and under opencode `<plugin>-<name>`", "the id the registry
  registers it under" (Installed tree). Oracle: those statements. Setup: the `claude`, `mage` and
  `opencode` slots, read only. The shipped names are each slot's `agents/*.md` stems and
  `skills/*` directory names. In every file `rendered_definitions` lists, the test finds every match
  of `devpro` followed by `:` or `-` and a shipped name, ending at a word boundary. Its docstring
  notes that literals such as `devpro-dispatch`, `devpro-help` and `.devpro-temp` match no shipped
  name, so they never count as references. Asserts that under `claude` and `mage` there is at least
  one `:` match and no `-` match. Asserts that under `opencode` there is at least one `-` match and
  no `:` match, and that every `-` match is an `id` the slot's `registry.json` holds. Fails on: a
  harness given the other harness's prefix; a reference rendered bare; under opencode, a reference
  to a definition the registry does not register. Adds no render.
- **`test_tuning_text_only_adds_at_anchors`** — new; integration; the test of this entry's code
  change. Shows: "A model family's tuning text may extend a definition's base text at anchors; it
  can never replace, suppress, or fork that text. A definition whose anchors the loaded family does
  not fill is byte-identical, below its banner, to its base text rendered under the same harness
  and category map." Oracle: that statement. Setup: the `claude` and `claude-gemma-4` slots, read
  only. Both render under claude with the settings file's one map, so they differ only in family.
  It first asserts `families()["claude"].overlays` is empty, read through
  `devpro.context.families()`. The claude render is the base text only while that holds, and a
  claude overlay added later is reported as the cause rather than as a diff. Asserts both slots
  hold the same set of paths, and that at least one file differs, since gemma-4 fills an anchor.
  For each file whose bytes differ, the `difflib` opcodes that turn the `claude` file's lines into
  the `claude-gemma-4` file's are `equal` and `insert` alone. Fails on: today's anchor site, whose
  empty line the tuned side replaces; tuning text that replaces or removes base text; a family that
  changes a model line under a map the settings file supplies. Adds no render.
- **`test_no_prompt_repeats_a_passage`** — new; integration. Shows the *No passage twice in one
  prompt* statement as this design's SPEC delta gives it. Oracle: that statement, its run length,
  15, held as a constant copied from SPEC.md. Setup: the `claude`, `claude-gemma-4`, `mage` and
  `opencode` slots, read only. Each takes its harness's agents file; `claude-gemma-4` takes claude's,
  since an agents file renders under the default family whatever the invocation's. Including
  `claude-gemma-4` holds tuning text to the rule, as the statement does. Every file
  `rendered_definitions` lists, supporting files included, is one prompt with its agents file: the
  file's text after its banner carrier, from `carrier_and_body`.
  - Normalization, as the statement gives it: `str.casefold()` on the text, each character for
    which `str.isalnum()` is false replaced by a space, then `str.split()` into words.
  - Counting: `Counter(windows(file_words)) + Counter(windows(agents_words))`, where `windows`
    yields every run of 15 consecutive words as a tuple. No window spans the two texts. A repeat
    inside the agents file alone fails every prompt.
  - Asserts no window counts more than one. The failure names each repeated phrase, the file and
    the agents file.
  - Asserts no body holds a line matching `^@\S`. No definition today carries an `@<path>` line, so
    no prompt takes a reached definition. The day one appears, this assertion fails, saying the
    test must now follow reached definitions.

  Fails on: a definition that carries a clause the agents file also carries; a clause written into
  one definition twice; a text function that puts its clause in twice; tuning text that repeats a
  passage of its definition; today's `development` `SKILL.md` and `prompt-engineer.md`, which fixes
  2 and 3 of this entry correct. Adds no render.

Existing tests:

- `tests/render/test_render.py::test_restricted_tools_rendering_empty_is_refused` is kept
  unchanged. It is the only test of a refusal no shipped definition reaches, and dropping the
  refusal fails it.
- `tests/test_placeholder.py` is deleted. `assert True` is a test no logic error can fail.
- The search: `grep -rn -E 'render|build_render|DEVPRO_DEV|filled_|agent_fields|harness_named|definitions\(|discover' tests devtools/tests`
  returns `tests/render/test_render.py` alone. The install suite renders through `install`. Its
  tests assert install outcomes (`tests/install/test_install.py`) and no rendered content, so
  none overlaps this suite. The `render-diff` reference slots report differences for a reader to
  judge and gate nothing (`justfile`, `render-diff`'s note). None of these tests reads a reference
  slot or compares content against an accepted baseline, so none duplicates what they show.

### [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**CODE:** none

**TEST:**

- **`test_a_placeholder_drops_its_row_or_table_or_is_refused`** — new; unit, for the fill's drop
  rules, which are tricky logic that no shipped definition reaches. Every optional reference a
  definition carries in a table row names `docdicer`, which ships with every install, and none
  stands in a header row. Parametrized. Shows: "where such a placeholder stands in a body row ...
  that row alone is dropped and the table stands; one in the header or the delimiter row drops the
  table whole"; "A plain reference to a definition outside the shipped set refuses the render,
  naming the citing definition and the referent"; "A placeholder-shaped span naming no key ... is
  refused, naming the definition and the span." Oracle: those statements, with each expected text
  built from the case's own input. Setup: `build_render(harness="claude", components="",
  family="claude")`, so `kbase` does not ship. Each case builds a probe skill `Definition` whose body
  holds the case's text, as the existing test builds its probe agent, and calls
  `render.filled_body`. Nothing is faked. The optional reference is spelled
  `vocabulary.optional_reference("kbase")` and the plain one `vocabulary.reference("kbase")`. The
  cases:
  - a table of a header row, a delimiter row and two body rows, the second holding the optional
    reference, then a paragraph: the result is the table without that row, then the paragraph;
  - the same table with the optional reference in its header row instead: the result is the
    paragraph alone;
  - a paragraph holding the plain reference: `InputError` naming `probe` and `kbase`;
  - a paragraph holding `@!zzz-nope!@`: `InputError` naming `probe` and `@!zzz-nope!@`.

  Fails on: a body-row reference that drops the whole table; a header-row reference that drops the
  header alone and leaves the rows; a plain reference filled as empty instead of refused; an
  unknown span left in the text. The optional-reference paragraph drop and the unfilled anchor
  paragraph are not cases here: the Plugins entry's test and the Rendering entry's
  `test_tuning_text_only_adds_at_anchors` show both over the shipped
  definitions. Setup cost: a few milliseconds.

No existing test changes.

### [Plugins](PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md)

**CODE:** none

**TEST:**

The setup is the common setup the Rendering entry of this delta states.

- **`test_a_component_only_adds`** — new; integration. Shows: "The optional kbase component adds,
  and only adds" the `kbase` skill and its supporting files, the `kbase` MCP entry and the
  optional references to it. From Rendering, it shows that where an optional reference's "referent
  does not ship, the paragraph holding it is dropped whole — or, where it stands in a table's body
  row, that row alone — and the rest of the definition is unchanged". Oracle: those statements.
  Setup: the `claude` and `claude-no-kbase` slots, read only. Both use the same settings file, so
  they differ only in the component. Asserts every path only in `claude` is under
  `skills/kbase/` or is `.mcp.json`, and that no path is only in `claude-no-kbase`. Asserts at
  least one file in both slots differs. For each such file, the `difflib` opcodes that turn the
  `claude-no-kbase` file's lines into the `claude` file's are `equal` and `insert` alone. Every
  paragraph of each inserted block, split at blank lines, contains `kbase`. Fails on: a dropped
  optional reference that leaves an empty paragraph or a stray blank line; a drop that takes the
  heading or sentence beside the paragraph; a component that changes text outside its optional
  references; a kbase file rendered without the component. A plain reference to `kbase` outside
  its own files refuses the `claude-no-kbase` render and fails the fixture. Adds no render.

No existing test changes.

### [Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)

**CODE:** none

**TEST:**

- **`test_maintainer_verbs_exist_only_under_devpro_dev`** — new; integration; parametrized over
  `DEVPRO_DEV` unset and `DEVPRO_DEV=0`, each set with `monkeypatch`. Shows: "Three maintainer
  verbs — `dev-render`, `render-agents-file` and `harness` — exist only where the environment
  variable `DEVPRO_DEV` is `1`. Elsewhere they are absent from `--help` and refused as an invalid
  choice". The `1` half is the shared fixture's, whose renders exit 0. Oracle: that statement.
  Setup: an empty `<tmp_path>/out`. The test runs `dev-render --out <tmp_path>/out
  --harness=claude`, `render-agents-file claude <tmp_path>/agents-file.md` and `--help` through
  `run_verb`. Nothing is faked. Asserts the first two exit 2, `<tmp_path>/out` is still empty and
  `<tmp_path>/agents-file.md` does not exist. Asserts `--help` exits 0. It reads the verb names
  `--help` offers from the `{...}` choices group of its usage line, and asserts they include
  `install` and none of `dev-render`, `render-agents-file` and `harness`. Fails on: the verbs
  registered whatever the environment; a gate that accepts any non-empty value, which the `0` case
  catches. Setup cost: argument parsing alone, a few milliseconds per case.

No existing test changes.

### [Bodies usable without frontmatter](PROJECT_DOCS/SPEC/bodies-usable-without-frontmatter.md)

**CODE:** none

**TEST:**

The setup is the common setup the Rendering entry of this delta states.

- **`test_a_rendered_body_stands_without_its_carrier`** — new; integration. Shows: "Dropping it,
  every line through the one that closes the frontmatter or the blank line that ends the comments,
  yields the body entire", and "The extracted body does not carry the definition's model line".
  From Installed tree, it shows "Under opencode every rendered file is written without
  frontmatter". Oracle: those statements, and `identity.GENERATED_MARK`, read from the package, as
  the banner's mark. Setup: the `claude`, `mage` and `opencode` slots, read only. Asserts:
  - under `claude` and `mage`, for every file under `agents/`, the carrier opens with `---` and its
    second line holds the mark. The body holds a non-blank line and no line holding the mark. Where
    the carrier holds a `model:` line, that line does not occur in the body;
  - under `opencode`, for every file `rendered_definitions` lists, the file does not open with
    `---`, and its carrier is a comment holding the mark, then a blank line. The body holds a
    non-blank line and no line holding the mark.

  Fails on: a banner moved below the frontmatter into the body; the model line written into the
  body as well as the frontmatter; a frontmatter that does not close, so the body runs on with
  fields; an opencode file given frontmatter. Adds no render.

No existing test changes.

### [Installed tree](PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)

**CODE:** none

**TEST:**

The setup is the common setup the Rendering entry of this delta states.

- **`test_dispatch_fields_sit_in_frontmatter_or_registry`** — new; integration. Shows: under
  claude and mage, an agent's "frontmatter carries the dispatch fields the harness reads, each in
  that harness's spelling: `name`, `description` and, unless its model renders empty, `model`",
  and "a skill entry file's frontmatter is `name` and `description`" (Surfaces and layout). Under
  opencode "the registry holds a record for every such file whose definition is an agent: its id,
  `<plugin>-<name>`, its `description`, `mode: subagent` and, unless its model renders empty, the
  `model`", and a skill entry file's "`name` and `description` come from the registry". From
  Rendering, it shows:
  - an agent a pin matches renders with the pin's primary, and every other agent with its
    category's member;
  - "the last entry matching an agent replacing every earlier one whole";
  - "a table naming only `step-down` leaves the primary the category member's".

  Oracle: those statements, the settings file's map and pins, and the agents and categories
  `discover()` declares. Setup: the `claude`, `mage` and `opencode` slots, read only. The field
  lines are read from the carrier `carrier_and_body` gives. Asserts:
  - under `claude`, each agent's file `agents/<name>.md` has field lines including `name`,
    `description` and `model`. `name` is `<name>`, and `description` is non-empty. `model` is
    `haiku` where `<name>` matches `*-coder` and is not `python-coder`, and `sonnet` otherwise;
  - under `mage`, each agent's file has `name`, `description` and `model`. `model` is `haiku`
    where the agent's category is `stem-mechanical`, and otherwise mage's `inherit_text`, read
    through `devpro.context.harness_named("mage")`;
  - under `claude` and `mage`, each `skills/<skill>/SKILL.md` has exactly the field lines `name`
    and `description`, with `name` equal to `<skill>`;
  - under `opencode`, `registry.json` parses as JSON. For each agent it holds an agents record
    whose `id` is `devpro-<name>`, with a non-empty `description`, `mode` `subagent` and no `model`
    member, since opencode's default map is `inherit` and its inherit text is empty. For each
    `skills/<skill>/` it holds a skills record whose `id` is `devpro-<skill>`, with a non-empty
    `description`.

  Fails on:
  - pins matched against namespaced names, which the exact `python-coder` entry refuses;
  - a later pin entry merged with an earlier one, which gives `python-coder` `haiku`;
  - the family's map used where the settings file supplies one;
  - a model-map entry applied to the wrong category under mage;
  - a skill entry file given an agent's fields;
  - an empty model written as `model:` or as an empty registry member;
  - an agent left out of the registry.

  Adds no render.

No existing test changes.

### [Generated files](PROJECT_DOCS/SPEC/generated-files.md)

**CODE:** none

**TEST:**

The setup is the common setup the Rendering entry of this delta states.

- **`test_every_banner_names_its_source`** — new; integration. Shows: "Every banner claiming a
  definition is generated names the source it was rendered from", for a supporting file as for a
  definition's own file. Oracle: that statement, `identity.GENERATED_MARK` as the mark, and the
  checkout, the parent of the `devpro` package's directory, as where a source is found. Setup: the
  `claude`, `mage` and `opencode` slots, read only. For every file `rendered_definitions` lists,
  the test finds the carrier line holding the mark. Asserts one of its whitespace-separated tokens
  is a relative path naming an existing file or directory below the checkout's
  `devpro/definitions/`. Fails on: a banner naming an absolute path; a definition package named
  with a `.py` suffix, a file that does not exist; a supporting file whose banner names nothing.
  Adds no render.
- **`test_no_rendered_definition_passes_the_line_cap`** — new; integration. Shows: "the
  rendered-line cap, at most 500 lines after the banner, every rendered definition; ... [it does
  not] apply to a supporting file". Oracle: that statement. Setup: the `claude`, `claude-gemma-4`,
  `mage` and `opencode` slots, read only; `claude-gemma-4` is there because tuning text adds lines.
  Asserts each file `rendered_definitions` lists that is not a supporting file holds at most 500
  lines after the line holding the mark. Fails on: a definition, a harness's paragraphs or a
  family's tuning text filled into one, that takes a rendered definition past the cap. Nothing in
  the package checks the cap, so this test is the only gate on it. Adds no render.

No existing test changes.
