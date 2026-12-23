# ACTIVE_PLAN — a0lite harness support

Release: 0.22.0

The source is the accepted design, [ACTIVE_DESIGN](ACTIVE_DESIGN/entry-point.md). Each package cites
the entries it implements by their leaves. A package restates an entry's clause only under
**Constraints**, where it rules out a likely wrong turn. Where a package's text and its leaf
disagree, the leaf governs and the report names the line.

The version is already bumped for this cycle, so no package bumps it:
`grep -n '__version__ = ' devpro/__init__.py` → `76:__version__ = "0.22.0"`, above the latest tag
(`git tag --sort=-v:refname | head -1` → `v0.21.0`).

## Packages

| ID | Title | Lifetime | Rating | Agent | Runs after |
| --- | --- | --- | --- | --- | --- |
| P1 | A list item drops alone | shipped | expert | `devpro:python-coder` | — |
| P2 | The a0lite harness module | shipped | expert | `devpro:python-coder` | P1 |
| P8 | The a0lite reference slot | persistent | mechanical | `devpro:shell-dsl-coder` | P2 |
| P3 | A skill's name as its reference, and the description cap | shipped | mechanical | `devpro:python-coder` | P8 |
| P4 | a0lite at the home directory: install and uninstall | shipped | expert | `devpro:python-coder` | P3 |
| P2a | a0lite's model form | shipped | mechanical | `devpro:python-coder` | P4 |
| P5 | The a0lite plugin entry and its host pin | shipped | expert | `devpro:python-coder` | P2a |
| P6 | The a0lite project install, end to end | persistent | mechanical | `devpro:python-coder` | P5 |
| P7 | The guide and the profiler skill under a0lite | shipped | expert | `devpro:prompt-engineer` | P6 |
| P9 | README under a0lite | shipped | expert | `devpro:tech-writer` | P7 |
| D1 | The contract documents | persistent | mechanical | `devpro:prompt-engineer` | P9 |
| R1 | Post-plan review | persistent | expert | the post-plan reviewers | D1 |
| B1 | Post-plan burndown — drafting | persistent | expert | `devpro:architect` | R1 |

## Sequencing

- Every package runs alone, in the order of the table, so P8 runs third and P9 runs after P7.
  P1 to P9 share the build and the test suite.
  D1 writes `PROJECT_DOCS/`, which `just test` reads through `just check-links`, so running D1 beside
  a code package could fail that package's run on a half-applied tree.
- P1 comes before P2: under a0lite, `edit_tools_rule` fills empty. Without the list unit P1 adds, an
  empty fill drops the agents file's whole *Coding* list, not the one bullet.
- P4 holds the install refusal and the uninstall change together. `_installed_trees` resolves every
  harness at the target, so a home-directory refusal that lands without the uninstall change makes
  every home-directory uninstall refuse.
- P8 comes after P2 and before P3. Before P2 there is no a0lite harness to render, and P2 makes an
  a0lite render that turns kbase on refuse, so no a0lite slot can be taken until P8 lands. Every
  package after P8 that takes a render footprint takes an a0lite pair.
- P2a runs after P4 and before P5 commits. P5's work stands written and uncommitted in the working
  tree, and its dispatch test passes the model as a0lite's two config keys, which P2's dispatch rule
  does not spell. P2a's commit carries `devpro/harnesses/a0lite.py` alone, and it leaves P5's files
  as they stand.
- P6 needs P5's resource file, since its test compares the installed copy with it byte for byte.
- D1 runs after the code. The ARCHITECTURE delta's pairs do not line up with the code packages
  (the [Placeholders](ACTIVE_DESIGN/architecture-delta/placeholders.md) pairs are implemented partly
  by P1 and partly by P2), so they are applied in one pass. That pass is the first point at which
  `check-design --deltas-applied` can pass.
- After accepting a package whose before/after `render-diff` lists a pair (P2, P3, P2a, P5, P7), and after
  accepting P8, whose retake takes `reference-a0lite` for the first time, the session runs
  `just retake-reference`
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
- The commit that lands the plan deletes `ACTIVE_DESIGN/`, `ACTIVE_PLAN.md`,
  `ACTIVE_PLAN_STATUS.md` and `ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs over that commit:
  `just test`, then `just lint`, then `just sweep-python`
  ([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)).

## Every package

- **Status table.** No dispatched agent edits `ACTIVE_PLAN_STATUS.md`. The session writes every row.
- **Facts.** Before editing, re-run each fact the package states. Where the output does not contain
  the quoted answer, stop and report that fact, and edit nothing. A line number moved by an earlier
  package of this plan, the quoted text otherwise unchanged, is drift: report it and go on.
- **Tests.** Change the tests and fixtures the package names, as its test entry directs. A test that
  fails on behavior the package does not state it changes is reported as a finding. It is never
  edited to pass. A design entry's verbatim text that fails an existing test, such as
  `test_no_prompt_repeats_a_passage`, is reported the same way, and the text is not reworded.
- **Verification.** Check most edits by reading the file. Run a test only where an edit's
  correctness is genuinely in doubt, and then the smallest one that could fail it:
  `just test -k '<expression>'`, which forwards to pytest. Run the done-line once, at the package's
  end, apart from observing the expected failures the package names. On this host `just test` takes
  about 16 s and `just lint` about 3 s.
- **Expected failures.** Each new-behavior check the package names states the failure it gives
  once enough of the change stands that it cannot fail on a missing file or function. Observe that
  failure before the edit that completes the change, and quote it in the report.
- **Render footprint.** A package that says *render footprint* takes before/after slots. Before
  any edit, run `just render <ID>-before-claude`,
  `just render <ID>-before-gemma --family=gemma-4 --config-file=devtools/reference-maps/claude.toml`,
  `just render <ID>-before-opencode --harness=opencode` and
  `just render <ID>-before-mage --harness=mage`. After the edits, render the same four as
  `<ID>-after-…`. Then run `just render-diff <ID>-before-<h> <ID>-after-<h>` for each pair. The
  report quotes each `render-diff` output whole. A package that runs after P8 takes a fifth pair,
  `just render <ID>-before-a0lite --harness=a0lite` and its `-after-` twin. P1 and P2 take no a0lite
  pair: before P8 lands, no a0lite slot can be rendered. The installed tool tree carries a copy of
  each `devpro/*.py`, so a package that edits a file under `devpro/` sees that file's copy as a pair
  in every run (`…/tools/devpro/<file>.py … differ`); "lists no pair" in a package's footprint means
  no pair beyond those copies.
- **Commit.** Each package lands in one commit, carrying its own paths only
  (`git commit -- <paths>`), with a body. The commit message ends with the paragraph
  `ai assisted by [devpro](https://github.com/benn-herrera/devpro) on claude code. submitter takes full responsibility.`
  and carries no other attribution.
- **Report.** The report lists the done-line runs and what each returned, every expected failure
  observed, and every path the package wrote.

## P1 — A list item drops alone

**Implements:** [Code delta, Placeholders](ACTIVE_DESIGN/code-delta/placeholders.md).

**Scope:** `devpro/render.py`: `filled_text`, its inner `kept`, and its docstring.
`devpro/vocabulary.py`: the `OptionalHarnessText` docstring. `tests/render/test_render.py`:
`test_a_placeholder_drops_its_row_or_table_or_is_refused`, which is renamed and gains cases.

**Facts:**

- `grep -n '    def kept(paragraph: str) -> str | None:' devpro/render.py` →
  `210:    def kept(paragraph: str) -> str | None:`
- `grep -n '^class OptionalHarnessText' devpro/vocabulary.py` → `92:class OptionalHarnessText(Enum):`
- `grep -n 'def test_a_placeholder_drops_its_row_or_table_or_is_refused' tests/render/test_render.py`
  → `293:def test_a_placeholder_drops_its_row_or_table_or_is_refused(`

**Reference search:** the renamed test is referenced nowhere else:
`git grep -l 'test_a_placeholder_drops_its_row_or_table_or_is_refused' -- devpro tests devtools` →
`tests/render/test_render.py`. No signature changes.

**Tests:** the entry's **TEST:** part, as written: the rename to
`…_drops_its_row_item_or_table_or_is_refused`, plus the three cases `list-item-drops-the-item`,
`every-item-drops-the-list` and `lead-in-paragraph-drops-whole`.

**Expected failure:** add the three cases first. Then
`just test -k 'drops_its_row_item_or_table'` fails `list-item-drops-the-item` before the `kept`
edit: the whole list is dropped, so the output is the trailing paragraph alone instead of the first
and third items and the paragraph. `every-item-drops-the-list` and `lead-in-paragraph-drops-whole`
pass before the edit, since they pin the behavior that stays.

**Render footprint:** each of the four `render-diff` runs lists no pair. The entry states that
every existing harness renders as before.

**Done-line:** `just test`, then `just lint`.

## P2 — The a0lite harness module

**Implements:** [Code delta, Harnesses and families](ACTIVE_DESIGN/code-delta/harnesses-and-families.md).

**Scope:** `devpro/harness.py`: `Harness`'s three new fields, `edit_tools_rule`, the
`__post_init__` exemption, `EDIT_TOOLS_RULE`, and the two shared dispatch-sentence constants.
`devpro/vocabulary.py`: `OptionalHarnessText.EDIT_TOOLS_RULE` added and `RELOAD_RULE` deleted.
`devpro/context.py`: `build_render`'s refusal. `devpro/definitions/harness_agents_file.py`: the
*Coding* bullet replaced by the placeholder. `devpro/clauses.py`: the placeholder's spelling, beside
the existing harness-text placeholders; `RELOAD_RULE_CLAUDE` and `RELOAD_RULE_A0LITE` added and the
`RELOAD_RULE` placeholder deleted. `devpro/harnesses/claude.py`, `opencode.py` and `mage.py`:
`edit_tools_rule`, and their `_DISPATCH_FORM_RULE` built from the shared constants; claude's
`reload_rule` taken from `clauses.RELOAD_RULE_CLAUDE`, its `_RELOAD_RULE` and the comment above it
moving there. `devpro/definitions/skills/guide.py`: the `{clauses.RELOAD_RULE}` line alone, which
becomes `{clauses.RELOAD_RULE_CLAUDE}`. `devpro/harnesses/a0lite.py`: new.
`tests/render/conftest.py`: `SLOTS`. `tests/render/test_render.py`: the tests the entry names.

**Facts:**

- `grep -n '^class Harness:' devpro/harness.py` → `171:class Harness:`
- `grep -n 'if not all(self.text(part) for part in HarnessText)' devpro/harness.py` →
  `225:        if not all(self.text(part) for part in HarnessText) or not self.model_shape:`
- `grep -n 'DISPATCH_FORM_RULE = "dispatch_form_rule"' devpro/vocabulary.py` →
  `106:    DISPATCH_FORM_RULE = "dispatch_form_rule"`
- `grep -n -- '- \*\*Create or change files only with the edit and write tools\*\*' devpro/definitions/harness_agents_file.py`
  → `129:- **Create or change files only with the edit and write tools** — never`. The bullet runs
  through line 134, its two nested exemptions included. Line 133 interpolates
  `{clauses.PROJECT_TEMP_DIR}`, and `devpro/harness.py` already imports `clauses`
  (`grep -n '^from devpro import __version__, clauses' devpro/harness.py` → line 29).
- The nested-dispatch sentence is in two harness modules:
  `grep -n -E 'agent makes from( inside its own dispatched work)?' devpro/harnesses/*.py` →
  `devpro/harnesses/claude.py:50:` and `devpro/harnesses/opencode.py:30:`. Claude's header-line
  sentence opens its `_DISPATCH_FORM_RULE`:
  `grep -n 'Every dispatched brief opens with the header line' devpro/harnesses/claude.py` → `46:`.
- `grep -n -A12 '^class Tool' devpro/vocabulary.py` lists the members in this order: `READ`, `GREP`,
  `GLOB`, `LSP`, `EDIT`, `WRITE`, `BASH`, `WEBFETCH`, `WEBSEARCH`, `AGENT`. `__post_init__` refuses
  a tools table that is not in that order, so a0lite's table follows it, not the order the entry
  lists the members in.
- `grep -n 'def build_render' devpro/context.py` → `429:def build_render(`
- `grep -n '^KBASE_OWNER = ' devpro/harness.py` → `34:KBASE_OWNER = "kbase"`
- Harness modules are discovered by module name:
  `grep -n 'load("devpro.harnesses", "HARNESS")' devpro/context.py` → `180:`, so `a0lite.py` is
  picked up with no registration.
- The incumbent manifest builder, `PLUGIN_MANIFEST` (`grep -n '^PLUGIN_MANIFEST = ' devpro/harness.py`
  → line 95), writes `"name": "{plugin}"` at `.claude-plugin/plugin.json`. a0lite's `plugin.json`
  needs the name `devpro/<plugin>` and a `title`, at the root, so the entry's own builder stands.
- `git grep -n -w 'RELOAD_RULE' -- devpro tests devtools` → `devpro/clauses.py:36:`,
  `devpro/definitions/skills/guide.py:231:` and `devpro/vocabulary.py:100:`. The guide holds the
  placeholder's one use. `grep -n '^_RELOAD_RULE = (' devpro/harnesses/claude.py` → `27:`, its
  comment on lines 25 and 26.

**Reference search:**

- `git grep -l 'OptionalHarnessText' -- devpro tests devtools` → `devpro/harness.py`,
  `devpro/render.py`, `devpro/vocabulary.py`. Both code sites iterate the enum, so the new member
  needs no edit there.
- `git grep -l -E 'Harness\(' -- devpro tests devtools` → `devpro/harnesses/claude.py`,
  `devpro/harnesses/mage.py`, `devpro/harnesses/opencode.py`. Each sets `edit_tools_rule`. The three
  new fields default.
- `git grep -l '_DISPATCH_FORM_RULE' -- devpro` → the same three modules.
- `git grep -n -w 'reload_rule' -- devpro tests devtools` → `devpro/harness.py:203:` (the field,
  which stays), `devpro/harnesses/claude.py:185:`, `devpro/install/install.py:651:` and `652:` (the
  print, which reads the field) and `devpro/vocabulary.py:100:` (the member deleted). No test names
  either spelling.

**Tests:** the entry's **TEST:** part, as written: `SLOTS` gains `"a0lite": Slot("a0lite", "")`, and
the fixed slot tuples of `test_every_banner_names_its_source` (`test_render.py:422`) and
`test_no_rendered_definition_passes_the_line_cap` (`:437`) gain it. `test_references_carry_the_harness_namespace`'s loop (`:206`)
gains `("a0lite", "-")`. The new tests are
`test_the_a0lite_plugin_json_builder_takes_only_a_plain_plugin_name`,
`test_an_a0lite_harness_needs_every_text_but_its_tool_prefix`, `REFUSALS` case
`kbase-under-a0lite`, and `test_the_edit_tools_rule_renders_only_where_the_harness_has_edit_tools`.

**Expected failures:**

- Write `a0lite.py` with a builder that does not yet refuse. Then
  `just test -k a0lite_plugin_json_builder` fails on `my-plugin` and `2plugin`: no `InputError` is
  raised.
- Add `kbase-under-a0lite` before `build_render`'s refusal. Then `just test -k kbase-under-a0lite`
  fails because the render does not refuse naming both `a0lite` and `kbase`.
- Add the edit-tools test while the bullet is still literal in `harness_agents_file.py`. Then
  `just test -k edit_tools_rule_renders` fails because the a0lite agents file still holds the
  rule's lines.
- `test_an_a0lite_harness_needs_every_text_but_its_tool_prefix` needs the exemption for `a0lite.py`
  to import at all, so its only non-trivial failure is the `display_name=""` case. Observe it by
  briefly widening the exemption to every `HarnessText`: the case then fails with no
  `InputError`.
- The reload constants take no test (the entry's last **TEST:** bullet), so they give no expected
  failure.

**Render footprint:** the claude and gemma runs list no pair. The opencode and mage runs each list
`guide`'s `references/installing.md` alone, its one change claude's reload sentence added as a
paragraph under *Agents missing or doubled*. The entry states that the other harnesses' agents
files are byte-identical, and the shared constants change no text.

**Done-line:** `just test`, then `just lint`.

## P8 — The a0lite reference slot

**Implements:** [Code delta, Why There Is No Verification Verb](ACTIVE_DESIGN/code-delta/why-there-is-no-verification-verb.md),
with [ARCHITECTURE delta, Recipes](ACTIVE_DESIGN/architecture-delta/recipes.md) and
[ARCHITECTURE delta, Why There Is No Verification Verb](ACTIVE_DESIGN/architecture-delta/why-there-is-no-verification-verb.md)
stating what it builds. D1 applies those two.

**Scope:** `devtools/scripts/_render-slot.sh`: the `install` line and the header comment.
`devtools/scripts/retake-reference.sh`: the new slot line and the header comment.
`devtools/scripts/render.sh`: the header comment and the `--components` refusal message.
`justfile`: the notes above `render` and `retake-reference`, and `retake-reference`'s `[doc]` string.

**Facts:**

- `grep -n -- '--components=kbase' devtools/scripts/_render-slot.sh` → `54:`, the `install` line.
- `grep -n '_harness-value.sh' devtools/scripts/_render-slot.sh` → `37:` (`agents-file`) and `38:`
  (`user-harness-dir`), the reads the new one sits beside.
- `grep -n -F '"${slot}" reference-' devtools/scripts/retake-reference.sh` → `11:` to `14:`, the
  four slot lines.
- `grep -n -E 'kbase component on|four (oracle|reference) slots' devtools/scripts/render.sh devtools/scripts/retake-reference.sh justfile`
  → `render.sh:33:`, `render.sh:46:`, `retake-reference.sh:2:`, `justfile:133:` and `justfile:146:`.
  The `render` note above `justfile:133` opens at line 128.
- The `harness` verb prints an empty value as one empty line (`devpro/cli.py:247`, the comment that
  says so), so `_harness-value.sh a0lite mcp-tool-prefix` prints the empty string once P2 has
  landed a0lite.
- Shell in this repository is bash, run as `/bin/bash` 3.2 on this host
  ([Shell in this repository is bash](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shell-in-this-repository-is-bash.md),
  [Long recipe bodies are scripts](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/long-recipe-bodies-are-scripts.md)).

**Constraints:** the script tests the value it reads, never the harness's name. A test of the name
passes every check below, so the report quotes the changed `install` line.

**Reference search:** `git grep -l -e _render-slot -e retake-reference -- tests devpro` → nothing.
No test or package code reaches the scripts.

**Tests:** none (the entry's **TEST:** is none).

**Expected failure:** before any edit, `just render P8-before-a0lite --harness=a0lite` exits
non-zero, its refusal naming `a0lite` and `kbase`. Quote it.

**Render footprint:** take the four standard before/after pairs. After the edits, also run
`just render P8-after-a0lite --harness=a0lite`. It exits 0, and its slot holds no `kbase` skill
directory. Each of the four `render-diff` runs lists no pair.

**Done-line:** `just lint`, which runs shellcheck over every tracked `.sh` file.

## P3 — A skill's name as its reference, and the description cap

**Implements:** [Code delta, Kinds](ACTIVE_DESIGN/code-delta/kinds.md).

**Scope:** `devpro/render.py`: `_field_lines`' skill branch. `devpro/harnesses/a0lite.py`: its agent emitter,
edited only where the changed `test_dispatch_fields_sit_in_frontmatter_or_registry` fails on an
a0lite agent's fields; the report quotes that failure. `devpro/definitions/skills/docdicer.py`:
`description`, replaced by the entry's text verbatim. `tests/render/test_render.py`: the two
changed tests and the one new test.

**Facts:**

- `grep -n 'return (f"name: {defn.name}"' devpro/render.py` →
  `132:        return (f"name: {defn.name}", f"description: {quoted(filled_description(defn, ctx))}")`.
  The prefix the name takes is `ctx.bound_harness.reference_prefix`. That is the bound harness,
  with `{plugin}` filled, which `filled_text` reads too. `ctx.harness.reference_prefix` would
  still hold `{plugin}-`.
- `grep -n 'description=(' devpro/definitions/skills/docdicer.py` → `12:        description=(`. The
  value runs through line 19.
- Today's description is past the cap: `PYTHONPATH=. .venv/bin/python -c 'from devpro.definitions.skills.docdicer import DEFINITIONS as D; print([(d.name, len(d.description)) for d in D])'`
  → `[('docdicer', 624)]`. The other skills' source descriptions hold no placeholder and run
  130 to 493 characters, so only `docdicer` passes 500.
- `grep -n -E 'def test_(dispatch_fields_sit_in_frontmatter_or_registry|a_rendered_body_stands_without_its_carrier)' tests/render/test_render.py`
  → `330:` (`a_rendered_body…`, its loop at `331:    for slot in ("claude", "mage"):`) and `360:`.

**Reference search:** `git grep -l '_field_lines' -- devpro tests devtools` → `devpro/render.py`.
The signature does not change.

**Tests:** the entry's **TEST:** part, as written. The changes are
`test_dispatch_fields_sit_in_frontmatter_or_registry` and
`test_a_rendered_body_stands_without_its_carrier`. The new test is
`test_no_skill_description_passes_the_cap`.

**Expected failures:**

- Add `test_no_skill_description_passes_the_cap` before the description edit. Then
  `just test -k no_skill_description_passes_the_cap` fails on `docdicer`, at 624 characters.
- Change `test_dispatch_fields_sit_in_frontmatter_or_registry` before the `_field_lines` edit. Then
  `just test -k dispatch_fields_sit_in_frontmatter` fails on an a0lite skill whose `name` is bare.

**Render footprint:** each of the claude, gemma, opencode and mage `render-diff` runs lists
`docdicer`'s `SKILL.md` alone, and under opencode `registry.json` beside it. Its only changed line
is the description. The a0lite run lists every skill's `SKILL.md`: each one's `name` line changes,
and `docdicer`'s description line changes too.

**Done-line:** `just test`, then `just lint`.

## P4 — a0lite at the home directory: install and uninstall

**Implements:** [Code delta, Install entry](ACTIVE_DESIGN/code-delta/install-entry.md) and
[Code delta, Uninstall](ACTIVE_DESIGN/code-delta/uninstall.md).

**Scope:** `devpro/install/install_target.py`: `_dir_inside`, `_own_dir_names` and
`resolve_install_target`. `devpro/install/install.py`: the call to
`_refuse_beside_user_level_plugin`, and the settings-file loop. `devpro/install/uninstall.py`:
`_installed_trees`, and `uninstall_target`'s `not installed` report where `--harness` names a
harness whose `user_level` is false, at the home directory. `tests/install/test_install.py`: four new `REFUSAL_CASES` and the three new tests.

**Facts:**

- `grep -n -E 'def _dir_inside|def _own_dir_names|def resolve_install_target' devpro/install/install_target.py`
  → `47:`, `55:`, `154:`.
- `grep -n -E 'def _refuse_beside_user_level_plugin|_refuse_beside_user_level_plugin\(ctx.bound_harness\)' devpro/install/install.py`
  → `490:` (the definition) and `588:` (its one call).
- `grep -n '    for name, setting in settings_by_harness.items():' devpro/install/install.py` →
  `859:` (the setting check) and `866:` (the install loop, where the skip goes).
- `grep -n 'def report_left_alone' devpro/install/install_base.py` → `32:def report_left_alone(message: str) -> None:`.
  It logs at `WARNING`.
- `grep -n 'def _installed_trees' devpro/install/uninstall.py` →
  `65:def _installed_trees(target: Path, *, subdir: str | None) -> list[InstallTarget]:`. It
  resolves every harness in name order, through `resolve_install_target`.
- `grep -n '^REFUSAL_CASES = {' tests/install/test_install.py` → `199:REFUSAL_CASES = {`.
  `grep -n 'def scratch_home' tests/install/conftest.py` → `29:` (autouse, the scratch `HOME`).

**Reference search:** `git grep -l -E '_refuse_beside_user_level_plugin|_dir_inside|_own_dir_names|_installed_trees' -- devpro tests devtools`
→ `devpro/install/install.py`, `devpro/install/install_target.py`, `devpro/install/uninstall.py`.
No signature changes.

**Tests:** the entry's **TEST:** parts, as written: the `REFUSAL_CASES` cases `a0lite-home`,
`a0lite-instance-home-itself`, `a0lite-instance-home` and `a0lite-instance-home-via-link`, plus
`test_a_home_target_detects_no_a0lite`, `test_settings_file_passes_over_a0lite_at_home` and
`test_a_home_uninstall_passes_over_a0lite`.
`test_user_level_uninstall_follows_a_project_uninstall_beside_it` stays as it is.

**Expected failures:** add the tests first.

- `just test -k 'a0lite-home or a0lite-instance'` fails: the install exits 0 and writes below the
  scratch `HOME`.
- `just test -k home_target_detects_no_a0lite` fails: detection finds two harnesses and refuses.
- `just test -k settings_file_passes_over_a0lite` fails: the loop installs or refuses at `a0lite`,
  where it should skip with a warning.
- After the install-target refusal lands and before the uninstall change,
  `just test -k home_uninstall_passes_over_a0lite` fails: the home uninstall refuses at `a0lite`.

**Done-line:** `just test`, then `just lint`.

## P2a — a0lite's model form

**Implements:** [Code delta, Harnesses and families](ACTIVE_DESIGN/code-delta/harnesses-and-families.md),
its `dispatch_form_rule` block, corrected after P2 landed: a0lite reads a model as two config keys.

**Scope:** `devpro/harnesses/a0lite.py`: `_DISPATCH_FORM_RULE`, its model sentence alone.

**Facts:**

- `grep -n -F '"model":"<provider>/<model id>"' devpro/harnesses/a0lite.py` → line `37:`, the
  end of the rule's one model sentence, which opens with "Where the" on line 36. The entry's two-key
  sentence replaces lines 36–37 from "Where the" through the closing `` ` ``.
- a0lite reads the model as two keys:
  `grep -n -A1 '^def current' .venv/lib/python3.15/site-packages/a0lite/extensions/llm.py` →
  `85:def current() -> tuple[Provider, str]:`, and line `86-` its docstring, "The provider and the
  model id named by" the config's `provider` and `model`. P5 observed a one-key
  `"model":"stub/m"` config fail the run with `Error: No model is set.`
- `grep -n -E 'model_(pattern|shape)=' devpro/harnesses/a0lite.py` → `93:` and `94:`. Neither
  changes: a model value stays the one `<provider>/<model id>` string, and the rule splits it.

**Constraints:**

- The rule's text is the entry's block verbatim, `{HEADER}` and `{NESTED}` standing for
  `DISPATCH_HEADER_SENTENCE` and `NESTED_DISPATCH_SENTENCE` as they do now.
- `model_pattern` and `model_shape` stay as they are.

**Reference search:** `git grep -l -e '_DISPATCH_FORM_RULE' -e 'model id' -- tests devtools` →
nothing. No test reads the rule's text; no signature changes.

**Tests:** none. The code delta adds no test for the rule's text; the form is held on the host by
P5's dispatch test, which runs the two-key form.

**Expected failure:** none. The change is one text constant no test reads, and P5's dispatch test
spells its own command line, so it passes before and after the edit. The a0lite `render-diff` is
the check.

**Render footprint:** the claude, gemma, opencode and mage `render-diff` runs list no pair. The
a0lite run lists the `development` skill's `SKILL.md` alone, its one change the dispatch bullet's
model sentence. P5's uncommitted `extensions/devpro.py` stands in both a0lite slots, so it lists
no pair.

**Done-line:** `just test`, then `just lint`. Both run P5's uncommitted files as they stand in the
working tree. The package is done only when both pass. A failure in P5's files is reported with its
quoted output, and those files are not edited.

## P5 — The a0lite plugin entry and its host pin

**Implements:** [Code delta, the a0lite entry](ACTIVE_DESIGN/code-delta/project-docs-architecture-install-a0lite-entry-md.md),
with [ARCHITECTURE delta, the a0lite entry](ACTIVE_DESIGN/architecture-delta/project-docs-architecture-install-a0lite-entry-md.md)
and [ARCHITECTURE delta, Recipes](ACTIVE_DESIGN/architecture-delta/recipes.md) stating what it
builds.

**Scope:** `devpro/harnesses/resources/a0lite/extensions/devpro.py`: new. `pyproject.toml`: the `dev`
group gains `a0lite==0.19.0`, and `[tool.mypy]` leaves `devpro/harnesses/resources/` out of the
strict pass. `justfile`: the `lint` recipe gains the entry's own mypy pass, with a comment above it
([Recipe notes go above the recipe](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/recipe-notes-go-above-the-recipe.md)).
`tests/install/test_a0lite_entry.py`: new.

**Facts:**

- a0lite 0.19.0 is on PyPI. `curl -s https://pypi.org/pypi/a0lite/0.19.0/json` gives
  `requires_python` `>=3.12` and a wheel `a0lite-0.19.0-py3-none-any.whl` uploaded
  `2026-12-21T10:26:57`. Fetch that wheel to `.devpro-temp/a0lite-0.19.0.whl` from the URL the
  JSON names, and unpack it with `unzip -q -o .devpro-temp/a0lite-0.19.0.whl -d .devpro-temp/a0lite-0.19.0`.
  The commands below run in `.devpro-temp/a0lite-0.19.0/`. The `ls` and `plugin.json` answers were
  observed in a0lite's source at tag `v0.19.0`, the wheel unfetched at drafting.
- `grep -E '^(License-Expression|Requires-Dist)' a0lite-0.19.0.dist-info/METADATA` →
  `License-Expression: MIT`, and no `Requires-Dist` line.
- The wheel ships no declarations: `find a0lite -name py.typed -o -name '*.pyi'` → no line.
  `command ls a0lite/core/__init__.py a0lite/extensions/__init__.py` → `a0lite/core/__init__.py`,
  and `No such file or directory` for `a0lite/extensions/__init__.py`.
- The hooks the entry uses exist in 0.19.0.
  `grep -n -E '^def (sections|summary)' a0lite/extensions/agent.py a0lite/extensions/compact.py` →
  `agent.py:34:def sections() -> dict[str, str]:` and `compact.py:48:def summary(text: str) -> str:`.
  `grep -n -E 'def (before|after)\(' a0lite/core/extensions.py` → `55:` and `60:`.
  `grep -n 'def write' a0lite/core/ui.py` →
  `74:def write(text: str = "", error: bool = False, end: str = "\n", mark: str = "") -> None:`.
  `grep -n 'def load()' a0lite/core/config.py` → `116:def load() -> dict:`.
- A session's terminal carries the variables the dispatch form names:
  `grep -n -E 'environ\["A0LITE(_SESSION)?"\]' a0lite/extensions/session.py` → `299:` sets
  `A0LITE_SESSION` and `300:` sets `A0LITE = paths.COMMAND`. `grep -n 'A0LITE_HOME' a0lite/core/paths.py`
  → `13:`. `grep -A3 '^\[console_scripts\]' a0lite-0.19.0.dist-info/entry_points.txt` → the lines
  `a0 = a0lite.__main__:main` and `a0lite = a0lite.__main__:main`. This answer was taken from the
  `[project.scripts]` table of a0lite's source at tag `v0.19.0`, not from the wheel; the line order
  is unobserved.
- a0lite states its own rules for an extension and a plugin in `a0lite/extensions/AGENTS.md` and
  `a0lite/plugins/AGENTS.md`, inside the installed package. Read both before writing a hook
  ([A hook contract is read, not assumed](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-hook-contract-is-read-not-assumed.md)).
  A bundled plugin's manifest shows the shape:
  `grep -o -E '^  "[a-z0-9]+"' a0lite/plugins/a0lite/pipe/plugin.json` → `"name"`, `"title"`,
  `"description"`, `"version"` and `"a0lite"`, in that order, each indented two spaces.
- `grep -n -E '^python_version = ' pyproject.toml` → `57:python_version = "3.11"`, and a0lite needs
  3.12. The entry's own pass names the Python version it checks under. `.venv/bin/python --version`
  → `Python 3.15.3`.
- `grep -n '@{{VENV_PYTHON}} -m mypy devpro devtools' justfile` → `233:`.
- `_venv` reinstalls the `dev` group whenever the group's text changes:
  `grep -n 'TOOLS_RECORD' justfile` → `39:`, `90:` (the comparison) and `92:` (the record write),
  so `just test` and `just lint` install the pin.
- `_lint-stream-writes` refuses `stdout.write(` and `stderr.write(` under `devpro/`:
  `grep -n 'stdout.write' devtools/scripts/_lint-stream-writes.sh` → `6:`, the header comment that
  says so. The entry writes through `core.ui.write`.
- `pyproject.toml`'s package data already takes `harnesses/resources/**/*`
  (`grep -n 'harnesses/resources' pyproject.toml` → `43:`), so the wheel carries the entry.

**Constraints:**

- The tests use no stand-in for `core` or `extensions`. The one stand-in is the model provider
  over HTTP, bound to `127.0.0.1`.
- The entry imports no devpro module and runs no devpro verb.
- The resource names no a0lite version anywhere: the pin's one home is `pyproject.toml`, and the
  observation's home is D1's CONVENTIONS edit.

**Reference search:** a new file and a new test module; no type or signature changes.

**Tests:** the entry's **TEST:** part, as written: `tests/install/test_a0lite_entry.py`, holding
`test_a_dispatched_child_runs_with_its_agent_section`,
`test_an_unknown_agent_fails_the_child_naming_it` and
`test_compaction_restates_the_development_skill_it_held` (three parameters). The dispatch test's
command line passes the model in the two-key form the corrected dispatch rule gives,
`"provider":"stub","model":"m"`. The compaction test's stub script holds four replies and its
assertions read `requests[2]`, as the entry states.

**Commit:** P5's work stands written in the working tree. It commits after P2a lands, since its
dispatch test runs the two-key form that P2a's rule spells.

**Expected failures:** write the module and the stub provider first, against an entry that
registers its hooks and returns at once.

- `just test -k dispatched_child_runs_with_its_agent_section` fails: the recorded system message
  holds no `<devpro-agent>`.
- `just test -k unknown_agent_fails_the_child` fails: the run exits 0, and the stub recorded a
  request.
- `just test -k compaction_restates_the_development_skill` fails its `cat` case: the skill's text
  is absent after the summary.

**Render footprint:** the a0lite slot's install copies `resources/a0lite/`, so the new entry lands
in the a0lite slot. The claude, gemma, opencode and mage `render-diff` runs list no pair. The a0lite
run lists the copied `extensions/devpro.py` alone, as one `Only in` line under the after slot that
names it or its `extensions` directory.

**Done-line:** `just test`, then `just lint`.

## P6 — The a0lite project install, end to end

**Implements:** [Code delta, Renders and copies](ACTIVE_DESIGN/code-delta/renders-and-copies.md).

**Scope:** `tests/install/test_install.py`: the new
`test_a0lite_project_install_writes_its_plugin_folder`. No code changes: the entry states the
install takes its existing paths. Where the test fails on install code, that failure is a finding
to report, not code to write.

**Facts:**

- `grep -n -E 'def test_(project_install_prepares_a_self_ignoring_scratch_directory|opencode_install_includes_its_snippets_in_the_justfile)' tests/install/test_install.py`
  → `138:` and `372:`. Neither is changed.
- The resource the test compares against is
  `devpro/harnesses/resources/a0lite/extensions/devpro.py` (P5). The printed sentence is a0lite's
  `reload_rule`, read from `devpro.harnesses.a0lite.HARNESS`.

**Reference search:** a new test; no type or signature changes.

**Tests:** the entry's **TEST:** part, as written.

**Expected failure:** write the test. Then briefly change the marker of a0lite's `plugin.json`
`HarnessFile` so it no longer matches the written file:
`just test -k a0lite_project_install_writes_its_plugin_folder` fails at the uninstall step, the
plugin folder still standing. Restore the marker, and quote the failure.

**Done-line:** `just test`, then `just lint`.

## P7 — The guide and the profiler skill under a0lite

**Implements:** [Code delta, Guide and README](ACTIVE_DESIGN/code-delta/guide-and-readme.md), its
guide half; P9 takes its README half. [Code delta, The skill](ACTIVE_DESIGN/code-delta/the-skill.md).

**Scope:** `devpro/definitions/skills/guide.py`: the `references/installing.md` body only.
`devpro/definitions/skills/profiler.py`: the *Locate the profiler* first paragraph.

**Facts:**

- `grep -n 'that file does not stand' devpro/definitions/skills/profiler.py` → `32:`. The paragraph
  ends at line 33, `installed here: say so and stop.`, and the entry's sentence follows it.
- `grep -n -E '^## Mage$|under claude \(Claude Code\), opencode or mage|A claude or opencode project install$' devpro/definitions/skills/guide.py`
  → `46:` (the harnesses the reference covers), `62:` (the project-install sentence) and `80:`
  (the mage section the a0lite section sits beside).
- `grep -n '{clauses.RELOAD_RULE_CLAUDE}' devpro/definitions/skills/guide.py` → `231:`, under
  *Agents missing or doubled*. P2 put it there, and it renders claude's sentence under every
  harness. `grep -n '^RELOAD_RULE_A0LITE = ' devpro/clauses.py` → one line, P2's a0lite constant.
- [Definition modules hold only constants](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/definition-modules-hold-only-constants.md)
  and [Never comment in a rendered body](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/never-comment-in-a-rendered-body.md)
  govern the two definition modules.

**Constraints:** `{clauses.RELOAD_RULE_A0LITE}` stands as a paragraph of its own in the a0lite
section. Nothing paraphrases the sentence beside it. The lead-in the entry asks for before
`{clauses.RELOAD_RULE_CLAUDE}` is a paragraph of its own too, so neither constant joins the module's
text in one paragraph.

**Tests:** none (both entries' **TEST:** is none). `test_no_prompt_repeats_a_passage` fails on an
a0lite guide that carries a0lite's sentence twice. It and the line cap already hold the guide's
render.

**Render footprint:** each of the five `render-diff` runs lists `profiler`'s `SKILL.md` and
`guide`'s `references/installing.md`, and nothing else.

**Done-line:** `just test`, then `just lint`.

## P9 — README under a0lite

**Implements:** [Code delta, Guide and README](ACTIVE_DESIGN/code-delta/guide-and-readme.md), its
`README.md` half.

**Scope:** `README.md`: the minimal installation path, its mage path and next step, the activity
profiler's paragraph, and the include-lines sentence at line 105.

**Facts:**

- `grep -n 'A project install under claude or opencode adds the include lines' README.md` → `105:`.
  After this plan, an a0lite project install writes the include line too (P6 asserts it). The
  entry does not name this sentence, so the plan carries it: "under claude or opencode" becomes
  "of every harness but mage".

**Reference search:** none; no code changes.

**Tests:** none (the entry's **TEST:** is none). No test reads `README.md`
(`git grep -l README -- tests devtools/tests` → nothing); `just check-links` checks its links.

**Done-line:** `just check-links`.

## D1 — The contract documents

**Implements:** every entry under [SPEC delta](ACTIVE_DESIGN/spec-delta/index.md) and
[ARCHITECTURE delta](ACTIVE_DESIGN/architecture-delta/index.md), together with any entry the session
adds there before D1 is dispatched. It also makes three CONVENTIONS edits that the plan carries
(below).

**Scope:** each entry's target leaf under `PROJECT_DOCS/SPEC/` and `PROJECT_DOCS/ARCHITECTURE/`.
`PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`: new, the entry's fenced text verbatim.
`PROJECT_DOCS/ARCHITECTURE/entry-point.md`: its *Contents* list gains
`  - [a0lite entry](install/a0lite-entry.md)` after the *Opencode entry* line, because the volume's
entry point lists every leaf its category index lists
([A renamed leaf takes its contents entries](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-renamed-leaf-takes-its-contents-entries.md)).
Plus the three CONVENTIONS leaves below.

**Application:** each **Becomes** replaces its **As it stands**, verbatim, links included exactly as
written, `#fragment`s untouched
([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
Then search the document set for each replaced wording, and for the rule in other words
([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)).
Report every statement the application leaves false, by file and line. Do not edit any of them.

**CONVENTIONS edits:** apply each pair below to its leaf, verbatim. The leaf's line wrapping is not
part of the match.

1. `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`:
   a new last paragraph.

   ```
   a0lite's plugin entry, `extensions/devpro.py`, names no version and claims no floor. The
   observations it is written from — the hooks `extensions.agent.sections` and
   `extensions.compact.summary`, `core.config.load`, `core.ui.write`, and the `A0LITE` and
   `A0LITE_SESSION` variables a session's terminal carries — stand on a0lite 0.19.0. The release its
   tests and its type check run against is the `dev` group's pin in `pyproject.toml`, that pin's one
   home (ARCHITECTURE.md, Recipes).
   ```

2. `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-host-version-is-checked-against-the-host-s-declarations.md`.
   The first paragraph becomes:

   ```
   A shipped resource is type-checked against what its host publishes, at the version the
   repository pins: the host's declarations where it ships them, and its own source where it ships
   none — never against a devpro-owned stub for a published package. What the host publishes is the
   authority on what the resource may call: a stub installed beside the package shadows the
   package's own types wherever the check reads the module, so the drift the check exists to catch
   passes it silently. a0lite ships no declarations — its wheel holds no `py.typed` and no `.pyi` —
   so its plugin entry is checked against a0lite's source, read from the pinned package's own
   folder.
   ```

   The third paragraph becomes:

   ```
   The declarations, or the source, reach the check as a dev-time dependency installed before the
   checker runs, at the version its pin names — `package.json`'s for opencode's declarations, the
   `dev` group's in `pyproject.toml` for a0lite — each pin that version's one home, which a
   resource's header never restates (ARCHITECTURE.md, Recipes). `just lint` runs the check, and a
   missing tool fails it, naming what is missing, rather than skipping the step.
   ```

3. `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md`. The sentence
   "Three rendered files carry the version, all filled from that constant: the plugin manifest's
   `version` in `.claude-plugin/plugin.json` (claude and mage), the agents file's begin marker line
   (every harness), and the `version` in opencode's `registry.json`." becomes:

   ```
   Four rendered files carry the version, all filled from that constant: the plugin manifest's
   `version` in `.claude-plugin/plugin.json` (claude and mage), the agents file's begin marker line
   (every harness), the `version` in opencode's `registry.json`, and the `version` in a0lite's
   `plugin.json`.
   ```

   The leaf's next sentence, "So after a bump, `just render-diff` shows the manifest line in the
   claude and mage slots, the marker line in every slot, the registry's version line in every
   opencode slot, and nothing else.", becomes:

   ```
   So after a bump, `just render-diff` shows the manifest line in the claude and mage slots, the
   marker line in every slot, the registry's version line in every opencode slot, the `plugin.json`
   version line in every a0lite slot, and nothing else.
   ```

**Expected failure:** before any edit, `just dev-check-design-deltas-applied` exits non-zero, its
summary line holding `landed: 0`. Quote that line.

**Done-line:** `just dev-check-design-deltas-applied`, which reports every pair landed; then
`just check-links`.

## R1 — Post-plan review

**Reviewers:** `devpro:python-coder` (the Python changed throughout). `devpro:architect` (the
harness structure, and the project documents' claims about the code after D1). `devpro:tech-writer`
(README.md). `devpro:prompt-engineer` (the rendered definitions' text, the agents
file, and the project documents). The shell seat is not convened. The one shipped `justfile` change
is P5's recipe line, the entry's mypy pass, which `just lint` exercises. P8's scripts and notes are
persistent and take no post-plan review.

**Work:** as `references/post-plan-review.md` of the `development` skill states. Each reviewer gets
the project documents and the design, not this plan, and writes its review in `.devpro-temp/`. The
session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`. R1 is `landed` in the commit that adds
that file.

**Done-line:** `just check-links`.

## Post-plan burndown

### B1 Post-plan burndown — drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
