# Tests are designed with the change they test

In every project the shipped process runs, each change to the code is designed together with the
tests that show it: a Code delta entry holds the code change and, beside it, the design of its
tests, reviewed for test quality alone and settled with the user before a plan exists. SPEC and
ARCHITECTURE entries change only their documents. The tests a plan's packages write implement those
designs, and a coder adds, changes or deletes no test its brief does not name.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [plan-status-form.md](PROJECT_DOCS/SPEC/plan-status-form.md)

**As it stands:**

```markdown
- Under each, nothing before its first `###` entry; an entry runs to the next `#`, `##` or `###`
  heading. An entry's heading names the leaf, or the section of an undiced document, it changes —
  or, under `## Code delta`, whose statements its code change must keep true: as a link where that
  leaf or section exists, as plain text where the change creates it.
```

**Becomes:**

```markdown
- Under each, nothing before its first `###` entry; an entry runs to the next `#`, `##` or `###`
  heading. An entry's heading names the leaf, or the section of an undiced document, it changes —
  or, under `## Code delta`, whose statements its code change must keep true: as a link where that
  leaf or section exists, as plain text where the change creates it.
- Every code change the design makes is a `## Code delta` entry, a change that implements one of
  its SPEC or ARCHITECTURE entries included; those entries change only their documents.
- A `## Code delta` entry holds two parts, each opened by a label at the start of a line, leading
  spaces aside, and nothing before the first: `**CODE:**`, the code change, then `**TEST:**`, the design of the tests
  that show it. What a part holds is the design's own: `**TEST:** none` is a test part.
```

**As it stands:**

```markdown
- Does not check that an entry's linked leaf or section exists; a link check does.
```

**Becomes:**

```markdown
- Does not check that an entry's linked leaf or section exists; a link check does.
- Reports a `## Code delta` entry with text before its first part, or whose part labels are not
  exactly one `**CODE:**` followed by one `**TEST:**`, as a breach of the final form. Does not read
  what a part holds.
```

### [check-design.md](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md)

**As it stands:**

```markdown
The checks below run over an entry's pairs and its heading's
  links; its other text and unlabeled fenced blocks are not checked.
```

**Becomes:**

```markdown
The checks below run over an entry's pairs, its heading's links
  and, in an entry inside a `Code delta`, its part labels and the lines before the first; its
  other text and unlabeled fenced blocks are not checked.
- **part label**: in an entry inside a `Code delta`, a line outside fenced code that opens with
  `**CODE:**` or `**TEST:**`, its leading spaces aside. What follows a label, on its line and after
  it, is not checked.
- **parts**: an entry inside a `Code delta` holds exactly one `**CODE:**` part label followed by
  exactly one `**TEST:**` part label, and no non-blank line between its heading and the first.
```

**As it stands:**

```markdown
| an entry heading that carries more than one link and whose title is not empty once its links are reduced to their text | the heading | the heading line |
```

**Becomes:**

```markdown
| an entry heading that carries more than one link and whose title is not empty once its links are reduced to their text | the heading | the heading line |
| a non-blank line in a `Code delta` entry, after its heading and before its first part label, where the entry has a part label; reported once per entry, at the first such line | the line | the line |
| a `Code delta` entry whose part labels, in order, are not exactly `**CODE:**` then `**TEST:**` | the entry heading | the heading line |
```

**As it stands:**

```markdown
| an entry heading that carries more than one link | `entry heading carries more than one link` |
```

**Becomes:**

```markdown
| an entry heading that carries more than one link | `entry heading carries more than one link` |
| text before an entry's parts | `entry holds text before its parts` |
| part labels not `**CODE:**` then `**TEST:**` | `entry parts are not CODE then TEST` |
```

**As it stands:**

```markdown
- **parts**: an entry inside a `Code delta` holds exactly one `**CODE:**` part label followed by
  exactly one `**TEST:**` part label, and no non-blank line between its heading and the first.
```

**Becomes:**

```markdown
- **parts**: an entry inside a `Code delta` holds exactly one `**CODE:**` part label followed by
  exactly one `**TEST:**` part label, and no non-blank line between its heading and the first.
- **runs on**: an entry of a diced design runs on where its text continues into another file of
  the design, a non-blank line there coming before the next heading of level 3 or less, as an
  entry's level-4 sections diced into files of their own do. A design diced with `--split-level 3`,
  at its level-2 and level-3 headings only, holds each entry whole in its own file. An
  entry that runs on is a breach, and nothing in it after its heading is checked: neither its part
  labels nor the parts, and its pairs are neither checked nor counted.
```

**As it stands:**

```markdown
| a `Code delta` entry whose part labels, in order, are not exactly `**CODE:**` then `**TEST:**` | the entry heading | the heading line |
```

**Becomes:**

```markdown
| a `Code delta` entry whose part labels, in order, are not exactly `**CODE:**` then `**TEST:**` | the entry heading | the heading line |
| an entry that runs on | the entry heading | the heading line |
```

**As it stands:**

```markdown
| part labels not `**CODE:**` then `**TEST:**` | `entry parts are not CODE then TEST` |
```

**Becomes:**

```markdown
| part labels not `**CODE:**` then `**TEST:**` | `entry parts are not CODE then TEST` |
| an entry that runs on | `design diced below its entries` |
```

## ARCHITECTURE delta

### [subsystem-map.md](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```markdown
  platform-expert groups carry the test-precondition clause, one constant in `clauses.py` beside
  `clauses.TESTS_PROTECT_LOGIC`, which defines the checksum a test must not be: the seat adds,
  changes or deletes only the tests its brief names, and reports a test it judges needed beyond
  them under Verification, without writing it; a named test it finds cannot be written as designed
  is a Blocker, not a redesign. The seat's report names, under Verification, the brief's test each
  test it added, changed or deleted implements.
```

**Becomes:**

```markdown
  platform-expert groups carry the test-precondition clause, one constant in `clauses.py` beside
  `clauses.TESTS_PROTECT_LOGIC`, which defines the checksum a test must not be: the seat adds,
  changes or deletes only the tests its brief names, and writes each as its brief designs it,
  never redesigning one. The seat reports through `clauses.DONE_FORMAT`, the closing list of its
  output format: its Verification bullet names the brief's test each test the seat added, changed
  or deleted implements, and each test the seat judges needed beyond those its brief names, which
  it did not write; its Blockers bullet names a test the brief names that cannot be written as
  designed.
```

**As it stands:**

```markdown
`references/design.md` carries a
  design's final form, its fixed line one constant, and `references/release.md` the release's
  locations. The design reference also carries the test entry a Code delta entry's `**TEST:**`
  part holds: for each test, the behavior it shows, as a SPEC.md or ARCHITECTURE.md statement
  gives it; its tier, unit only for an interface, tricky logic or tricky math, and otherwise an
  integration test; its oracle, the source of its expected answer, never the code's own output; its
  setup, what runs real and what is faked, each fake at a collaborator's public interface; and the wrong implementation it fails on; then each existing
  test the change makes obsolete or changes. Two cases are called out: an entry whose `**CODE:**`
  is none and whose tests make an existing behavior an invariant; and a change that keeps
  behavior, whose `**TEST:**` is none where no existing test is expected to break, the package's
  done-line run confirming it, and otherwise names each existing test it would break as
  over-catching, to be loosened or deleted, never updated to the new code. The tier rule is the
  design reference's own; the other criteria a test entry is designed to are the coding seats'
  clauses `clauses.TESTS_PROTECT_LOGIC`, `clauses.INTEGRATION_ARTIFACT` and
  `clauses.MOCKING_THRESHOLD_GENERAL`, interpolated, not restated.
```

**Becomes:**

```markdown
`references/design.md` carries a
  design's final form, its fixed line one constant, and `references/release.md` the release's
  locations. The design reference also carries the test entry a Code delta entry's `**TEST:**`
  part holds, which its author designs after looking for the existing tests near the code the
  change touches: for each test, whether it is new, changes a named existing test, or splits a
  named larger existing test that covers it; the behavior it shows, as a SPEC.md or
  ARCHITECTURE.md statement gives it; its tier, unit only for an interface, tricky logic or tricky
  math, and otherwise an integration test; its oracle, the source of its expected answer, never
  the code's own output; its setup, what runs real and what is faked, each fake at a
  collaborator's public interface; and the wrong implementation it fails on; then each existing
  test the change makes obsolete or changes, and what becomes of it: deleted, or its new
  expectation. Two cases are called out: an entry whose `**CODE:**` is none and whose tests make
  an existing behavior an invariant; and a change that keeps behavior, whose `**TEST:**` is none
  where no existing test is expected to break, the package's done-line run confirming it, and
  otherwise names each existing test it would break as over-catching, to be loosened or deleted,
  never updated to the new code. The tier rule is the design reference's own; the other criteria
  a test entry is designed to are the coding seats' clauses `clauses.TESTS_PROTECT_LOGIC`,
  `clauses.INTEGRATION_ARTIFACT` and the two mocking thresholds,
  `clauses.MOCKING_THRESHOLD_GENERAL`, which the coders carry, and
  `clauses.MOCKING_THRESHOLD_PLATFORM`, which the platform experts carry, interpolated, not
  restated.
```

**As it stands:**

```markdown
The *Design*
  section has the session run `check-design` before a design is offered for acceptance and again
  on an entry added to an accepted design, and orders a design's reviews once its final form
  passes that check: a test review, then the one `prompt-engineer` review, each followed by the
  author's one revision, before the design is offered. The test review goes to the coder for each
  language the design's `**TEST:**` parts write tests in, one dispatch per language, and reads, for
  each Code delta entry with tests, only its `**CODE:**` part, its `**TEST:**` part and the SPEC.md
  or ARCHITECTURE.md statement its tests show, judged by `clauses.TEST_REVIEW`, under which a
  missing test is a finding only where a plausible wrong implementation passes every test already
  designed or written. A design whose every
  `**TEST:**` part is none has no test review. A Code delta entry with tests added to an
  accepted design gets a test review of that entry alone, followed by the author's one revision.
```

**Becomes:**

```markdown
The *Design*
  section has the session run `check-design` before a design is offered for acceptance and again
  on an entry added to an accepted design, and orders a design's reviews once its final form
  passes that check: a test review, then the one `prompt-engineer` review, each followed by the
  author's one revision, before the design is offered. The test review goes to the coder for each
  language the design's `**TEST:**` parts add, change or delete tests in, one dispatch per
  language. Its brief gives, for each Code delta entry whose `**TEST:**` part is not none, only
  its `**CODE:**` part, its `**TEST:**` part and the SPEC.md or ARCHITECTURE.md statement its
  tests show. The coder may look up and read existing tests near the code the `**CODE:**` part
  changes, to judge whether a designed test overlaps one, whether changing an existing test serves
  better than adding one, or whether a larger existing test should be split; it reads tests to
  settle those questions, never to survey the suite. It judges by `clauses.TEST_REVIEW`, under
  which a missing test is a finding only where a plausible wrong implementation passes every test
  already designed or written, the existing tests it read among them. A design whose every
  `**TEST:**` part is none has no test review. A Code delta entry whose `**TEST:**` part is not
  none, added to an accepted design, gets a test review of that entry alone, followed by the
  author's one revision.
```

**As it stands:**

```markdown
The *Dispatchability* section requires what the coding seats' bullet
  states: a package that adds a test names the defect it fails on.
```

**Becomes:**

```markdown
The *Dispatchability* section requires what the coding seats' bullet
  states: a package that adds, changes or deletes a test cites the test entry it implements — its
  design's, or, for a plan written without a design, one the plan states in the same form beside
  the package — and the existing tests a package names as pinning a behavior it changes are those
  its test entry lists. A package implementing a settled test entry is rated as any other:
  mechanical where the entry leaves no choice.
```

## Code delta

### [plan-status-form.md](PROJECT_DOCS/SPEC/plan-status-form.md)

**CODE:** The development skill's *Design* section and `references/design.md`
(`devpro/definitions/skills/development/skill.py`, `design.py`) and the guide skill's design
walkthrough (`devpro/definitions/skills/guide.py`) state a design's final form with Code delta
entries for fixes and refactors only, and without their two parts. Each states the form as the leaf
does: every code change a Code delta entry, its `**CODE:**` and `**TEST:**` parts, and SPEC and
ARCHITECTURE entries changing only their documents. Where the *Design* section and the design
reference leave a decision finer than the documents record to the executing agent, that covers how
the code inside an entry is written, never whether a code change or a test exists. The prompt
engineer's *Delta form* criterion (`devpro/definitions/agents/prompt_engineer.py`), that each entry
applies to its target with nothing left to interpret, is stated for SPEC and ARCHITECTURE entries
only; a Code delta entry is held to its target and carries its two parts.

**The guide's worked example and the parts sentence.** The guide skill's worked example
(`devpro/definitions/skills/guide.py`, the `references/using.md` body's *Worked example*) still
shows the old form: its step 3 offers a design holding a SPEC entry and an ARCHITECTURE entry
"describing the export code" and no Code delta entry, and its step 4 has P2 write "the export and
its tests". Step 3 keeps its SPEC entry and its ARCHITECTURE entry as they are, and adds a Code
delta entry, held to SPEC.md's orders section, which the SPEC entry adds the export to, holding a
`**CODE:**` part writing the export and a `**TEST:**` part designing its test; step 3 then has the
tests reviewed by the coder for the app's language before the prompt-engineer review;
step 4's P2 implements that Code delta entry. The design reference's sentence on a Code delta
entry's two parts (`devpro/definitions/skills/development/design.py`) says each label opens a line
but not that leading spaces are set aside, as the leaf says; it says so.

**TEST:** none: model-facing text; `just render-diff` shows the rendered change.

### [subsystem-map.md](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**CODE:** The texts the leaf's changed passages describe state what it says:
`clauses.TEST_PRECONDITION`, the Verification and Blockers bullets of `clauses.DONE_FORMAT`, and the
closing sentence of `clauses.TEST_REVIEW`, rewritten to the missing-test bar the *Design* passage
gives (`devpro/clauses.py`); the development skill's *Design* section — its review order, its test
review citing `clauses.TEST_REVIEW` without restating it, and the revision after each review where
it now names one revision after one review — its *Plans* sentence on a design's one review, now the
prompt-engineer review that follows the test review, and its *Dispatchability* test bullets
(`devpro/definitions/skills/development/skill.py`); the test entry, its tier rule and its
interpolated criteria in the design reference (`devpro/definitions/skills/development/design.py`);
the guide skill's design walkthrough, which has a final-form design "reviewed once"
(`devpro/definitions/skills/guide.py`); and the architect's *Revision* seat, which covers a
prompt-engineer review's findings only and now covers a test review's too
(`devpro/definitions/agents/architect.py`).

**The test entry, the test review and the test precondition, completed.** The texts this entry's
first paragraph names state what the leaf now says:

- The design reference's test entry (`devpro/definitions/skills/development/design.py`) is
  designed after looking for the existing tests near the code the change touches; it gives, for
  each test, whether it is new, changes a named existing test, or splits a named larger existing
  test that covers it; and, for each existing test the change makes obsolete or changes, what
  becomes of it: deleted, or its new expectation. It names each existing test but gives no fate
  today, while *Dispatchability* puts "changing them as that entry directs" in scope.
- The design reference interpolates `clauses.MOCKING_THRESHOLD_PLATFORM` beside
  `clauses.MOCKING_THRESHOLD_GENERAL`, naming the seats that carry each. It interpolates the
  general threshold alone today, so a test entry designed to it can fail the threshold a platform
  expert judges it by.
- The development skill's test review (`devpro/definitions/skills/development/skill.py`,
  *Design*) goes to the coder for each language the `**TEST:**` parts add, change or delete tests
  in, and covers each Code delta entry whose `**TEST:**` part is not none. Today it covers entries
  "with tests" and goes to the languages they "write tests in", so a `**TEST:**` part that only
  deletes tests gets no dispatch. Its brief still gives only the `**CODE:**` part, the `**TEST:**`
  part and the statement shown; the reviewing coder may look up and read existing tests near the
  code the `**CODE:**` part changes, to judge whether a designed test overlaps one, whether
  changing an existing test serves better than adding one, or whether a larger existing test
  should be split, and reads tests to settle those questions, never to survey the suite. The
  *Design* passage counts the existing tests it read among those already written;
  `clauses.TEST_REVIEW` itself is unchanged.
- `clauses.TEST_PRECONDITION` (`devpro/clauses.py`) states the acts alone: only the tests the
  brief names, each written as designed, never redesigned. It drops its Blocker sentence, which
  `clauses.DONE_FORMAT`'s Blockers bullet already states, so all sixteen coding seats carry that
  Blocker once.
- The guide skill's design walkthrough (`devpro/definitions/skills/guide.py`, *A request becomes a
  design*) names the prompt-engineer review it calls being "reviewed once", and has the tests
  reviewed where any `**TEST:**` part is not none, by the coder for each language those parts add,
  change or delete tests in.

**TEST:** none: model-facing text; `just render-diff` shows the rendered change.

### [check-design.md](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md)

**CODE:** `devpro check-design` reports neither part breach the leaf states:
`design_from_files` in `devpro/doccheck/planform.py` reads an entry's heading links and pairs only.
It reports both, for each entry inside a `Code delta`, at the line and in the wording the leaf
gives, each with its own `BreachKind`.

**A design diced below its entries is refused.** Against the leaf's *runs on* term and its breach
and wording rows, `design_from_files` (`devpro/doccheck/planform.py`) today reads an entry's part labels
(`_entry_part_breaches`) and its pairs (`_entry_pairs`) in the entry's own file alone, from the
line after its heading to `Part.last`, and reports nothing for an entry that `read_layout` marks as
running on into a later file (`Part.runs_on`). Diced at the default split level, a `####` heading
inside a Code delta entry moves the text after it into a file of its own: a `**TEST:**` label there
is missed and the entry gets a false `entry parts are not CODE then TEST`, and a pair there is
never checked. A new `BreachKind`, `ENTRY_RUNS_ON`, is reported from `design_from_files` for each
entry, in any delta, whose `runs_on` is set: at the entry's heading line, its `found` text that
line, its `accepted` text the remedy the term gives — dice the design with `--split-level 3` — in
the string T10 states. For such an entry `design_from_files` calls neither `_entry_pairs` nor
`_entry_part_breaches`, so it has no pairs and no part breach; its heading's multi-link check
stands. `_PROBLEMS` in `devpro/doccheck/plancheck.py` gives the kind the leaf's wording,
`design diced below its entries`. The kind is not added to `LAYOUT_BREACHES`: the board keeps only
those from `design_from_files`, and refuses a run-on ticket's move itself
(`devpro/kanban/board.py`), so the board is unchanged.

**The order breach's accepted text is built from the labels.** `_entry_part_breaches` spells
`**CODE:**` and `**TEST:**` by hand in the `PARTS_ORDER` breach's `accepted` text; it builds them
from `PART_LABELS`, the text unchanged. A refactor: the leaf stays true.

**TEST:** One integration test file, `tests/dicing/test_check_design_parts.py`, replacing nothing
(the suite is placeholders). Each test writes a design under `tmp_path` and runs the
`devpro check-design <design>` verb in-process as `devpro.cli.main(["check-design", str(design)])`,
reading the exit status from the `SystemExit` it raises and the output through `capsys`. Oracle for all: the
leaf's breach and wording tables. Setup for all: nothing faked; entry headings are plain text, so
no entry has a target and no target file is needed.

- **Well-formed parts pass.** Shows: a Code delta entry holding `**CODE:**` then `**TEST:** none`,
  beside SPEC and ARCHITECTURE entries with no labels, is the final form. Expected: exit 0, no
  breach. Fails on: a check that demands parts of SPEC or ARCHITECTURE entries, or reads a part's
  content.
- **Malformed parts are refused**, parametrized over Code delta entries with: no `**TEST:**`;
  `**TEST:**` before `**CODE:**`; `**CODE:**` twice; no label, heading only; no label, text only;
  two text lines, a blank between them, before `**CODE:**` then `**TEST:**`. Expected: exit 1 and exactly one
  breach line each — at the entry heading with `entry parts are not CODE then TEST` for the first
  five, at the first text line with `entry holds text before its parts` for the last. Fails on: a
  check that finds each label anywhere in the entry without regard to order or count; one that
  passes an entry with no labels; one that ignores text before the parts, or reports it per line
  or in an entry with no label.
- **A label inside fenced code is not a label.** Shows: part labels are read outside fenced code
  only. A Code delta entry whose only `**TEST:**` line sits inside a fenced block. Expected: exit 1,
  `entry parts are not CODE then TEST`. Fails on: label detection that ignores fencing — which
  would also misread every design that quotes a label in a passage, this one included.

**The fenced-label test becomes a row.** No new test. `test_malformed_parts_are_refused` changes:
it gains a seventh parametrized case, id `fenced-test-label`, with the entry body
`test_label_inside_fenced_code_is_not_a_label` uses — `**CODE:**`, then a `**TEST:**` line inside
a fenced block — expected at the entry heading's line with `entry parts are not CODE then TEST`.
`test_label_inside_fenced_code_is_not_a_label` is deleted: the new row asserts exactly what it
asserts. The accepted-text refactor keeps behavior, and no test reads a breach's accepted text, so
no other existing test is expected to break; the done-line run confirms it.

**The test of a design diced below its entries.** The existing tests near the code are the parts
tests above, in `tests/dicing/test_check_design_parts.py`: each writes a monolith whole under
`tmp_path` and none dices it, so nothing in them runs on, none covers this and none changes.
`tests/dicing/test_dicing.py` holds a placeholder, `assert True`, and stands. The one test below is
new, in `tests/dicing/test_check_design_parts.py`, placed after `test_malformed_parts_are_refused`:
it reuses that file's `DESIGN_HEAD`, whose SPEC and ARCHITECTURE entries hold no `####` heading and
so do not run on, and runs the verb in-process as the parts tests do.

- **A design diced below its entries is refused.** New, one test parametrized over three cases.
  Shows: the leaf's *runs on* term and its breach and wording rows — an entry of a diced design, in
  any delta, whose text runs on into another file is reported once, at its heading, as
  `design diced below its entries`, and nothing else in it is checked, its pairs neither checked
  nor counted; and the remedy the breach's accepted text gives, the same design diced with
  `--split-level 3`, passes. Tier: integration; the behavior is the verb's output over a tree the
  real dice writes, neither an interface nor tricky logic. Oracle: the leaf's *runs on* term and
  its breach and wording tables. Setup: nothing faked; the dice is the real verb, so the tree is
  the one a user's dice writes. The two designs, each written as `design.md` under `tmp_path`:
  - The Code delta design: `DESIGN_HEAD` followed by a Code delta entry body of a `**CODE:**` line,
    a `#### Detail` heading, a text line, then `**TEST:** none`, so at the default split level the
    `**TEST:**` label sits in the file the dice writes for `#### Detail`. Its entry heading line is
    the one whose text is `A code change`.
  - The SPEC delta design: a level-1 title and a SPEC delta holding one entry, its heading a link,
    `### [The target leaf](target.md)`, its body one pair, then a `#### Detail` heading and a text
    line. `target.md`, written under `tmp_path`, holds one line that neither the pair's from nor its
    becomes passage matches, so the pair, were it checked, would give `from not found`. Its entry
    heading line is the one whose text opens `[The target leaf](`, the link's target being
    whatever the dice rebased it to.

  The cases: the Code delta design and the SPEC delta design, each diced at the default split
  level, refused; the Code delta design diced with `--split-level 3`, passing. The SPEC delta
  design is not diced at level 3: whole in its file, its pair is checked and gives
  `from not found`, as it should. Each case runs
  `devpro.cli.main(["dice", <design>, "--out", <dir>])`, adding `"--split-level", "3"` in the
  third, into an absent directory under `tmp_path`, then
  `devpro.cli.main(["check-design", <dir>/entry-point.md])`, `<dir>` absolute under `tmp_path`.
  The dice resolves a monolith's links against the working directory (`run_dir = os.getcwd()`,
  passed to `dice` as `root`, in `devpro/dicing/cli.py`), so the test runs with
  `monkeypatch.chdir(tmp_path)`; run from elsewhere, the SPEC design's link is rebased to a
  `target.md` under that directory, not the one the test wrote.
  Each call raises `SystemExit`, which carries its exit status. The dice's exit status is asserted
  0, and its own output read off `capsys` and discarded, before the check runs.

  Expected, for each refused case: the check exits 1 with exactly one stderr breach line, opening
  `<file>:<line>: design diced below its entries: `, where `<file>` is the one `.md` file under
  `<dir>` holding the design's entry heading line, at whatever level the dice rebased it to, and
  `<line>` that line's 1-based number in it, both read from the tree, never written by hand, so the
  test does not pin the dice's file naming. `<file>` is built as the verb prints it: `<dir>` as
  passed joined with that file's path relative to `<dir>`, so an absolute path under `tmp_path`.
  For the passing case: exit 0 and no stderr line. The breach's `accepted` text is not asserted.

  Fails on: the current code, which reports `entry parts are not CODE then TEST` at the Code delta
  entry heading and `from not found` at the SPEC entry's pair, and no run-on breach; a run-on breach
  added while the entry's parts are still read from its own file, which reports the part breach
  beside it, two lines; one added while `_entry_part_breaches` alone is skipped and `_entry_pairs`
  still called, which reports `from not found` beside it in the SPEC case, two lines; one reported
  only for an entry in the Code delta, which leaves the SPEC case `from not found` and no run-on
  breach; one keyed to a `####` heading inside an entry rather than to the entry's text running on
  into a later file (`Part.runs_on`), which refuses the `--split-level 3` case; a run-on breach
  located at the run-on file's line rather than the entry heading; and one worded other than the
  leaf's row.
