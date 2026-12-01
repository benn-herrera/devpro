# Post-plan review — maintenance batch

The post-plan review of the shipped packages P1, P2, P3, P3a, P4, P5, S1 and S2, with the
persistent packages' tests read where the shipped code depends on them. Four reviewers worked
independently from the project documents and `ACTIVE_DESIGN.md`: `devpro:python-coder`,
`devpro:typescript-coder`, `devpro:architect` and `devpro:prompt-engineer`. This document
reconciles their findings into one account, grouped by root cause. A finding several reviewers
raised appears once, under the group its cause belongs to, with every source named.

Confirmed by the session against the code: G1.1 (`devpro/profiler/read.py:454-466` joins on the
Dispatch cell alone) and G2.1 (`.devpro-temp/PR1-fenced-link-probe.py` prints `matches: False`).

Clean: the definition package's move changed no rendered text (the prompt-engineer compared the
pre-move module's `DEFINITIONS` with the package's, every field equal); every design pair has
landed (`just dev-check-design-deltas-applied`: `pairs: 37, landed: 37`); no new upward edge joins
`dicing/`, `doccheck/`, `kanban/` and `profiler/`, and the `doccheck/ticketedit.py` ↔ `profiler/`
cycle is unchanged; the agent-prefix pattern reads alike in Python and the browser; `ROADMAP.md`'s
edits stand.

## G1 The board's dispatch join reads the Dispatch cell, not the dispatch's target

1. **Critical. A resumed dispatch keeps its dot on the row it left** (python C1).
   `dispatch_notes` (`devpro/profiler/read.py:454`, called at `devpro/kanban/server.py:206`) joins a
   running dispatch to every row whose Dispatch cell names its id, and never reads
   `Dispatch.plan_target`. A dispatch launched under one package and resumed under another draws
   dots on both cards; one resumed to `design` keeps its old card's dot, which SPEC
   `kanban/the-agents-column.md` forbids ("no card carries the dot of a dispatch whose target is a
   whole document"). The move test (`tests/dashboard/test_board_payload.py`,
   `test_a_resume_with_a_header_line_moves_the_dispatch_to_its_target`) asserts the agents list
   only. Fix: join a running dispatch to a row only where its `plan_target` is that row's package;
   extend the move test to assert the old card's `dispatch_colors` empty and the new card's set.
2. **Warning. The tie-rule test does not exercise a tie the rule settles** (python W2).
   `test_records_sharing_an_at_take_the_later_line_s_target` holds both records in one file, so a
   stable sort on `at` alone passes it; the file-name tie-break is tested by nothing. Fix: replace it
   with a two-file case parametrized both ways.
3. **Note. An `at` that does not parse sorts earliest yet names a target** (python N1,
   `read.py:355`). Fix: pass over such records, as `session_of` does, or state the rule.
4. **Note. The board's agent name is rendered in two layers** (architect N7): `dispatch_notes`
   applies `rendered_name` in `profiler/read.py`, whose docstring says nothing there renders, while
   `_card` applies it in `kanban/server.py`. Fix: render where the board builds the dot.
5. **Note. A resume's `to` is written into the Dispatch cell from a hand-built payload** (python
   N7, `capture.py:371-378,637-639`). If the host lets `to` name an agent by name, the cell gains a
   name that joins nothing. Fix: a captured `SendMessage` `PostToolUse` payload checked into
   `tests/profiler/` beside `claude-launch-fixture.json`, and the test read over it.

## G2 check-design's link-resolving match

1. **Critical. A passage quoting a link that sits in a fenced block of its target reads as not
   found** (python C2). `_matchable` (`devpro/doccheck/plancheck.py:203-210`) rebases a passage's
   links on its own; quoted from inside a fence, the passage holds no fence line, so its links
   resolve while the target's stay as written. A regression against the literal match before P3a,
   on both the plain and `--deltas-applied` paths. Fix: a passage matches where its resolved form is
   in the resolved target, or its as-written form is in the as-written target; the probe's case is
   the test that fails before the fix.
2. **Note. The target is re-resolved once per pair** (python N4). Fix: cache per target path beside
   `_target_text`'s cache.
3. **Medium. CONVENTIONS restates the SPEC matching rule and has lost its exceptions**
   (prompt-engineer M4, `CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`).
   Fix: cite SPEC check-design, *The delta claims*, and keep only the convention.
4. **Low. "A removal" is used before it is defined** (prompt-engineer L2,
   `SPEC/dicing-and-checks/check-design.md:81` against `:88`). Fix: reorder.

## G3 The header-line rule after resumes joined it

1. **High. Nothing bars a header line on a follow-up outside any package** (prompt-engineer H2).
   P5 extended the positive case to follow-up messages but not the negative one: "any other brief
   carries none" (`devpro/definitions/skills/development/skill.py`, SPEC `plan-status-form.md`) and
   the *Dispatch* bullet ("A brief opens with a header line only where …") cover briefs only. Under
   the latest-target read, such a header moves the dispatch on the board. Fix: "brief or follow-up
   message" in all three.
2. **Low. One referent named two ways in the P5 bullet** (prompt-engineer L1): "the whole
   {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}" then "the whole design or the whole
   plan"; "a package" then "a work package".
3. **Medium. The claude resume's note is stated three times, once before its base case**
   (prompt-engineer M3, `ARCHITECTURE/harness-profiler/the-dispatch-note-write.md` and
   `the-agents-column.md`). Fix: keep the statement that follows the base case; cite it elsewhere.
4. **Medium. The namespace-drop rule is restated inside the dispatch card's field list**
   (prompt-engineer M5, `ARCHITECTURE/harness-profiler/the-agents-column.md` against `serving.md`).
5. **Low. "Its brief's target" for a follow-up** (prompt-engineer L4,
   `the-dispatch-note-write.md`). Fix: "the target its message's header line names".

## G4 The definition package's rules and their statement

1. **High. "Never a call" contradicts the body constant that may name `clauses`**
   (prompt-engineer H1, `ARCHITECTURE/rendering/structural-rules.md:13-14` against `:38-39`). Fix:
   state the exception at the first statement.
2. **Medium. "Definition package" is defined in two leaves by different criteria, and restated in
   a third** (prompt-engineer M1: `rendering/index.md`, `structural-rules.md`,
   `CONVENTIONS/adding-definitions/where-it-goes.md`); "outgrow one module" names no threshold.
   Fix: one bold definition in structural-rules.md; the others cite it.
3. **Medium. The package layout sits inside the "Substitution depth is one" bullet**
   (prompt-engineer M2). Fix: its own bullet.
4. **Note. Discovery and the structure walk decide "definition package" by different tests**
   (python N5, architect N4): runtime `hasattr(module, "DEFINITIONS")` against an AST assignment in
   `__init__.py`; they part on a re-export. Fix: state the AST form's reason, or read the package
   list from `discover()`.
5. **Note. The term test's `CHECK_ROADMAP_COMMAND` exemption is unstated in the Subsystem Map**
   (architect N5).
6. **Note. A definition package's supporting files carry a banner naming the package directory,
   not their body's module** (python N3, `devpro/render.py:91-97`). Optional; SPEC
   `generated-files.md` is met loosely.
7. **Unsettled. The package lifetime scale leaf says `development/release.py` holds the scale**
   (prompt-engineer, to the architect); it holds the release's re-rating rule, not the values.

## G5 The `pages/` package's rule and names

1. **Warning. The no-cross-import rule is stated and checked by nothing, and worded falsely**
   (architect W2). `ARCHITECTURE/harness-profiler/the-code-belongs-to-devpro.md` and the
   `pages/__init__.py` docstring say an import of one module "loads no other page module", yet both
   page modules load `presentation.py`. Fix: a `sys.modules` probe test of the shape
   `test_importing_the_profiler_hook_wiring_never_reaches_the_renderer` already uses, and the
   wording "loads `presentation.py` and not the other".
2. **Note. Stale `pages.` references** (python N2, architect N1): `devpro/profiler/read.py:303`
   (`pages.models_in`), `:476` and `devpro/profiler/view.html:87` (`pages.AGENT_PREFIX_LINE`);
   `pages/presentation.py:141-142` says "the four spellings" and lists three (typescript, seen).
3. **Note. `UsageError` lives in the presentation module** (architect N2); the hook wiring and the
   CLI import a rendering module for an exception class. Predates the plan. Fix: `profiler/values.py`
   or `devpro/errors.py`.

## G6 The test suite's selection, gates and fixtures

1. **Warning. A change to `tests/opencode_plugin_stub.ts` selects neither surface that runs it**
   (architect W1). Fix: a `TEST_SURFACE_MAP` row selecting `bun`, `profiler` and `devpro`, and the
   stub named in Repo Layout.
2. **Warning. No gate runs `just lint-runner-typescript`, and no document names it** (architect
   W3). T5 widened its program to every `.ts` under `tests/`; it runs only when recalled, and
   ARCHITECTURE `recipes.md` reads as if the tests' TypeScript is never checked. Fix: run it in the
   full `just test` or in `lint`, and name it in Recipes and in CONVENTIONS *A runner's stand-in is
   type-checked*.
3. **Warning. The shared-install fixture rests on a false invariant** (python W1,
   `tests/install/conftest.py:185-212`). Its docstring says no installed file names its install
   directory; `AGENTS.md` names the basename in its heading, so the copies match only because both
   directories are called `project`; the only check of the invariant covers mage kbase. Fix: state
   the real invariant, make the name one constant both sides use, and assert over every fixture tree
   that no file holds its project's absolute path.
4. **Note. The time limit and `test-durations` are worded wider than the code** (architect N6):
   the limit counts from `test.sh`'s start, not `just test`'s dependency steps; `test-durations`
   refuses the `bun`, `docs` and `wheel` surfaces. **Low. The limit's file goes unnamed**
   (prompt-engineer L3: `repo-layout.md`, `scratch-for-tests-and-recipes.md`).
5. **Note. Two record-fixture tests copy the same fixture to check two children** (python N6,
   `tests/profiler/test_record_fixtures.py:60,73`). Fix: one test.

## G7 The bun tests and the record fixtures

1. **Warning. The `close-set/` fixtures are hand-written and have drifted from what `profiler.ts`
   writes** (typescript W1): their `resume` and `ended` records lack keys the capture always writes,
   against the design's "no side drifts from the others without a test failing". Fix: produce them
   from the capture scenario, or assert each record's key set against the capture's.
2. **Warning. Nothing regenerates the capture fixtures** (typescript W3; also T1's report):
   a format change means hand-editing 15 JSONL files. Fix: a recipe that runs the capture scenario
   and writes the fixture set.
3. **Warning. "Byte for byte" is not what the fixture test checks** (typescript W2,
   `opencode-capture.test.ts:13,584`, `tests/fixtures/__init__.py:9`): it compares parsed objects.
   Fix: compare file text, or reword.
4. **Warning. The startup-pass case reads before the unawaited pass is known to finish**
   (typescript W4, `opencode-capture.test.ts:382-389`). Fix: yield a macrotask before reading.
5. **Warning. The reconcile phase reuses the capture phase's session ids**, so its records take the
   capture root's stamps (typescript W5). Fix: ids of its own.
6. **Warning. Two cases pin the resolver's write order, which is the directory's** (typescript W6,
   `opencode-capture.test.ts:847,864`), beside the file's own "read as a set". Fix: compare as sets.
7. **Warning. The stand-in contexts are cast `as never`, so T5's check never sees them**
   (typescript W7), against CONVENTIONS *A runner's stand-in is type-checked*. Fix: type them
   against `Parameters<typeof profiler.default.setup>[0]`.
8. **Notes** (typescript N1, N2, N3, N5, N6): hook registrations accumulate across `setup` calls and
   three resolver timers outlive their roots; `readStore` reads a malformed store as empty;
   `SESSIONS` is a hand-kept list; two probe imports assert their types; `@types/bun` floats above
   the Bun the tests run under (1.4.5 against 1.4.4).

## G8 Smaller code findings

1. **Warning. ticketedit's "cannot read" reason is written twice** (python W3, architect N3,
   `devpro/doccheck/ticketedit.py:99,151`); `_Unwritable` stays outside `EditError`, so the capture
   prints its `repr`. Fix: `run` prints the error; the owner's call whether `_Unwritable` joins
   `EditError`.
2. **Note. A table whose every body row drops keeps a header and delimiter with no rows** (python
   N8, `devpro/render.py:205-210`); the design does not cover the case.

## Outside this plan

`PROJECT_DOCS/SPEC/entry-point.md` and `PROJECT_DOCS/ARCHITECTURE/entry-point.md` do not list
`the-agents-column.md`, though their section indexes do (architect, unverified by `check-tree`).
