# ACTIVE_PLAN — a0lite dispatch: the launch under *Dispatch*, the agent named by its reference

Release: 0.22.0

The source is the accepted design, [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Each package cites the
entries it implements by their heading anchors. A package restates an entry's clause only under
**Constraints**, where it rules out a likely wrong turn. Where a package's text and its entry
disagree, the entry governs, and the report names the line.

The version is already bumped for this cycle, so no package bumps it:
`grep -n '__version__ = ' devpro/__init__.py` → `76:__version__ = "0.22.0"`, above the latest tag
(`git tag --sort=-creatordate | head -1` → `v0.21.0`)
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

Every package is shipped. The plan is in release 0.22.0, and the `development` skill's
`references/release.md`, *Scope*, sets every package of a release's plans to shipped.

## Packages

| ID | Title | Lifetime | Rating | Agent | Runs after |
| --- | --- | --- | --- | --- | --- |
| P1 | An agent's frontmatter name is its reference | shipped | expert | `devpro:python-coder` | — |
| P2 | The a0lite launch rule under *Dispatch* | shipped | mechanical | `devpro:python-coder` | P1 |
| D1 | The contract documents | shipped | mechanical | `devpro:prompt-engineer` | P2 |
| R1 | Post-plan review | shipped | expert | the post-plan reviewers | D1 |
| B1 | Post-plan burndown — drafting | shipped | expert | `devpro:architect` | R1 |
| BD1 | One spelling for a definition's reference | shipped | mechanical | `devpro:python-coder` | B1 |
| BD2 | The nested-dispatch rule under mage, and the shared dispatch-form sentence | shipped | mechanical | `devpro:python-coder` | BD1 |
| BD3 | The a0lite launch condition and dispatch model, stated as they are | shipped | mechanical | `devpro:python-coder` | BD2 |
| BD4 | The docstring and test text P1 left inexact | shipped | mechanical | `devpro:python-coder` | BD3 |
| BD5 | The rendering leaves' counts and their restated outcome | shipped | mechanical | `devpro:prompt-engineer` | BD4 |

## Sequencing

- Every package runs alone, in the order of the table. P1 and P2 share the build and the test
  suite. Both edit `devpro/harness.py`, `devpro/harnesses/a0lite.py` and
  `tests/render/test_render.py`.
- P1 runs before P2. P2's launch text names `<agent>` as "the `name` in the agent file's
  frontmatter, such as `devpro-architect`". Until P1 lands, an a0lite agent file's frontmatter
  `name` is the bare `architect`. The plugin entry refuses a dispatch name without the
  `devpro-` prefix: `grep -n 'removeprefix' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  → `42:`, and a name that finds no file raises at `45:`. With P1 first, today's launch text
  ("`<agent>` the agent's name as this skill spells it") stays true at every commit.
- D1 runs after P2. Its pairs state what P1 and P2 make true of the code, and
  [Harnesses and families](ACTIVE_DESIGN.md#harnesses-and-families) holds pairs for each, so
  applied earlier they would be false at the commits between. D1 also writes `PROJECT_DOCS/`,
  which `just test` reads through `just check-links`.
- After accepting P1, and again after accepting P2, the session runs `just retake-reference`
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
- The commit that lands the plan deletes `ACTIVE_DESIGN.md`, `ACTIVE_PLAN.md`,
  `ACTIVE_PLAN_STATUS.md` and `ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs over that commit:
  `just test`, then `just lint`, then `just sweep-python`, whose list the session reads and says
  which pairs are one idea
  ([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md),
  [A checkpoint includes the sweep](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-checkpoint-includes-the-sweep.md)).

## Every package

- **Status table.** No dispatched agent edits `ACTIVE_PLAN_STATUS.md`. The session writes every row.
- **Facts.** Before editing, re-run each fact the package states. Where the output does not contain
  the quoted answer, stop, report that fact, and edit nothing. A line number moved by an earlier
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
- **Render footprint.** A package with a **Render footprint** renders its "before" slots before its
  first edit: `just render <ID>-before-claude`,
  `just render <ID>-before-gemma --family=gemma-4 --config-file=devtools/reference-maps/claude.toml`,
  `just render <ID>-before-opencode --harness=opencode`, `just render <ID>-before-mage --harness=mage`
  and `just render <ID>-before-a0lite --harness=a0lite`. Each render removes and rebuilds its slot
  whole, so a slot of the same name left from an earlier plan is replaced. After the edits, render
  the same five as `<ID>-after-…`, then run `just render-diff <ID>-before-<h> <ID>-after-<h>` for
  each harness. The report quotes each `render-diff` output whole. The installed tool tree carries
  a copy of the whole `devpro/` package tree at the same relative paths, so a package that edits a
  file under `devpro/` sees that file's copy as a pair in every run (`…/tools/devpro/<path> …
  differ`). Every footprint below names the pairs beyond those copies.
- **Commit.** The executor does not commit. After accepting a package, the session lands it in one
  commit carrying the package's paths and its status-table row (`git commit -- <paths>`).
- **Report.** The report lists the done-line runs and what each returned, every expected failure
  observed, every path the package edited, and by path what its runs produced: the rendered slots
  and each run's log
  ([A verification entry names what the run produced](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-verification-entry-names-what-the-run-produced.md)).

## P1 — An agent's frontmatter name is its reference

**Implements:** [Code delta, Kinds](ACTIVE_DESIGN.md#kinds-1).

**Scope:**

- `devpro/harness.py`: `Harness.skill_name_is_reference`, renamed `name_is_reference`, and its
  comment. `AgentFields`' docstring.
- `devpro/harnesses/a0lite.py`: `HARNESS`'s `skill_name_is_reference=True`, which becomes
  `name_is_reference=True`.
- `devpro/render.py`: two new functions, their names the executor's. One computes a definition's
  reference: the bound harness's `reference_prefix`, then the name. The other chooses the
  frontmatter name from it: the reference where `ctx.harness.name_is_reference` holds, else the
  bare name. `shipped_definitions` (its `reference=`) calls the first. `_field_lines`' skill branch
  and `agent_fields` (its `name=` and docstring) both call the second, so the conditional is
  written once and in neither caller. `_references` is unchanged.
- `tests/conftest.py`: `frontmatter_fields`, the render suite's `_fields` moved unchanged, and the
  import it needs.
- `tests/render/test_render.py`: `_fields` removed, its three call sites renamed, the imports, and
  `test_dispatch_fields_sit_in_frontmatter_or_registry`'s agent `name` expectation.
- `tests/install/test_a0lite_entry.py`: `test_a_dispatched_child_runs_with_its_agent_section`'s
  `devpro.agent` value, and the import.

**Facts:**

- `git grep -n skill_name_is_reference -- devpro tests devtools` → `devpro/harness.py:241:`,
  `devpro/harnesses/a0lite.py:75:` and `devpro/render.py:132:`.
- The new name is free: `git grep -n -w name_is_reference -- devpro tests devtools` → nothing.
- `grep -n -E '^def (agent_fields|_field_lines|shipped_definitions|_references)' devpro/render.py`
  → `74:`, `126:`, `159:`, `272:`.
- The two reference computations the new function replaces:
  `grep -n 'reference_prefix + defn.name' devpro/render.py` → `132:` (the skill branch's name) and
  `277:` (`ShippedDefinition.reference`). `agent_fields` sets `name=defn.name` on line 87.
- `grep -n '^class AgentFields' devpro/harness.py` → `45:`, its docstring on line 46.
- The emitters write the name as given:
  `grep -n 'f"name: {fields.name}"' devpro/harness.py devpro/harnesses/a0lite.py` →
  `devpro/harness.py:355:` and `devpro/harnesses/a0lite.py:51:`. opencode's registry reads the
  reference, not the name: `grep -n '"id": defn.reference' devpro/harnesses/opencode.py` → `60:`.
- `grep -n '_fields(' tests/render/test_render.py` → `98:` (`agent_fields`, a different function),
  `483:` (the helper's definition), and its three calls at `501:`, `516:` and `542:`.
- The helper reads `GENERATED_MARK`, which `tests/conftest.py` does not import:
  `grep -n GENERATED_MARK tests/conftest.py` → nothing. `grep -n '^def carrier_and_body' tests/conftest.py`
  → `23:`.
- `grep -n 'fields\["name"\] == agent.name' tests/render/test_render.py` → `503:`.
- `grep -n '"devpro-architect"' tests/install/test_a0lite_entry.py` → `173:`.

**Reference search:**

- The field rename: `git grep -l skill_name_is_reference -- devpro tests devtools PROJECT_DOCS` →
  `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`,
  `PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md`, `devpro/harness.py`, `devpro/harnesses/a0lite.py`,
  `devpro/render.py`. The three code files are in scope. D1 applies the two leaves' pairs.
- `AgentFields.name`'s readers are the two emitters above. `git grep -l -w agent_fields -- devpro tests devtools`
  → `devpro/definition.py` (a local variable of that name, not the function), `devpro/render.py`,
  `tests/render/test_render.py`. The signature does not change.
- The moved helper: `git grep -l -w _fields -- devpro tests devtools` →
  `tests/render/test_render.py`.

**Tests:** the **TEST:** part of [Code delta, Kinds](ACTIVE_DESIGN.md#kinds-1), as written. The
changes are `test_dispatch_fields_sit_in_frontmatter_or_registry` (an a0lite agent's `name` is
`f"{NAME}-{agent.name}"`) and `test_a_dispatched_child_runs_with_its_agent_section` (the dispatch
carries the installed `agents/architect.md`'s frontmatter `name`). The first pins the bare a0lite
agent name today, and the second the literal `"devpro-architect"`, at the lines the facts give.
The move is `_fields` to `tests/conftest.py` as `frontmatter_fields`, its four call sites named in
the entry. No expectation changes with the move, and no existing test becomes obsolete.

**Constraints:**

- The frontmatter name is chosen in `render`, once. No emitter prefixes a name of its own:
  `harness.agent_frontmatter` and a0lite's `_agent_frontmatter` are not edited. A prefix written in
  the emitter renders the same bytes, so no test catches it. The report states that neither emitter
  changed.
- The choice reads `name_is_reference`, never a non-empty `reference_prefix`. claude, mage and
  opencode each have a prefix and no flag.

**Expected failures:** move the helper first, then make the two test changes, all before any edit
under `devpro/`.

- `just test -k dispatch_fields_sit_in_frontmatter` fails on the a0lite slot: an agent's `name` is
  its bare name, not `devpro-<name>`.
- `just test -k a_dispatched_child_runs_with_its_agent_section` fails because the child exits
  non-zero, its output naming `devpro.agent 'architect'`.

**Render footprint:** beyond the copies of `harness.py`, `render.py` and `harnesses/a0lite.py`,
the a0lite run lists every agent file under `plugins/devpro/devpro/agents/`, each one's `name:`
line alone changed to `name: devpro-<name>`. The claude, gemma, opencode and mage runs list no
pair beyond those copies.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## P2 — The a0lite launch rule under *Dispatch*

**Implements:** [Code delta, Placeholders](ACTIVE_DESIGN.md#placeholders-1).

**Scope:**

- `devpro/vocabulary.py`: `OptionalHarnessText.DISPATCH_LAUNCH_RULE`, new.
- `devpro/clauses.py`: `DISPATCH_LAUNCH_RULE`, new, beside `DISPATCH_FORM_RULE`.
- `devpro/harness.py`: `Harness.dispatch_launch_rule`, new, and its comment.
- `devpro/harnesses/a0lite.py`: `_DISPATCH_FORM_RULE` rewritten, `_DISPATCH_LAUNCH_RULE` new, and
  `HARNESS`'s `dispatch_launch_rule=`.
- `devpro/definitions/skills/development/skill.py`: the *Dispatch* list's new first item.
- `tests/render/test_render.py`: `test_each_dispatch_rule_renders_in_its_development_section`,
  new, and the imports it needs.

**Facts:**

- `grep -n 'DISPATCH_FORM_RULE = "dispatch_form_rule"' devpro/vocabulary.py` → `106:`.
- `grep -n 'DISPATCH_FORM_RULE = "@!hrn-dispatch-form-rule!@"' devpro/clauses.py` → `41:`.
- `grep -n '    dispatch_form_rule: str = (' devpro/harness.py` → `235:`.
  `grep -n '        for part in OptionalHarnessText:' devpro/harness.py` → `268:`. That loop
  refuses a value that is not a string and accepts `""`.
- `grep -n '^_DISPATCH_FORM_RULE = ' devpro/harnesses/a0lite.py` → `34:`. The value runs through
  line 46, `  {NESTED_DISPATCH_SENTENCE}"""`, and interpolates `DISPATCH_HEADER_SENTENCE` on line
  36. The module imports both shared sentences (lines 9 and 11).
  `grep -n 'dispatch_form_rule=_DISPATCH_FORM_RULE' devpro/harnesses/a0lite.py` → `85:`.
- `grep -n -E '^- \{clauses\.DISPATCH_FORM_RULE\}$|^\{clauses\.AGENTS_PATH\}$|^- Rate each dispatch' devpro/definitions/skills/development/skill.py`
  → `283:` (in *Plan status*, which opens at line 251), `357:` and `359:` (in *Dispatch*, which
  opens at line 355). `## Dispatchability` opens at line 315, before `## Dispatch`.
- `grep -n '^def _development_skill(' tests/render/test_render.py` → `137:`.
  `grep -n '^SLOTS = {' tests/render/conftest.py` → `43:`, six slots, three of them rendering claude.
- `grep -n '^from devpro.harness import' tests/render/test_render.py` →
  `19:from devpro.harness import EDIT_TOOLS_RULE, Harness`.

**Reference search:**

- `git grep -l -E 'Harness\(' -- devpro tests devtools` → `devpro/harnesses/a0lite.py`,
  `devpro/harnesses/claude.py`, `devpro/harnesses/mage.py`, `devpro/harnesses/opencode.py`. The new
  field defaults to `""`, and a0lite's `HARNESS` alone sets it.
- `git grep -l OptionalHarnessText -- devpro tests devtools` → `devpro/harness.py`,
  `devpro/render.py`, `devpro/vocabulary.py`. The code sites iterate the enum (`harness.py:268`,
  `render.py:193` and `:205`), so the new member needs no edit there.

**Tests:** the **TEST:** part of [Code delta, Placeholders](ACTIVE_DESIGN.md#placeholders-1), as
written: the new `test_each_dispatch_rule_renders_in_its_development_section`. No existing test pins where a
dispatch rule renders: `git grep -n -E 'dispatch_form_rule|DISPATCH_FORM|NESTED_DISPATCH|DISPATCH_HEADER' -- tests devtools`
→ nothing. No existing test becomes obsolete or changes expectation.

**Constraints:**

- a0lite's `_DISPATCH_FORM_RULE` is built from `DISPATCH_HEADER_SENTENCE` and
  `NESTED_DISPATCH_SENTENCE`, never a copy of their text
  ([Shared text is one constant](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shared-text-is-one-constant.md)).
  The test reads the constants, so a copy passes it. The report quotes the new value's source.
- `_DISPATCH_LAUNCH_RULE` renders, after the item's `- `, exactly as the entry's fenced block
  shows. It interpolates no constant, so it is a plain string with single JSON braces, never an
  f-string with `{{ }}`. Its first line follows the item's `- `, and each later line opens with
  two spaces, as `_DISPATCH_FORM_RULE`'s lines do today. No test or footprint catches doubled
  braces or a broken indent, so the report quotes the launch item whole as it renders in
  `rendered/P2-after-a0lite/devpro/plugins/devpro/devpro/skills/development/SKILL.md`.
- `- {clauses.DISPATCH_LAUNCH_RULE}` joins the *Dispatch* list's paragraph, with no blank line
  between it and the item opening "Rate each dispatch". The `- {clauses.DISPATCH_FORM_RULE}` item
  stays where it is in *Plan status*.
- `devpro/harnesses/claude.py`, `opencode.py` and `mage.py` are not edited.

**Expected failure:** add the vocabulary member, the clauses constant, the `Harness` field, a0lite's
two constants and `HARNESS`'s wiring, and the new test, leaving `skill.py` unedited. Then
`just test -k each_dispatch_rule_renders_in_its_development_section` fails on the `a0lite` slot:
its `dispatch_launch_rule` value does not occur in the `## Dispatch` section. The `skill.py` edit
completes the change.

**Render footprint:** beyond the copies of `vocabulary.py`, `clauses.py`, `harness.py`,
`harnesses/a0lite.py` and `definitions/skills/development/skill.py`, the a0lite run lists
`skills/development/SKILL.md` alone. Its *Plan status* dispatch-form item holds the header-line and
nested-dispatch sentences alone, and *Dispatch* gains the launch item as its list's first item.
The claude, gemma, opencode and mage runs list no pair beyond those copies.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## D1 — The contract documents

**Implements:** every entry under [SPEC delta](ACTIVE_DESIGN.md#spec-delta) and
[ARCHITECTURE delta](ACTIVE_DESIGN.md#architecture-delta).

**Scope:** the five target leaves.

- `PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md`
- `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`
- `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`
- `PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md`
- `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`

No leaf is added or renamed, so no contents list changes. An entry added to either delta before
D1 is dispatched comes with a revision of this package's Scope, Facts and pair counts.

**Facts:** each pair's passage, by its first line in the target.

- `grep -n -F "by its file's name" PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md` → `67:`.
- `grep -n -E 'the nine$|supplies none\) and .dispatch_form_rule|The fourth field is$' PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`
  → `13:`, `28:`, `99:`.
- `grep -n -E 'for the nine harness-specific|Parallel Execution\* section\), .dispatch_form_rule' PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`
  → `20:`, `33:`.
- `grep -n -E 'the model and tools written nowhere;|skill_name_is_reference' PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md`
  → `10:` (the agent row), `13:` (the skill row), `21:`.
- `grep -n 'dispatch-form bullet' PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md` → `37:`.
- No passage holds a link, so nothing is rebased.

**Application:** each **Becomes** replaces its **As it stands**, verbatim
([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
The leaf's line wrapping is not part of the match. Then search the document set for each replaced
wording, and for the rule in other words
([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
`git grep -n -E 'skill_name_is_reference|nine harness-specific|the nine$|dispatch-form bullet' -- PROJECT_DOCS`,
`git grep -n -F "by its file's name" -- PROJECT_DOCS`, and
`git grep -n -i -E 'dispatch.form|child a0lite process|A0LITE --session' -- PROJECT_DOCS` for a
statement that places a0lite's launch command line in *Plan status* or in `dispatch_form_rule`.
Read each hit. Report every statement the application leaves false, by file and line. Do not edit
any of them.

**Expected failure:** before any edit, `just dev-check-design-deltas-applied` exits non-zero, its
summary line holding `pairs: 10, landed: 0, pending: 10`. Quote that line.

**Done-line:** `just dev-check-design-deltas-applied`, which reports
`pairs: 10, landed: 10, pending: 0, drifted: 0, conflicting: 0, problems: 0`; then
`just check-links`.

## R1 — Post-plan review

**Reviewers:**

- `devpro:python-coder`: the Python in `devpro/` and `tests/`.
- `devpro:architect`: the `Harness` fields, `render`'s one reference and frontmatter-name choice,
  and the project documents' claims about the code after D1.
- `devpro:prompt-engineer`: the rendered `development` skill's *Plan status* and *Dispatch* items
  under every harness, the a0lite agent files' frontmatter, and the project documents.

`devpro:tech-writer` is not convened: no package changes `README.md` or a human-facing guide. No
shell or `justfile` changes, so no shell seat.

**Work:** as the `development` skill's `references/post-plan-review.md` states. Each reviewer gets
the project documents and `ACTIVE_DESIGN.md`, not this plan, and writes its review in
`.devpro-temp/`. Each brief names the change under review as the commits landing P1, P2 and D1,
by hash. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`. R1 is `landed` in the
commit that adds that file.

**Done-line:** `just check-links`.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, one per root-cause group: G1 is BD1, G2
is BD2, G3 is BD3, G4 is BD4 and G5 is BD5. These findings take no item:

- G3's first finding, a quoted heredoc for writing a0lite's brief file. It would change the launch
  text the design gives, and it waits for the user's decision.
- The two findings under *Not taken*.

Each item cites the design entries it implements. Every contract statement it changes is a pair in
the active design.

- **Every package.** The *Every package* section applies to each item.
- **Order.** The items run alone, in the order of the table, after B1.
  - BD1 to BD4 share the build and the test suite.
  - BD2, BD3 and BD4 each edit `devpro/harness.py`. BD2 and BD4 each edit
    `tests/render/test_render.py`.
  - BD3 and BD5 write `PROJECT_DOCS/`, which `just test` reads through `just check-links`.
  - BD5 runs last: its expected failure counts BD3's pairs as landed.
- **Retakes.** After accepting BD2, and again after accepting BD3, the session runs
  `just retake-reference`. Their `render-diff` runs list a rendered definition beyond the installed
  tool tree's copies.
- **Pairs.** The design holds 15 pairs. Before BD3, 5 are landed (D1's, untouched) and 10 pending.
  BD3 lands 5 of them and BD5 the other 5. One of BD3's pairs, SPEC Plan Status Form, is the
  SPEC side of BD2's `skill.py` target-list edit.

### B1 — Post-plan burndown — drafting

### BD1 — One spelling for a definition's reference

**Implements:** [Code delta, Kinds](ACTIVE_DESIGN.md#kinds-1): its `devpro/render.py` bullet's
opening paragraph and its three callers, and its **TEST:** bullet on the one reference function.

**Scope:** `devpro/render.py` alone, in four places:

- `_definition_reference`'s signature, which becomes `(prefix: str, name: str)`;
- its docstring;
- its two calls, in `_frontmatter_name` and `shipped_definitions`;
- the value line in `_references`.

**Facts:**

- `grep -n -E '^def (_definition_reference|_frontmatter_name|_references|shipped_definitions)' devpro/render.py`
  → `74:`, `79:`, `169:`, `282:`.
- The function's body today: `grep -n 'ctx.bound_harness.reference_prefix + defn.name' devpro/render.py`
  → `76:`.
- Its calls: `grep -n '_definition_reference(defn, ctx)' devpro/render.py` → `82:`
  (`_frontmatter_name`) and `287:` (`shipped_definitions`).
- The second spelling: `grep -n 'prefix + name' devpro/render.py` → `177:`, in `_references`.

**Reference search:** `git grep -l _definition_reference -- devpro tests devtools` →
`devpro/render.py`. The signature change reaches no other file. `_references`' signature does not
change.

**Tests:** the entry's **TEST:** bullet on the one reference function. No test is added or changed.

**Constraints:**

- `_definition_reference` is the one function. No second helper stands beside it.
- `_references` keeps its `functools.cache` and its `(prefix, shipped)` parameters.
- `_frontmatter_name` keeps its `ctx.harness.name_is_reference` test. Only its call changes.

**Expected failure:** none. The change keeps behavior, and the render footprint shows it.

**Render footprint:** beyond the copy of `render.py`, each of the five runs lists no pair.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

### BD2 — The nested-dispatch rule under mage, and the shared dispatch-form sentence

**Implements:** [Code delta, Plan Status Form](ACTIVE_DESIGN.md#plan-status-form-1), all of it.
BD3 applies the matching SPEC pair, [SPEC delta, Plan Status Form](ACTIVE_DESIGN.md#plan-status-form).

**Scope:**

- `devpro/harness.py`: `RESUMED_DISPATCH_SENTENCE` and its docstring, new.
- `devpro/harnesses/mage.py`: `_DISPATCH_FORM_RULE`, and the import from `devpro.harness`.
- `devpro/harnesses/opencode.py`: `_DISPATCH_FORM_RULE`, and the import from `devpro.harness`.
- `devpro/definitions/skills/development/skill.py`: the dispatch-note bullet's target list, and the
  status-table bullet's header-line sentence.
- `tests/render/test_render.py`: `test_each_dispatch_rule_renders_in_its_development_section`, and
  the module's import from `devpro.harness`. Adding `RESUMED_DISPATCH_SENTENCE` takes that import
  line past 120 columns, which isort in `just lint` refuses. Run `just format-python` after the
  edits and before the done-line: it writes the import in its parenthesized form, so the done-line
  runs once.

**Facts:**

- SPEC moved after mage's value, so mage's value gains the sentence and SPEC stands:
  - `git log --format='%h %as %s' -L '/Wherever a dispatched brief carries a/,+2:PROJECT_DOCS/SPEC/plan-status-form.md' | grep -E '^[0-9a-f]{8} ' | head -2`
    → `c6d664f4 2026-12-22 D1: contract documents under a0lite`, then
    `2973c046 2026-12-02 B13: a nested dispatch takes its own brief's target`. 2973c046 stated the
    rule "Under either harness", claude and opencode, and its body says "Mage's text is
    unchanged". c6d664f4 widened the rule to "Wherever a dispatched brief carries a header line",
    which takes in mage.
  - `git log --format='%h %as %s' -L '/^_DISPATCH_FORM_RULE/,+3:devpro/harnesses/mage.py' | grep -E '^[0-9a-f]{8} '`
    → `33419cc6 2026-12-22`, `bffa9662 2026-12-02`, `2ebab9e9 2026-12-02`.
  - 33419cc6 changed no word:
    `git show --format= 33419cc6 -- devpro/harnesses/mage.py | grep -E '^[-+]_DISPATCH'` gives two
    lines that differ only in a leading `- `. The value's wording dates from 2026-12-02, before
    c6d664f4.
- `grep -n -E '^(DISPATCH_HEADER_SENTENCE|NESTED_DISPATCH_SENTENCE) = ' devpro/harness.py` → `145:`,
  `152:`. `NESTED_DISPATCH_SENTENCE`'s docstring ends on line 156.
- `grep -n '^_DISPATCH_FORM_RULE = ' devpro/harnesses/mage.py devpro/harnesses/opencode.py` →
  `devpro/harnesses/mage.py:22:` and `devpro/harnesses/opencode.py:29:`. Mage's value ends on line
  24, and opencode's on line 32.
- `grep -n '^from devpro.harness import' devpro/harnesses/mage.py devpro/harnesses/opencode.py` →
  `mage.py:7:` and `opencode.py:10:`, each a parenthesized list.
  `grep -n NESTED_DISPATCH_SENTENCE devpro/harnesses/mage.py` → nothing.
- ``grep -n -F 'or `design`, `plan` or `no-doc-or-ticket`' devpro/definitions/skills/development/skill.py``
  → `280:`.
- `grep -n 'A brief or follow-up message opens with a header line only where' devpro/definitions/skills/development/skill.py`
  → `384:`. The sentence ends with "one." on line 385.
- `grep -n 'if SLOTS\[slot\].harness in {"claude", "a0lite"}:' tests/render/test_render.py` →
  `204:`. Its two assertions follow, `DISPATCH_HEADER_SENTENCE` on line 205 and
  `NESTED_DISPATCH_SENTENCE` on line 206.
- `grep -n '^from devpro.harness import' tests/render/test_render.py` →
  `19:from devpro.harness import DISPATCH_HEADER_SENTENCE, EDIT_TOOLS_RULE, NESTED_DISPATCH_SENTENCE, Harness`.
- The test loops over the slots in `SLOTS` order and stops at the first failing slot. Its opencode
  slot comes before its mage slot:
  `grep -n -E '^    "(opencode|mage)": Slot' tests/render/conftest.py` → `47:` (`opencode`),
  `48:` (`mage`).
- The `no-doc-or-ticket` token is in every slot's `## Plan status` today, in the dispatch-note
  bullet on `skill.py:280`. Once this package's `skill.py` edit lands, the token there comes only
  from opencode's own dispatch-form value.

**Reference search:**

- `git grep -n -w RESUMED_DISPATCH_SENTENCE -- devpro tests devtools` → nothing. The name is free.
- The sentence's existing homes:
  `git grep -n 'resumes a dispatch' -- devpro ':!devpro/harnesses/resources'` →
  `devpro/harnesses/mage.py:22:` and `devpro/harnesses/opencode.py:29:`, the two copies the
  constant replaces.
- No signature changes.

**Tests:** the entry's **TEST:** part, as written. It changes one test,
`test_each_dispatch_rule_renders_in_its_development_section`, in three ways:

- its `NESTED_DISPATCH_SENTENCE` assertion moves out of the `{"claude", "a0lite"}` condition, so it
  runs for every slot;
- a `RESUMED_DISPATCH_SENTENCE` assertion is added for every slot whose harness is mage or
  opencode;
- an assertion of the bare token `no-doc-or-ticket` is added for every slot whose harness is
  opencode.

**Constraints:**

- Mage's and opencode's values are built from `RESUMED_DISPATCH_SENTENCE` and
  `NESTED_DISPATCH_SENTENCE`, never from a copy of their text
  ([Shared text is one constant](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shared-text-is-one-constant.md)).
  A copy identical to a constant's text still passes the test, so the report quotes both values'
  source.
- `devpro/harnesses/claude.py` and `devpro/harnesses/a0lite.py` are not edited.

**Expected failures:** add `RESUMED_DISPATCH_SENTENCE` to `devpro/harness.py`, and change the test
and its import, before editing `mage.py`, `opencode.py` or `skill.py`. A test importing the
constant before it exists would fail on the import alone.

- `just test -k each_dispatch_rule_renders_in_its_development_section` fails at the `opencode`
  slot: `RESUMED_DISPATCH_SENTENCE` does not occur in its `## Plan status` section, because
  opencode's own copy ends in a semicolon and wraps.
- Rewrite opencode's value, then run the same command. It fails at the `mage` slot: mage's
  `## Plan status` holds neither `RESUMED_DISPATCH_SENTENCE` nor `NESTED_DISPATCH_SENTENCE`, and
  the failure names whichever one the test asserts first.
- The `no-doc-or-ticket` assertion passes once written, as the facts above say. It pins opencode's
  standing sentence, and it carries weight only after the `skill.py` edit removes the token from the
  dispatch-note bullet. No failure is observed for it.

**Render footprint:** beyond the copies of `harness.py`, `harnesses/mage.py`,
`harnesses/opencode.py` and `definitions/skills/development/skill.py`, each of the five runs lists
`skills/development/SKILL.md` alone.

- Under every harness, the dispatch-note bullet's targets end "or `design` or `plan`", and the
  status-table bullet has lost its header-line sentence.
- Under mage and opencode, the dispatch-form item's follow-up sentence ends in a period, and "Any
  other brief or follow-up message" opens the next sentence.
- Under mage, the item also gains the nested-dispatch sentence.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

### BD3 — The a0lite launch condition and dispatch model, stated as they are

**Implements:**

- [SPEC delta, Rendering](ACTIVE_DESIGN.md#rendering): both pairs. One is the `inherit` gloss, and
  the other the a0lite dispatch-model sentence.
- [SPEC delta, Plan Status Form](ACTIVE_DESIGN.md#plan-status-form): the header-line sentence's
  target list. It is the SPEC side of BD2's `skill.py` target-list edit.
- [ARCHITECTURE delta, Harnesses and families](ACTIVE_DESIGN.md#harnesses-and-families): the pair
  whose passage opens "a dispatched agent is started, supplied where no agent tool".
- [ARCHITECTURE delta, Placeholders](ACTIVE_DESIGN.md#placeholders): the pair whose passage opens
  "`dispatch_launch_rule` (how a dispatched agent is started".
- [Code delta, Placeholders](ACTIVE_DESIGN.md#placeholders-1): the comment sentence of its
  `devpro/harness.py` bullet.
- [Code delta, Rendering](ACTIVE_DESIGN.md#rendering-1).

**Scope:**

- `devpro/harness.py`: `Harness.dispatch_launch_rule`'s comment.
- `devpro/definitions/skills/guide.py`: the one sentence that [Code delta, Rendering](ACTIVE_DESIGN.md#rendering-1)
  names.
- The five pairs named above, in `PROJECT_DOCS/SPEC/rendering.md`,
  `PROJECT_DOCS/SPEC/plan-status-form.md`,
  `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` and
  `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`. No other pair is applied.

**Facts:**

- The pinned a0lite starts a dispatch on the model its saved settings name, unless the dispatch's
  `--config` names one. The pin is `grep -n 'a0lite==' pyproject.toml` →
  `34:    "a0lite==0.19.0",`. The project's `.venv` holds that version:
  `command ls .venv/lib/python*/site-packages | grep '^a0lite-'` → `a0lite-0.19.0.dist-info`.
  - `grep -n 'Override settings for this process' .venv/lib/python*/site-packages/a0lite/extensions/commands.py`
    → `27:`, the `--config` option.
  - `grep -n 'config.save(values, persist=False)' .venv/lib/python*/site-packages/a0lite/extensions/chat.py`
    → `76:`. A launch's `--config` values go into that process alone, never into its saved files.
  - `grep -n 'os.environ\["A0LITE"\] = paths.COMMAND' .venv/lib/python*/site-packages/a0lite/extensions/session.py`
    → `300:`. `$A0LITE` is the bare command, and it carries none of the session's settings.
  - `grep -n 'files = (root / "config.json" for root in reversed(paths.roots()))' .venv/lib/python*/site-packages/a0lite/core/config.py`
    → `96:`. `grep -n '^def current' .venv/lib/python*/site-packages/a0lite/extensions/llm.py` →
    `85:`, which reads `provider` and `model` from the config merged from those files.
  - So SPEC's "the session's model" holds only for a session whose own model came from those
    files. That is true both of the a0lite dispatch-model sentence and of the `inherit` gloss. The
    gloss says the inherit word "tells the harness to use the session's own model". Yet a0lite
    renders `inherit` as nothing (`grep -n 'inherit_text=' devpro/harnesses/a0lite.py` →
    `95:    inherit_text="",`), and every member under a0lite must be `inherit`.
- `grep -n "use the session's own model" PROJECT_DOCS/SPEC/rendering.md` → `42:`, the gloss's
  passage, which opens on line 41.
- `grep -n "where no agent tool of the harness's starts one" devpro/harness.py PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`
  → `devpro/harness.py:240:`, `…/harnesses-and-families.md:32:` and `…/placeholders.md:36:`.
- `grep -n "under a0lite a dispatch runs on the session's model" PROJECT_DOCS/SPEC/rendering.md` →
  `106:`.
- `grep -n "session's model, or on one the session chooses for that dispatch" devpro/definitions/skills/guide.py`
  → `401:`. Its sentence opens on line 400, at "under a0lite devpro names no step-down model".
- ``grep -n "holding a non-whitespace character, `<target>` the package's ID" PROJECT_DOCS/SPEC/plan-status-form.md``
  → `73:`. That sentence's subject is a brief under a package, or one attending the whole design or
  the whole plan, and none of those takes `no-doc-or-ticket`. The target stays in SPEC elsewhere:
  `grep -n "is one of the header line's targets" PROJECT_DOCS/SPEC/plan-status-form.md` → `99:`,
  and the claude, opencode and a0lite sentences after line 73 each give it.
- No passage holds a link, so nothing is rebased.

**Application:** each of the five pairs' **Becomes** replaces its **As it stands**, verbatim
([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
The leaf's line wrapping is not part of the match. Then search the document set for each replaced
wording, and for the rule in other words
([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
`git grep -n -i 'agent tool of the harness' -- PROJECT_DOCS devpro`,
`git grep -n -i -E "session's (own )?model" -- PROJECT_DOCS devpro/definitions` and
``git grep -n -F '`plan` or `no-doc-or-ticket`' -- PROJECT_DOCS devpro/definitions``. Two sets of
hits hold:

- the second search's hits in `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md` and
  `wiring.md`, which name the models recorded sessions ran on;
- the third search's hits in `PROJECT_DOCS/ARCHITECTURE/harness-profiler/`, which list every target
  the gate and the capture accept.

Read each hit. Report every statement the application leaves false, by file and line. Do not edit
any of them.

**Tests:** none. The **TEST:** part of [Code delta, Rendering](ACTIVE_DESIGN.md#rendering-1) is
none, and a comment has no behavior.

**Constraints:** `devpro/harnesses/a0lite.py` is not edited: its `_DISPATCH_LAUNCH_RULE` stays as
the design gives it.

**Expected failure:** before any edit, `just dev-check-design-deltas-applied` exits non-zero, its
summary line holding `pairs: 15, landed: 5, pending: 10, drifted: 0, conflicting: 0`. Quote that
line.

**Render footprint:** beyond the copies of `harness.py` and `definitions/skills/guide.py`, each of
the five runs lists the `guide` skill's `references/using.md` alone. Its *Running the plan*
sentence on the a0lite dispatch model is the one that changes.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above. Then `just dev-check-design-deltas-applied`, which exits non-zero by design:

- its lines for this package's five pairs read `landed`;
- its summary holds `pairs: 15, landed: 10, pending: 5, drifted: 0, conflicting: 0`;
- the five pending pairs are BD5's, and BD5 lands them.

### BD4 — The docstring and test text P1 left inexact

**Implements:** [Code delta, Kinds](ACTIVE_DESIGN.md#kinds-1): its `AgentFields` docstring
sub-bullet, and two of its **TEST:** bullets. They are the one changing
`test_dispatch_fields_sit_in_frontmatter_or_registry` again and the one changing a comment in
`test_a_dispatched_child_runs_with_its_agent_section`.

**Scope:**

- `devpro/harness.py`: `AgentFields`' docstring.
- `tests/render/test_render.py`: `test_dispatch_fields_sit_in_frontmatter_or_registry`.
- `tests/install/test_a0lite_entry.py`: the one comment.

**Facts:**

- `grep -n '^class AgentFields' devpro/harness.py` → `45:`. Its docstring is on lines 46 and 47.
- `grep -n -E 'if slot == "a0lite" else (agent|skill)\.name' tests/render/test_render.py` → `519:`
  (`name = f"{NAME}-{agent.name}" if slot == "a0lite" else agent.name`) and `535:` (the skill
  assertion). Both sit inside the loop `for slot in ("claude", "mage", "a0lite"):` that opens on
  line 512.
- `grep -n "The dispatch rule's object" tests/install/test_a0lite_entry.py` → `174:`.

**Reference search:** no signature changes. The docstring and the comment have no readers.

**Tests:** the two **TEST:** bullets named above, as written. Neither changes an expectation.

**Expected failure:** none. No behavior changes.

**Done-line:** `just test`, then `just lint`.

### BD5 — The rendering leaves' counts and their restated outcome

**Implements:** the five pairs that `just dev-check-design-deltas-applied` reports pending after
BD3.

- Under [ARCHITECTURE delta, Harnesses and families](ACTIVE_DESIGN.md#harnesses-and-families), the
  pairs whose passages open "harnesses: the seven harness strings", "operator's own instructions
  file (Placeholders); the ten" and "whose skill listing shows a skill's `name`".
- Under [ARCHITECTURE delta, Placeholders](ACTIVE_DESIGN.md#placeholders), the pairs whose passages
  open "for the seven harness strings" and "operator's own instructions file), and for the ten".

**Scope:** `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` and
`PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`, and no other file.

**Facts:** each pair's passage, by its line in the target.

- `grep -n -w -E 'seven|ten' PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`
  → `harnesses-and-families.md:4:`, `harnesses-and-families.md:13:`, `placeholders.md:16:` and
  `placeholders.md:20:`.
- `grep -n 'so the name a session reads in an agent file' PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`
  → `103:`. The SPEC outcome it restates, and the new text cites:
  `grep -n 'so the name a session reads in the agent' PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md`
  → `68:`.
- No passage holds a link, so nothing is rebased.

**Application:** each pair's **Becomes** replaces its **As it stands**, verbatim; the leaf's line
wrapping is not part of the match. Then search:
`git grep -n -i -E '(seven|eight|nine|ten|eleven) harness' -- PROJECT_DOCS` and
`git grep -n 'reads in an agent file is the one' -- PROJECT_DOCS/ARCHITECTURE`. Read each hit.
Report, by file and line, every statement still giving the count of `HarnessText` or
`OptionalHarnessText` members, and every restatement of the Installed tree outcome. Do not edit any
of them.

**Expected failure:** before any edit, `just dev-check-design-deltas-applied` exits non-zero, its
summary line holding `pairs: 15, landed: 10, pending: 5, drifted: 0, conflicting: 0`. Quote that
line.

**Done-line:** `just dev-check-design-deltas-applied`, which reports
`pairs: 15, landed: 15, pending: 0, drifted: 0, conflicting: 0, problems: 0`; then
`just check-links`.
