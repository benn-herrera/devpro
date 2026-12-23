# Post-plan review — a0lite harness support

Reviewers: `devpro:python-coder` (code and tests), `devpro:architect` (structure and the project
documents' claims about the code), `devpro:tech-writer` (README.md), `devpro:prompt-engineer`
(rendered definitions and the project documents). Each read the project documents and the active
design, not the plan, over `git diff e1b22543..HEAD`. Findings the session recorded while the plan
ran (package reports, the delta application's doc-set search, a live a0lite run on Qwen4-35B-A3B)
are folded in where they share a root cause. Severity: High / Warning / Note.

No reviewer found a Critical defect. a0lite stays a profile: shared code branches on `Harness`
fields, never on the harness's name; the plugin entry imports nothing from devpro and holds no copy
of definition text; its host calls match a0lite 0.19.0's source.

## G1 — a0lite's development skill: the cold-read list and the dispatch rule

- **High.** a0lite's empty `cold_read_rule` (`devpro/harnesses/a0lite.py`) sits on the first line of
  the cold-read list paragraph in `devpro/definitions/skills/development/project_documents.py:102-119`
  and carries its own `- `, so the list-item rule does not apply and the whole paragraph drops: the
  four harness-independent bullets (orientation questions only, SPEC read twice, what counts as a
  finding, the stop) go with it. What remains tells the session to give the document "to
  `devpro-architect`", which under a0lite starts a child that loads the project's instruction files —
  a read that is not cold, where the design says a0lite supports none. Fix: a non-empty a0lite
  `cold_read_rule` saying no cold read runs there: "- Under a0lite no cold read runs: a dispatched
  reader is an a0lite process started in this repository, which loads the project's instruction
  files, so it cannot read cold. Skip the reads this section gives, and where a step calls for a cold
  read, report the document as not cold-read." ARCHITECTURE `rendering/harnesses-and-families.md`'s
  `cold_read_rule` description follows ("supplied under every harness — a0lite's stating that none
  runs there").
- **High.** a0lite's `_DISPATCH_FORM_RULE` puts the header-line sentence after the command template and
  gives the brief file no reason; the live run showed a real model passing the brief inline and
  omitting the `devpro-dispatch:` line. `$A0LITE` and the empty `--session=` are also unexplained, and
  dropping `--session=` routes the brief into the calling session. Fix: reorder so the brief file and
  its header come first, each non-obvious part with its reason; the shared `DISPATCH_HEADER_SENTENCE`
  and `NESTED_DISPATCH_SENTENCE` stay the constants:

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
- **Note.** `{clauses.DISPATCH_FORM_RULE}` stands at column 0 without `- ` in
  `devpro/definitions/skills/development/skill.py`, so the list-item rule reads it as a continuation
  of the *dispatch note* item; a harness that left it empty would drop that item too. Nothing drops
  today. Fix: the `EDIT_TOOLS_RULE` form — `- {clauses.DISPATCH_FORM_RULE}` in the source, each
  harness's constant without its leading `- `.

## G2 — "does this harness take this target" has several homes, and they disagree

- **Warning.** The home-directory skip is spelled at three sites (`install.py` `install_selected`,
  `uninstall.py:74`, `uninstall.py:92`), and `install_target.py:52`, `:63` repeat the `user_level`
  test, all anticipating `_refuse_home_install`. The instance-home half of that refusal has no matching
  skip: `_installed_trees` resolves every harness at a non-home target, so `devpro uninstall <dir at or
  under ~/.a0lite>` holding only a claude or opencode tree is refused naming a0lite, and the other
  harness's uninstall never runs. Fix: one predicate in `install_target.py` (e.g.
  `takes_install_at(harness, target)`) covering both the home and the instance-home case; the loops
  filter on it; `resolve_install_target` keeps the refusal for an explicit `--harness`. A test pins
  the uninstall under `~/.a0lite` running the other harness's uninstall.
- **Note.** In the settings-file loop at home, an a0lite entry set to `never` also logs the
  pass-over warning; `never` should pass silently as it does for every other harness.
- **Note.** `Harness.user_level`'s docstring (`devpro/harness.py`) says false "refuses a
  home-directory target"; the settings-file loop and uninstall pass over it. The predicate's
  docstring carries the true statement.

## G3 — an empty MCP prefix is the only "no MCP client" signal, and its guard is keyed to kbase

- **Warning.** `context.py:445-448` refuses a render that ships kbase under a harness with an empty
  `mcp_tool_prefix`; the fact that only kbase names the placeholder is stated in a docstring and
  checked by nothing. A later definition naming an MCP tool would render a bare name under a0lite.
  Fix: `render.filled_text` refuses `HarnessText.MCP_TOOL_PREFIX` filling to `""`, naming `where` and
  the harness; the `build_render` check is deleted so the rule has one home (the `kbase-under-a0lite`
  refusal case keeps passing).
- **Note.** The empty-prefix-means-no-client inference also sits in `harness.py` (`__post_init__`) and
  `devtools/scripts/_render-slot.sh`; a named `Harness` property read by `context.py` would carry it,
  with the script's comment naming the property it mirrors.

## G4 — the project documents left false or incomplete by the change

From the delta application's doc-set search and the reviewers:

- `ARCHITECTURE/install/plugins.md:32` (`KBASE_OWNER` "read by … every harness's `.mcp.json` and
  registry record") and `:41` ("Under every harness the entry's command is `KBASE_NAME`") — false
  under a0lite, which renders no MCP entry.
- `SPEC/guide-and-readme.md:23-35`: the Installation page "covers every harness, including a
  user-level install" — a0lite has none.
- `SPEC/guide-and-readme.md:53-55` (what a rendering pins by default) and
  `ARCHITECTURE/install/installing-this-repository.md:10` (category maps) say nothing of a0lite.
- `SPEC/deployed-surfaces/installed-tree.md:65-67`: "under a0lite `name` and `description` alone"
  reads as fields a0lite reads; it reads none — a dispatch names the agent by its file name.
- `SPEC/plan-status-form.md:89-90`: "No capture records an a0lite dispatch" is true of every harness
  without a capture; name the category (mage, a0lite).
- `ARCHITECTURE/rendering/kinds.md` skill row: the 500-character cap sits among construction
  refusals but only a render test holds it; move it to a sentence saying the tests hold it.
- `ARCHITECTURE/rendering/harnesses-and-families.md:36`: `edit_tools_rule` "supplied under every harness
  but a0lite" → name the category ("every harness with edit and write tools of its own").
- `ARCHITECTURE/rendering/placeholders.md:33`: two list items run together ("section) and
  `dispatch_form_rule`" → "section), `dispatch_form_rule`").
- Under a0lite every agent gets the terminal, so a read-only agent's tool list is not enforced; no
  SPEC statement tells the consumer (the user's decision; the consequence goes unstated). SPEC Shipped
  files gains the sentence.

## G5 — the guide under a0lite

- `devpro/definitions/skills/guide.py:212-217` (*Cold reads*): names the cold-read script and
  `DEVPRO_COLD_READ_DIR` unconditionally; neither works under a0lite. Scope it to claude and
  opencode (and SPEC `guide-and-readme.md:50` to match).
- `guide.py:62`, `:149`, `:162`: "claude or opencode project install" where a0lite now belongs — the
  project-root sentence, the shared-`AGENTS.md` uninstall sentence, the agents-file block sentence.
  Name the category (a project install of a nested plugin).
- `guide.py:77`: "Under any other harness the profiler ships nothing" is false under a0lite, where
  the skill and wrapper ship; what is absent is the recording ("nothing records a session"), and
  `:99`'s restatement in the a0lite section goes.

## G6 — README

- Line 49: "`--harness` takes these three names" — false; a0lite is a fourth (and line 85 uses it).
- Lines 4-5: the intro names three harnesses.
- Lines 88-103: the `.gitignore` block has no a0lite line; the plugin tree is
  `.a0lite/plugins/devpro/`.
- The project-install section never says a0lite takes project installs only, or refuses the home
  directory, `~/.a0lite` and `--components=kbase`.
- Lines 129-131 (predates this plan): claims a project install writes no project agents file where
  `~/.claude/CLAUDE.md` or `~/.config/opencode/AGENTS.md` holds a block; no code does this — every
  project install of a nested plugin writes the project's `AGENTS.md`.
- Notes: the reload sentence (160-164) is a four-way run-on; changed lines past the file's wrap.

## G7 — tests

- **Note.** `tests/install/test_a0lite_entry.py`: `_without_frontmatter` copies the entry's own
  splitter, so a fence bug in both passes; use the suite's independent `carrier_and_body`
  (`tests/render/test_render.py`), moved to a shared helper. The `run` helper's unused `env`
  parameter (`env or self.env`) goes.
- **Note.** `tests/render/test_render.py:129`: `dataclasses.replace(a0lite.HARNESS)` re-runs a
  construction the module import already performs; delete it. The `("devpro", "devpro/devpro")`
  builder case duplicates `tests/install/test_install.py`'s install assertion; drop it.
- **Note.** The edit-tools test checks the bullet after the rule, not the one before it; a marker
  placed back inside `EDIT_TOOLS_RULE` would drop the preceding *Coding* bullet under a0lite and pass.
  A test asserts a0lite's agents file still holds the preceding bullet.
- **Note.** The a0lite entry's `devpro` config value: `{"devpro":"x"}` or `null` raises a bare
  `AttributeError`; raise the `LookupError` naming `devpro.agent`.

## Decided by the user

- **D1 — model settings under a0lite.** A category map or agent pin naming a model passes
  a0lite's `model_pattern` and is consumed nowhere: no model line renders and the entry sets none, so
  an operator's map silently does nothing. Decision: under a0lite every category map value other
  than `inherit` is refused, and so is every agent model pin, `primary` and `step-down` alike, with
  nothing written, naming the harness. The a0lite render carries none of the step-down instructions:
  the `development` skill names no step-down model and no way a mechanical dispatch gets one. The
  a0lite dispatch rule's optional `"provider"`/`"model"` keys are not step-down text and stay: they
  carry a model the session chooses for a child, such as one the user names during the session.
  SPEC Rendering states the outcome.
- **D2 — the a0lite plugin-name refusal.** `components.NAME` is `devpro`, the one name every install
  takes, so the identifier refusal in `a0lite.py`, its test and SPEC Install destination's sentence
  guard an input no command can deliver. Decision: delete all three.

## Settled by the record — no item

- The Python floor: the `dev` group's `a0lite` pin needs Python 3.12 while the package declares 3.11;
  ARCHITECTURE Recipes records and accepts that a venv below 3.12 cannot install the `dev` group.
- A header-line check in the a0lite entry: the user ruled out a gate and the profiler under a0lite;
  G1's rewording is the remedy.
- `instance_home` ignoring `A0LITE_HOME`: the user's decision that a0lite takes no user-level install
  set aside the `A0LITE_HOME` question; the refusal guards the default home.
