# Quoted passages match as written; an a0lite session is recorded whole and keeps its skills

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md): `check-design` matches a
quoted passage as written against its target as written; the profiler records an a0lite session as
it records claude and opencode sessions, each dispatched child a session of its own under its
dispatch row; and an a0lite skill loads by command and stays in force through every compaction. It
also carries the two CONVENTIONS changes the design cannot hold. No release package: the user
releases after local testing.

## Execution frame

- **Sequence.** `P1 -> P2 -> P3 -> P4 -> P5 -> P6 -> P7 -> B1`, one dispatch at a time. The
  concurrent-dispatch cap is 4, but every package after P1 shares the one Python build and test
  tree, and P1's done-line runs the `check-design` verb P2 rewrites, so none runs beside another. P5
  depends on P3 (`read.dispatch_child` and `values.COMMAND_TOOLS`, which P5's changed dispatch test
  reads through the feed and the store) and on P4 (the stamp's `.a0lite/` walk).
- **One commit per package.** Stage only the package's paths and its status row. A missing status
  row is corrected in the commit immediately after, never by a second closing commit.
- **Checkpoint gate.** [The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md) binds
  it: `just test`, then `just lint`, then `just sweep-python`, once before a checkpoint commit, never
  between edits; read the sweep's candidates and state which pairs are one idea. The gate is additional to each package's done-line, and the final landing gate runs over the last
  landing commit.
- **Reference retake.** After accepting each package that changes what the install renders or
  copies — P2 (`skill.py`, `design.py`), P4 (`profiler.ts`), P5 (`devpro.py`) and P6
  (`profiler.py`, `guide.py`) — run `just retake-reference`, never before acceptance
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
- **Runner targets.** `grep -nE '^(retake-reference|check-links|test|test-slow|lint|sweep-python|dev-check-plan|dev-check-design|dev-check-design-deltas-applied)( |:|\*)' justfile`
  finds each: `retake-reference` 148, `check-links` 179, `test` 209, `test-slow` 216, `lint` 243,
  `sweep-python` 315, `dev-check-plan` 392, `dev-check-design` 396, `dev-check-design-deltas-applied`
  400. `just test` forwards pytest arguments. No needed target is missing. `just test-slow` is no
  done-line or gate member.
- **Terms.** `git grep -n -F 'plan size limit:' -- '*CONVENTIONS*'` returns nothing: the limit is the
  skill's default, 800 lines, and this plan is below it. The checkpoint gate and the step-down
  application are bound in *The gates*.
- **Scope guard.** No package edits `ROADMAP.md`, a root pointer file, `rendered/`, or a document its
  scope does not name. A test failing on behavior its package does not state it changes is reported
  as a finding, never edited to pass.

## Package index

| ID | Title | Rating | Lifetime |
|---|---|---|---|
| P1 | Apply the design's SPEC and ARCHITECTURE deltas | mechanical | persistent |
| P2 | Match quoted passages as written | mechanical | shipped |
| P3 | Read an a0lite child as a session | mechanical | shipped |
| P4 | Walk `.a0lite/` in the operational-context stamp | mechanical | shipped |
| P5 | Record the a0lite session and load its skills by command | expert | shipped |
| P6 | State the a0lite capture and skill loading in the profiler and guide skills | mechanical | shipped |
| P7 | Post-plan review | expert | persistent |
| B1 | Post-plan burndown drafting | expert | persistent |

## Packages

### P1 Apply the design's SPEC and ARCHITECTURE deltas

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** none.

**Design entries.** Apply each pair as written, its links as the passage spells them:
[check-design](ACTIVE_DESIGN.md#check-design), [Shipped files](ACTIVE_DESIGN.md#shipped-files),
[Guide and README](ACTIVE_DESIGN.md#guide-and-readme), [a0lite entry](ACTIVE_DESIGN.md#a0lite-entry),
[The a0lite capture](ACTIVE_DESIGN.md#the-a0lite-capture), [The skill](ACTIVE_DESIGN.md#the-skill) and
[The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp), the first occurrence
of each heading (the `## SPEC delta` and `## ARCHITECTURE delta` entries).

**Scope.** One commit touching only `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`,
`PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`, `PROJECT_DOCS/SPEC/guide-and-readme.md`,
`PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`,
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md`,
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md` and
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md`. No code, test or
CONVENTIONS file.

**Checkable facts.**

- `git ls-files` on the seven paths above lists all seven: every target exists, and no entry
  creates a leaf, so no Contents line changes.
- `just dev-check-design` reports `entries: 13, problems: 0` before the package starts: every from
  passage matches its target.

**Tests.** None: a document-only package.

**Done-line.** `just dev-check-design-deltas-applied`, then `just check-links`, each once at the
package's end; both pass. Then, per
[A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md),
run `git grep -l -e 'dispatches alone' -e 'skills/development/SKILL.md' -e 'rebased to the target leaf' -e 'relative to the file the entry' -e 'names no session' -- PROJECT_DOCS`
and the same search for each rule in other words (a0lite recording only dispatches; the development
skill alone restated; a passage's links resolved or rebased), read every hit. Report each statement the deltas leave false to the session before committing; the
commit waits for the session's answer, and carries any fix the session adds to this scope. A hit in a
CONVENTIONS leaf P2 or P5 names is that package's.

### P2 Match quoted passages as written

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P1.

**Design entry.** The Code delta's [check-design](ACTIVE_DESIGN.md#check-design-1): its **CODE:**
part and its **TEST:** part, which settles every test change.

**Scope.** One commit touching only:

- `devpro/doccheck/plancheck.py`: delete `_matchable`, the resolved half of `_Target`, the resolved
  branch of `_occurs` and the `rebase_links` import; `_pair_state` compares normalized forms; the
  comment above `_WHITESPACE` and the docstrings of `_Target`, `_target` and `_occurs` say passages
  and targets match as written.
- `devpro/definitions/skills/development/skill.py` and `devpro/definitions/skills/development/design.py`:
  the two replacements the entry quotes.
- `tests/dicing/test_check_design.py`: `test_pairs_match_their_targets` as the entry directs.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`: its second
  paragraph, from `A link the application rebases to its target leaf` through
  `` `drifted` for a replacement. ``, becomes: "A passage's links are matched as written, so an
  applied link keeps the passage's spelling exactly, its `#fragment` included: it adds none and drops
  none, even where the leaf's neighbors write the same link with one. A link spelled otherwise leaves
  the pair unlanded: `pending` for an addition, `drifted` for a replacement."

**Checkable facts.**

- `git grep -n '_matchable\|_occurs\|rebase_links\|_Target\b' -- devpro tests` finds
  `plancheck.py` lines 14, 74, 213-252, 255-265, 316 and 323, and `rebase_links` in
  `devpro/dicing/linkrewrite.py:242` and `devpro/kanban/board.py:23,274,325`. Only `plancheck.py`'s
  hits change; `rebase_links` stays for the board. No public signature or test double changes.
- `grep -n 'link-from-each-side\|quoted-from-a-fenced-block\|"docs/x.md"' tests/dicing/test_check_design.py`
  finds lines 156, 163 and 205: the two cases and the file the entry drops.
- `grep -n 'A link the application rebases' PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`
  finds line 15.

**Required pre-completion failure.** After the test changes and before the `plancheck.py` edit, run
`just test tests/dicing/test_check_design.py -k pairs_match_their_targets`. The case
`link-rebased-to-the-design` must fail with exit 0 and no breach where one `from not found` breach
is expected, since the current code resolves the passage's link; `link-as-the-target-spells-it` passes
as a control, by the current as-written fallback. A collection error is not the failure. Then
complete the edit.

**Done-line.** `just test tests/dicing tests/render`, `just lint`, `just dev-check-design` and `just check-links`,
each once at the package's end; all pass. `just dev-check-design` is the real-tree case: the active
design's 13 entries check under the new matching.

### P3 Read an a0lite child as a session

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P2.

**Design entry.** The Code delta's [The a0lite capture](ACTIVE_DESIGN.md#the-a0lite-capture-1), its
**CODE:** and **TEST:** parts.

**Scope.** One commit touching only `devpro/profiler/values.py` (`COMMAND_TOOLS`),
`devpro/profiler/capture.py` (`name_of`, `args_of`, the module docstring),
`devpro/profiler/read.py` (`dispatch_child`, `_joined`, and the docstrings of `dispatches`,
`dispatch_child`, `child_page` and the comment on `Dispatch.id`) and `tests/profiler/test_profiler.py`
(the new test).

**Checkable facts.**

- `grep -n 'if tool_name == "Bash"' devpro/profiler/capture.py` finds lines 64 (`name_of`) and 77
  (`args_of`), the two reads `COMMAND_TOOLS` replaces.
- `git grep -n 'dispatch_child\|_joined(\|def child_page\|def dispatches' -- devpro tests` finds
  `read.py` lines 91, 99, 102, 347, 358, 364, 392, 411, 415 and 418; no test names either function,
  and neither signature changes.
- `grep -n 'def scratch_project\|def format_duration' tests/profiler/test_profiler.py devpro/profiler/pages/presentation.py`
  finds the fixture at `test_profiler.py:78` and the formatter at `presentation.py:103`, both reused.

**Required pre-completion failure.** After adding the test and before the `read.py` edit, run
`just test tests/profiler/test_profiler.py -k a0lite_dispatch_row_ends_at_its_end_record`. It must
fail with the `Agent` line carrying `format_duration(14000)`: the current `_joined` joins the row to
the child's store. Then complete the edit.

**Done-line.** `just test tests/profiler tests/dashboard tests/install/test_a0lite_entry.py`, then
`just lint`, each once at the package's end; both pass.

### P4 Walk `.a0lite/` in the operational-context stamp

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P3.

**Design entry.** The Code delta's
[The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp-1), its **CODE:** and
**TEST:** parts.

**Scope.** One commit touching only `devpro/profiler/directives.py` (`PROJECT_HARNESS_DIRS` and the
comment above it, its "all three" becoming four), `devpro/harnesses/resources/opencode/profiler.ts`
(`HARNESS_DIRS` and the comment above it, its "All three" becoming four) and
`tests/profiler/test_profiler.py` (`test_directive_files_cover_an_ordinary_agents_file` made
parametrized, and the new sync test).

**Checkable facts.**

- `git grep -n 'PROJECT_HARNESS_DIRS\|HARNESS_DIRS' -- devpro tests` finds `directives.py:24,49`,
  `profiler.ts:461,561`, and `tests/install/test_install.py`'s own `PROJECT_HARNESS_DIRS` and
  `USER_HARNESS_DIRS` dicts (lines 343-387), a separate test constant this package does not touch.
- `grep -n '^def test_directive_files_cover_an_ordinary_agents_file' tests/profiler/test_profiler.py`
  finds line 289.

**Required pre-completion failure.** After the test changes and before either constant edit, run
`just test tests/profiler/test_profiler.py -k 'directive_files_cover or walks_the_python_capture'`:
case `a0lite-harness-directory` must fail with the file absent from `directive_files`; the sync test
passes as a control. Then edit `directives.py` alone and run it again: the sync test must now fail,
naming `.a0lite` on the Python side only. Then edit `profiler.ts`.

**Done-line.** `just test tests/profiler`, then `just lint` (which type-checks the TypeScript), each
once at the package's end; both pass.

### P5 Record the a0lite session and load its skills by command

**Rating:** expert. **Lifetime:** shipped. **Depends on:** P3 and P4.

**Design entry.** The Code delta's [a0lite entry](ACTIVE_DESIGN.md#a0lite-entry-1), its **CODE:**
and **TEST:** parts, against the leaf P1 landed.

**Scope.** One commit touching only:

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`, as the entry directs.
- `tests/install/test_a0lite_entry.py`: the changed, new and deleted tests the entry names.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`:
  in its a0lite paragraph, after "`extensions.chat.start`;" insert: "`extensions.chat.new` and
  `extensions.chat.identifier`; `extensions.tools.invoke` and a call's `call._extras`;
  `extensions.agent.turn`, `extensions.agent.attach` and `extensions.agent.messages`, and the `user`
  role a0lite gives an attachment and a compaction's summary; `extensions.compact.compact`;
  `extensions.llm.current`; `extensions.skills.skills` and the `skills` system-prompt section;
  `core.commands.command`, and a command run from a session's shell returning its output and exit
  status to that shell (`extensions/session.py`'s `receive` and `capture`);". The paragraph's 0.20.1
  claim stands.

**Checkable facts.**

- `git grep -n 'restate_development_skill\|DEVELOPMENT_SKILL\|RESTATED\|token_hex' -- devpro tests`
  finds only `devpro.py` lines 34, 36, 110, 116, 120 and 151: no test names them.
- `grep -n '^def test\|^@pytest.mark.parametrize' tests/install/test_a0lite_entry.py` finds the
  tests the entry changes at 333, 419, 447, 498 (its parametrize at 494), 559 and 655 (651), and the
  one it deletes at 668 (667).
- a0lite 0.20.1, `.venv/lib/python3.15/site-packages/a0lite`: `extensions/chat.py:203-207` refuses a
  `--chat` id with no saved chat; `extensions/chat.py:139-141` takes an id in `new`;
  `extensions/compact.py:75` gives the summary the `user` role; `extensions/agent.py:236` gives
  attachments the `user` role; `extensions/session.py:107-116` returns a socket command's output and
  exit status, 1 where it raised; `extensions/terminal.py:175` sets a command's `ok` from its exit
  status.
- `git grep -n '_capture\b' -- devpro tests` finds only `devpro.py` 161, 205, 219 (callers) and 279
  (`def _capture`): no test names it. No test double changes; the stub provider is unchanged.
- `restate_development_skill` (`devpro.py:110-123`) appends the skill wherever a non-system
  message's JSON text names `skills/development/SKILL.md`; the `/skill` attachment's marker line
  names that file's installed path, so with both hooks in place the old one fires at the first
  summary of `test_a_skill_loaded_by_command_stays_through_every_compaction`, and at the second,
  whose summary carries the restated marker line.

**Required pre-completion failure.** After the test changes and before the `devpro.py` edit, run
`just test tests/install/test_a0lite_entry.py -k 'runs_its_child or skill_loaded_by_command or unknown_agent or gate_failures'`.
It must fail on: the dispatch test, at one of the assertions the change adds (feed entry,
`terminal` record, `SessionStart` record), not at one the test already held;
`test_a_skill_loaded_by_command_stays_through_every_compaction`, no `$A0LITE skill` in the
`<skills>` section; the `not/an-id` case of `test_an_unknown_agent_fails_the_child_naming_it`, at
its nonzero-exit or `provider.requests == []` assertion: the child ran and asked the model; the
`cannot-start` case, stderr naming no unrecorded start. A collection
error is not the failure.

**Retirement order.** The command and the restatement hook replace `restate_development_skill`.
Add them with the old hook still in place and run
`just test tests/install/test_a0lite_entry.py -k skill_loaded_by_command`: it must fail at an
assertion that the development skill's body occurs once in a request after a summary, the count
two, both hooks restating it. A failure at any other assertion, or a pass, is not this one: stop and
report it. Then delete `restate_development_skill`, `DEVELOPMENT_SKILL` and `RESTATED`.

**Done-line.** `just test tests/install/test_a0lite_entry.py`, `just lint` (which includes
`_lint-a0lite-entry`) and `just check-links`, each once at the package's end; all pass. The ordinary
run excludes the slow `timeout` case; its only runner is an owner-requested `just test-slow`.

### P6 State the a0lite capture and skill loading in the profiler and guide skills

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P5.

**Design entries.** The Code delta's [The skill](ACTIVE_DESIGN.md#the-skill-1) and
[Guide and README](ACTIVE_DESIGN.md#guide-and-readme-1), each `**TEST:** none`.

**Scope.** One commit touching only `devpro/definitions/skills/profiler.py` and
`devpro/definitions/skills/guide.py`: the replacements the two entries quote.

**Checkable facts.**

- `grep -n 'dispatches alone' devpro/definitions/skills/profiler.py devpro/definitions/skills/guide.py`
  finds `profiler.py:85` and `guide.py:76`, the two sentences replaced.
- `grep -n 'dispatches an agent with the plugin' devpro/definitions/skills/guide.py` finds line 100,
  the sentence the guide's new one follows.
- `git grep -n 'dispatches alone\|dispatched nothing' -- tests` returns nothing: no test pins either
  sentence.

**Tests.** None, as both entries state; the done-line run confirms no existing test breaks.

**Done-line.** `just test tests/render`, then `just lint`, each once at the package's end; both
pass.

### P7 Post-plan review

**Rating:** expert. **Lifetime:** persistent. **Depends on:** P1-P6 landed.

**Scope.** The reviewers review the shipped changes and their tests against the project's standards
and fitness for purpose, given the project documents and `ACTIVE_DESIGN.md`, not this plan. Each
writes an independent review under `.devpro-temp/`; the session synthesizes them into
`ACTIVE_PLAN_REVIEW.md`, de-duplicating and reconciling findings, without waiting for an approval
between the last report and the write-up. One commit adds the review document; the package changes
no source, test, contract document or plan text. The review document is never diced.

**Reviewers.**

- `devpro:python-coder`: the Python changes and their tests.
- `devpro:architect`: structure, and the project documents' claims about the code.
- `devpro:prompt-engineer`: the model-facing skill text, the system-prompt sentence and the
  project documents.
- `devpro:tech-writer`: the guide skill's user-facing a0lite text.

`profiler.ts` changes by one array literal, which P4's sync test holds to the Python walk, so no
TypeScript seat reviews it. `git grep -n 'name="python-coder"\|name="architect"\|name="prompt-engineer"\|name="tech-writer"' -- devpro/definitions/agents`
finds each at `python_coder.py:9`, `architect.py:9`, `prompt_engineer.py:12` and `tech_writer.py:9`.

**Tests.** None.

**Done-line.** `just check-links`, once at the package's end.

**Handoff to B1.** B1's scope is this plan's `## Post-plan burndown` section and the status rows
written through `edit-plan-ticket`. Once the review lands, B1 dispatches `devpro:architect` to
draft one work package per root-cause group from `ACTIVE_PLAN_REVIEW.md`, each with its own ID,
status row, rating and one-commit close; then one `devpro:prompt-engineer` usability review over
the drafted items together, the architect's revision, and each item's row set by its state. Drafting
replaces B1's placeholder body, and the section's opening names `ACTIVE_PLAN_REVIEW.md` as the
items' source. B1 closes in one commit; its done-line is `just dev-check-plan`, then
`just check-links`. Where the review finds nothing needing a fix, B1 lands having drafted no items
and the plan ends. The items move through the states individually; B1 stays `landed`.
`ACTIVE_PLAN_REVIEW.md` is deleted in the commit that lands the plan.

## Post-plan burndown

### B1 Post-plan burndown drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
