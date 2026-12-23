# ACTIVE_PLAN — the a0lite dispatch tool

Release: 0.22.0

The source is the accepted design, `ACTIVE_DESIGN/`, read from its
[entry point](ACTIVE_DESIGN/entry-point.md). Each package cites the entry leaves it implements. A
package restates an entry's clause only under **Constraints**, where it rules out a likely wrong
turn. Where a package's text and its entry disagree, the entry governs, and the report names the
line.

The version is already bumped for this cycle, so no package bumps it:
`grep -n '__version__ = ' devpro/__init__.py` → `76:__version__ = "0.22.0"`, above the latest tag
(`git tag --sort=-v:refname | head -1` → `v0.21.0`)
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

Every package is shipped. The plan is in release 0.22.0, and the `development` skill's
`references/release.md`, *Scope*, sets every package of a release's plans to shipped.

The plan also carries three CONVENTIONS changes, which are not design deltas (C1).

## Packages

| ID | Title | Lifetime | Rating | Agent | Runs after |
| --- | --- | --- | --- | --- | --- |
| P1 | The header-line helpers move to `values.py`, and the address module gains its one post | shipped | mechanical | `devpro:python-coder` | — |
| P2 | The a0lite capture verb, and the readers that read its store | shipped | expert | `devpro:python-coder` | P1 |
| L1 | The lint's a0lite pass checks the entry in a plugin's layout, and `just test` leaves `slow` tests to `just test-slow` | shipped | expert | `devpro:shell-dsl-coder` | P2 |
| P3 | The plugin entry's `dispatch` tool | shipped | expert | `devpro:python-coder` | L1 |
| P4 | The a0lite launch rule names the tool | shipped | mechanical | `devpro:python-coder` | P3 |
| P5 | The guide and the profiler skill say what a0lite records | shipped | mechanical | `devpro:prompt-engineer` | P4 |
| D1 | The contract documents | shipped | mechanical | `devpro:prompt-engineer` | P5 |
| C1 | The CONVENTIONS changes | shipped | mechanical | `devpro:prompt-engineer` | D1 |
| R1 | Post-plan review | shipped | expert | the post-plan reviewers | C1 |
| B1 | Post-plan burndown — drafting | shipped | expert | `devpro:architect` | R1 |

## Sequencing

- Every package runs alone, in the order of the table. P1 to P5 and L1 share the build and the test
  suite.
- P1 and P2 run before P3. The entry imports `values.header_line_target` and
  `address.post_agent_state`, which P1 adds, and runs the `profiler dispatch` verb, which P2 adds.
- L1 runs before P3. P3 marks test 4 `slow`, and the marker's registration, `just test`'s
  exclusion of it and `just test-slow` are L1's. P3 adds the entry's relative import of `..tools.devpro.profiler`. Today's
  a0lite pass type-checks the entry as a top-level module, and mypy refuses that import as a
  blocker no `# type: ignore` silences ([Code delta, Recipes](ACTIVE_DESIGN/code-delta/recipes.md)).
  With L1 landed, P3's `just lint` run checks the whole entry, the new code included, and P3 fixes
  what it reports in its own Python. L1 itself cannot show the relative import resolving, because
  the entry holds none until P3. P3's `just lint` run is that check. A blocker there means the
  layout is wrong, and P3 reports it as a finding instead of working around it.
- P4 runs after P3. The old mechanism is the launch rule that teaches the terminal command. P3's
  done-line run shows the tool doing the job while that rule still stands, so P4 names that run as
  its precondition before it replaces the rule. Test 1's rendered-rule oracle depends on that rule,
  so P3 writes test 1 without it and P4 adds it. The old rule keeps its test,
  `test_a_dispatched_child_runs_with_its_agent_section`, until P4 retires the rule and deletes the
  test.
- P5 runs after P3. Its sentences say an a0lite session's dispatches are recorded, and they are
  false until the entry records them.
- D1 runs after P5. Its pairs state what P1 to P5 make true of the code, so applying them earlier
  would leave them false at the commits between. Until D1 runs, `just dev-check-design-deltas-applied`
  exits 1, with every pair `pending`. That is the expected state for every package before D1.
- C1 runs after P3, which adds the a0lite surfaces it lists and the first test marked `slow`, and
  after L1, which adds `just test-slow`. It runs after D1 so that every documentation edit lands in
  sequence.
- **Links.** The plan names `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md`, which
  D1 creates, and the CONVENTIONS leaf C1 renames, under its old and new paths, in code spans and
  never as a link, so `just check-links`, which reads the root `*.md` files, passes at every commit.
- **`just test-slow`.** No gate runs it: not the checkpoint gate, and no done-line but P3's. It runs
  over test 4 once, in P3's done-line beside `just test`, the owner's request for this plan
  (`PROJECT_DOCS/CONVENTIONS/planning-and-execution/browser-tests-run-on-request.md` until C1
  renames it). L1 also runs it once over its probe, which checks the recipe, not a slow test.
- After accepting each of P3, P4 and P5, the session runs `just retake-reference`. Each one changes
  rendered output
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
- The commit that lands the plan deletes the `ACTIVE_DESIGN/` tree, `ACTIVE_PLAN.md`,
  `ACTIVE_PLAN_STATUS.md` and `ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs over that commit:
  `just test`, then `just lint`, then `just sweep-python`. The session reads the sweep's list and
  says which pairs are one idea
  ([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)).
- After the plan lands, the user runs `just agents` to reinstall this repository's own plugin. This
  is a step for the user, not a package, and no package depends on it.

## Every package

- **Status table.** No dispatched agent edits `ACTIVE_PLAN_STATUS.md`. The session writes every row.
- **Facts.** Before editing, re-run each fact and reference search the package states. If the
  output does not contain the quoted answer, stop, report that fact, and edit nothing. If an earlier
  package of this plan moved a line number but left the quoted text unchanged, that is drift: report
  it and go on.
- **a0lite's source.** Facts about a0lite read the pinned package's own folder,
  `A0=$(.venv/bin/python -c 'import a0lite; print(*a0lite.__path__)')`. On this host that folder is
  `.venv/lib/python3.15/site-packages/a0lite`, version 0.19.0
  (`grep -n '^Version' .venv/lib/python3.15/site-packages/a0lite-*.dist-info/METADATA` → `3:Version: 0.19.0`).
- **Tests.** Change the tests and fixtures the package names, as its test entry directs. A test that
  fails on behavior the package does not state it changes is reported as a finding. Never edit it to
  pass.
- **Verification.** Check most edits by reading the file. Run a test only where an edit's
  correctness is genuinely in doubt, and then run the smallest test that could fail:
  `just test -k '<expression>'`, which forwards to pytest. That run also runs bun, `check-links` and
  `check-wheel`, a build included, so it costs most of a full run. From L1 on, `just test`
  deselects a test marked `slow`, whatever `-k` names. Run the done-line once, at the package's
  end, apart from observing the expected failures the package names. On this host
  `just test` measured about 17 s (16 s of it pytest) from P3 on; BD1's new test is expected to add
  about 4 s, one parent run like test 2's. `just test-slow` runs test 4 alone in about 40 s. `just lint` takes about 3 s.
- **Formatting.** A package that edits Python runs `just format-python` after its last edit and
  before its done-line.
- **Expected failures.** Each new-behavior check the package names states the failure it gives once
  enough of the change stands that it cannot fail on a missing file or function. Observe that
  failure before the edit that completes the change, and quote it in the report.
- **Render footprint.** A package with a **Render footprint** renders its "before" slots before its
  first edit:
  - `just render <ID>-before-claude`
  - `just render <ID>-before-gemma --family=gemma-4 --config-file=devtools/reference-maps/claude.toml`
  - `just render <ID>-before-opencode --harness=opencode`
  - `just render <ID>-before-mage --harness=mage`
  - `just render <ID>-before-a0lite --harness=a0lite`

  After the edits, render the same five slots as `<ID>-after-…`. Then run
  `just render-diff <ID>-before-<h> <ID>-after-<h>` for each `<h>` of `claude`, `gemma`, `opencode`,
  `mage` and `a0lite`. Each `just render` run's output goes to
  `.devpro-temp/<ID>-render-<side>-<h>.log`. The report quotes each `render-diff` output whole.

  Every slot carries a copy of the whole `devpro/` tree: `skills/devpro/tools/devpro/` under claude
  and gemma, `plugins/devpro/tools/devpro/` under opencode, `tools/devpro/` under mage, and
  `plugins/devpro/devpro/tools/devpro/` under a0lite. A file the package edits under `devpro/`
  therefore shows as a changed pair in every run. Each footprint below names only the pairs beyond
  those copies.
- **Commit.** The executor does not commit. After accepting a package, the session lands it in one
  commit carrying the package's paths and its status-table row (`git commit -- <paths>`). A path
  the package creates is added first (`git add -- <path>`).
- **Report.** The report lists:
  - the done-line runs and what each returned;
  - every expected failure observed;
  - every path the package edited, created or deleted;
  - by path, what its runs produced: the rendered slots and each run's log
    ([A verification entry names what the run produced](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-verification-entry-names-what-the-run-produced.md)).

## P1 — The header-line helpers move to `values.py`, and the address module gains its one post

**Implements:**

- From [Code delta, a0lite entry](ACTIVE_DESIGN/code-delta/a0lite-entry.md), its paragraph opening
  "`DISPATCH_HEADER`, `HEADER_WORD` and `header_line_target` move", and only that paragraph.
- [Code delta, The agents column](ACTIVE_DESIGN/code-delta/the-agents-column.md), all of it.

**Scope:**

- `devpro/profiler/capture.py`: `DISPATCH_HEADER`, `HEADER_WORD` and `header_line_target`, with the
  comments above the two constants, move out of this file, which imports them from `values`.
  `DESCRIPTION_TARGET` stays.
- `devpro/profiler/values.py`: receives the three moved names unchanged.
- `devpro/profiler/gate.py`: its import line, and its docstring's "the capture's own
  `header_line_target`" (line 5 to line 6), which names `values` instead.
- `devpro/profiler/address.py`: `post_agent_state(root, body)`, new.
- `devpro/profiler/report.py`: `report`'s read, check and post, which become one call to
  `post_agent_state`, and the imports that change as a result.
- `tests/profiler/test_profiler.py`: `test_post_agent_state_raises_file_not_found_without_an_address_file`,
  new.

**Facts:**

- `git grep -n -w -E 'DISPATCH_HEADER|HEADER_WORD|header_line_target' -- '*.py'` →
  `devpro/profiler/capture.py:138:`, `:141:`, `:154:`, `:156:`, `:162:`, `:164:`, `:165:`, and
  `devpro/profiler/gate.py:6:`, `:15:`, `:45:`, `:51:`, `:67:`. The comments above the constants
  are on `capture.py` lines 136, 137, 139 and 140.
- `grep -n -E '^(import|from)' devpro/profiler/values.py devpro/profiler/address.py` → standard
  library modules only. Both modules must stay that way, because P3's entry imports them where no
  other devpro module resolves.
- `grep -n 'first_line' devpro/profiler/capture.py` shows `first_line` already imported from
  `.values`. `values.py` defines it at line 135 (`grep -n '^def first_line' devpro/profiler/values.py`).
- `sed -n 45,57p devpro/profiler/report.py`: the address read (line 47), the `loopback` check
  (line 51) and `post_json(urljoin(url, SNAPSHOT_PATH), body)` (line 55), each failure logged at
  `ERROR`.
- `git grep -n -E 'profiler\.report|"report"|agent_state\(' -- tests` → nothing. No test reaches
  `report.py`, and none calls a post.

**Reference search:** the first fact's run lists every reader of the moved names. After the change,
`git grep -n -w -E 'DISPATCH_HEADER|HEADER_WORD|header_line_target' -- devpro/profiler/capture.py`
returns only uses, no definitions. The same search over `devpro/profiler/values.py` returns the
three definitions. The report quotes both runs.

**Tests:** the agents column entry's **TEST:** part, as written: one unit test of
`post_agent_state` with no address file. The move's paragraph says the names' behavior stays as it
is, so the done-line run showing that no existing test breaks is its check.

**Constraints:**

- Each exception `post_agent_state` raises carries, as its message, the text today's line logs
  after `report: `, and `report` logs `report: {error}` at `ERROR` for any `OSError`. So the three
  logged lines stay as they are:
  - the address file cannot be read: `no dashboard address at <file>: <strerror or error>`. This is
    a `FileNotFoundError` where the file does not stand, and an `OSError` for any other read
    failure;
  - the URL is not of the loopback form: an `OSError`,
    `<file> names <url!r>, not a dashboard's loopback URL: nothing reported`;
  - the post fails: an `OSError`, `the dashboard at <url> took no agent state: <error>`.

  Then it posts once through `post_json`. `devpro/harnesses/resources/opencode/bridge.ts` states
  the same three reasons
  (`grep -n -E 'no dashboard address|loopback URL|took no agent state' devpro/harnesses/resources/opencode/bridge.ts`
  → `80:`, `83:`, `184:`).
- No re-export is left in `capture.py` for the moved names. Every reader imports from `values`.

**Expected failure:** none. The move keeps behavior, and the new test's one failure before the
change is the missing function.

**Done-line:** `just test`, then `just lint`.

## P2 — The a0lite capture verb, and the readers that read its store

**Implements:** [Code delta, The a0lite capture](ACTIVE_DESIGN/code-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md),
all of it. The statements it must keep true are those of
[its ARCHITECTURE entry](ACTIVE_DESIGN/architecture-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md),
the leaf D1 writes.

**Scope:**

- `devpro/profiler/cli.py`: the `dispatch` subcommand in `run`, under the never-block contract
  `capture` keeps, and the `profiler` verb's help string.
- `devpro/profiler/hooks.py`: `USAGE` gains the line
  `  devpro profiler dispatch a0lite start|end ...  (run by the plugin entry, not by hand)`, after
  the `report` line. `tests/profiler/test_profiler.py:33` compares the bare usage output against
  the constant, so it passes unchanged.
- `devpro/profiler/capture.py`: `dispatch_launch_record`, `dispatch_end_record`, the run that
  appends one record and, for a `start` with `--background`, writes the note through
  `write_dispatch_note`; `session_file`, which takes the record's harness; `capture`'s own call of it
  and its `store` line.
- `devpro/profiler/values.py`: `TRACE_HARNESSES` gains `a0lite`. `TRACE_DIR` stays the claude
  store's.
- `devpro/profiler/read.py`: `_dispatched` and its docstring, and `read_sessions`' docstring
  sentence that says "both harnesses' sessions".
- `devpro/profiler/pages/index.py`: the script's `HARNESSES`, a checked `harness-a0lite` box, and a
  `.harness.a0lite` dot rule naming `--harness-a0lite`.
- `devpro/kanban/assets/board.css`: `--harness-a0lite: #b4befe` beside the other two, and the
  comment naming each harness's mark.
- `tests/profiler/test_profiler.py`: `test_an_a0lite_launch_record_is_a_dispatch`,
  `test_a_dispatch_run_it_cannot_make_records_nothing` and
  `test_a_background_start_for_no_package_row_writes_no_note`, all new.
- `tests/conftest.py`: `STATUS_PLAN`, new: the `ACTIVE_PLAN.md` text item 6 of the entry's
  **TEST:** part writes, which P3's a0lite fixture also writes.

**Facts:**

- `sed -n 82,106p devpro/profiler/cli.py`: the never-block blocks for `capture` and `report`.
  `grep -n 'help="tree' devpro/profiler/cli.py` → `38:`.
- `git grep -n -w session_file -- devpro tests devtools` → `devpro/profiler/capture.py`'s
  `def session_file(directory: Path | str, session: object) -> Path:` and
  `file = session_file(directory, payload["session_id"])`. That is the only caller.
  `grep -n 'store = directory / TRACE_DIR' devpro/profiler/capture.py` → one line. The line numbers
  (284, 320 and 318 before P1) move up once P1 takes the header-line helpers out of the file.
- `grep -n -E '^USAGE|report claude --pid' devpro/profiler/hooks.py` → `55:`, `60:`.
  `grep -n 'USAGE.splitlines' tests/profiler/test_profiler.py` → `33:`.
- Today `profiler dispatch` is an unknown subcommand: `run` prints `USAGE` and returns 1
  (`sed -n 139,140p devpro/profiler/cli.py`).
- `grep -n -E '^(TRACE_HARNESSES|TRACE_DIR|TRACE_STORES) ' devpro/profiler/values.py` → `25:`,
  `26:`, `27:`. `TRACE_STORES` is derived from `TRACE_HARNESSES`, and `read.py:315`, `:324` and
  `pages/session.py:736` read it.
- `grep -n -E '^def (_dispatched|dispatches|dispatch_hues)' devpro/profiler/read.py` → `151:`,
  `200:`, `344:`. `grep -n "both harnesses' sessions" devpro/profiler/read.py` → `311:`.
- `grep -n -E "harness-(claude|opencode)|HARNESSES = " devpro/profiler/pages/index.py` → `157:`,
  `158:`, `176:`, `177:`, `208:`.
- `grep -n -- '--harness-' devpro/kanban/assets/board.css` → `14:`, `49:`, `50:`.
- `grep -n -E '^def (test_failed_capture_is_named_on_stderr|test_non_hook_output_prints_on_stdout)' tests/profiler/test_profiler.py`
  → `12:`, `49:`. The `logged` and `run_verb` fixtures are in `tests/conftest.py` (`:54:`, `:69:`).
- `git grep -n -F '.profiler-claude' -- tests` → `tests/install/conftest.py:41:`, `:79:`,
  `tests/install/test_install.py:138:`, `:139:`, `tests/profiler/test_profiler.py:26:`, `:41:`.
  The entry expects these to pass unchanged.

**Reference search:** `session_file`'s signature changes. Its one caller is in the second fact.
`STATUS_PLAN` is a new name: `git grep -n -w STATUS_PLAN -- tests` → nothing.

**Tests:** items 2, 3, 5 and 6 of the entry's **TEST:** part, as written. Item 1 is P3's tests. Item
4 is the session's acceptance check below.

**Constraints:**

- `dispatch` parses its own options. An option line it cannot parse is named on stderr and exits 0.
  argparse's own exit must not escape. A harness other than `a0lite` records nothing.
- Each run appends one record through `serialize`, to
  `.devpro-temp/.profiler-a0lite/<session>.jsonl` under the root `values.project_dir` resolves from
  the working directory.
- The note is keyed on `--background` alone, and is written only for a target that is none of
  `values.WHOLE_DOCUMENTS`.

**Expected failures:**

- Write `dispatch_launch_record` and test 2 before editing `_dispatched`. Then
  `just test -k an_a0lite_launch_record_is_a_dispatch` fails: the a0lite dispatch id gets no hue.
- Write test 3, then the `dispatch` subcommand inside the never-block handling, but without its
  harness check. Then `just test -k a_dispatch_run_it_cannot_make_records_nothing` fails on its
  `opencode` case, because a `.profiler-opencode` store is written. Observe it before adding the
  check.
- Write test 6, then the run's note for every `start` with `--background`, without the
  `values.WHOLE_DOCUMENTS` check. Then `just test -k a_background_start_for_no_package_row` fails on
  its `design` case, at the `logged` fixture's teardown, on the note error logged for `design`.
  Observe it before adding the check.

**Acceptance check (the session's):** after P2's done-line passes, from the repository root:

1. Run `just dev-devpro profiler dispatch a0lite start --session p2-check --id p2 --agent devpro-architect --target P0`.
   It writes `.devpro-temp/.profiler-a0lite/p2-check.jsonl`.
2. Run `just dev-dashboard` in the background, and read its URL from `.devpro-temp/.dashboard.url`.
3. Run `just screenshot /profiler/ --base <url>` and view the PNG it prints. The `p2-check` row
   stands, and its `a0lite` box is checked.
4. Stop the dashboard and delete the store file.

**Done-line:** `just test`, then `just lint`.

## L1 — The lint's a0lite pass checks the entry in a plugin's layout, and `just test` leaves `slow` tests to `just test-slow`

**Implements:** [Code delta, Recipes](ACTIVE_DESIGN/code-delta/recipes.md), all of it.

**Scope:**

- the `justfile`'s `lint` recipe: its a0lite mypy line and the comment above the recipe. Where the
  new pass's body is longer than three command lines, it goes in
  `devtools/scripts/_lint-a0lite-entry.sh`, run by a private recipe `_lint-a0lite-entry` among
  `lint`'s dependencies, on the pattern of `_lint-stream-writes`
  ([Long recipe bodies are scripts](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/long-recipe-bodies-are-scripts.md)).
- `pyproject.toml`'s `[tool.pytest.ini_options]`: `markers`, new, registering `slow`; `addopts`,
  which gains `-m "not slow"` after `-ra`.
- the `justfile`: `test-slow`, new, beside `test`, with its doc attribute and comment; `test`'s
  comment. Where `test-slow`'s body is longer than three command lines, it goes in
  `devtools/scripts/test-slow.sh`, on the pattern of `test.sh`.

**Facts:**

- `grep -n -E '^lint:|a0lite/extensions/devpro.py' justfile` → `235:` and `240:`. Line 240 is
  today's pass. The recipe comment's account of it runs from line 225 to line 230.
- `grep -n -E '^_lint-stream-writes:' justfile` → `249:`. Its script is
  `devtools/scripts/_lint-stream-writes.sh`.
- `grep -n devpro-temp .gitignore` → `29:.devpro-temp/`. The links are scratch.
- `grep -n -E '^(from|import)' devpro/harnesses/resources/a0lite/extensions/devpro.py` → `10:`,
  `11:`, `13:`, `14:`, `15:`. The entry has no relative import yet.
- `grep -n -E '^(addopts|markers) ' pyproject.toml` → `72:addopts = ["-ra"]` alone: no marker is
  registered. `git grep -n -E '\bslow\b' -- justfile pyproject.toml tests devtools` → nothing, and
  `git grep -n -E 'pytest\.mark\.' -- tests devtools | grep -v parametrize` → nothing: no test
  carries a marker but `parametrize`.
- `grep -n -E '^test \*pytest_args|^test-durations:' justfile` → `204:`, `208:`. `test.sh` sets
  `TMPDIR` and `PYTHONPATH` for pytest on its lines 11, 12 and 15.

**Tests:** none tracked. The entry's **TEST:** part is none: `just lint` checks the pass, and a
temporary probe checks the marker:

- After the recipe and the `pyproject.toml` lines stand, add `tests/test_slow_probe.py` holding one
  passing test marked `slow`. `just test-slow` runs it alone, its summary `1 passed` and the rest
  deselected; quote that line. The probe stands through the done-line's `just test`, then is
  deleted (`git status --short -- tests` lists no probe).

**Constraints:**

- The pass recreates the two symbolic links on every run: `extensions` points to
  `devpro/harnesses/resources/a0lite/extensions/`, and `tools/devpro` points to `devpro/`, both
  under `.devpro-temp/a0lite-lint/plugins/devpro/devpro/`. It writes nothing outside
  `.devpro-temp/` ([A lint recipe is read-only](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md)).
- mypy keeps its present flags and adds `--explicit-package-bases`. `MYPYPATH` holds the
  `.devpro-temp/a0lite-lint` root and a0lite's folder. mypy runs over
  `.devpro-temp/a0lite-lint/plugins/devpro/devpro/extensions/devpro.py`.
- A failure of the new pass is reported as a finding with mypy's output quoted, and is never
  silenced. No `# type: ignore`, no excluded path and no dropped flag. Whether mypy follows the links
  and maps the namespace packages is unverified, and this run settles it.
- The exclusion is `addopts`' alone, so every pytest run a recipe starts deselects a marked test.
  `test.sh` takes no `-m` of its own. `test-slow` runs pytest alone, with no bun, `check-links` or
  `check-wheel` step, and depends on `_venv` alone.
- No gate runs `just test-slow`, and this package's done-line does not (Sequencing).

**Expected failure:**

- The pass must be shown to check the linked entry. After the new pass stands, add one annotated,
  mistyped assignment to `devpro/harnesses/resources/a0lite/extensions/devpro.py`, such as
  `_PROBE: int = "x"`. `just lint` then fails, with mypy reporting it at
  `.devpro-temp/a0lite-lint/plugins/devpro/devpro/extensions/devpro.py`. Quote that output, then
  remove the line. This temporary edit to the entry is in scope, and the package leaves the entry
  as it found it (`git diff -- devpro/harnesses/resources/a0lite/extensions/devpro.py` prints
  nothing). The check of a relative import is P3's `just lint` run (Sequencing).

**Done-line:** `just lint`; then `just test`, the probe standing, its pytest summary counting
`1 deselected`; then delete the probe.

## P3 — The plugin entry's `dispatch` tool

**Implements:** [Code delta, a0lite entry](ACTIVE_DESIGN/code-delta/a0lite-entry.md), all of it but
the paragraph P1 implemented. Test 1's oracle on the rendered rule is P4's. The statements it must
keep true are the **Becomes** of [ARCHITECTURE delta, a0lite entry](ACTIVE_DESIGN/architecture-delta/a0lite-entry.md)
and its bridge, [ARCHITECTURE delta, The agents column](ACTIVE_DESIGN/architecture-delta/the-agents-column.md),
*The a0lite bridge*.

**Precondition:** P1, P2 and L1 have landed.

**Scope:**

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: the module docstring; the imports,
  including `from ..tools.devpro.profiler import address, values`; the agent lookup, made one
  function that both `add_agent_section` and the tool call; the `dispatch` tool and its description,
  verbatim from the entry; the step title hook; the end of a dispatch; the bridge's reports; the
  capture's runs.
- `devpro/harnesses/resources/opencode/bridge.ts`: the comment on lines 15 and 16, which names the
  importers of `address.py` as "the dashboard's server and the claude bridge both". It names the
  a0lite bridge too. No code line changes.
- `tests/install/test_a0lite_entry.py`: the fixture changes the entry's **TEST:** part gives, the
  module-scoped `dashboard` fixture and the status-table fixture writing P2's `STATUS_PLAN`
  included; tests 1 to 4, new, test 4 marked `slow`.
  `test_a_dispatched_child_runs_with_its_agent_section` stays until P4. If the fixture
  change breaks it, adapt it to the new fixture, for example by scripting its child's reply through
  `child_script`, without changing what it shows, and say so in the report.

**Facts:**

- `grep -n -E '^def |^@after|^(PLUGIN|AGENTS|DEVELOPMENT_SKILL) =' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  → `17:`, `18:`, `19:`, `23:`, `30:`, `31:`, `51:`, `52:`. The lookup is lines 41 to 47.
- These a0lite 0.19.0 surfaces are the ones the entry uses (Every package, a0lite's source):
  - `grep -n -E '^class Result|^def (tool|title)\b' $A0/extensions/tools.py` → `19:`, `55:`, `76:`
  - `grep -n -E '^TIMES|^shells|^class Shell|def (absorb|exited)|^async def terminal' $A0/extensions/terminal.py`
    → `29:`, `40:`, `64:`, `115:`, `127:`, `241:`. `TIMES["run"]` is `(30, 30, 240, 2)`.
  - `grep -n 'self.busy' $A0/extensions/terminal.py` → `76:`, `122:`: a `Shell`'s `busy`.
  - `grep -n '^def start' $A0/extensions/chat.py` → `117:`
  - `grep -n -E '^async def (ended|join|wake)|^def wake|^async def wake' $A0/extensions/background.py`
    → `15:`, `30:`, `35:`
  - `grep -n -E '^async def serve|A0LITE_SESSION"\] = ' $A0/extensions/session.py` → `288:`, `299:`
  - `grep -n '^def package' $A0/core/extensions.py` → `131:`
- The installed tree the relative import resolves to: `command ls rendered/reference-a0lite/devpro/plugins/devpro/devpro/tools`
  → `devpro`, `devpro.sh`, `runner-snippets`. `tools/devpro/profiler/` holds `address.py` and
  `values.py`. `tools/` holds no `__init__.py`.
- `grep -n -E '^def test_|^@pytest.fixture|^class (Provider|A0lite)|^RUN_TIMEOUT' tests/install/test_a0lite_entry.py`
  → `25:`, `29:`, `81:`, `111:`, `156:`, `169:`, `213:`, `226:`. The test P4 deletes runs from line 169
  to line 206.
- The status-table shape: `grep -n -E '^HEADER|^def _status_section|^PLAN = ' tests/dicing/test_edit_plan_ticket.py`
  → `25:`, `35:`, `53:`.
- `grep -n -B1 "dashboard's server and the claude bridge both" devpro/harnesses/resources/opencode/bridge.ts`
  → `15-`, `16:`.

**Reference search:**

- The lookup becomes a function both callers share, and no name outside the entry reads it:
  `git grep -n -w add_agent_section -- devpro tests devtools` → the entry's `31:` alone.
- The module's fixtures change, and no other module takes them:
  `git grep -n -E 'def (a0lite|provider|dashboard)\(' -- tests` →
  `tests/install/test_a0lite_entry.py:112:` and `:157:` alone. `dashboard` is a new name.

**Tests:** the entry's **TEST:** part, as written: the fixture changes and tests 1 to 4, test 4
under the marker `slow`, so `just test` runs tests 1 to 3 and `just test-slow` runs test 4. The
deletion of `test_a_dispatched_child_runs_with_its_agent_section` is P4's: it tests the terminal
launch rule, which stands until P4 retires it. Leave out one of test 1's oracles,
"that name appears backticked in the rendered `skills/development/SKILL.md` between `## Dispatch`
and the next `## ` heading". P4 adds it. `test_an_unknown_agent_fails_the_child_naming_it` and
`test_compaction_restates_the_development_skill_it_held` stand unchanged and pass.

**Constraints:**

- The entry imports no devpro module but `address` and `values`, and only by that relative import.
  No constant they hold is restated in the entry.
- A call is judged entirely before anything runs. A refusal names every failure and starts,
  records and reports nothing.
- The child runs in a fresh terminal session numbered above every number `shells` holds, through
  `extensions.terminal.terminal` and never a subprocess of the entry's own. The brief and the
  settings are each `shlex.quote`d, and no scratch file is written.
- The capture's runs are the installed wrapper, `<plugin>/tools/devpro.sh profiler dispatch a0lite …`,
  through `asyncio.create_subprocess_exec`. A failed run never fails the tool call. The bridge posts
  through `address.post_agent_state` in `asyncio.to_thread`. A missing address file posts nothing
  and names nothing; no test shows that silence, so it is the reviewed line the agents column
  entry names.
- A dispatch's end is recorded and reported exactly once: inside the call where the shell has
  already ended, otherwise by the task `extensions.chat.start` starts, whatever `background` is.
- Every `core.ui.write` message opens `devpro: `.
- Tests 1, 2 and 4 take one dashboard, the module-scoped `dashboard` fixture, and the module's one
  installed project and stub. No test starts a dashboard of its own, and test 2 runs with the
  dashboard serving.
- Test 4 waits out a0lite's real `TIMES["run"]` limit. No test plugin, patch or setting lowers it.
- Each test's teardown kills its parent's process group, and the `dashboard` fixture stops the
  dashboard at the module's end, as the entry gives, so no a0lite or bash process outlives the
  test and no dashboard outlives the module.

**Expected failure:** write the tests first. Then write the tool with its header-line check alone,
the launch, the capture's runs and the end recorded inside the call. Leave out the bridge's
reports, the agent and model checks, and the end-of-dispatch task. Then
`just test -k 'a_dispatch_runs_its_child or out_of_form or background_dispatch_notes'` fails three
ways:

- test 1 fails at its poll for one card in `agents`, because nothing reports the launch;
- test 3 fails at its oracle that the second call's refusal names both `devpro-nobody` and `m`;
- test 2 fails at its poll for an end record while the parent is held.

Each poll waits out its bound, so this run takes some minutes. Observe all three before adding the
bridge, the checks and the task.

Test 4's failure is not observed before the change, by the owner's direction to run it once for
this change: its one run is the done-line's `just test-slow`.

**Render footprint:** the copies are `harnesses/resources/a0lite/extensions/devpro.py` and
`harnesses/resources/opencode/bridge.ts`. Beyond them:

- the a0lite run lists `plugins/devpro/devpro/extensions/devpro.py`;
- the opencode run lists `plugins/devpro/bridge.ts`;
- the claude, gemma and mage runs list no pair.

**Done-line:** `just test`, whose log counts test 4 deselected while tests 1 to 3 run; then
`just test-slow`, whose log shows test 4 run alone and passing; then `just lint`; then the five
`render-diff` runs, each listing the footprint above. The done-line's `just test-slow` is the owner's
request for this plan, its one run of test 4, not a gate: CONVENTIONS names no gate that runs it
(Sequencing).

## P4 — The a0lite launch rule names the tool

**Implements:** [Code delta, Harnesses and families](ACTIVE_DESIGN/code-delta/harnesses-and-families.md),
all of it, and test 1's rendered-rule oracle from
[Code delta, a0lite entry](ACTIVE_DESIGN/code-delta/a0lite-entry.md).

**Precondition:** P3 has landed, and P3's accepted report quotes its `just test` done-line
passing, `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded` included. That is the
run showing the tool doing the job while the old rule still stands. The session confirms it before
dispatching this package (Sequencing).

**Scope:**

- `devpro/harnesses/a0lite.py`:
  - `_DISPATCH_LAUNCH_RULE`, replaced by the entry's bullet verbatim;
  - the `tools` map's `Tool.AGENT`, spelled `("dispatch",)`;
  - the module docstring. Today it calls the terminal a0lite's "one tool". It comes to say that
    a0lite's own one tool is the terminal, that the plugin entry adds `dispatch`, and that the
    dispatch bullet is supplied under a harness whose dispatch is a tool its plugin entry gives it.
- `devpro/harness.py`: the `dispatch_launch_rule` field's comment, which comes to say it is
  supplied under a harness whose dispatch is a tool devpro's plugin entry gives it.
- `tests/install/test_a0lite_entry.py`:
  - test 1's oracle that the tool's name appears backticked in the rendered
    `skills/development/SKILL.md` between `## Dispatch` and the next `## ` heading;
  - `test_a_dispatched_child_runs_with_its_agent_section`, deleted, as the entry's **TEST:** part
    directs, and imports that become unused, removed. Test 1 carries its claims.

**Facts:**

- `grep -n -E '^_DISPATCH_LAUNCH_RULE|Tool.AGENT|its one tool' devpro/harnesses/a0lite.py` → `2:`,
  `37:`, `107:`. The rule runs from line 37 to line 48.
- `grep -n -A2 'dispatch_launch_rule: str' devpro/harness.py` → `223:`, and the comment is on
  `224-`.
- `git grep -n -w -E 'dispatch_launch_rule|_DISPATCH_LAUNCH_RULE' -- devpro tests` →
  `devpro/harness.py:223:`, `devpro/harnesses/a0lite.py:37:`, `:88:`, `devpro/vocabulary.py:107:`,
  `tests/render/test_render.py:193:`, `:194:`, `:196:`. The render test reads the constant, so it
  passes unchanged.
- The `tools` map reaches no a0lite rendered file. `devpro/render.py`'s `agent_fields` puts it into
  `AgentFields.tools` and `governed`, and only `devpro/harness.py:327` (the default frontmatter
  emitter) and `devpro/harnesses/opencode.py:50` read those
  (`git grep -n -w -E 'governed|fields\.tools' -- devpro`). a0lite's `_agent_frontmatter`
  (`devpro/harnesses/a0lite.py:51`) writes the name and the description alone.
- The old rule names no backticked `dispatch`:
  ``awk '/^## Dispatch$/{f=1;next} /^## /{f=0} f' rendered/reference-a0lite/devpro/plugins/devpro/devpro/skills/development/SKILL.md | grep -c -F '`dispatch`'``
  → `0`.

**Tests:** test 1's added oracle, as the entry gives it, and the deletion the a0lite entry's
**TEST:** part names. The **TEST:** part of the harnesses entry is none.

**Expected failure:** add the oracle first. Then `just test -k a_dispatch_runs_its_child` fails at
it, because the rendered Dispatch section names no `` `dispatch` ``. Observe it before editing
`a0lite.py`.

**Render footprint:** the copies are `harnesses/a0lite.py`, `harness.py`. Beyond them, the a0lite
run lists `plugins/devpro/devpro/skills/development/SKILL.md`, whose Dispatch section holds the new
bullet. The claude, gemma, opencode and mage runs list no pair. The report quotes the rendered
bullet from the a0lite after-slot.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## P5 — The guide and the profiler skill say what a0lite records

**Implements:** [Code delta, Guide and README](ACTIVE_DESIGN/code-delta/guide-and-readme.md) and
[Code delta, The skill](ACTIVE_DESIGN/code-delta/the-skill.md), all of each.

**Scope:**

- `devpro/definitions/skills/guide.py`: the requirements bullet on the `profiler` skill's recording,
  and the *a0lite* section's dispatch sentence. The skill reference is spelled through `clauses.ref`,
  as now.
- `devpro/definitions/skills/profiler.py`: the body's three sentences.

Each edit is the entry's sentence, verbatim.

**Facts:**

- `grep -n 'Under any other harness nothing records a session' devpro/definitions/skills/guide.py`
  → `75:`. The bullet runs from line 74 to line 76.
- `grep -n -B1 'dispatches an agent as a child a0lite process' devpro/definitions/skills/guide.py`
  → `98-`, `99:`. The sentence opens "A session" at the end of line 98 and ends on line 100.
- `grep -n -E "profiler-opencode/\` under|reads both stores|Under a0lite the file stands" devpro/definitions/skills/profiler.py`
  → `25:`, `26:`, `33:`. The third sentence ends on line 34.
- The bodies are f-strings: neither new text holds a brace.
- No test pins the old text: `git grep -n -E 'nothing records a session|reads both stores|no session is recorded' -- tests devtools`
  → nothing.

**Tests:** none. Both entries' **TEST:** parts are none.

**Expected failure:** none.

**Render footprint:** the copies are `definitions/skills/guide.py` and
`definitions/skills/profiler.py`. Beyond them, every run lists the guide's
`references/installing.md` and the profiler skill's `SKILL.md`:

- under claude and gemma, at `skills/devpro/skills/guide/references/installing.md` and
  `skills/devpro/skills/profiler/SKILL.md`;
- under opencode, at `plugins/devpro/skills/…`;
- under mage, at `skills/…`;
- under a0lite, at `plugins/devpro/devpro/skills/…`.

The report quotes the changed sentences from the claude and a0lite after-slots.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## D1 — The contract documents

**Implements:** every entry under [SPEC delta](ACTIVE_DESIGN/spec-delta/index.md) and
[ARCHITECTURE delta](ACTIVE_DESIGN/architecture-delta/index.md).

**Scope:** 27 pairs in 16 target leaves, and one new leaf.

- SPEC, 10 pairs:
  - `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` (4)
  - `PROJECT_DOCS/SPEC/plan-status-form.md` (2)
  - `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md` (2)
  - `PROJECT_DOCS/SPEC/rendering.md` (1)
  - `PROJECT_DOCS/SPEC/guide-and-readme.md` (1)
- ARCHITECTURE, 17 pairs:
  - `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md` (2)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` (4)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md` (3)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/index.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/entry-point.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/recipes.md` (1)
- A new leaf, `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md`, from
  [its entry](ACTIVE_DESIGN/architecture-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md).

No other leaf is added, renamed or deleted.

**Facts:**

- `grep -c -F '**As it stands:**' ACTIVE_DESIGN/spec-delta/*.md ACTIVE_DESIGN/architecture-delta/*.md`
  gives the counts above, and 0 for the two `index.md` files and the new leaf's entry.
- The new leaf's text is the fenced block of its entry:
  ``grep -n '^```' ACTIVE_DESIGN/architecture-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md``
  → `3:`, `45:`. The text is lines 4 to 44.
- `just dev-check-design-deltas-applied` exits 1 before any edit, with each of the 27 pairs
  `pending`.

**Application:**

- Each pair's **Becomes** replaces its **As it stands**, verbatim
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
  The leaf's line wrapping is not part of the match.
- Write the new leaf as lines 4 to 44 of its entry, verbatim, ending in a newline. Then
  `diff <(sed -n '4,44p' ACTIVE_DESIGN/architecture-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md) PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md`
  prints nothing. The delta check gives a whole-text entry no state, so this run is the check for
  the new leaf. The report quotes it.
- Search the document set for each replaced wording, and for the same rule in other words
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
  `git grep -n -i -E "command line|from its terminal|one tool is|not recorded|no capture runs|registers no tool|does not record|both stores|either capture|claude and opencode|claude bridge both|no devpro module|runs no devpro" -- PROJECT_DOCS`.
  Read each hit. Report every statement the application leaves false, by file and line. Do not edit
  any of them.

**Constraints:**

- Every link inside a **Becomes**, and every link in the new leaf, is already written relative to
  its target leaf's own directory. Write each one as it stands, with its `#fragment` exactly as
  written. A link rebased from the design leaf's directory names a file under `ACTIVE_DESIGN/`, and
  `just check-links` fails on it.
- The new leaf and the two Contents pairs that list it land together, in `entry-point.md` and
  `harness-profiler/index.md`. `just check-links` fails on a listing of a missing leaf, and its
  `check-tree` step fails on a leaf that no listing reaches.

**Expected failure:** the third Fact's run, before any edit. Quote its summary line.

**Done-line:** `just dev-check-design-deltas-applied`, which reports every one of the 27 pairs
landed and no problem; then `just check-links`.

## C1 — The CONVENTIONS changes

**Implements:** the three CONVENTIONS changes this plan carries. They are not design deltas, so no
delta check reads them.

**Scope:**

1. `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`,
   the sentence that opens "The observations it is written from" and ends "stand on a0lite
   0.19.0." It becomes, verbatim:

   ```
   The observations it is written from — the hooks `extensions.agent.sections`,
   `extensions.compact.summary` and `extensions.tools.title`; `extensions.tools.tool` and its
   `Result`; `extensions.terminal.terminal`, `extensions.terminal.shells` and a `Shell`'s `busy`,
   `absorb()` and `exited()`; `extensions.chat.start`; the message `extensions.background` gives when
   a background command ends; `core.config.load`, `core.ui.write`, and `core.extensions.package`'s
   mount of a plugin folder as the package `plugins.<author>.<repo>`; and the `A0LITE` and
   `A0LITE_SESSION` variables a session's terminal carries, `A0LITE_SESSION` also set in a0lite's own
   process by `extensions.session.serve` — stand on a0lite 0.19.0.
   ```

2. `PROJECT_DOCS/CONVENTIONS/planning-and-execution/browser-tests-run-on-request.md` is renamed
   `slow-tests-run-on-request.md` in the same directory (`git mv`), and its whole text becomes,
   verbatim:

   ```
   # Slow tests run on request

   A test that drives a real browser, or that waits out a time limit of the host harness it runs
   under, runs only through a runner target of its own, never through `just test`. A browser test
   runs through `just test-browser`. A test that waits out a harness's limit carries the pytest
   marker `slow`, which `pyproject.toml`'s `addopts` deselects from every other run, and runs
   through `just test-slow`. No gate names either target: not the checkpoint gate, not a package's
   done-line, and not a run for a change to the code the test covers. Each runs only when the owner
   asks for that run. Until `just test-browser` exists, no browser test is added, and a request to
   run one surfaces the missing target.

   A browser run takes minutes, and a harness's time limit tens of seconds; run with every check,
   either would add that time to each one.
   ```

   Both listings of the leaf move with it, in this change
   ([A renamed leaf takes its contents entries](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-renamed-leaf-takes-its-contents-entries.md)):
   - `PROJECT_DOCS/CONVENTIONS/entry-point.md`: the line
     `  - [Browser tests run on request](planning-and-execution/browser-tests-run-on-request.md)`
     becomes `  - [Slow tests run on request](planning-and-execution/slow-tests-run-on-request.md)`;
   - `PROJECT_DOCS/CONVENTIONS/planning-and-execution/index.md`: the line
     `- [Browser tests run on request](browser-tests-run-on-request.md)` becomes
     `- [Slow tests run on request](slow-tests-run-on-request.md)`.

3. `PROJECT_DOCS/CONVENTIONS/planning-and-execution/scratch-for-tests-and-recipes.md`, the sentence
   opening "A test run's temporary directories sit under it too": the words naming `test.sh` as
   what points `TMPDIR` at `.devpro-temp/tmp/` come to name `test.sh` and `just test-slow` both,
   the rest as it stands.

**Facts:**

- `grep -n -E 'observations it is written from|stand on a0lite 0.19.0' PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`
  → `19:`, `21:`.
- Each surface the first change's sentence names is one P3's entry uses. Each one stands in a0lite
  0.19.0, as P3's Facts show.
- `git grep -n -e 'Browser tests run on request' -e 'browser-tests-run-on-request' -- PROJECT_DOCS devpro devtools tests justfile README.md AGENTS.md`
  → `PROJECT_DOCS/CONVENTIONS/entry-point.md:58:`, `PROJECT_DOCS/CONVENTIONS/planning-and-execution/index.md:20:`
  and the leaf's own `:1:`: the two listings are its only readers.
- `grep -n 'points .TMPDIR.' PROJECT_DOCS/CONVENTIONS/planning-and-execution/scratch-for-tests-and-recipes.md`
  → `12:`.

**Application:**

- After the edits, read the entry `devpro/harnesses/resources/a0lite/extensions/devpro.py` for any
  a0lite name it uses that the first change's sentence does not list. Report each one by line. Do
  not edit the sentence for it.
- Re-run the third Fact's search. It returns nothing; report any hit by line.

**Expected failure:** none.

**Done-line:** `just check-links`, which fails on a listing still naming the old path and on a leaf
no listing reaches.

## R1 — Post-plan review

**Reviewers:**

- `devpro:python-coder`: the Python in `devpro/` and `tests/`, including the plugin entry and the
  a0lite tests' fixture and teardown.
- `devpro:architect`: the entry's import of the installed `profiler` copy, the capture verb's place
  beside the claude capture, the bridge's in-process reports, and the project documents' claims
  about the code after D1.
- `devpro:prompt-engineer`: the `dispatch` tool's description, the rendered a0lite launch rule, the
  rendered guide and profiler skill under every harness, and the project documents, CONVENTIONS
  included.
- `devpro:shell-dsl-coder`: the `justfile`'s `lint` pass and `test-slow` recipe, each one's script
  if L1 wrote one, and the `pyproject.toml` lines that register and deselect `slow`.

No README or human guide changes, so `devpro:tech-writer` is not convened. The page script and
style changes in P2 add one harness name to a list and one color variable. A defect there shows in
P2's acceptance screenshot, so no web seat is convened.

**Work:** as the `development` skill's `references/post-plan-review.md` states. Each reviewer gets
the project documents and the design, `ACTIVE_DESIGN/` read from its `entry-point.md`, and not
this plan. Each writes its review in `.devpro-temp/`. Each brief names the change under review as
the commits that land P1 to P5, L1, D1 and C1, by hash. The session synthesizes the reviews into
`ACTIVE_PLAN_REVIEW.md`. R1 is `landed` in the commit that adds that file.

**Done-line:** `just check-links`.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, one per root-cause group: each of the
review's sections 1 to 6 is one group. Section 4 changes the project documents and the code's own
text, which have different owners, so it is two items: BD7 for the documents, BD4 for the
docstrings and the comment. Every finding in sections 1 to 6 is fixed by exactly one item, named in
the item's **Fixes** line. The findings under *Not carried to the burndown* take no item. No design
precedes these items, so each item that changes a test states its test entry beside it, in the
design's `**CODE:**`/`**TEST:**` form.

| ID | Title | Lifetime | Rating | Agent | Runs after |
| --- | --- | --- | --- | --- | --- |
| BD1 | Each dispatch takes a session of its own, and its end outlives the chat | shipped | expert | `devpro:python-coder` | B1 |
| BD2 | A dispatch names a model only where the user named one | shipped | mechanical | `devpro:python-coder` | BD1 |
| BD3 | The never-block wrapper is one helper, and the capture's tests read their own oracles | shipped | expert | `devpro:python-coder` | BD2 |
| BD4 | The profiler modules' docstrings and comment name the a0lite entry | shipped | mechanical | `devpro:python-coder` | BD3 |
| BD5 | The profiler skill and the guide state what an a0lite session needs and gets | shipped | mechanical | `devpro:prompt-engineer` | BD4 |
| BD6 | `just test-slow` collects both test roots, and the test environment has one spelling | shipped | expert | `devpro:shell-dsl-coder` | BD5 |
| BD7 | The project documents left stale or malformed | shipped | mechanical | `devpro:prompt-engineer` | BD6 |

- **Every package.** The *Every package* section applies to each item. Each item closes in one
  commit, the one carrying its work and its status row.
- **Order.** The items run alone, in the order of the table.
  - BD1 to BD5 share the build and the test suite. BD1, BD2 and BD3 each edit
    `devpro/harnesses/resources/a0lite/extensions/devpro.py`. BD1 and BD3 each edit
    `tests/install/test_a0lite_entry.py`. BD2 and BD5 each edit `devpro/definitions/skills/guide.py`,
    at passages of their own.
  - BD6 runs after the Python items and before BD7. BD7's Repo Layout text states the `just test-slow`
    BD6 leaves.
  - BD7 runs last. It edits `PROJECT_DOCS/SPEC/rendering.md` and
    `PROJECT_DOCS/SPEC/guide-and-readme.md`, which BD2 and BD5 also edit, each at its own passage.
    BD2 rewords the end of `rendering.md`'s line 101 and keeps its opening and its indent, so BD7's
    re-indent fact for that line still matches after BD2.
- **Line numbers.** BD1 moves lines of the entry that BD2 and BD3 cite. Each later item's facts give
  the command, and a moved line with its quoted text unchanged is drift (*Every package*, *Facts*).
- **Retakes.** After accepting each of BD1 to BD5, the session runs `just retake-reference`. Each one
  changes a file under `devpro/`, which every rendered slot copies.
- **`just test-slow`.** No item runs it over a slow test. BD1 changes code that test 4 covers, and the
  slow-tests rule names no run for such a change
  (`PROJECT_DOCS/CONVENTIONS/planning-and-execution/slow-tests-run-on-request.md`). BD6 runs it once
  with `-k` naming its probe alone, which deselects test 4.
- **The design's delta check.** BD1, BD2, BD5 and BD7 rewrite passages that D1 applied from the
  design. After them, `just dev-check-design-deltas-applied` may report some of D1's pairs as no
  longer found. No item and no gate runs it, and the commit that lands the plan deletes
  `ACTIVE_DESIGN/`.

### B1 — Post-plan burndown — drafting

### BD1 — Each dispatch takes a session of its own, and its end outlives the chat

**Fixes:** review 1.1, 1.2, 1.3 and 1.4.

**Scope:**

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`:
  - `dispatch`: the session number is computed after the launch capture, immediately before
    `terminal.terminal`; the dispatch is registered as pending before its launch capture, inside a
    `try` that covers that capture; `terminal.shells.get(number)` replaces `terminal.shells[number]`, and a missing shell counts as
    ended, at the call site or in `_ended`;
  - `_end`: the dispatch leaves the pending set before its end's capture begins;
  - a new hook, `@after("extensions.chat.end")`, and the module state it reads;
  - `_capture`: replaced by one synchronous, time-bounded run of the wrapper (Constraints), and a
    new constant naming the bound;
  - `_report` and `_post`, as far as the hook's synchronous report needs;
  - the imports, gaining `subprocess`, and the module docstring, which names the new hook.
- `tests/install/test_a0lite_entry.py`:
  - `Reply`, `_chunks` and the `Provider` docstring: a reply may be several tool calls;
  - `test_two_dispatches_of_one_reply_run_apart_and_end_with_the_parent`, new, placed after
    `test_a_dispatch_out_of_form_is_refused_naming_why`.
- `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`: edits 1 to 4 below, verbatim.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`: edit 5 below, verbatim.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`:
  edit 6 below, verbatim.

**Facts:**

- `grep -n -E 'number = max|await _capture\("start"|terminal\.terminal\(command|_ended\(terminal\.shells\[number\]\)|create_subprocess_exec|process\.communicate' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  → `137:`, `140:`, `150:`, `154:`, `212:`, `222:`. The number is computed three lines before the
  launch capture's await, and the `try` opens on line 149, after it.
- In a0lite 0.19.0 (*Every package*, *a0lite's source*):
  - `grep -n 'all at the same time' $A0/extensions/agent.py` → `225:`: every tool call of one reply
    runs at once.
  - `grep -n -E '^async def terminal|shell = shells\[session\] = create_shell|async with shell.turn|if command and shell.busy' $A0/extensions/terminal.py`
    → `241:`, `253:`, `254:`, `266:`. `terminal` enters a new shell in `shells` before its first
    await, and refuses a command to a busy shell.
  - `grep -n -E 'shells.pop\(number\)' $A0/extensions/terminal.py` → `333:`: `/terminals kill`
    removes the shell.
  - `grep -n -E '^def end|task.cancel' $A0/extensions/chat.py` → `126:`, `130:`: `chat.end` cancels
    every task `chat.start` started.
  - `grep -n -E 'atexit.register|os.execve' $A0/extensions/commands.py` → `72:`, `87:`: `shutdown`,
    whose `@after` in `extensions/chat.py` calls `end()`, runs at exit and before `/reload`'s
    `os.execve`, which keeps the pid.
  - `grep -n 'asyncio.run' $A0/core/kernel.py` → `13:`. `asyncio.run` cancels every remaining task
    when the command returns, so at exit a pending end task is cancelled before `shutdown` runs, and
    no event loop runs during `shutdown`.
  - `grep -n 'Release external resources in an' $A0/extensions/AGENTS.md` → `127:`, the line naming
    an `@after` of `extensions.chat.end` as the place to release what outlives a turn.
- `grep -n 'LOCK_EX' devpro/doccheck/ticketedit.py` → `250:`: a background launch's note write waits
  on the lock with no bound.
- `grep -n -E '^POLL_SECONDS|def _sweep' devpro/kanban/server.py` → `70:POLL_SECONDS = 0.25`, `349:`.
  The dashboard drops a dead pid's agent state within a quarter second.
- `grep -n -E '^Reply|^def _chunks|"id": "call_1"' tests/install/test_a0lite_entry.py` → `35:`, `63:`,
  `72:`. A reply carries one tool call, index 0.
- The ARCHITECTURE passages: `grep -n -E '^Otherwise the tool takes|^\*\*The end of a dispatch\.\*\*|^\*\*The bridge\.\*\*|asyncio.create_subprocess_exec|A failed run leaves' PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`
  → `52:`, `71:`, `81:`, `88:`, `93:`. `grep -n -E 'and from no hook|in a worker thread' PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`
  → `124:`, `134:`. `grep -n 'compact.summary. and .extensions.tools.title' PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`
  → `20:`.

**Reference search:**

- `_capture` is replaced: `grep -n -E '_capture\(' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  → `140:`, `183:`, `208:`, the two calls and the definition. No name outside the entry reads it:
  `git grep -n -w _capture -- devpro tests devtools` lists that file alone.
- `Reply` and `_chunks` change: `git grep -n -w -E '_chunks|Reply' -- tests` lists
  `tests/install/test_a0lite_entry.py` alone, lines 35, 43, 57, 58, 63 and 103.
- The new test's name is free:
  `git grep -n two_dispatches_of_one_reply -- tests` → nothing.

**Tests:**

**CODE:** `dispatch` takes the session number after the launch capture, with nothing awaited
between it and `terminal.terminal`, so two dispatches of one reply run in two sessions. A hook on
`extensions.chat.end` records the end of every dispatch whose end no run has begun, and reports an
empty running set once, so exit and `/reload` lose no end. A shell gone from `shells` counts as
ended, and every run of the wrapper is bounded in time.

**TEST:**

- New, `test_two_dispatches_of_one_reply_run_apart_and_end_with_the_parent`, in
  `tests/install/test_a0lite_entry.py`.
  - Behavior: each dispatch runs in a terminal session of its own, and its launch and its end are
    recorded, one line each (SPEC Shipped files). A dispatch's end is recorded once, by the hook on
    `extensions.chat.end` where the chat ends first (ARCHITECTURE a0lite entry, *The end of a
    dispatch*, as edit 2 gives it).
  - Tier: integration. The real pinned a0lite runs the installed entry and the installed wrapper.
  - Setup: the module's fixtures `a0lite`, `provider` and `status_plan`, and no dashboard. The stub
    stays the one stand-in. Its one change is that a reply may be a list of `(name, arguments)` tool
    calls, sent in one assistant message, each with its own `index` and `id`. A one-call reply's events
    stay as they are. The parent's script is one reply carrying two `dispatch` calls, both
    `background` true, the architect's reference, briefs with header lines `devpro-dispatch: P1` and
    `devpro-dispatch: P2`; then `Held("parent done")`. The child script is two `Held` replies, which
    the test never releases: `_parent` releases them on its way out. `before = _stores(a0lite.project)`
    is taken before the parent starts.
  - Steps and oracles, in this order:
    1. Wait (`_until`) for the parent's second request. Its two tool messages (`_tool_texts`) each
       name a terminal session (`_session_number`), and the two numbers differ.
    2. Wait for two requests in `provider.child_requests`: both children were asked.
    3. Release `parent done` and take the parent's output. The parent exits 0 while both children
       still run.
    4. The store's new records (`_records(_stores(...) - before)`) hold two launch records. The ids
       of their end records equal their `child_agent_id`s, one end record for each.
  - Why the parent exits at step 3 with no trailing reply. a0lite 0.19.0 settles it:
    - `message --wait` returns `agent.prompt`'s one answer (`$A0/extensions/steer.py:140-141`,
      `$A0/extensions/agent.py:297-315`).
    - A turn ends when a step has no tool calls and `more` joins nothing (`$A0/extensions/agent.py:237-240`).
    - `background.join` adds a completion message only for a background shell no longer busy or
      exited (`$A0/extensions/background.py:15-32`).
    - Both children are still held, so nothing joins. The turn ends on `parent done`, the command
      returns, and `asyncio.run` cancels the rest (`$A0/core/kernel.py:13`).
    - Test 2 needs its trailing `"seen"` because its child ended before `parent done`, so the
      completion message joined that turn.
  - The wrong implementations it fails on: the number taken before the launch capture's await (both
    texts name one session, at step 1); an end recorded only by the task `chat.start` starts, which
    `asyncio.run` cancels at exit (no end record, at step 4). A hook that also records an end a run
    already began is caught by test 1, not this test: test 1's `launches == ends` is read after its
    parent exits, so the hook's second end record would show there.
- Not tested, and the reason for each:
  - The empty running set the hook reports. At exit the dashboard drops the dead pid's state within
    `POLL_SECONDS` whether or not the hook posts, so no read of the column tells the two apart. Only
    `/reload`, which keeps the pid, would, and reaching it needs an interactive a0lite session driven
    from outside, a setup this module does not have. The post is a reviewed line.
  - Finding 1.3 needs `/terminals kill`, a command of an interactive session. The same reason
    applies.
  - Finding 1.4's bound shows only by waiting it out, and no new test waits out a time limit.
  - A cancellation during the launch capture needs an interrupt in the middle of the call.
- Tests 1 to 4 and the module's other tests pass unchanged. Test 4 is not run: no item runs
  `just test-slow` over it (Order).

**Edits to the documents,** each **As it stands** replaced by its **Becomes**, verbatim; line
wrapping is not part of the match:

1. `install/a0lite-entry.md`, the dispatch tool's second paragraph.

   **As it stands:** from "Otherwise the tool takes the lowest terminal session number" through
   "`extensions.background` gives." (lines 52 to 60).

   **Becomes:**

   ```
   Otherwise the tool generates the dispatch's id, a hex token unique to the dispatch, then records
   the launch (*The capture*) and reports the running set (*The bridge*). Then it takes the lowest
   terminal session number above every number `extensions.terminal.shells` holds and calls
   `extensions.terminal.terminal(command=..., session=<number>, background=<background>)` with it,
   nothing awaited between the two: a0lite runs every tool call of one reply at once, and the terminal
   function enters a new session's shell in `shells` before its first await, so each dispatch runs in
   a fresh bash of its own, in the session's working directory, never in a session the model's own
   commands or another dispatch use. Since the call is the terminal tool's own function, the shell,
   the background flag, the status line's count, `/terminals` and an interrupt's Ctrl+C apply to the
   child as to any command the model runs, and a dispatch in the background gets the completion
   message `extensions.background` gives.
   ```

2. `install/a0lite-entry.md`, the whole *The end of a dispatch* paragraph (lines 71 to 79).

   **Becomes:**

   ```
   **The end of a dispatch.** A dispatch ends when its terminal session's command does: `Shell.busy`
   false after `Shell.absorb()`, or `Shell.exited()` not None, the states `extensions.background.ended`
   reads; or when its shell is gone from `extensions.terminal.shells`, as `/terminals kill` leaves it.
   Where that holds as the terminal call returns, the tool records the end and reports before it
   returns. That is the case for a foreground dispatch that finished inside the call. In every other
   case — a dispatch in the background, one still running when the call hands back, one an interrupt
   or a failed launch cut off — a task started through `extensions.chat.start` checks the shell every
   half second, as `extensions.background.wake` does, and records the end and reports once it holds.
   The task reads the shell's state alone and takes none of its output, which the terminal tool and
   the background message hand the model. `extensions.chat.end` cancels that task at exit and before
   `/reload`, which keeps the process, so a hook `@after("extensions.chat.end")`, the place a0lite
   names for releasing what outlives a turn, records the end of every dispatch whose end no run has
   begun to record, and then, where it recorded any, reports an empty running set once. It runs the
   wrapper and posts synchronously, since no event loop runs there, and raises nothing. A dispatch is
   pending from before its launch is recorded until its end's run begins, so exactly one of the tool,
   the task and the hook records and reports its end.
   ```

3. `install/a0lite-entry.md`, *The bridge*.

   **As it stands:** "each report a task started through `extensions.chat.start`, which the tool
   does not await."

   **Becomes:**

   ```
   each report from the tool or its end task posted by a task started through `extensions.chat.start`,
   which the tool does not await; the end hook posts its one report synchronously.
   ```

4. `install/a0lite-entry.md`, *The capture*.

   **As it stands:** "through `asyncio.create_subprocess_exec`:"

   **Becomes:** "through one function that runs it with `subprocess.run` under a time bound, which the
   tool and its end task call in a worker thread (`asyncio.to_thread`) and the end hook calls directly:"

   **As it stands:** "A failed run leaves the dispatch running and never fails the tool call."

   **Becomes:** "A run that outlasts the bound is killed and named the same way. A failed run leaves
   the dispatch running and never fails the tool call."

5. `harness-profiler/the-agents-column.md`, *The a0lite bridge*.

   **As it stands:** "reports from its own `dispatch` tool, and from no hook."

   **Becomes:** "reports from its own `dispatch` tool, and from one hook, on `extensions.chat.end`,
   which reports an empty running set where a dispatch's end was still pending (*The end of a
   dispatch*, there)."

   **As it stands:** "so a0lite's event loop never waits on the post."

   **Becomes:** "so a0lite's event loop never waits on the post; the hook, where no event loop runs,
   posts directly."

6. `a-harness-resource-s-version-claims-testing.md`.

   **As it stands:** "the hooks `extensions.agent.sections`, `extensions.compact.summary` and
   `extensions.tools.title`;"

   **Becomes:** "the hooks `extensions.agent.sections`, `extensions.compact.summary`,
   `extensions.tools.title` and `extensions.chat.end`, which runs at exit and before `/reload`;"

**Constraints:**

- No `await` stands between computing the session number and calling `terminal.terminal`. The end's
  partial, or whatever carries the number to `_end`, is built after the number is taken.
- One function runs the wrapper: `subprocess.run` with `stdin` from the null device, `stdout`
  discarded, `stderr` captured, and `timeout` a module constant of 10 seconds. The tool and `_end`
  call it through `asyncio.to_thread`, and the hook calls it directly. A run past the bound, a
  wrapper that cannot start, and each stderr line are each named through `ui.write(..., error=True)`,
  the message opening `devpro: `. No run raises out of the tool or the hook.
- The hook reads the dispatches still pending from the module's state. A dispatch enters that state
  before its launch capture and leaves it before its end's capture begins, in the tool and in `_end`
  alike, so no end is recorded twice. Whether that state is `running` or a set beside it is the
  coder's call, but `running` still holds exactly the cards the bridge reports.
- Where the launch capture is interrupted, the handler leaves the dispatch pending and re-raises,
  and the hook on `extensions.chat.end` records its end. This is settled.
- The hook posts through `address.post_agent_state`, called directly, no task and no thread. It
  treats a missing address file as `_post` does, silently, and names any other `OSError`.
- The entry imports nothing new but the standard library. No test plugin, patch or setting changes
  a0lite's behavior, and the new test waits out no time limit: each of its polls returns as soon as
  its condition holds.
- No dashboard fixture, module fixture or a0lite installation is added. The new test takes the
  module's existing fixtures.

**Expected failures:**

- Write the stub's change and the new test before any edit to the entry. Then
  `just test -k two_dispatches_of_one_reply` fails at step 1: both tool texts name the same session.
- Make the session-number change alone, then run the same command. It fails at step 4: the store
  holds two launch records and no end record. Observe it before adding the hook.

Neither failure waits out a poll's bound.

**Render footprint:** the copy is `harnesses/resources/a0lite/extensions/devpro.py`. Beyond it, the
a0lite run lists `plugins/devpro/devpro/extensions/devpro.py`. The claude, gemma, opencode and mage
runs list no pair.

**Done-line:** `just format-python` first, then `just test`, then `just lint`, then the five
`render-diff` runs, each listing the footprint above.

### BD2 — A dispatch names a model only where the user named one

**Fixes:** review 2.1 and 2.2. The guide and SPEC sentences below state the same rule in other
words, so they change with it.

**Scope:**

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: `DESCRIPTION`, whose text becomes,
  verbatim, as one string:

  ```
  Start a devpro agent as a child a0lite process. `agent`: the agent's reference, the `name` in its agent file, such as `devpro-architect`. `brief`: the whole brief, its first non-blank line the header line `devpro-dispatch: <target>`. `model` (optional): `<provider>/<model id>`, given only where the user named a model for this dispatch; otherwise leave it out, and the child runs on the model a0lite's saved settings name. `background` (optional): true to go on without waiting; the child's answer then arrives as a message when it ends. The result opens with the terminal session the child runs in; a child still running is waited on, read or ended through the terminal tool with that session. A brief, agent or model out of form is refused, naming what is wrong.
  ```

- `devpro/definitions/skills/guide.py`, the *What the user sees* bullet: "or on one the session
  chooses for that dispatch" becomes "or on one the user names for that dispatch".
- `PROJECT_DOCS/SPEC/rendering.md`: "or on one the session chooses for that dispatch" becomes "or on
  one the user names for that dispatch". On line 101, "a dispatch that chooses one names it in the
  `dispatch`" becomes "a dispatch on a model the user names names it in the `dispatch`". The line
  keeps its opening, "a0lite reads no model per agent", and its indent, which BD7 corrects.
- `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md:117`: "where the dispatch chooses the child's
  model" becomes "where the user named the child's model".

**Facts:**

- `grep -n -E '^DESCRIPTION = |saved settings name|naming what"' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  → `35:`, `39:`, `42:` before BD1, which moves them. The constant's text runs from line 36 to line 43.
- `grep -n 'or on one the session chooses for that dispatch' devpro/definitions/skills/guide.py PROJECT_DOCS/SPEC/rendering.md`
  → `devpro/definitions/skills/guide.py:398:` and `PROJECT_DOCS/SPEC/rendering.md:108:`. The guide's
  sentence opens on line 397 ("under a0lite devpro names no step-down model"), and SPEC's on line 107.
- `git grep -n -i -E 'chooses (one|the child)' -- PROJECT_DOCS devpro/definitions` →
  `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md:117:` and `PROJECT_DOCS/SPEC/rendering.md:101:`.
  After the edits the same search returns nothing; the report quotes it.
- No test reads the description's text or any of these sentences:
  `git grep -n -E 'saved settings name|session chooses' -- tests devtools` → nothing.
- The guide body is an f-string. The new words hold no brace.

**Reference search:** no name or signature changes.

**Tests:** none. The description and the two sentences are prose no test reads, and the done-line's
`just test` confirms no existing test breaks.

**Expected failure:** none.

**Render footprint:** the copies are `harnesses/resources/a0lite/extensions/devpro.py` and
`definitions/skills/guide.py`. Beyond them:

- the a0lite run lists `plugins/devpro/devpro/extensions/devpro.py`;
- every run lists the guide's `references/using.md`: under claude and gemma at
  `skills/devpro/skills/guide/references/using.md`, under opencode at `plugins/devpro/skills/…`,
  under mage at `skills/…`, and under a0lite at `plugins/devpro/devpro/skills/…`.

The report quotes the rendered description from the a0lite after-slot's entry, and the changed guide
sentence from the claude after-slot.

**Done-line:** `just format-python` first, then `just test`, then `just lint`, then the five
`render-diff` runs, each listing the footprint above.

### BD3 — The never-block wrapper is one helper, and the capture's tests read their own oracles

**Fixes:** review 6.1, 6.2, 6.3, 6.4 and 6.5.

**Scope:**

- `devpro/profiler/cli.py`: `run`'s `capture`, `report` and `dispatch` branches each call one new
  helper that sends console logging to stderr, silences stdout, runs the branch's work, logs any
  exception at `ERROR` and returns 0. The comment above the branches stays one statement of the
  contract.
- `devpro/profiler/capture.py`: `session_file` raises `ValueError`, naming the harness, for a harness
  `values.TRACE_HARNESSES` does not name.
- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: `dispatch`'s refusal condition reads
  `failures` alone. `target`'s type is narrowed for the code after it without that condition.
- `tests/install/test_a0lite_entry.py`: `test_a_dispatch_out_of_form_is_refused_naming_why` takes
  the `status_plan` fixture.
- `tests/profiler/test_profiler.py`:
  - `test_a_dispatch_run_it_cannot_make_records_nothing`: its two cases matched by substring;
  - `test_an_a0lite_launch_record_is_a_dispatch`: `"v": 6` becomes `SCHEMA_VERSION`, imported from
    `devpro.profiler.values`;
  - `test_a_store_path_for_an_unknown_harness_is_refused`, new, placed after
    `test_a_background_start_for_no_package_row_writes_no_note`.

**Facts:**

- `grep -n -E 'if command == "(capture|report|dispatch)"|nothing (recorded|reported)"|never-block contract' devpro/profiler/cli.py`
  → `133:`, `136:`, `142:`, `144:`, `156:`, `158:`, `164:`. Each branch logs
  `<command>: <type>: <error>: nothing recorded`, `report`'s `nothing reported`. `report` takes
  `taken_at` before it reads stdin.
- `grep -n -E '^def session_file|^TRACE_HARNESSES' devpro/profiler/capture.py devpro/profiler/values.py`
  → `devpro/profiler/capture.py:309:`, `devpro/profiler/values.py:25:`. `capture` passes the harness
  from argv, `"unknown"` where none is given (`grep -n 'rest\[0\] if rest else "unknown"' devpro/profiler/cli.py`
  → `140:`).
- `grep -n -E 'if target is None or failures' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  → `133:` before BD1.
- `grep -n -E '^def test_a_dispatch_out_of_form|"P9" not in second' tests/install/test_a0lite_entry.py`
  → `413:`, `431:` before BD1. The test takes `a0lite` and `provider` alone.
- `grep -n -E 'the following arguments are required|"v": 6|^from devpro.profiler' tests/profiler/test_profiler.py`
  → `7:`, `8:`, `9:`, `10:`, `11:`, `86:`, `159:`. Each case of the dispatch test compares the log
  record and stderr against one whole string. `expect_one` is `tests/logcheck.py:68:`.
- `grep -n '^SCHEMA_VERSION' devpro/profiler/values.py` → `18:SCHEMA_VERSION = 6`.

**Reference search:**

- `session_file` keeps its signature. Its callers are `git grep -n -w session_file -- devpro tests devtools`
  → `devpro/profiler/capture.py:309:`, `:350:`, `:368:`. Both callers pass a harness the code
  already holds, so only the `capture` verb run by hand with an unknown harness meets the new refusal.
- The new test's name is free: `git grep -n unknown_harness_is_refused -- tests` → nothing.

**Tests:**

**CODE:** one helper holds the never-block contract the three branches keep, with their logged
lines unchanged. `session_file` refuses a store name no harness owns. The refusal's condition and
one schema literal in a test are tidied.

**TEST:**

- Changes `test_a_dispatch_out_of_form_is_refused_naming_why`: it takes `status_plan`, so its
  oracle that the refusal does not name `P9` holds whatever ran before it. It fails on a refusal that
  judges the target against the status table (SPEC Plan Status Form: the target is not judged).
- Changes `test_a_dispatch_run_it_cannot_make_records_nothing`: each case gives the substrings its
  failure must hold, and the test finds the one `ERROR` record holding them all through
  `expect_one`, and checks stderr is one line holding them all. The first case's substrings are
  `dispatch: ValueError`, `--session`, `--id`, `--agent`, `--target` and `nothing recorded`. The
  second's are `dispatch: ValueError`, `'opencode'` and `nothing recorded`. It fails on a run that
  records, or that does not name a missing option. It no longer fails on argparse's wording.
- New, `test_a_store_path_for_an_unknown_harness_is_refused`, a unit test of `session_file`'s
  interface. Its setup is `tmp_path` alone. `session_file(tmp_path, "s", harness="../outside")` raises
  `ValueError` whose message holds `../outside`. The oracle is `values.TRACE_HARNESSES`, which does
  not name it. It fails on today's code, which returns a path outside the store's directory.
- `test_an_a0lite_launch_record_is_a_dispatch`: the literal becomes `SCHEMA_VERSION`, and what the
  test shows does not change.
- The helper keeps behavior. `test_failed_capture_is_named_on_stderr` and the dispatch tests pin the
  logged lines and stay as this entry gives them.

**Expected failure:** write the new unit test before editing `session_file`. Then
`just test -k unknown_harness_is_refused` fails: `session_file` raises nothing. Observe it before
adding the check.

**Constraints:**

- The three logged lines stay as they are, word for word.
- `report`'s `taken_at` is still taken before stdin is read, and `report.py` is still imported only
  in the `report` branch.
- The `gate` branch keeps its own contract and does not use the helper.

**Render footprint:** the copies are `harnesses/resources/a0lite/extensions/devpro.py`,
`profiler/cli.py` and `profiler/capture.py`. Beyond them, the a0lite run lists
`plugins/devpro/devpro/extensions/devpro.py`. The claude, gemma, opencode and mage runs list no pair.

**Done-line:** `just format-python` first, then `just test`, then `just lint`, then the five
`render-diff` runs, each listing the footprint above.

### BD4 — The profiler modules' docstrings and comment name the a0lite entry

**Fixes:** review 4.8.

**Scope:**

- `devpro/profiler/values.py` and `devpro/profiler/address.py`, each module docstring, which gains
  one statement: the a0lite plugin entry imports this module by relative path, from the plugin's
  installed copy, where no `devpro.*` import resolves. So the module imports the standard library
  alone, and an absolute `devpro.*` import in it fails the entry's import, and with it every hook the
  entry registers. `address.py`'s existing sentence naming its importers stays true as it stands.
- `devpro/profiler/__init__.py`, the package docstring: `capture` also builds the dispatch records of
  the a0lite plugin entry, `cli` parses the `dispatch` subcommand, `report` stays the claude bridge,
  and `address` is read by the dashboard's server, the claude bridge (`report`) and the a0lite plugin
  entry.
- `devpro/profiler/read.py`: the comment on `Dispatch.id`, which names a0lite's id beside the
  opencode and claude ones: `child_agent_id`'s, as under claude.

**Facts:**

- `sed -n 1,5p devpro/profiler/values.py` and `sed -n 1,3p devpro/profiler/address.py`: the two
  docstrings, neither naming the a0lite entry.
- `grep -n -E 'the claude bridge|the bridge and the dashboard' devpro/profiler/__init__.py`
  → `8:`, `11:`. No line of the docstring names the dispatch records or the `dispatch` subcommand.
- `grep -n "the dispatch's identifier" devpro/profiler/read.py` → `146:`, naming the opencode and
  claude ids alone.
- Neither module imports beyond the standard library:
  `grep -n -E '^(import|from)' devpro/profiler/values.py devpro/profiler/address.py` → standard
  library modules only.

**Reference search:** no name or signature changes.

**Tests:** none. Docstrings and a comment, and the done-line's `just test` confirms no test breaks.

**Expected failure:** none.

**Done-line:** `just format-python` first, then `just test`, then `just lint`.

### BD5 — The profiler skill and the guide state what an a0lite session needs and gets

**Fixes:** review 3.1 and 3.2. SPEC's requirements item states the guide bullet's claim, so it
changes with it.

**Scope:** each edit is the text below, verbatim.

- `devpro/definitions/skills/profiler.py`, the paragraph opening "Where the plain tree prints the
  column header alone": after its last sentence, which ends "and the next install renames it.", and
  before the body's closing quotes, add:

  ```
  Under a0lite the plugin entry records a session's dispatches alone, so a session that has dispatched nothing has no trace yet, and nothing needs initializing: say so and stop.
  ```

- `devpro/definitions/skills/guide.py`, the *Requirements* bullet opening "For the
  `{clauses.ref(name="profiler")}` skill's recording". Its whole text becomes:

  ```
  - For the `{clauses.ref(name="profiler")}` skill's recording, a claude, opencode or a0lite project
    install, and nothing beyond what that install delivers; an a0lite install has nothing to
    initialize, and records a session's dispatches alone, each one's launch and end. Under any other
    harness nothing records a session; the skill and the installation's wrapper still ship.
  ```

- `PROJECT_DOCS/SPEC/guide-and-readme.md`, the requirements item. **As it stands:** "`profiler`
  skill's recording of a claude or opencode project install, which needs no more than what delivers
  it (Shipped files, the activity profiler), and records nothing under any other harness;"
  **Becomes:** "`profiler` skill's recording of a claude, opencode or a0lite project install, which
  needs no more than what delivers it (Shipped files, the activity profiler), and records nothing
  under any other harness;"

**Facts:**

- `grep -n -E 'No traces in|the next install renames it' devpro/definitions/skills/profiler.py`
  → `79:`, `85:`. The paragraph's branches name claude and opencode alone.
- `grep -n -E 'skill.s recording of a claude or opencode project install|Under any other harness nothing records' devpro/definitions/skills/guide.py`
  → `74:`, `76:`. The bullet runs from line 74 to line 77.
- `grep -n "recording of a claude or opencode project install" PROJECT_DOCS/SPEC/guide-and-readme.md`
  → `48:`. The item runs from line 45 to line 50.
- Both bodies are f-strings. The new text holds braces only in the `clauses.ref` call that stands
  today.
- No test pins the old text:
  `git grep -n -E 'nothing records a session|No traces in|has dispatched nothing' -- tests devtools`
  → nothing.

**Reference search:** no name or signature changes.

**Tests:** none. Prose no test reads, and the done-line's `just test` confirms no test breaks.

**Expected failure:** none.

**Render footprint:** the copies are `definitions/skills/guide.py` and
`definitions/skills/profiler.py`. Beyond them, every run lists the guide's
`references/installing.md` and the profiler skill's `SKILL.md`: under claude and gemma at
`skills/devpro/skills/guide/references/installing.md` and `skills/devpro/skills/profiler/SKILL.md`;
under opencode at `plugins/devpro/skills/…`; under mage at `skills/…`; under a0lite at
`plugins/devpro/devpro/skills/…`. The report quotes the changed text from the claude and a0lite
after-slots.

**Done-line:** `just format-python` first, then `just test`, then `just lint`, then the five
`render-diff` runs, each listing the footprint above.

### BD6 — `just test-slow` collects both test roots, and the test environment has one spelling

**Fixes:** review 5.1, 5.2, 5.3 and 5.4.

**Scope:**

- `justfile`:
  - `test-slow`: pytest over `tests/` and `devtools/tests/`, as `test.sh` gives it; its comment,
    which stops saying `tests/` alone;
  - one spelling of the test environment that both `test-slow` and `test.sh` take (Constraints);
  - `test`'s comment gains one sentence: a `-m` among the arguments replaces `addopts`' `not slow`,
    so slow tests run;
  - `lint`'s comment: the reasons for the a0lite pass's mypy flags, and the account of the linked
    layout, leave it. It keeps one clause naming `_lint-a0lite-entry` as the pass that checks the
    entry under Python 3.12, a0lite's floor.
- `devtools/scripts/test.sh`: takes the environment from the recipe.
- `devtools/scripts/_lint-a0lite-entry.sh`: its header gains the reasons the `lint` comment loses:
  why each of `--no-site-packages`, `--follow-imports=silent`, `--allow-untyped-decorators` and
  `--python-version=3.12` is set, and why `MYPYPATH` holds a0lite's folder.

**Facts:**

- `grep -n -E '^test \*pytest_args|^test-slow \*pytest_args|^lint:|^_lint-a0lite-entry:' justfile` →
  `205:`, `212:`, `247:`, `264:`. `test-slow`'s body is lines 213 and 214. `lint`'s comment runs from
  line 229 to line 245. Lines 236 to 242 hold the pass's account and the flags' reasons.
- `git grep -n -E 'devpro-temp/tmp' -- justfile devtools/scripts` → `devtools/scripts/test.sh:11:`,
  `justfile:213:`, `justfile:214:`: the scratch path, spelled twice.
- `grep -n -E 'PYTHONPATH=|/tests"' devtools/scripts/test.sh justfile | grep -E 'test.sh|:21[34]:'`
  → `devtools/scripts/test.sh:15:`, `:16:` and `justfile:214:`: pytest's `PYTHONPATH` and roots,
  spelled in both.
- `sed -n 1,6p devtools/scripts/_lint-a0lite-entry.sh`: the header states the layout and nothing of
  the flags.
- `grep -n -E '^addopts' pyproject.toml` → `74:addopts = ["-ra", "-m", "not slow"]`.
- `git grep -n -E 'pytest\.mark\.slow' -- devtools/tests` → nothing: no slow test stands there yet.

**Reference search:** `test.sh`'s environment changes. Its one caller is the `test` recipe:
`git grep -n 'test.sh' -- justfile devtools` → `justfile:206:`, the recipe's body, and `justfile:209:`,
`test-slow`'s comment.

**Tests:** none tracked. A temporary probe checks the roots:

- Before editing `test-slow`, add `devtools/tests/test_slow_probe.py`, holding one passing test named
  `test_slow_probe`, marked `slow`.
- Delete the probe after the done-line's `just test` (`git status --short -- devtools/tests` lists no
  probe).

**Expected failure:** with the probe standing and `test-slow` unchanged, `just test-slow -k slow_probe`
selects no test: pytest reports no test run and exits 5. Quote its summary line. After the change the
same command reports `1 passed`; quote that line too. `-k` deselects test 4, so neither run waits out
a0lite's limit.

**Constraints:**

- The scratch `TMPDIR` path, the `PYTHONPATH` pytest takes and the two test roots each have one
  spelling, which both `test-slow` and `test.sh` take. Whether that is a justfile variable passed to
  both, or one small script both run for pytest, is the coder's call.
- `test.sh` still exports `TMPDIR` for bun as well as pytest, and `test-slow` still runs pytest
  under it. CONVENTIONS' scratch leaf says both point `TMPDIR` at `.devpro-temp/tmp/`, and that stays
  true.
- `test-slow` still runs pytest alone, with no bun, `check-links` or `check-wheel` step, and depends
  on `_venv` alone. `addopts` stays the one place `slow` is deselected.
- The `lint` recipe's commands do not change. `_lint-a0lite-entry.sh`'s commands do not change, only
  its header.

**Done-line:** `just lint`; then `just test`, the probe standing, its pytest summary counting the
probe deselected; then delete the probe.

### BD7 — The project documents left stale or malformed

**Fixes:** review 4.1, 4.2, 4.3, 4.4, 4.5, 4.6 and 4.7.

**Scope:** each edit below, verbatim; line wrapping is not part of the match.

1. `PROJECT_DOCS/ARCHITECTURE/entry-point.md`: the line
   `    - [The opencode capture](harness-profiler/the-opencode-capture.md)` loses two of its four
   leading spaces, so it stands at its neighbors' depth.
2. `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`:
   - "Every session's store carries its operational context," becomes "Every claude and opencode
     session's store carries its operational context,". After that sentence, which ends "the
     session's is the first it holds.", add: "An a0lite session's store, which records its dispatches
     alone, carries none."
   - "opencode's periwinkle, claude's coral." becomes "opencode's periwinkle, claude's coral, and
     a0lite's lavender, the highlight color of a0lite's own screen."
3. `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`:
   - In the `profiler/` line, "run as the `profiler` verb's `capture`, `gate`, `report`, `tree` and
     `init`" becomes "run as the `profiler` verb's `capture`, `dispatch`, `gate`, `report`, `tree` and
     `init`". After "the board panel's routes a bridge posts to;" add: "`address.py` and `values.py`,
     which the a0lite plugin entry imports by relative path from the installed copy (Install, a0lite
     entry), import nothing of the package, and neither do `profiler/__init__.py` and
     `devpro/__init__.py`, which that import runs;"
   - The sentence "`just test` is one full run: pytest over `tests/` and `devtools/tests/`, `bun test
     tests`, `just check-links` and `just check-wheel`; extra arguments go to pytest." becomes:

     ```
     `just test` is one full run: pytest over `tests/` and `devtools/tests/`, every test marked `slow`
     deselected by `pyproject.toml`'s `addopts`, then `bun test tests`, `just check-links` and
     `just check-wheel`; extra arguments go to pytest, and a `-m` among them replaces that
     deselection. `just test-slow` runs pytest alone over the same two paths, the tests marked `slow`
     and no others, under the `TMPDIR` and `PYTHONPATH` `just test` gives pytest.
     ```

4. `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`: "read from either `.profiler-claude/` or
   `.profiler-opencode/` under `.devpro-temp/`, the two stores `devpro profiler tree` walks" becomes
   "read from `.profiler-claude/`, `.profiler-opencode/` or `.profiler-a0lite/` under `.devpro-temp/`,
   every store `devpro profiler tree` walks".
5. `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md`: after
   "and under opencode the launch acknowledgment" add ", and under a0lite the plugin entry's `Agent`
   launch record".
6. Each of these lines loses the extra indent, standing at its neighbors' two spaces, or four in
   the guide's nested item:
   - `PROJECT_DOCS/SPEC/plan-status-form.md`, the lines opening "follow-up message carries no header
     line." and "it names as well; under claude a follow-up writes none.": four spaces become two;
   - `PROJECT_DOCS/SPEC/rendering.md`, the line opening "a0lite reads no model per agent": four spaces
     become two;
   - `PROJECT_DOCS/SPEC/guide-and-readme.md`, the line opening "refused; that the profiler records":
     eight spaces become four.
7. `PROJECT_DOCS/CONVENTIONS/planning-and-execution/slow-tests-run-on-request.md`: "or that waits out
   a time limit of the host harness it runs under" becomes "or that waits out a time limit of a
   harness it drives".

**Facts:**

- `grep -n -E '^ +- \[(What does not exist|The opencode capture|The a0lite capture)\]' PROJECT_DOCS/ARCHITECTURE/entry-point.md`
  → `32:` and `34:` at two spaces, `33:` at four.
- `grep -n -E "Every session's store carries|opencode's periwinkle, claude's coral" PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`
  → `229:`, `245:`; the first sentence ends on line 231. `grep -n -- '--harness-a0lite: ' devpro/kanban/assets/board.css` →
  `51:  --harness-a0lite: #b4befe;`, and `grep -n '"highlight": "38;2;180;190;254"' $A0/core/ui.py`
  → `18:`: that color is a0lite's highlight.
- The operational-context stamp is written by the claude capture and the opencode plugin alone:
  `git grep -n -E 'session_stamp\(' -- devpro` → `devpro/profiler/capture.py:324:` (the definition)
  and `:353:` (in `capture`, on `SessionStart`), and `grep -n 'the operational-context stamp' devpro/harnesses/resources/opencode/profiler.ts`
  → `450:`. The a0lite dispatch records carry none:
  `sed -n 276,315p devpro/profiler/capture.py | grep -c -E '"plan"|"directives"'` → `0`, and
  `record_dispatch` calls no `session_stamp`.
- `grep -n -E "verb's .capture., .gate.|^.just test. is one full run" PROJECT_DOCS/ARCHITECTURE/repo-layout.md`
  → `16:`, `60:`. The full-run sentence ends on line 61.
- `grep -n -E '^(import|from)' devpro/__init__.py devpro/profiler/__init__.py` →
  `devpro/__init__.py:69:import sys` alone.
- `grep -n -E '^(import|from)' devpro/profiler/values.py devpro/profiler/address.py` → standard
  library modules only, as BD4 also checks.
- `grep -n 'the two stores' PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` → `73:`.
- `grep -n 'under opencode the launch acknowledgment' PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md`
  → `37:`.
- `grep -n -E '^    (follow-up message carries|it names as well; under claude)' PROJECT_DOCS/SPEC/plan-status-form.md`
  → `79:`, `91:`. `grep -n -E '^    a0lite reads no model per agent' PROJECT_DOCS/SPEC/rendering.md`
  → `101:`. `grep -n -E '^        refused; that the profiler records' PROJECT_DOCS/SPEC/guide-and-readme.md`
  → `41:`.
- `grep -n 'the host harness it runs' PROJECT_DOCS/CONVENTIONS/planning-and-execution/slow-tests-run-on-request.md`
  → `3:`.
- `just test-slow` as BD6 leaves it: `grep -n -A3 '^test-slow' justfile` shows pytest over both
  roots.

**Application:** after the edits, search the document set for the replaced wordings and for the
same claims in other words:
`git grep -n -i -E "two stores|either .\.profiler-claude|every session's store|host harness it runs|periwinkle, claude's coral\.|is one full run" -- PROJECT_DOCS`.
Read each hit. Report every statement still false, by file and line, and edit none of them.

**Expected failure:** none.

**Done-line:** `just check-links`.
