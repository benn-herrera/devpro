# Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, the post-plan review PR1 landed. Each
package names the review findings it closes by group and number (G1.1 is group G1's first
finding).

**Every package below:**

- **Run order:** linear, BD1 through BD10, after PB1.
- **G7 is split across BD7 and BD8** so each closes in one commit. Both edit
  `tests/profiler/opencode-capture.test.ts`: BD7 moves the scenario out of it, and BD8 edits what
  remains, in that order.
- **Build:** all share one build, so none runs concurrently.
- **Commits:** each closes in one commit.
- **Gates and discipline:** the checkpoint gate and the verification discipline are the plan's
  (entry point).
- **Time limit:** the suite's limit is `full_run_limit_seconds=63` (`devtools/scripts/test.sh:30`).
  No package raises it. A package whose `just test` exceeds it reports the time and stops.
- **Doc corrections:** a correction to a SPEC or ARCHITECTURE leaf is made in the leaf directly, by
  the sentence the package names. The design's pairs have all landed, and these are corrections,
  not deltas.
- **After a leaf edit:** `just check-links` runs, and the search for the replaced wording applies
  ([A delta application ends by searching the doc set](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)).
- **Costs:**
  - `just test`'s cost is its limit, 63s.
  - A narrower test surface's figure predates T2 and T3's trimming, so it reads "cost unmeasured
    since T0; the executor reports it".
  - The non-test targets keep the plan's base figures (entry point).
  - A done-line that runs `just test` names no surface it already runs.

## PB1 Post-plan burndown: draft the items

Landed with this section: the ten items below.

## BD1 The board joins a dispatch to the row its target names

Lifetime: shipped. Rating: expert.

Closes G1.1, G1.2, G1.3 and G1.4.

Scope:

- `devpro/profiler/read.py`:
  - `dispatch_notes` (:454-466) and `DispatchNote` (:446-451);
  - `_plan_targets` (:337-358), for the unparsed `at`.
- `devpro/kanban/server.py:206` (the `dispatch_colors` build) and `:43` (its import).
- `devpro/kanban/board.py:114`, `dispatch_colors`' comment, "the running dispatches its Dispatch
  cell names". It becomes "the running dispatches joined to this package: its Dispatch cell names
  them and their target is the package".
- `tests/dashboard/test_board_payload.py`:
  - `test_a_running_dispatch_colors_its_packages_dots` (:144);
  - `test_a_claude_dispatch_s_card_and_dot_read_its_agent_bare` (:183);
  - `test_a_resume_with_a_header_line_moves_the_dispatch_to_its_target` (:275);
  - `test_records_sharing_an_at_take_the_later_line_s_target` (:303).
- `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`, one sentence.

Facts:

- **G1.1.** `dispatch_notes(notes, running)` keeps every running dispatch whose id the row's
  Dispatch cell carries (`read.py:460-466`, `named = {token for note in notes for token in dispatch_ids(note)}`)
  and never reads `Dispatch.plan_target`.
  - A dispatch resumed from package A to package B carries its id in both rows' cells, since a
    note is never removed (SPEC Plan Status Form), so both cards draw its dot.
  - It takes `package: str` as its first parameter and keeps a dispatch only where its id is in
    the cell and its `plan_target == package`.
  - `server.py:206` reads `dispatch_notes([pkg.dispatch], self._agents)`, which becomes
    `dispatch_notes(pkg.id, [pkg.dispatch], self._agents)`.
- **The SPEC sentence** at `the-agents-column.md:39-40` reads "A dispatch is **joined** where a row
  of the plan's status table carries its identifier in the row's `Dispatch` cell, written there
  once the capture holds the dispatch's record;". It becomes "A dispatch is **joined** to the row
  of the package its target names, where that row's `Dispatch` cell carries its identifier,
  written there once the capture holds the dispatch's record;". The leaf's own rule, "no card
  carries the dot of a dispatch whose target is a whole document" (:44-45), is what the code
  breaks today. This sentence makes the definition agree with it.
- **G1.2.** `_plan_targets` sorts on `(at, file name, line)` (`read.py:355-357`). A two-file case
  with an equal `at`, parametrized with the later target in either file, is what tests the
  file-name tie-break. The one-file test at :303 passes a stable sort on `at` alone.
- **G1.3.** `_epoch_ms(record["at"]) or 0` (:355) sorts an `at` that does not parse as earliest,
  and the record still names a target. Such a record is passed over, as `session_of` passes over
  an unparsed `at` (`read.py:545-546`, inside `session_of` at :534), and the docstring says so.
- **G1.4.** `DispatchNote(dispatch.hue, rendered_name(dispatch.name, "Agent"))` renders inside
  `profiler/read.py`, while `_card` renders in `kanban/server.py:276`. `dispatch_notes` returns
  the recorded name; `server.py` applies `rendered_name` where it builds `dispatch_colors`, as
  `_card` does. `DispatchNote.name`'s comment says it holds the recorded name.
- **Reference search:** `git grep -n "dispatch_notes\|DispatchNote\b" -- devpro tests` returns
  `devpro/kanban/board.py:55,114`, `devpro/kanban/server.py:43,206` and
  `devpro/profiler/read.py:447,454,463`. No test calls `dispatch_notes` directly.

Tests pinning it:

- `test_a_running_dispatch_colors_its_packages_dots` (:144) and
  `test_a_claude_dispatch_s_card_and_dot_read_its_agent_bare` (:183) record their dispatches with
  no `plan_target`. Under the target join they would join no row.
  - Each fixture's dispatch record gains `"plan_target": "P1"`.
  - :144's expectation at :180, `[[dot], [dot], [], []]`, becomes `[[dot], [], [], []]`. P2's cell
    reads `under ses_child`, which names the id but not under P2's target, so P2 now draws no dot.
- `:275` and `:303`, below.

Tests added, or tests changed to fail on their defect:

- A new case beside `:275`, parametrized over claude and opencode as `:275` is (`:275` itself has
  no package cards). The plan's P1 and P2 rows both carry `a1` in their Dispatch cells. `a1` is
  launched targeting `P1` and resumed to `P2`. It asserts P1's `dispatch_colors` is `[]` and P2's
  holds `a1`'s hue. The defect: the join reads the cell alone, so both cards draw the dot.
- A second case in the same form with a launch under `P1` resumed to `design`: no card carries the
  dot. The defect: as above, against SPEC's whole-document rule.
- `:303` replaced by a two-file case with an equal `at`, parametrized both ways, asserting the
  target from the file whose name sorts later. The defect: a tie settled by `at` and read order
  alone.
- A record whose `at` does not parse, carrying a later target, leaves the earlier target. The
  defect: an unparsed `at` names a target.

Done-line: `just test` (under its 63s limit; it runs the `kanban` and `profiler` surfaces);
`just lint` (2.3s); `just check-links` (under 1s).

## BD2 check-design matches a passage quoted from a fenced block

Lifetime: shipped. Rating: expert.

Closes G2.1, G2.2, G2.3 and G2.4.

Scope:

- `devpro/doccheck/plancheck.py`: `_matchable` (:203-210), `_pair_state` (:227-), the plain
  branch of `_design_report` (its target match at :303), and `_target_text`'s cache (:217-224).
- Two comments in `plancheck.py`:
  - :66-67, "Matching reads each run of whitespace on either side as one space and each relative
    link as the file it names (_matchable), every other character exact." It gains ", or, failing
    that, a passage as written within the target as written".
  - :70, "The states a pair's target text gives it, as SPEC §8.7 names them." The section number is
    stale, so it becomes "as SPEC check-design, *The delta claims*, names them".
- Two new data cases under `tests/dicing/data/`.
- `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`, *The delta claims*, two sentences.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`, one
  sentence.

Facts:

- **G2.1.** `_matchable` rebases a passage's links through `rebase_links`, which leaves lines
  inside a fence unchanged (`fence_flags`). A passage quoted from inside a fenced block of its
  target holds no fence line, so its links are resolved while the target's stay as written, and
  the match fails. That regresses the literal match P3a replaced, in both modes. PR1's probe
  showed it (`matches: False`). The fix: a passage matches where its resolved form is in the
  resolved target, or its as-written form (whitespace normalized) is in the as-written target.
- **G2.2.** `_matchable(target, pair.target)` runs once per pair (`plancheck.py:236` and `:303`). The
  resolved target is cached per target path, beside `_target_text`'s cache.
- **G2.4, SPEC.** In *The delta claims* (`check-design.md:72-92`):
  - "A removal passes while its from matches, and once its from is gone it passes where its
    becomes matches, as an empty becomes always does." (:81-82) uses the term before
    "A pair whose from passage contains its becomes passage is a removal: it is conflicting while
    its from is present, and landed only once its from is gone." (:87-89) defines it.
  - The first becomes "A removal, a pair whose from passage contains its becomes passage, passes
    while its from matches, and once its from is gone it passes where its becomes matches, as an
    empty becomes always does."
  - The second becomes "A removal is conflicting while its from is present, and landed only once
    its from is gone."
  - G2.1's rule is added after "link inside code is text, every other / character exact." (:78-79)
    as its own sentence: "A passage also matches where it occurs as written in the target as
    written, as a passage quoted from inside a fenced block of its target does."
- **G2.3, CONVENTIONS.** In "each `becomes` block of the entry occurs in its target leaf with each
  run of whitespace read as one space, each relative link read as the file it names, and every
  other character exact," (`a-delta-application-ends-verified.md:4-6`), the matching clause
  becomes "occurs in its target leaf as SPEC check-design, *The delta claims*, matches a passage,".
  The rest of the sentence stands.
- **Reference search:** `git grep -n "_matchable\|_target_text" -- devpro tests` returns
  `devpro/doccheck/plancheck.py` alone.

Tests pinning it: the `check-design-*` data cases through `tests/dicing/test_dicer.py`, including
P3a's `check-design-deltas-landed-rebased` and `check-design-landed-rebased-plain`.

Tests added:

- The data case `check-design-fenced-link`. Its target holds a fenced block quoting a markdown
  link; the pair's from quotes that block's lines without the fence; plain mode; expected exit 0.
  The defect: HEAD reports `from not found`. Run the case before the edit to show it.
- The data case `check-design-deltas-fenced-link`, under `--deltas-applied`. Its target holds the
  pair's becomes, a fenced block's lines with a link, applied inside a fence, and no longer its
  from. Expected: exit 0, the pair `landed`. The defect: HEAD reads it `drifted`.

Done-line: `just test devpro` (cost unmeasured since T0; the executor reports it); `just lint` (2.3s);
`just dev-check-design-deltas-applied` (`pairs: 37, landed: 37`, under 1s); `just check-links`
(under 1s).

## BD3 A header line on a follow-up is barred outside a package, and the resume's note is stated once

Lifetime: shipped. Rating: mechanical.

Closes G3.1, G3.2, G3.3, G3.4 and G3.5.

Scope:

- `devpro/definitions/skills/development/skill.py:255-260` (*Plan status*, the dispatch-note
  bullet) and `:355-356` (*Dispatch*).
- `PROJECT_DOCS/SPEC/plan-status-form.md:71-75`.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md:45-46`.

Facts, each edit given whole:

- **G3.1 and G3.2, `skill.py:255-260`.**
  - "A brief dispatched under a package, or attending the whole {ACTIVE_DESIGN_TERM} or the whole
    {ACTIVE_PLAN_TERM}, opens with a header line, and so does a follow-up message that resumes a
    dispatch to work under a work package, the whole design or the whole plan:" becomes "A brief
    dispatched under a package, or attending the whole {ACTIVE_DESIGN_TERM} or the whole
    {ACTIVE_PLAN_TERM}, opens with a header line, and so does a follow-up message that resumes a
    dispatch to work under a package, the whole {ACTIVE_DESIGN_TERM} or the whole
    {ACTIVE_PLAN_TERM}:".
  - "any other brief carries none." becomes "any other brief or follow-up message carries none."
- **G3.1, `skill.py:355-356`.** "A brief opens with a header line only where that definition
  gives it one." becomes "A brief or follow-up message opens with a header line only where that
  definition gives it one."
- **G3.1, SPEC, `plan-status-form.md:74-75`.** "Any other brief / carries no header line." becomes
  "Any other brief or follow-up message carries no header line."
- **G3.3, `the-dispatch-note-write.md:25-27`.** Delete "That holds for a claude resume as well:
  the resume's note is written at the `SendMessage` call's `PostToolUse`, which comes back once
  the message is delivered, as the resumed run begins." At :34-35, "the resume's note falls to the
  `SendMessage` call's `PostToolUse`." becomes "the resume's note falls to the `SendMessage` call's
  `PostToolUse`, which comes back once the message is delivered, as the resumed run begins."
- **G3.3, `the-agents-column.md:35-36`.** "Where that target is a package, the record writes the
  dispatch note for the child `resumes` names, as the `Agent` record does." becomes "The resumed
  child's dispatch note is written as
  [the dispatch note write](the-dispatch-note-write.md#the-dispatch-note-write) states."
- **G3.4, `the-agents-column.md:98-100`.** "name as `read.rendered_name` renders it — the plugin's
  namespace, `devpro-` or `devpro:`, dropped, as on every agent name the board and the profiler
  pages show, the dots' titles included, while the stores and the traces feed keep the name as
  recorded —" becomes "name as `read.rendered_name` renders it, on the card and the dots' titles
  alike ([serving](serving.md#serving) states the rule) —".
- **G3.4, `serving.md:45-46`,** so the cut loses nothing. "An agent name a page renders drops the
  plugin's namespace, `devpro-` or `devpro:`: the / reader knows the set's provenance already."
  becomes "An agent name a page or the board renders drops the plugin's namespace, `devpro-` or
  `devpro:`, while the stores and the traces feed keep the name as recorded: the reader knows the
  set's provenance already."
- **G3.5, `the-dispatch-note-write.md:19-20`.** "acknowledgment already carries its brief's
  target" becomes "acknowledgment already carries the target its message's header line names".
- The skill text renders into `SKILL.md`.
  `just render` then `just render-diff` shows the three skill edits and nothing else.

Tests pinning it: `tests/render/` (the term test and the prose check). The edits keep every term
spelled through its constant. No test is added.

Done-line: `just test render` (cost unmeasured since T0; the executor reports it); `just render`
then `just render-diff` (0.7s and 0.3s);
`just lint` (2.3s); `just check-links` (under 1s).

## BD4 The definition package is defined once

Lifetime: persistent. Rating: mechanical.

Closes G4.1, G4.2, G4.3, G4.4, G4.5 and G4.7.

Scope:

- `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md:11-39`.
- `PROJECT_DOCS/ARCHITECTURE/rendering/index.md:13-14`.
- `PROJECT_DOCS/CONVENTIONS/adding-definitions/where-it-goes.md:6-7`.
- `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:121-124`.
- `PROJECT_DOCS/ARCHITECTURE/the-package-lifetime-scale.md:14-16`.
- `devpro/definitions/__init__.py:30-31`, the package docstring. "A skill whose files outgrow one
  module is a definition package, a subpackage / named as its module would be, which discovery
  takes as that one module." becomes "A skill may instead be a definition package, a subpackage
  named as its module would be, which discovery takes as that one module."
- The doc-set search after the edits covers code too: `git grep -n "outgrow one module" -- PROJECT_DOCS devpro`
  returns nothing once the package lands.

Facts, each edit given whole:

- **G4.1, `structural-rules.md:13-14`.** "imported by name from a sibling module of its definition
  package (below), never a call;" becomes "imported by name from a sibling module of its definition
  package (below), never a call, save a definition package module's body constant (below);".
- **G4.3 and G4.2.** The text from "A skill whose files outgrow one module is a **definition
  package**" (:26) through "never interpolated or passed." (:39) leaves the *Substitution depth*
  bullet and becomes its own bullet, after it. That bullet opens "- **A definition package is one
  definition.** A **definition package** is a subpackage under `skills/` whose `__init__.py`
  assigns `DEFINITIONS`: one module per file the skill renders, in place of the one module that
  would otherwise hold them all. It is" and continues with the moved text from "named as its
  module would be:" (:27), so "A skill whose files outgrow one module is a **definition package**
  under `skills/`," is gone.
- **G4.4.** The new bullet ends: "Discovery imports the package and tests `DEFINITIONS` on it; the
  walk, which imports nothing, tests the assignment in `__init__.py`'s syntax tree.
  `tests/render/test_structural_rules.py`'s agreement test asserts `definition_sources()` equals
  the modules `discover()` names, so the two tests cannot part on the tree." The agreement test is
  the assertion `sorted(definition_sources()) == sorted(module for module, _ in discover())`
  (`grep -n "sorted(definition_sources())" tests/render/test_structural_rules.py` returns :299).
- **G4.2, `rendering/index.md:13-14`.** "a package whose `__init__.py` defines `DEFINITIONS` is one
  such module, a **definition package** / (Structural rules)," becomes "a definition package
  (Structural rules) is one such module,".
- **G4.2, `where-it-goes.md:6-7`.** "A skill whose files outgrow one module is a definition package
  instead / (ARCHITECTURE.md, Rendering, Structural rules)." becomes "A skill may instead be a
  definition package (ARCHITECTURE.md, Rendering, Structural rules)."
- **G4.5, `subsystem-map.md:123-124`.** After "module-level string constant other than the term's
  own," insert "and other than `CHECK_ROADMAP_COMMAND`, docdicer's verb name, which holds the
  roadmap term's value as part of a command,". The test exempts it at
  `tests/render/test_structural_rules.py:302`, `_COMMAND_NAMING_A_TERM = "CHECK_ROADMAP_COMMAND"`.
- **G4.7, `the-package-lifetime-scale.md:14-16`.**
  - Settled by the code. `grep -n "persistent\|transient" devpro/definitions/skills/development/skill.py devpro/definitions/skills/development/release.py devpro/definitions/skills/guide.py`
    shows the scale's three values defined in `skill.py:173-177` and `guide.py:337-339`, and
    `release.py:24` holding the re-rating rule only.
  - "The scale is held in the definition sources alone — `devpro/definitions/skills/development/skill.py`,
    / `devpro/definitions/skills/development/release.py` and `devpro/definitions/skills/guide.py`;"
    becomes "The scale is held in the definition sources alone — `devpro/definitions/skills/development/skill.py`
    and `devpro/definitions/skills/guide.py`;".
  - The next sentence's "A release's plans carry shipped packages only" gains
    "(`devpro/definitions/skills/development/release.py`)".

Tests pinning it: none; documents and one docstring.

Done-line: `just check-links` (under 1s); `just lint` (2.3s, for the docstring).

## BD5 The page modules' import rule is tested and its names are current

Lifetime: shipped. Rating: expert.

Closes G5.1, G5.2 and G5.3.

Scope:

- `devpro/profiler/pages/__init__.py` (docstring).
- `devpro/profiler/pages/presentation.py:20` (`UsageError`) and `:139-142` (comment).
- `devpro/errors.py`.
- `devpro/profiler/hooks.py:29`, `devpro/profiler/cli.py:62`, `devpro/profiler/pages/session.py:65`.
- `devpro/profiler/read.py:303,476`, and `devpro/profiler/view.html:87`.
- `tests/render/test_structural_rules.py`, the new probe test.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-code-belongs-to-devpro.md:12-13`.

Facts:

- **G5.1, the wording.** `the-code-belongs-to-devpro.md:12-13` and the `pages/__init__.py`
  docstring say "an import of one module loads no other page module". Both page modules import
  `presentation.py` (`grep -n "from .presentation import" devpro/profiler/pages/index.py devpro/profiler/pages/session.py`).
  The leaf's sentence ends "and the package's `__init__.py` imports none of them, so an / import of
  one module loads no other page module." The "so …" clause is deleted, and the sentence ends at
  "imports none of them." Its first half, "`session.py` and `index.py` import `presentation.py`
  and not each other", already states the rule. The docstring's "This package imports none of
  them, so an import of one module loads no other page module." ends at "imports none of them."
  in the same way.
- **G5.1, the probe.** A test of the shape of
  `test_importing_the_profiler_hook_wiring_never_reaches_the_renderer`
  (`tests/render/test_structural_rules.py`): a subprocess imports `devpro.profiler.pages.index` and
  asserts `devpro.profiler.pages.session` is not in `sys.modules`, then the reverse. The defect:
  an import from one page module to the other, against the leaf's rule.
- **G5.2.** The stale references:
  - `read.py:303` names `pages.models_in`, defined at `pages/presentation.py:165`.
  - `read.py:476` and `view.html:87` name `pages.AGENT_PREFIX_LINE`, which is
    `pages.presentation.AGENT_PREFIX_LINE`.
  - `presentation.py:141-142` says "the four spellings" and lists three, so it becomes "the three
    spellings".
- **G5.3.** `UsageError` moves to `devpro/errors.py`, which `hooks.py:26` and `cli.py:58` already
  import (`git grep -n "devpro.errors" -- devpro/profiler`). Its docstring "The one error the
  package raises." becomes "The errors the package raises." The capture path then imports no
  rendering module for an exception class.
- **Reference search:** `git grep -n "UsageError" -- devpro tests` returns `devpro/profiler/cli.py:62,89`,
  `devpro/profiler/hooks.py:29,149,152,154`, `devpro/profiler/pages/presentation.py:20` and
  `devpro/profiler/pages/session.py:65,721,732,744,748,756`. No test imports it. No document
  names it (`git grep -n UsageError -- PROJECT_DOCS` returns nothing).
- **The move's import direction.** `test_importing_the_profiler_hook_wiring_never_reaches_the_renderer`
  (`tests/render/test_structural_rules.py:282`) bans `devpro.render`, `devpro.context`,
  `devpro.definitions`, `devpro.loading` and `devpro.family`. Its banned tuple gains
  `devpro.profiler.pages.presentation`.

Tests pinning it: none; `test_importing_the_profiler_hook_wiring_never_reaches_the_renderer` is the
pin. No test under `tests/` imports `UsageError` or asserts its messages
(`git grep -n UsageError -- tests` returns nothing).

Tests added:

- The page-module probe above, with the defect named there.
- The hook-wiring test's added banned module. The defect: the hook wiring importing a rendering
  module for an exception class, as `hooks.py:29` does at HEAD. Run it before the move to show it
  fails.

Done-line: `just test` (under its 63s limit; it runs the `profiler` and `render` surfaces);
`just lint` (2.3s); `just check-links` (under 1s).

## BD6 The test surfaces select what they run, and the runners' types are gated

Lifetime: persistent. Rating: expert.

Closes G6.1, G6.2, G6.3, G6.4 and G6.5.

Scope:

- The justfile:
  - `TEST_SURFACE_MAP` (:329-357);
  - the `lint` recipe (:230);
  - `lint`'s doc string at :229, `[doc("[dev] check the shell, the python, the types and the shipped
    TypeScript are clean, writing nothing")]`. It becomes "check the shell, the python, the types,
    the shipped TypeScript and the test runners' TypeScript are clean, writing nothing".
- `tests/install/conftest.py:184-212` (`_installed_projects`, `_prior_install`).
- `tests/install/test_shared_install.py`, new, for G6.3's invariant test.
- `tests/profiler/test_record_fixtures.py:60-85`.
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`: :46 (the `profiler/*.test.ts` listing line, for
  G6.1) and :59-65 (for G6.4).
- `PROJECT_DOCS/ARCHITECTURE/recipes.md:72-73`.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-runner-s-stand-in-is-type-checked.md`.

Facts:

- **G6.1, the stub's selection.** `tests/opencode_plugin_stub.ts` is imported by the `bun` tests
  (`tests/profiler/opencode-capture.test.ts:15`, `tests/profiler/profiler-internals.test.ts:4`) and
  by pytest-driven runners. It matches only the `tests/ devpro` row.
  - A row `tests/opencode_plugin_stub.ts bun profiler devpro` goes above the `tests/` row.
  - Repo Layout's `profiler/*.test.ts` listing line gains "beside `tests/opencode_plugin_stub.ts`,
    the host stub they and the pytest-driven runners import".
- **G6.2, the runners' types.** No recipe depends on `lint-runner-typescript` (`grep -n "lint-runner-typescript" justfile`
  returns its own definition alone).
  - `lint` gains it as a dependency, `lint: _venv _lint-shell _lint-typescript lint-runner-typescript`.
    `lint` carries no time limit, and the run costs 0.2s.
  - `recipes.md:72-73`'s "the test runners' TypeScript is dev-time only and / outside it." becomes
    "the test runners' TypeScript is dev-time only and outside it, and `lint` checks it in a pass
    of its own, `just lint-runner-typescript`, every `.ts` under `tests/` against
    `tests/tsconfig.json`'s program."
  - The CONVENTIONS leaf's "type-checks the stand-in against the host's pinned declarations in that
    change" gains "(`just lint-runner-typescript`, which `just lint` runs)".
- **G6.3, the shared-install fixture.** `_prior_install`'s docstring says "No installed file names
  the directory it was installed into". `AGENTS.md`'s heading holds the install directory's
  basename, so the copy matches only because both directories are named `project`
  (`_installed_projects` at :196 and `_prior_install` at :207 each spell `"project"`).
  - One module constant, `_PROJECT_DIR = "project"`, serves both.
  - The docstring states the real invariant: no installed file holds its install directory's
    absolute path, and the copy keeps the basename.
  - A test in `tests/install/test_shared_install.py` asserts it over every tree
    `_installed_projects` builds. The defect: an installed file
    holding the absolute install path, which a copied tree would carry wrongly. Run it once to show
    it passes, and once with a planted absolute path to show it fails.
- **G6.4, the wording.** The limit counts from `test.sh`'s start (`SECONDS`,
  `devtools/scripts/test.sh:138`), not `just test`'s dependency steps. `test-durations` refuses the
  `bun`, `docs` and `wheel` surfaces.
  - In `repo-layout.md:59-60`, "`just test-durations [surface]` reports a / surface's default run"
    becomes "`just test-durations [surface]` reports a pytest surface's default run".
  - In `repo-layout.md:62-63`, "has an absolute limit on its whole wall time, every step it runs
    / (the link check and the wheel check included), in seconds, written in the test runner"
    becomes "has an absolute limit, in seconds, on its wall time from the test runner's start, every
    step that follows included (pytest, the bun tests, the link check and the wheel check), written
    in `devtools/scripts/test.sh` as `full_run_limit_seconds`".
  - PR1's L3 also names the CONVENTIONS scratch leaf. That leaf names no limit
    (`grep -n "limit" PROJECT_DOCS/CONVENTIONS/planning-and-execution/scratch-for-tests-and-recipes.md`
    returns nothing), and the limit is not its subject, so it takes no edit. L3 closes with the
    Repo Layout edit above, which names the file.
- **G6.5.** The two close-set tests (`test_record_fixtures.py:60` and `:73`) each copy the
  `close-set` fixture to check one child. They become one test asserting both, `a-child` running
  and the two-close child ended, each assertion keeping its docstring's defect.

Tests pinning it: `devtools/tests/test_changed_map.py` (the map's row order), the install tests
over `_prior_install`, and the two close-set tests.

Tests added: G6.3's invariant test, with its defect named above.

Done-line: `just test` (under its 63s limit; it runs the `devpro` and `dupe_sweep` surfaces);
`just lint` (2.3s at base plus `lint-runner-typescript`'s 0.2s); `just check-links` (under 1s).

## BD7 The capture's record fixtures are generated by one scenario

Lifetime: persistent. Rating: expert.

Closes G7.1, G7.2 and G7.3.

Scope:

- `tests/profiler/opencode-capture.test.ts`: the capture scenario moves out to
  `tests/profiler/capture-scenario.ts`. The symbols that move, by name:
  - the store helpers `writeText`, `jsonl`, `readStore` and `storesIn`, and `STORE`;
  - the stepped clock `CLOCK_START`, `clockSteps` and `stepClock`;
  - the host stand-in `listed`, `heldList`, `hooks`, `add`, `context` and `fire`;
  - the input builders `session`, `call`, `dispatch`, `finished` and `completed`;
  - the session ids `reconciler`, `nesting`, `nestingChild` and `nestingGrandchild`;
  - `captureRun`;
  - a new `closeSetRun`, which builds the close-set stores (below).

  The test imports them. `resolverRun`, `reconcileRun` and the cases stay in the test.
- `tests/profiler/capture-scenario.ts`, new, exporting those symbols.
- `tests/profiler/regenerate-capture-fixtures.ts`, new, which runs the scenario and writes
  `tests/fixtures/profiler-records/`.
- The justfile: a `regenerate-profiler-fixtures` recipe running it under bun
  ([Long recipe bodies are scripts](../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/long-recipe-bodies-are-scripts.md#long-recipe-bodies-are-scripts)
  holds for a long body).
- `tests/fixtures/profiler-records/` (`capture/`, 15 files; `close-set/`, 4 files), regenerated.
- `tests/fixtures/__init__.py:7-11`.

Facts:

- **G7.1.** The `close-set/` files are hand-written. Their `resume` and `ended` records lack keys
  the capture writes on every record, against Repo Layout's "no side drifts from the others without
  a test failing" (ARCHITECTURE, Repo Layout, the `profiler/*.test.ts` line).
  - `closeSetRun` produces them. The launch acknowledgments, the `resume` and the `ended` records
    are fired through the capture, as `captureRun` fires its inputs.
  - The `discovered` records are written by the resolver, not the capture, so `closeSetRun` runs
    `profiler.resolveDiscovered` over the root with a held list omitting the children, at the point
    each sequence needs it.
  - The regenerated stores keep the sequences `tests/profiler/test_record_fixtures.py` pins:
    `a-child` a discovery and then a later resume (its docstring at :66-67), and `b-child` a
    discovery and then a newer `ended`, with no resume (:79-80).
- **G7.2.** Nothing regenerates the fixtures:
  `command ls tests/fixtures/profiler-records/capture | wc -l` returns 15. The recipe writes both
  sets from the scenario, and the test compares against them.
- **G7.3.** "Byte for byte" (`opencode-capture.test.ts:13`, `tests/fixtures/__init__.py:9-10`) is
  what the test claims, but it compares parsed objects (`expect(written).toEqual(fixtureStores)`,
  :584). The comparison becomes file text against file text, the claim then true.
- **`tests/fixtures/__init__.py:7-11`** becomes: "`profiler-records/` is the opencode record
  format's one fixture set, written by `just regenerate-profiler-fixtures` from the scenario in
  `tests/profiler/capture-scenario.ts`. `capture/` holds the stores the shipped `profiler.ts`
  writes over that scenario's host-shape inputs, which `tests/profiler/opencode-capture.test.ts`
  holds the capture to as file text, so a field the capture gains, renames or drops fails there
  until the files are regenerated. `close-set/` holds the closes and resumes both close-set readers
  decide on: the capture's resumes and ends, and the resolver's discoveries. The Python reader's
  tests, `tests/profiler/test_record_fixtures.py`, read both."
- **The one source.** The test and the regenerate script import one scenario module, so the
  fixture is what the test runs, and no switch exists only for testing. The regenerate script is a
  writer the session runs, not a test mode.

Tests pinning it: `tests/profiler/opencode-capture.test.ts` ("writes the record fixture set",
"reads the close-set fixtures as the Python reader reads them") and
`tests/profiler/test_record_fixtures.py`.

Test added: none new. The capture test's comparison becomes textual. The defect it then fails on:
a capture change that keeps the parsed objects but changes the written text, such as key order or
spacing, which the Python reader reads too.

Done-line: `just regenerate-profiler-fixtures` (new; the package states its cost), then
`git status` showing the fixture changes the regeneration makes, listed in the report;
`just test` (under its 63s limit; it runs the `bun` and `profiler` surfaces); `just lint` (2.3s).

## BD8 The bun tests read settled state and type their stand-ins

Lifetime: persistent. Rating: expert.

Closes G7.4, G7.5, G7.6, G7.7 and G7.8.

Scope:

- `tests/profiler/opencode-capture.test.ts`.
- `tests/profiler/capture-scenario.ts` (BD7's), for the stand-in (`context`, `hooks`, `add`,
  `heldList`) and `readStore`.
- `tests/profiler/profiler-internals.test.ts`.
- `package.json` and `bun.lock` (through `just js-lock`).

Facts. BD7 runs first and moves code, so these cite symbols, not line numbers, except where noted
"at HEAD":

- **G7.4.** The startup pass is unawaited inside `setup`. `resolverRun` reads the sink right after
  its `await profiler.default.setup(...)`, the `bootstrap` reading. It yields a macrotask
  (`await new Promise((resolve) => setTimeout(resolve, 0))`) before that reading.
- **G7.5.** `reconcileRun` reuses `reconciler` (`"ses_reconciler"`), the capture phase's session
  id, so its records take the capture root's stamps. It takes ids of its own.
- **G7.6.** The case "discovers the child the host does not hold" pins
  `expect(writtenChildren).toEqual(["c7", "c2"])`, and "runs its first pass at setup" pins
  `expect(resolverCases.named.written).toEqual(["c7", "c2", "u-stale"])`. Both fix the resolver's
  write order, which is a directory's, beside that case's own comment that "the ids are read as a
  set". Both compare through the file's `sortedIds`.
- **G7.7.** `grep -n "as never" tests/profiler/*.ts` returns eight casts at HEAD. Each is typed:
  1. `:143` `profiler.default.setup(context(run, heldList) as never)` (in `captureRun`):
     `Parameters<typeof profiler.default.setup>[0]`.
  2. `:382` `profiler.default.setup(context(resolverRoot, …) as never)` (in `resolverRun`): the
     same.
  3. `:407` `profiler.resolveDiscovered(resolver as never, resolverRoot)`:
     `Parameters<typeof profiler.resolveDiscovered>[0]`.
  4. `:455` `profiler.resolveDiscovered(counting as never, rereadRoot)`: the same.
  5. `:506` `profiler.reconcileIdle(reconcileContext as never, …)`:
     `Parameters<typeof profiler.reconcileIdle>[0]`.
  6. `:509` the idle argument of that call, `{ … } as never`:
     `Parameters<typeof profiler.reconcileIdle>[2]`.
  7. `:516` `profiler.reconcileIdle(reconcileContext as never, reconcileRoot, { sessionID: reconciler } as never)`:
     the context as in 5 and the idle as in 6.
  8. `:568` the close-set's `{ tool: { hook: … }, session: { hook: …, list: heldList } } as never`
     (in `beforeAll`): `Parameters<typeof profiler.resolveDiscovered>[0]`.

  `profiler.ts` exports neither `Context` (:58) nor `Idle` (:67), so the types are taken from the
  exported functions through the `profiler` variable's type. A field those types leave open carries
  the comment
  [A runner's stand-in is type-checked](../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-runner-s-stand-in-is-type-checked.md#a-runners-stand-in-is-type-checked)
  asks for.
- **G7.8:**
  - **Hooks.** The stand-in's `hooks` map accumulates registrations across `setup` calls. Each run
    clears it before its `setup`.
  - **Timers.** The plugin discards the `setInterval` handle (`profiler.ts:1156-1158` at HEAD:
    `setInterval(() => { … }, RESOLVE_MS).unref()`), so no handle is exposed. The scenario module
    replaces `globalThis.setInterval` for the file's run with a wrapper that calls the original
    and records each returned id. `afterAll` clears every recorded id and restores the original.
  - **`readStore`** returns `[]` on any error. It returns `[]` only where the file does not exist
    (`ENOENT`), and rethrows otherwise, so a malformed line fails the case.
  - **`SESSIONS`** (in the test at HEAD :527) is a hand-kept list of the capture's stores. It
    becomes the capture fixture directory's listing, sorted.
  - **The type probes.**
    - `opencode-capture.test.ts:99` is already `typeof import("../../devpro/harnesses/resources/opencode/profiler.ts")`,
      the shipped path, and stays.
    - `profiler-internals.test.ts` imports a patched copy that exports the module-private
      `serialize` and `sessionStamp`. Neither is exported by the shipped module, so neither can be
      typed against it; the hand-declared signatures (`let serialize: …`, `let sessionStamp: …`)
      stay. The guard is runtime: after the import, `beforeAll` asserts
      `typeof serialize === "function"` and `typeof sessionStamp === "function"`, so a renamed or
      removed function fails there instead of at a later call.
  - `@types/bun` is `^1.4.5` (`package.json:7`), above the bun the tests run under
    (`bun --version` returns `1.4.4`). It is pinned to `1.4.4`, which the registry holds
    (`npm view @types/bun@1.4.4 version` returns `1.4.4`).

Tests pinning it: the cases in `opencode-capture.test.ts` named above, unchanged in what they
assert, apart from G7.6's order-free comparisons. No test is added.

Done-line: `just test` (under its 63s limit; it runs the `bun` surface); `just lint` (2.3s at base,
with `lint-runner-typescript` after BD6).

## BD9 ticketedit's "cannot read" reason has one spelling

Lifetime: shipped. Rating: mechanical.

Closes G8.1, without `_Unwritable`, whose joining `EditError` is the owner's call.

Scope: `devpro/doccheck/ticketedit.py`: `run` (:140-156).

Facts:

- `_Unreadable.__init__` builds `f"cannot read: {path}"` as its message (`ticketedit.py:99`), and
  `run` spells it again (`print(f"cannot read: {unreadable.path}", file=sys.stderr)`, :151).
- `run`'s two `EditError` handlers keep their exit statuses, and each prints the error's own
  message. At :147-152:
  - `print(refusal.message, file=sys.stderr)` becomes `print(refusal, file=sys.stderr)`;
  - `print(f"cannot read: {unreadable.path}", file=sys.stderr)` becomes
    `print(unreadable, file=sys.stderr)`.

  `str()` of either is the message `EditError` carries (`super().__init__(...)` at :91 and :99).
- The `_Unwritable` handler stays as it is, so `cannot write:` is unchanged.
- **Reference search:** `git grep -n "_Unreadable\|cannot read: " -- devpro/doccheck/ticketedit.py tests/dicing/test_ticketedit.py`
  lists the sites. The stderr text is unchanged, so no test moves.

Tests pinning it: `tests/dicing/test_ticketedit.py` (the unreadable-file case's stderr and exit
2). No test is added; the refactor changes no behavior.

Done-line: `just test devpro` (cost unmeasured since T0; the executor reports it); `just lint`
(2.3s).

## BD10 The volume entry points list the agents column

Lifetime: persistent. Rating: mechanical.

Closes the review's *Outside this plan* finding.

Scope:

- `PROJECT_DOCS/SPEC/entry-point.md` and `PROJECT_DOCS/ARCHITECTURE/entry-point.md`, one contents
  line each.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-renamed-leaf-takes-its-contents-entries.md`,
  carried by the plan, one sentence.

Facts:

- `grep -n "the-agents-column" PROJECT_DOCS/SPEC/entry-point.md PROJECT_DOCS/ARCHITECTURE/entry-point.md`
  returns nothing.
- The section indexes list it: `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md:58` after
  "Columns and cards", and `PROJECT_DOCS/ARCHITECTURE/harness-profiler/index.md:16` after
  "Serving".
- Each entry point takes the line in the same place:
  - SPEC: `    - [The agents column](dicing-and-checks/kanban/the-agents-column.md)` after the
    "Columns and cards" line;
  - ARCHITECTURE: `  - [The agents column](harness-profiler/the-agents-column.md)` after the
    "Serving" line.

  This follows
  [A renamed leaf takes its contents entries](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-renamed-leaf-takes-its-contents-entries.md#a-renamed-leaf-takes-its-contents-entries).
- **No check catches the omission, so the CONVENTIONS leaf's claim is corrected.**
  - `just check-links` runs `check-links` and then `check-tree` (`justfile:178-180`), and it
    passed with both entry points missing the leaf.
  - `check-tree`'s reachability rule ("not reachable by following links from the root's
    `entry-point.md`", SPEC `dicing-and-checks/check-tree.md:16`) is met through the section
    index, which the entry point links.
  - So the leaf's "`just dev-check-links` catches a listing still naming the old path, a dead
    link, and a leaf dropped from the entry-point, but not one left off its category's index, which
    the tree check does not read;" becomes "`just dev-check-links` catches a listing still naming
    the old path, a dead link, and a leaf no listing reaches, but not a leaf one listing still
    reaches while the other omits it, whether the entry-point or its category's index;". The rest
    of the sentence stands.

Tests pinning it: none.

Done-line: `just check-links` (under 1s); after the edit,
`grep -n "the-agents-column" PROJECT_DOCS/SPEC/entry-point.md PROJECT_DOCS/ARCHITECTURE/entry-point.md`
returns one line per file.
