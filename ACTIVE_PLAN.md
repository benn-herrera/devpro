# Quoted passages match as written; an a0lite session is recorded whole and keeps its skills

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md): `check-design` matches a
quoted passage as written against its target as written; the profiler records an a0lite session as
it records claude and opencode sessions, each dispatched child a session of its own under its
dispatch row; and an a0lite skill loads by command and stays in force through every compaction. It
also carries the two CONVENTIONS changes the design cannot hold. No release package: the user
releases after local testing.

## Execution frame

- **Sequence.** `P1 -> P2 -> P3 -> P4 -> P5 -> P6 -> P7 -> B1`, one dispatch at a time, then the
  burndown in the order its section states. The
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

Drafted from `ACTIVE_PLAN_REVIEW.md`, P7's synthesis of the review of `9f4c82a5^..74437e4e`. Its
*Relationships* section proposes three groups and the F notes; the items below split its a0lite
entry group by root cause, recording against skill reading, and carry the README out of the text
group, since README is `devpro:tech-writer`'s. Order: `B2` and `B3` may run together (B3 touches
documents alone), then `B4 -> B5 -> B6 -> B7`, one at a time: B4 and B5 share `devpro.py` and
`tests/install/test_a0lite_entry.py`, and B2, B4-B7 share the one Python build. Run
`just retake-reference` after accepting B2, B4, B5 and B6, each of which changes what the install
renders or copies.

Left out: E5 (naming one thing "the a0lite capture" asks a term choice across four leaves, and its
second cause is unverified); D3's duplicate-name refusal test (the review records it as low value
for its setup); F's records lost at `/reload` (the stated fix waits on futures from a synchronous
hook, not a cheap change), the over-8 MiB result (no fix required) and the a0lite row with no
recorded end (it asks a SPEC-or-join choice). F's one-shot `a0lite skill` is in B5 and the double
normalization in B7.

### B1 Post-plan burndown drafting

Drafts B2-B7 from `ACTIVE_PLAN_REVIEW.md`, per P7's *Handoff to B1*.

### B2 State the a0lite recording truly in the profiler and guide skills

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** B1.

**Findings.** A1 (High) and E2 (Note): statements in the rendered skills about what a0lite records
and how a loaded skill stays in force.

**Scope.** One commit touching only:

- `devpro/definitions/skills/profiler.py`: delete the sentence "Under a0lite only the session's
  dispatches are recorded, each one's launch and end: say so, then serve the trace as below." (lines
  34-35); the trace is served under a0lite as under any harness. In the sentence at line 85,
  "records the session itself from its first turn" becomes "records the session itself from its
  start".
- `devpro/definitions/skills/guide.py`: the requirements bullet's "an a0lite install has nothing to
  initialize." (lines 75-76) becomes "an a0lite install has nothing to initialize, and records the
  session from its start: each tool call, each skill the `/skill` command loads, each compaction and
  each dispatch."; the `## a0lite` sentence "A skill loads with `/skill <name>`, `<name>` the skill's
  name as a0lite's skill listing shows it, or by the model running `$A0LITE skill <name>` from its
  shell; a skill loaded either way stays in force across compactions, and one the model reads without
  the command does not." (line 101) becomes "A skill loads with
  `/skill <name>`, `<name>` the skill's name as a0lite's skill listing shows it, such as
  `devpro-development`, or by the model running `$A0LITE skill <name>` from its shell. A skill loaded
  either way is restated after each compaction, so it stays in force; one the model reads from its
  file falls out of force at the next compaction." Both are wrapped to their neighbors' width.

**Checkable facts.**

- `grep -n "only the session's" devpro/definitions/skills/profiler.py` finds line 34 alone.
- `grep -n 'nothing to\|A skill loads' devpro/definitions/skills/guide.py` finds lines 75 and 101.
- `grep -n 'from its first turn' devpro/definitions/skills/profiler.py PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md`
  finds `profiler.py:85` and `the-skill.md:8`; B4 changes the leaf.
- `git grep -n "only the session's dispatches\|nothing to initialize\|A skill loads" -- tests`
  returns nothing: no test pins these sentences.

**Tests.** None: wording of model-facing text no program parses. The done-line run confirms no test
breaks.

**Done-line.** `just test tests/render`, then `just lint`, each once at the package's end; both pass.

### B3 State a0lite's profiler in the SPEC's README bullet and the README

**Rating:** expert. **Lifetime:** shipped. **Depends on:** B1. Dispatched to `devpro:tech-writer`.
The SPEC bullet's replacement below is verbatim and is this package's one edit outside the README:
it is in scope here because the README follows it, and it is applied exactly as written.

**Finding.** A2 (Medium): the README and the SPEC bullet requiring it say only claude and opencode
installs ship the profiler, against SPEC Shipped files and `values.TRACE_HARNESSES`. The SPEC edit
follows from the accepted design, which gives a0lite the profiler.

**Scope.** One commit touching only:

- `PROJECT_DOCS/SPEC/guide-and-readme.md`, first: the bullet "the activity profiler: what a claude or
  opencode project install records and the store the records land in, and the states where nothing
  records: any other harness's install, and a web session;" (lines 132-134) becomes "the activity
  profiler: what a claude, opencode or a0lite project install records and the store the records land
  in, and the states where nothing records: any other harness's install, and a web session;".
- `README.md`, then, to that bullet: line 195's "either harness's records" names every harness's;
  `## The activity profiler` (lines 213-224) states that a claude, opencode or a0lite project
  install ships the profiler, a0lite's records — one line per event in
  `.devpro-temp/.profiler-a0lite/`: the session's start, each tool call, each skill the `/skill`
  command loads, each compaction and each dispatch, each dispatched agent a session of its own — as
  SPEC Shipped files states them, and that `devpro profiler tree` reads `.profiler-a0lite/` beside the
  other two stores. What the README says of claude and opencode is unchanged.

**Checkable facts.**

- `sed -n 132,134p PROJECT_DOCS/SPEC/guide-and-readme.md` prints the bullet quoted above.
- `grep -n 'either harness\|claude or opencode project install\|named exactly' README.md` finds lines
  195, 213 and 217.
- `grep -n 'TRACE_HARNESSES = ' devpro/profiler/values.py` prints `("claude", "opencode", "a0lite")`.
- `grep -n 'TRACE_STORES' devpro/profiler/values.py devpro/profiler/read.py` finds `values.py:33`, the
  stores derived from `TRACE_HARNESSES`, and `read.py:318`, which reads every one: `devpro profiler
  tree` reads `.profiler-a0lite/`.

**Tests.** None: documents only.

**Done-line.** `just check-links`, once at the package's end; it passes.

### B4 Record the a0lite start where the session begins, and name every record lost

**Rating:** expert. **Lifetime:** shipped. **Depends on:** B1.

**Findings.** A3, C1 (Medium), C2, C3 and D3's `duration_ms` and test names (Notes): the session's
start is recorded at the first turn rather than where the session begins, and a recording failure
can pass unnamed, unexplained, or as a failed tool call.

**Decision on A3, from a0lite 0.20.1.** `@after("extensions.session.serve")` is the right point:
`extensions.session.serve` (`extensions/session.py:286-299`) sets `A0LITE_SESSION` and runs before
any input or turn on both paths, interactive through `@after("core.kernel.start")`
(`session.py:286`) and `message` through `extensions.agent.prompt` (`agent.py:307-309`), and
`llm.current` is available there. The hook keeps the `started` flag, since `serve` returns early
where it already serves. `/reload` re-executes the process (`extensions/commands.py:87`), which
re-imports the entry, so a reload records a second start naming the model then set; the leaf and
SPEC say so.

**Scope.** One commit touching only:

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`:
  - `record_session_start` hangs on `@after("extensions.session.serve")`, still awaited and still
    once per process; its docstring and the `started` comment say so.
  - `_capture`: on a nonzero exit it writes `devpro: <what> was not recorded: <wrapper> exited
    <status>`, followed by `: <first stderr line>` where stderr holds one, in place of the bare
    stderr lines; on exit 0 it writes stderr's lines as now. That departs from the review's C1 fix,
    which printed stderr only on a nonzero exit: `capture` and `dispatch` run through
    `cli._never_block` (`devpro/profiler/cli.py:172-177`), which logs a failure at `ERROR` on stderr
    and returns 0 whatever happened (`cli.py:142-151`), so a capture's own failure exits 0 with its
    line on stderr, and suppressing stderr on exit 0 would hide it. Every "was not recorded" line ends
    `; the session is unaffected`.
  - `record_tool_call`: its body runs in a `try`; an exception is named through
    `core.ui.write(..., error=True)` as ``devpro: the `<called.name>` call was not recorded: <error>;
    the session is unaffected``, `called` bound before the `try`, and leaves the call's result as it
    is.
- `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`, *The session's records*: the first bullet's
  "from a hook `@before("extensions.agent.turn")` at the process's first turn" becomes "from a hook
  `@after("extensions.session.serve")`, once per process, where the session begins serving, before
  its first input or turn"; the sentence "The session's start is awaited in a worker thread, so it
  stands first in the store." becomes "The session's start is awaited in a worker thread, so it
  stands first in the store. A `/reload` re-executes a0lite, which re-imports the entry, so the
  session's store gains a second start, naming the model then set." *The capture*: "Its stdout is
  discarded, and its stderr, where it writes any, goes to `core.ui.write(..., error=True)`; a wrapper
  that cannot be started is named the same way." (lines 149-150) becomes "Its stdout is discarded. A
  run that exits nonzero is named through `core.ui.write(..., error=True)` with what was not recorded
  and the exit status, followed by its first stderr line where it writes one; a run that exits 0
  writes its stderr's lines there; a wrapper that cannot be started is named the same way. Every line
  naming a record not written ends `; the session is unaffected`." *What it does not do*: "no model
  switched to mid-session" becomes "no model switched to mid-session, unless a `/reload` follows the
  switch".
- `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`: "the session's start, at its first turn;"
  (line 225) becomes "the session's start, before its first input or turn;"; "the session's start
  names the model its first turn runs on" (line 252) becomes "the session's start names the model set
  as the session starts"; and "a model switched to mid-session goes unrecorded." (lines 253-254) becomes "a
  model switched to mid-session goes unrecorded unless a `/reload` follows it, which records a second
  start."
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md`: "from its first turn" (line 8) becomes
  "from its start".
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`:
  "`extensions.agent.turn`, `extensions.agent.attach`" becomes "`extensions.agent.attach`", since
  nothing hooks `extensions.agent.turn` after this package; "`A0LITE_SESSION` also set in a0lite's own
  process by `extensions.session.serve`," becomes "`A0LITE_SESSION` also set in a0lite's own process
  by `extensions.session.serve`, which runs before a session's first input or turn, interactive or
  `message`, and returns early where the session already serves; `/reload` re-executing the process
  (`extensions/commands.py`'s `restart`);".
- `ACTIVE_DESIGN.md`: the **Becomes:** of each pair whose text this package changes in its target —
  *SPEC delta* Shipped files, the pairs whose Becomes open at lines 79 and 116; *ARCHITECTURE delta*
  a0lite entry, those opening at 275 and 313; *ARCHITECTURE delta* The skill, at 388 — is re-pointed
  to the leaf's new wording; each **As it stands:** is left as written
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md),
  its last paragraph).
- `tests/install/test_a0lite_entry.py` and `tests/profiler/test_profiler.py`: the test entry below.

**Checkable facts.**

- `grep -n 'record_session_start\|^started\|def _capture\|def record_tool_call' devpro/harnesses/resources/a0lite/extensions/devpro.py`
  finds lines 77, 188, 210 and 414; `git grep -n 'record_session_start\|record_tool_call' -- tests`
  returns nothing. `_capture`'s signature does not change.
- `grep -n 'stands first\|switched to\|process.s first turn' PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`
  finds lines 164, 174 and 179; `grep -n 'first turn\|switched to mid-session' PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`
  finds lines 225, 251, 252 and 253, the last running on to 254.
- `grep -n 'Its stdout is discarded' PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md` finds 149.
- `grep -n 'extensions.agent.turn' PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`
  finds line 25.
- `grep -n '^\*\*Becomes:\*\*' ACTIVE_DESIGN.md` finds, among others, lines 79, 116, 275, 313 and 388:
  the pairs whose Becomes this package re-points. `just dev-check-design-deltas-applied` passes before
  the package starts: `pairs: 19, landed: 19`.
- a0lite 0.20.1: `message --wait` runs `agent.prompt` (`extensions/steer.py:146-147`), whose
  `turn.result()` (`agent.py:318`) raises the error `fit` raised in the turn's task; `core.kernel.run`
  catches it, writes it and returns 1 (`core/kernel.py:29-33`). So the new test's run exits 1.
- `sed -n 142,151p devpro/profiler/cli.py` shows `_never_block`, which runs `capture` and `dispatch`,
  returning 0 whatever happened: a nonzero exit is the wrapper's own failure.
- a0lite 0.20.1 (`.venv/lib/python3.15/site-packages/a0lite`): `extensions/compact.py:79-86`
  (`fit`, `@before("core.kernel.message")`) raises before the turn where a message does not fit
  `context.limit`, after `agent.prompt` has called `session.serve` (`agent.py:307-309`).

**Test entry.**

- New `test_a_session_whose_message_is_refused_still_records_its_start`, integration, under the real
  a0lite and the module fixture `a0lite`, no fake but the stub provider, which is asked nothing: one
  `a0lite.run(a0lite.config(context={"limit": 1}), "anything")`. Asserts: a nonzero exit,
  `provider.requests == []`, and the store the run added holds one `SessionStart` of `model`
  `stub/m`. Shows: the session's start is recorded where the session begins serving, before its
  first turn (SPEC Shipped files; *The session's records*). Oracle: a0lite refusing the message
  before any turn, `stub/m` the fixture's saved settings. Fails on: a start recorded at the first
  turn, which this run never reaches. Cost: one a0lite process, no model request.
- Changes the `empty-stderr` case of `test_a_dispatch_gate_failures_are_refused_before_launch`,
  adding: `assert "devpro: the session's start was not recorded:" in err and "exited 7" in err`. Shows: a run
  that exits nonzero is named (SPEC Shipped files, a record that cannot be written named to the
  user). Oracle: the stub wrapper, `exit 7`. Fails on: the current `_capture`, which writes nothing
  for a nonzero exit with empty stderr.
- Changes `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded`: the scripted
  `("terminal", {"command": "true"})` becomes `("terminal", {"command": "sleep 0.2"})`, and its
  commands assertion `[("sleep 0.2", True)]`; adds: the `terminal` record's `duration_ms` is an int,
  at least 200 and at most the run's wall time in milliseconds, the test's own `time.monotonic()`
  span around its `with _parent(...)` block. Shows: a tool call's record carries its span (*The
  session's records*). Oracle: the command's own sleep and the test's clock. Fails on: a span in
  seconds, which reads 0; a constant beyond the run.
- Renames `test_an_unknown_agent_fails_the_child_naming_it` to
  `test_a_malformed_devpro_setting_fails_the_child_naming_it`, and
  `test_directive_files_cover_an_ordinary_agents_file` (`tests/profiler/test_profiler.py:303`) to
  `test_directive_files_cover_each_directive_source`; their bodies unchanged.

C2's suffix and C3's guard have no test: no assertion reads the suffix's wording, and C3's one
reachable trigger, the a0lite process's working directory removed under it, has no cheap setup;
the done-line run shows the existing assertions on "was not recorded" still hold.

**Required pre-completion failure.** After the test changes and before the `devpro.py` edit, run
`just test tests/install/test_a0lite_entry.py -k 'message_is_refused or gate_failures'`: the new test
must fail at its `SessionStart` assertion, no start recorded, and the `empty-stderr` case at its
not-recorded assertion. A collection error is not the failure.

**Done-line.** `just test tests/install/test_a0lite_entry.py tests/profiler`, `just lint` and
`just dev-check-design-deltas-applied`, each once at the package's end; all pass. `just test` runs
`just check-links` itself (`devtools/scripts/test.sh:16`).

### B5 Read a skill as a0lite does, and word the skill command for its user

**Rating:** expert. **Lifetime:** shipped. **Depends on:** B4 (shared files).

**Findings.** B1, E1, D1, D2 (Medium) and F's one-shot `a0lite skill`: the skill command and its
restatement strip frontmatter by a rule a0lite does not use, say too little, load nothing silently
outside a session, and are pinned by a test whose order can flake and which no restatement scanning
tool results would fail.

**Scope.** One commit touching only:

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`:
  - `_without_frontmatter`: the text after a leading frontmatter block, a first line `---` through
    the next `---` line, as a0lite's `extensions/skills.py:26` reads it; a file not opening with
    `---` is returned whole.
  - `restate_loaded_skills`: each skill's read and strip in its own `try`, any failure named,
    `devpro: the skill <path> was not restated after the compaction: <error>`, and that skill alone
    left out.
  - `load_skill`: an empty argument raises `/skill takes a skill name: /skill <name>`; no match
    raises `no skill named '<name>' is listed`; several raise `<n> listed skills are named '<name>';
    none was loaded`; where `extensions.session.server` is None it raises `no a0lite session is
    running: run /skill inside a session, or $A0LITE skill <name> from its shell`, before anything is
    attached or recorded; success writes `devpro: loaded skill <name>`.
- `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`, *The agent section*: "drops its frontmatter,
  every line through the second `---` line," (lines 25-26) becomes "drops its frontmatter as a0lite
  reads it, a leading `---` block alone (`extensions/skills.py`'s `frontmatter`),"; *The skill
  command*'s "as the agent section does" stays. *The skill command*: "writes one line through
  `core.ui.write`, `devpro: ` and the skill's name" (lines 52-53) becomes "writes one line through
  `core.ui.write`, `devpro: loaded skill ` and the skill's name"; after the refusal sentence add "Where no session serves (`extensions.session.server` is
  None), as for a one-shot `a0lite skill <name>` outside a session, it raises, naming that, and loads
  nothing." *The skill restatement*: "A skill whose file cannot be read is named on stderr through
  `core.ui.write(..., error=True)` and left out" becomes "A skill whose file cannot be read or
  stripped is named on stderr through `core.ui.write(..., error=True)` and left out alone".
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`:
  after "`extensions.skills.skills` and the `skills` system-prompt section;" insert "a skill file's
  frontmatter read only where it starts with `---` (`extensions/skills.py`); `extensions.session.server`,
  None for a command run outside a session (`core.kernel.run` with no `start`);".
- `ACTIVE_DESIGN.md`: the **Becomes:** of the *ARCHITECTURE delta* a0lite entry pair opening at line
  203, whose text this package changes in its target, is re-pointed to the leaf's new wording; its
  **As it stands:** is left as written.
- `tests/install/test_a0lite_entry.py`: the test entry below.

**Checkable facts.**

- `sed -n 52,53p PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md` prints "load (*The session's
  records*) and writes one line through `core.ui.write`, `devpro: ` and the" / "skill's name, the one
  line a run from a shell prints (`extensions/session.py`'s `capture` hands a"; `grep -n 'every line
  through the second' PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md` finds line 26.
- `grep -n '^\*\*Becomes:\*\*' ACTIVE_DESIGN.md` finds line 203 among others;
  `just dev-check-design-deltas-applied` reports `pairs: 19, landed: 19` before the package starts.
- `sed -n 80,84p devpro/harnesses/resources/a0lite/extensions/devpro.py` shows `_without_frontmatter`
  indexing `fences[1]`, which raises `IndexError` for a file with fewer than two `---` lines.
- `sed -n 24,26p .venv/lib/python3.15/site-packages/a0lite/extensions/skills.py` shows a0lite reading
  frontmatter only `if text.startswith("---")`.
- `git grep -n '_without_frontmatter' -- devpro tests` finds `devpro.py` 80, 98 and 145 alone; the
  agent section's call (98) keeps working, since every rendered agent opens with `---`.
- `grep -n '\[False, True, True\]\|def test_a_skill_loaded' tests/install/test_a0lite_entry.py` finds
  lines 686 and 736.
- a0lite 0.20.1: a trusted project's `.agents/skills/<name>/SKILL.md` is a listed skill, its title
  the folder name where it has no frontmatter `name` (`extensions/skills.py:36-47`).

**Test entry.**

- Changes `test_a_skill_loaded_by_command_stays_through_every_compaction` (its one run and module
  fixture unchanged):
  - before `a0lite.run`, since a0lite reads its skill roots once per process, the test writes
    `.agents/skills/plain/SKILL.md` in the project, a skill with no frontmatter whose body holds two
    `---` rules between three paragraphs, and removes it in its `finally`;
  - the first command's chain gains `$A0LITE skill plain; echo {shlex.quote(f"devpro-skill-loaded: {guide}")}`
    immediately before its closing `false`, `guide` the test's own path, so that command still exits
    nonzero;
  - adds: `provider.requests[2]` and `provider.requests[6]` each hold plain's whole text, its first
    paragraph included;
  - the ordered `ok` assertion becomes `sorted(...) == [False, True, True]`, and the failed
    `terminal` record's `name` starts with `cat `: the assertion the item lands with, the three
    records written by unawaited runs in no fixed order.
  Shows: a skill without frontmatter, or with `---` rules in its body, loads and is restated whole;
  one skill that cannot be read leaves the others restated, at the third summary; a marker line in a
  tool result restates nothing, the guide's body staying absent (*The skill command*, *The skill
  restatement*). Oracle: the file the test wrote; the guide's installed body; the script's calls.
  Fails on: a strip of everything through the second `---` line anywhere, which drops plain's first
  paragraph, or raises for it; a restatement scanning tool results, which restates the guide; the
  ordered assertion's flake, gone.
- New `test_a_skill_command_outside_a_session_loads_nothing`, integration, nothing faked: one
  `subprocess.run([str(A0LITE), "skill", "devpro-development"], cwd=a0lite.project, env=a0lite.env,
  stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=RUN_TIMEOUT)`, the fixture's
  environment holding no `A0LITE_SESSION`. Asserts `run.returncode != 0` and
  `"no a0lite session is running" in run.stdout + run.stderr`. Oracle: no session serving. Fails on: the current command, which prints
  success and exits 0. Cost: one a0lite process, no model request.

E1's other texts have no assertion of their wording: no program reads them; the existing
assertion that the refusal names `devpro-nobody` stays.

**Required pre-completion failure.** After the test changes and before the `devpro.py` edit, run
`just test tests/install/test_a0lite_entry.py -k 'skill_loaded_by_command or outside_a_session'`: the
changed test must fail at the assertion that plain's first paragraph is present in
`provider.requests[2]`: the current strip loads plain with everything through its second `---` line
dropped. The new test fails at its nonzero-exit assertion. A collection error is not the failure.

**Done-line.** `just test tests/install/test_a0lite_entry.py`, `just lint` and
`just dev-check-design-deltas-applied`, each once at the package's end; all pass. `just test` runs
`just check-links` itself.

### B6 Say how a passage writes a link it adds, and keep only the trap in its convention

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** B5 (shared build).

**Findings.** E3 (Medium) and E4 (Note).

**Scope.** One commit touching only:

- `devpro/definitions/skills/development/design.py`: "A passage spells each link as its target does,
  unlike the entry's heading." (lines 24-25) becomes "A passage writes each link as its target
  holds it — relative to the target's directory, spelled as the target spells the links it already
  holds — unlike the entry's heading, which links relative to the design file."
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`: the
  paragraph beginning "A passage's links are matched as written" (line 15) becomes "An applied link
  keeps the passage's spelling exactly, its `#fragment` included: it adds none and drops none, even
  where the leaf's neighbors write the same link with one."

**Checkable facts.**

- `grep -n 'spells each' devpro/definitions/skills/development/design.py` finds line 24.
- `grep -n "A passage's links are matched as written" PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`
  finds line 15.
- `git grep -n 'spells each link' -- tests` returns nothing.

**Tests.** None: model-facing wording no program parses.

**Done-line.** `just test tests/render`, then `just lint`, each once at the package's end; both
pass. `just test` runs `just check-links` itself.

### B7 Normalize each passage once in `check-design`

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** B6 (shared build).

**Finding.** F: `plancheck._pair_state` normalizes each passage twice (python N4, architect N6).

**Scope.** One commit touching only `devpro/doccheck/plancheck.py`: in `_pair_state`,
`applied = becomes in target` and `survives = bool(source) and source in target`, using the forms
already computed; `_occurs` then serves `_design_report` alone.

**Checkable facts.**

- `grep -n '_occurs(' devpro/doccheck/plancheck.py` finds lines 226 (`def`), 240, 241 and 299.
- No signature changes: `_occurs` keeps its signature and its one remaining caller.

**Tests.** None: the change keeps behavior, and no existing test is expected to break; the
done-line run confirms it.

**Done-line.** `just test tests/dicing`, `just lint` and `just dev-check-design`, each once at the
package's end; all pass.
