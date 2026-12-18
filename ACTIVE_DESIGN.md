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

## ARCHITECTURE delta

### [subsystem-map.md](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```markdown
  platform-expert groups carry the test-precondition clause, one constant in `clauses.py` beside
  `clauses.TESTS_PROTECT_LOGIC`, which defines the checksum a test must not be: a test the seat
  adds names what it protects — a stated invariant or acceptance criterion no test exercises, or
  the defect a fix closes, with the run that fails before the change — and the seat's report
  names it under Verification.
```

**Becomes:**

```markdown
  platform-expert groups carry the test-precondition clause, one constant in `clauses.py` beside
  `clauses.TESTS_PROTECT_LOGIC`, which defines the checksum a test must not be: the seat adds,
  changes or deletes only the tests its brief names, and reports a test it judges needed beyond
  them under Verification, without writing it; a named test it finds cannot be written as designed
  is a Blocker, not a redesign. The seat's report names, under Verification, the brief's test each
  test it added, changed or deleted implements.
```

**As it stands:**

```markdown
`references/design.md` carries a
  design's final form, its fixed line one constant, and `references/release.md` the release's
  locations.
```

**Becomes:**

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

**As it stands:**

```markdown
The *Design*
  section has the session run `check-design` before a design is offered for acceptance and again
  on an entry added to an accepted design,
```

**Becomes:**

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

**TEST:** none: model-facing text; `just render-diff` shows the rendered change.

### [check-design.md](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md)

**CODE:** `devpro check-design` reports neither part breach the leaf states:
`design_from_files` in `devpro/doccheck/planform.py` reads an entry's heading links and pairs only.
It reports both, for each entry inside a `Code delta`, at the line and in the wording the leaf
gives, each with its own `BreachKind`.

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
