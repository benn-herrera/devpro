# Remove cold reads and default a0lite dispatch to background

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md): devpro no longer ships a
cold-read runner, a cold-read step in its development process, or harness surface for either, and
a0lite dispatch runs in the background unless the caller sets `background` false. It applies the
design's SPEC and ARCHITECTURE deltas, removes the cold-read code and tests, changes the a0lite
dispatch default and its tests, and cleans the two cold-read references from the parked Codex
harness research. No release package.

## Execution frame

- **Sequence.** `P1 -> P2 -> P3 -> P4 -> P4b -> P5 -> B1 -> B2`, one dispatch at a time. P1 lands the
  contract first. P2, P3 and P4b share the one Python build and test tree, so P4b runs after P3. P4
  depends on nothing and is sequenced between P3 and P4b only to keep the tree serial. No package runs
  beside another; the concurrent-dispatch cap is 4. P5 depends on P1-P4b landed.
- **One commit per package.** Stage only the package's paths and its status row. A missing status row
  is corrected in the commit immediately after, never by a second closing commit. The owner's
  existing `ROADMAP.md` modification, which removes the cold-read ticket, is preserved: no package
  stages, edits, redoes or reverts it.
- **Checkpoint gate.** [The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md) binds
  it: `command just test`, then `command just lint`, then `command just sweep-python`, once before a
  checkpoint commit, never between edits; read the sweep's candidates and state which pairs are one
  idea. P2, P3 and P4b name the full gate as their done-line. The final landing gate runs over the last
  landing commit, its output the logs under `.devpro-temp/<job>-<target>.log`.
- **Reference retake.** After accepting P2, P3 and P4b, each of which changes what an install copies
  or renders, run `command just retake-reference` ([Reference retakes follow
  acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
  It is not a done-line or gate member.
- **Runner targets.** `command grep -nE '^(render|retake-reference|check-links|test|lint|sweep-python|check-roadmap|dev-check-plan|dev-check-design|dev-check-design-deltas-applied)( |:)([^=]|$)' justfile`
  finds `render` 136, `retake-reference` 148, `check-links` 179, `test` 209, `lint` 243,
  `sweep-python` 315, `check-roadmap` 381, `dev-check-plan` 392, `dev-check-design` 396 and
  `dev-check-design-deltas-applied` 400. `command just test` forwards pytest arguments. No needed
  target is missing. `command just test-slow` is no done-line or gate member.
- **Terms.** `command git grep -n -F 'plan size limit:' -- '*CONVENTIONS*'` returns nothing: the limit
  is the skill's default, 800 lines, and this plan is below it. The checkpoint gate is bound in *The
  gates*.
- **Scope guard.** No package edits `ACTIVE_DESIGN.md`, `ROADMAP.md`, a root pointer file, or parked
  research other than P4's one file. No package stages or commits `rendered/`, the gitignored build
  output that `command just render` and `command just retake-reference` write. No package creates or
  edits `ACTIVE_PLAN_STATUS.md`; the dispatching session owns it. A test failing on behavior its package
  does not state it changes is reported as a finding, never edited to pass.
- **No permanent absence test.** The owner ruled out a permanent test asserting the absence of
  cold-read text. P3's two one-off sweeps are the only such verification.

## Package index

| ID | Title | Rating | Lifetime |
|---|---|---|---|
| P1 | Apply the design's SPEC and ARCHITECTURE deltas | mechanical | persistent |
| P2 | Remove the cold-read shipped package and its install wiring | mechanical | shipped |
| P3 | Remove the cold-read rendering surface and definition text | mechanical | shipped |
| P4 | Remove cold-read references from the Codex harness research | mechanical | persistent |
| P4b | Default a0lite dispatch to background | mechanical | shipped |
| P5 | Post-plan review | expert | persistent |
| B1 | Post-plan burndown drafting | expert | persistent |
| B2 | Cover the profiler deco script in Packaging | mechanical | persistent |

## Packages

### P1 Apply the design's SPEC and ARCHITECTURE deltas

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** none.

**Design entries.** Apply each pair verbatim, its links as the passage spells them:

- `## SPEC delta`: [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md) (three pairs),
  [Install destination](PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md),
  [Plugins](PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md),
  [Surfaces and layout](PROJECT_DOCS/SPEC/deployed-surfaces/surfaces-and-layout.md),
  [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md).
- `## ARCHITECTURE delta`: [Plugins](PROJECT_DOCS/ARCHITECTURE/install/plugins.md),
  [Renders and copies](PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md),
  [Packaging](PROJECT_DOCS/ARCHITECTURE/packaging.md),
  [Repo Layout](PROJECT_DOCS/ARCHITECTURE/repo-layout.md),
  [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md),
  [Harnesses and families](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md),
  [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md),
  [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md).

**Scope.** One commit touching only the thirteen target leaves those entries link. No code, test or
CONVENTIONS file, and no Contents line: every target already exists.

**Checkable facts.**

- `command just dev-check-design` reports `design checked: /Users/benn/projects/devpro/ACTIVE_DESIGN.md,
  entries: 19, problems: 0`: every entry's from passage matches its target before this package.
- `command git ls-files -- PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md
  PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md
  PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md
  PROJECT_DOCS/SPEC/deployed-surfaces/surfaces-and-layout.md
  PROJECT_DOCS/SPEC/guide-and-readme.md PROJECT_DOCS/ARCHITECTURE/install/plugins.md
  PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md
  PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md PROJECT_DOCS/ARCHITECTURE/packaging.md
  PROJECT_DOCS/ARCHITECTURE/repo-layout.md PROJECT_DOCS/ARCHITECTURE/subsystem-map.md
  PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md
  PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md` lists all thirteen.
- `pyproject.toml` already lists `profiler/deco.js` in `[tool.setuptools.package-data]`, so the
  Packaging entry's becomes text is true once `development-tools/**/*` goes in P2.

**Tests.** None: a document-only package.

**Done-line.** `command just dev-check-design-deltas-applied`, then `command just check-links`, each
once at the package's end; both pass. The delta check reports `pairs: 15, landed: 15, pending: 0, drifted: 0,
conflicting: 0, problems: 0`. Then, per [A delta application ends by searching the doc
set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md),
run `command git grep -n -i -E 'cold[-_ ]read|development scripts|development-tools' -- PROJECT_DOCS`
and read every hit. Expected: no hits, exit 1. A hit is a statement the deltas leave false: report it
to the session before committing; the commit waits for the session's answer and carries any fix the
session adds to this scope.

### P2 Remove the cold-read shipped package and its install wiring

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P1.

**Design entries.** The Code delta's
[Plugins](PROJECT_DOCS/ARCHITECTURE/install/plugins.md), its **CODE:** and **TEST:** parts, and
[Repo Layout](PROJECT_DOCS/ARCHITECTURE/repo-layout.md), its **CODE:** part, whose **TEST:** is none.

**Scope.** One commit touching only:

- `devpro/install/install.py`: delete the `DEVELOPMENT_SCRIPTS_PACKAGE` constant and its comment,
  the `ShippedPackage("development-tools", DEVELOPMENT_SCRIPTS_PACKAGE, "development")` row, and the
  module-docstring phrase `the development scripts inside the development skill's directory, and`.
  Keep the generic `ShippedPackage` machinery: the runner-snippets, devpro-copy and kb-tools rows
  still use it.
- `devpro/development-tools/cold-read.sh`: delete it and its now-empty directory.
- `devpro/__init__.py`: remove the docstring line `    development-tools/ the development
  component's shipped scripts`.
- `pyproject.toml`: remove `"development-tools/**/*",` from `[tool.setuptools.package-data]`.
- `tests/install/test_install.py`: change `test_mage_install_keeps_the_agents_file_and_removes_a_stray`
  as its design **TEST:** part directs: both installs run with `--components=kbase`; replace the
  assertion that `skills/development/scripts/cold-read.sh` is a file with
  `assert not (plugin / "skills" / "development" / "scripts").exists()`, and add
  `assert (plugin / "skills" / "kbase" / "kb-tools" / "runner-snippets" / "kb.just").is_file()`.

**Checkable facts.**

- `command git grep -n -E 'DEVELOPMENT_SCRIPTS_PACKAGE|development-tools|development scripts' --
  devpro tests pyproject.toml` finds `devpro/install/install.py:15,87,88,120`, `devpro/__init__.py:39`
  and `pyproject.toml:45`, all this package's, and `devpro/definitions/skills/guide.py:129`, which
  P3's *Global setup* edit removes: every site is assigned.
- `command git grep -n 'cold-read\.sh' -- devpro tests` finds
  `devpro/development-tools/cold-read.sh:4` and `tests/install/test_install.py:621`, both this
  package's, and `devpro/harness.py:112,123` and `devpro/harnesses/mage.py:53`, both P3's. Every
  holder is assigned.
- `command git grep -n -E 'SHIPPED_PACKAGES|ShippedPackage' -- devpro tests` finds `devpro/install/install.py`
  lines 91, 119-128, 221, 410, 414 and 493, and `tests/install/test_install.py` lines 16 and 571.
  Line 571 reads the `runner-snippets` row, which stays; no signature, type or test double changes.
- `command git ls-files devpro/development-tools` lists only `cold-read.sh`, so the directory goes with it.
- `command grep -n 'def test_mage_install_keeps_the_agents_file_and_removes_a_stray' tests/install/test_install.py`
  finds line 605. The test uses `tmp_path`, `monkeypatch` and the `run_verb` fixture
  (`tests/conftest.py:81`), under the install suite's autouse `scratch_home` fixture
  (`tests/install/conftest.py`), and runs the real `install` verb into `tmp_path` with no mocks; the
  installed tree is the oracle. `test_include_lines_report_only_a_line_naming_another_tree`
  (`tests/install/test_install.py:570`) is the other reader of `SHIPPED_PACKAGES` and stays green.
- `command find devpro/kb-tools -type f` lists `runner-snippets/kb.just` and `runner-snippets/kb.mk`, so the
  new kb-tools assertion names a file a `--components=kbase` install ships.

**Required pre-completion failure.** After the test edit and before the `install.py`, `pyproject.toml`
and script edits, run `command just test tests/install/test_install.py -k
mage_install_keeps_the_agents_file_and_removes_a_stray`. It must fail at
`assert not (plugin / "skills" / "development" / "scripts").exists()`, because the current install
still writes `cold-read.sh`. Then complete the edits.

**Done-line.** Stage this package's paths first, including the deletion and `pyproject.toml`, then run
the full checkpoint gate in order, each once: `command just test`, then `command just lint`, then
`command just sweep-python`; all pass, and the sweep's candidates are read with each pair judged one
idea or not. Staging first is required by *The gates*: `check-wheel`, the last step of
`command just test`, compares the wheel's package data with
`command git ls-files --cached --others --exclude-standard`, so an unstaged package-data deletion
fails it.

### P3 Remove the cold-read rendering surface and definition text

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P2.

**Design entries.** The Code delta's
[Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md), its **CODE:** and **TEST:** parts,
[Harnesses and families](PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md), its
**CODE:** part, whose **TEST:** is none, and
[Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md), its **CODE:** part, whose
**TEST:** is none.

**Scope.** One commit touching only:

- `devpro/harness.py`: delete `COLD_READ_SCRIPT_RULE` and its docstring, and the
  `Harness.cold_read_rule` field.
- `devpro/harnesses/claude.py`, `devpro/harnesses/opencode.py`: drop the `COLD_READ_SCRIPT_RULE`
  import and the `cold_read_rule=` value. `devpro/harnesses/a0lite.py`: delete `_COLD_READ_RULE` and
  its field value. `devpro/harnesses/mage.py`: delete the `cold_read_rule=` value and its comment.
- `devpro/clauses.py`: delete `COLD_READ_RULE`. `devpro/vocabulary.py`: delete
  `OptionalHarnessText.COLD_READ_RULE`.
- `devpro/definitions/skills/development/project_documents.py`: delete the `## Cold reads` section
  and the then-unused `from devpro import clauses`; in *Writing the first set*, steps 2, 3 and 4
  become `Write THESIS.md with the user, from the project's breakdown into pieces.`,
  `Write SPEC.md against THESIS.md.`, and `Write ARCHITECTURE.md against both.`; in *Recovering a
  drifted set*, the first bullet's second sentence becomes `Revise each as one document, top down,
  against the accepted ones above it; then dice them back over the originals.`, and the second
  bullet becomes `Within a document, settle one kind of fault at a time, in the order *Full review*
  lists. Each finding waits for its turn.`
- `devpro/definitions/skills/guide.py`: *Global setup* reads `with no kb-tools package and no include
  line`; delete the `## Cold reads` section; *Getting started* reads `The session first lists each
  concept and the one term for it, for the user to accept; then each document, accepted before the
  next.`
- `devpro/definitions/agents/architect.py`: remove `cold-reads project documents, ` from the
  description, leaving `acceptance criteria), and reviews implementations for structural
  correctness.`, and delete the `**Cold read**` dispatch bullet.
- `tests/render/test_render.py`: delete `test_the_cold_read_list_renders_under_every_harness` and its
  helper `_project_documents_lines`, as the design **TEST:** part directs.

**Checkable facts.**

- `command git grep -n -E 'cold_read_rule|COLD_READ_RULE|COLD_READ_SCRIPT_RULE' -- devpro tests`
  finds `devpro/clauses.py:39`, `devpro/harness.py:110-123,218`, `devpro/harnesses/a0lite.py:30-33,84`,
  `devpro/harnesses/claude.py:9,170`, `devpro/harnesses/mage.py:53-58`,
  `devpro/harnesses/opencode.py:11,113-115`, `devpro/vocabulary.py:104` and
  `devpro/definitions/skills/development/project_documents.py:106`. Every hit is in scope; no test
  references the field or constants, and no test double changes.
- `command git grep -n -i -E 'cold[-_ ]read' -- devpro tests` is the comprehensive source search, and
  every hit is assigned: P2 takes `devpro/development-tools/cold-read.sh`,
  `devpro/install/install.py:87` and `tests/install/test_install.py:621`; this package takes
  `devpro/clauses.py:39`, `devpro/harness.py:110-123,218`, `devpro/harnesses/a0lite.py:30-33,84`,
  `devpro/harnesses/claude.py:9,170`, `devpro/harnesses/mage.py:53-57`,
  `devpro/harnesses/opencode.py:11,113-114`, `devpro/vocabulary.py:104`,
  `devpro/definitions/skills/development/project_documents.py:100,106,126-128,166`,
  `devpro/definitions/skills/guide.py:214,217,323`, `devpro/definitions/agents/architect.py:13,87-88`
  and `tests/render/test_render.py:116`. No cold-read source site is left unassigned.
- `command git grep -n 'OptionalHarnessText' -- devpro tests` finds `devpro/harness.py:32,234-254,309`,
  `devpro/render.py:31,206,218` and `devpro/vocabulary.py:93-104,136,151`: the enum is iterated and
  filled generically, with no per-member reference, so removing the member and the dataclass field
  together leaves `__post_init__` and the renderer consistent.
- `command grep -n 'clauses\.' devpro/definitions/skills/development/project_documents.py` finds only
  lines 103, 104 and 106, all inside the deleted `## Cold reads` section, so the import goes with it.
- `command grep -n -E '_project_documents_lines|test_the_cold_read_list_renders_under_every_harness'
  tests/render/test_render.py` finds lines 111, 116, 117 and 127: the helper serves only that test.
  The `shared_renders` fixture (`tests/render/conftest.py:71`) stays, used by the remaining render
  tests.
- After P2, `command git grep -n -i -E 'cold[-_ ]read' -- tests` finds only the render test P3
  deletes.

**Tests.** The design **TEST:** entry for Subsystem Map is the test change: delete the test and its
helper, with no replacement. The remaining render tests, including
`test_an_a0lite_harness_needs_every_text_but_its_tool_prefix` (`tests/render/test_render.py:106`),
which uses `dataclasses.replace`, still exercise the harness and render path.

**Required pre-completion observation.** After deleting the test and helper but before the source
removals, run `command git grep -n -i -E 'cold[-_ ]read' -- devpro tests`: it must still list the
source sites above, showing the sweep can fail. Then complete the removals.

**Done-line.** The full checkpoint gate in order, each once: `command just test`, then
`command just lint`, then `command just sweep-python`; all pass, and the sweep's candidates are read
with each pair judged one idea or not.

**One-off cold-read removal verification, not a permanent test.** After the gate, run both sweeps
once; each must return no hits:

1. `command git grep -n -i -E 'cold[-_ ]read' -- devpro tests PROJECT_DOCS` — expected no output,
   exit 1.
2. `command just render`, the project's runner target, which writes a fresh `rendered/latest`; then
   `command grep -rIniE 'cold[-_ ]read' rendered/latest` — expected no output, exit 1.

No test is added for either sweep.

### P4 Remove cold-read references from the Codex harness research

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** none; sequenced after P3.

**Scope.** One commit touching only `ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md`: delete the
`cold_read_rule` table row and the open-question bullet "A way to run a tool-less cold reader under
`codex exec`." This is parked-research cleanup outside the design's delta sections.

**Checkable facts.**

- `command grep -n -i -E 'cold[-_ ]read' ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md` currently finds
  line 302, the table row whose first cell is `cold_read_rule` (its second is `codex exec` with read-only
  sandbox **[unverified]**, its third `no documented "no tools" switch`), and line 334, the
  open-question bullet "A way to run a tool-less cold reader under `codex exec`."
- `command just check-roadmap` reports `roadmap checked: /Users/benn/projects/devpro/ROADMAP.md,
  tickets: 14, problems: 0` before the edit; the file it checks is the owner's, which this package does not touch.

**Tests.** None.

**Done-line.** `command grep -n -i -E 'cold[-_ ]read' ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md`,
expected no output and exit 1, then `command just check-roadmap`, once; it passes.

### P4b Default a0lite dispatch to background

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P3; sequenced after P4 to keep the tree serial.

**Design entry.** The Code delta's [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md),
its **CODE:** and **TEST:** parts.

**Scope.** One commit touching only:
- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: change `dispatch`'s default to
  `background: bool | str = True`; update `DESCRIPTION` to state that `background` defaults to true
  and `background: false` selects a foreground dispatch. The explicit boolean still passes through
  to `extensions.terminal.terminal`; no other dispatch behavior changes.
- `tests/install/test_a0lite_entry.py`: make exactly the test changes the design's **TEST:** part
  names:
  - `test_a_background_dispatch_notes_its_package_and_records_its_end_later`: omit `background`,
    rename it `test_a_dispatch_defaults_to_background_and_notes_its_package`.
  - `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded`: pass `background: False`
    explicitly; where it reads `first["tools"]`, select the `dispatch` tool and assert its
    description states that an omitted `background` defaults to true and `background: false`
    selects a foreground dispatch.
  - `test_a_dispatch_with_a_whole_document_target_needs_no_plan`: pass `background: False`
    explicitly.
  - `test_a_foreground_dispatch_that_outlasts_its_call_still_ends`: pass `background: False`
    explicitly.
  - Leave refusal-only calls without `background` unchanged.

**Checkable facts.**
- `command git grep -n 'background: bool | str = False' -- devpro/harnesses/resources/a0lite/extensions/devpro.py`
  finds line 277, the only default.
- `command git grep -n 'background.*optional' -- devpro/harnesses/resources/a0lite/extensions/devpro.py`
  finds line 51, the description to update.
- `command git grep -n -E 'def test_a_dispatch_runs|def test_a_background_dispatch|def test_a_dispatch_with_a_whole|def test_a_foreground_dispatch|"background": (True|False)' -- tests/install/test_a0lite_entry.py`
  finds lines 341, 406, 412, 489, 607, 608 and 642: the four tests to change and the two
  explicit-true calls in `test_two_dispatches_of_one_reply_run_apart_and_end_with_the_parent`, which
  stay.
- `command git grep -n '"dispatch"' -- tests` finds the a0lite dispatch-tool calls in
  `tests/install/test_a0lite_entry.py` at 349, 412, 441, 442, 471, 492, 526, 585, 607, 608 and
  648, plus non-call hits at 402 (an assertion that no dispatch tool record exists) and 678 (a
  settings parameter). The calls to change are 349, 412, 492 and 648; 441, 442, 471, 526 and 585
  are refusal-only calls that return before launch, and 607-608 are the explicit-true calls in
  `test_two_dispatches_of_one_reply_run_apart_and_end_with_the_parent`, which stay.
  `tests/profiler/test_profiler.py:235,239,272` are `profiler dispatch` CLI argv, not the a0lite
  dispatch tool, and need no edit.
- The test file runs against the pinned real a0lite with the stub provider
  (`tests/install/test_a0lite_entry.py:1-5`), not a stand-in for `core.extensions`;
  `test_a_foreground_dispatch_that_outlasts_its_call_still_ends` is marked `slow` and runs only under
  `command just test-slow`, which no gate names.

**Tests.** The design **TEST:** entry is the test change: the default-background test shows the SPEC
Shipped files default and the dispatch note/launch/end records; the three explicit-false tests
preserve foreground behavior and their SPEC/ARCH oracles; the description assertion catches a stale
`DESCRIPTION`. The slow foreground test preserves its foreground scenario but does not discriminate
the default, since omitting `background` would run the same scenario as a background dispatch. No
new test file and no permanent cold-read absence test.

**Required pre-completion failure.** After the test edits and before the source edit, run
`command just test tests/install/test_a0lite_entry.py -k 'runs_its_child_shows_on_the_board_and_is_recorded'`.
It must fail at the new `dispatch`-description assertion, because `DESCRIPTION` still says
`true to go on without waiting` and does not state the default or the explicit-false foreground
choice. Then complete the source edit.

**Done-line.** The full checkpoint gate in order, each once: `command just test`, then
`command just lint`, then `command just sweep-python`; all pass, and the sweep's candidates are read
with each pair judged one idea or not. `command just test-slow` is not a done-line or gate member;
the slow test's explicit-false edit is not run unless the owner asks.

### P5 Post-plan review

**Rating:** expert. **Lifetime:** persistent. **Depends on:** P1-P4b landed.

**Scope.** The reviewers review the shipped changes and their tests against the project's standards
and fitness for purpose, given the project documents and `ACTIVE_DESIGN.md`, not this plan. Each
writes an independent review under `.devpro-temp/`; the session synthesizes them into
`ACTIVE_PLAN_REVIEW.md`, de-duplicating and reconciling findings, without waiting for an approval
between the last report and the write-up. One commit adds the review document; the package changes
no source, test, contract document or plan text. The review document is never diced.

**Reviewers.**

- `devpro-python-coder`: the Python code and tests, including P4b's a0lite dispatch default and its
  test changes.
- `devpro-architect`: structure, and the project documents' claims about the code.
- `devpro-prompt-engineer`: the project documents and model-facing text, including P4b's `DESCRIPTION`.

No `devpro-tech-writer`: no README or human-facing guide changed.
`command git grep -n -E 'name="(python-coder|architect|prompt-engineer)",'` finds each definition at
`python_coder.py:9`, `architect.py:9` and `prompt_engineer.py:12`. `command git grep -n
'reference_prefix' -- devpro/harnesses/a0lite.py` finds line 71, `reference_prefix="{plugin}-",`, so
under this harness a definition whose source name is `architect` dispatches as `devpro-architect`: the
namespace these references and B1's use.

**Tests.** None.

**Done-line.** `command just check-links`, once at the package's end.

**Handoff to B1.** B1's scope is this plan's `## Post-plan burndown` section and the status rows
written through `edit-plan-ticket`. Once the review lands, B1 dispatches `devpro-architect` to draft
one work package per root-cause group from `ACTIVE_PLAN_REVIEW.md`, each with its own ID, status row,
rating and one-commit close; then one `devpro-prompt-engineer` usability review over the drafted
items together, the architect's revision, and each item's row set by its state. Drafting replaces
B1's placeholder body, and the section's opening names `ACTIVE_PLAN_REVIEW.md` as the items'
source. B1 closes in one commit; its done-line is `command just dev-check-plan`, then
`command just check-links`.
Where the review finds nothing needing a fix, B1 lands having drafted no items and the plan ends.
The items move through the states individually; B1 stays `landed`. `ACTIVE_PLAN_REVIEW.md` is
deleted in the commit that lands the plan.

## Post-plan burndown

Burndown items are drafted from `ACTIVE_PLAN_REVIEW.md`.

### B1 Post-plan burndown drafting

### B2 Cover the profiler deco script in Packaging

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** B1.

**Scope.** One commit touching only `PROJECT_DOCS/ARCHITECTURE/packaging.md`: in the
**Package data** bullet, replace `the profiler's page template (Harness profiler)` with
`the profiler's page template and deco script (Harness profiler)`. No other file changes.

**Checkable facts.**

- `command git grep -n -F "profiler/deco.js" -- PROJECT_DOCS/ARCHITECTURE/packaging.md`
  prints `PROJECT_DOCS/ARCHITECTURE/packaging.md:14`: the six-pattern list already includes
  the deco script.
- `command git grep -n -F "the profiler's page template (Harness profiler)" --
  PROJECT_DOCS/ARCHITECTURE/packaging.md` prints `PROJECT_DOCS/ARCHITECTURE/packaging.md:18`:
  the explanatory clause names only the page template.
- `command git grep -n -E 'from importlib.resources import files|files\("devpro.profiler"\) / "deco.js"'
  -- devpro/dashboard/server.py devpro/profiler/pages/session.py` prints the imports at
  `devpro/dashboard/server.py:45` and
  `devpro/profiler/pages/session.py:13`, and the reads at `devpro/dashboard/server.py:73` and
  `devpro/profiler/pages/session.py:80`: both modules read `deco.js` through
  `importlib.resources`.

**Tests.** None: a document-only package.

**Done-line.** `command just check-links`, once at the package's end; it passes.
