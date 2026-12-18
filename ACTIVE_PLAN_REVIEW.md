# Post-plan review — Tests are designed with the change they test

Reviewers: `devpro:python-coder` (T2's code and tests), `devpro:architect` (the part check's
structure, the applied leaves' claims about the code), `devpro:prompt-engineer` (the model-facing
text of T3–T5 and the applied leaves). The three applied leaves match the design's Becomes blocks;
every other claim they make about the code was found true.

## Findings

### R1 — `check-design` refuses a valid diced design

`devpro/doccheck/planform.py`, `_entry_part_breaches`, called from `design_from_files`. The check
reads only the entry's own file (`part.first+1..part.last`) and ignores `Part.runs_on`. Diced at the
default split level, a `####` heading inside a Code delta entry moves the text after it, a
`**TEST:**` label included, into a child file, and the entry gets a false
`entry parts are not CODE then TEST`. Breaks `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`
Terms: a diced design is read as one document, and an entry runs to the next heading of level 3 or
less. Reproduced: `.devpro-temp/T6-py/mono/design.md` passes; its diced form
`.devpro-temp/T6-py/diced/entry-point.md` fails with that breach.

`_entry_pairs` has the same single-file limit, where it fails silently: a pair after an entry's
first `####` heading in a diced design is never checked. It predates this plan.

Both cases arise only in a design diced below its entries: the development and docdicer skills dice
a design with `--split-level 3`, so each entry is one file. The fix is to refuse such a tree, not
to read across it: `check-design` reports a design entry whose text runs on into another file.

A test that fails on the HEAD code is missing: a diced design under `tmp_path` whose `**TEST:**`
label sits in the entry's run-on file, expected to pass. Under `clauses.TEST_REVIEW` this is a
finding: the HEAD code passes every test written.

### R2 — Part-check details

- `planform.py`, the PARTS_ORDER `accepted` text spells `**CODE:**` and `**TEST:**` by hand instead
  of building them from `PART_LABELS`.
- `tests/dicing/test_check_design_parts.py`: `test_label_inside_fenced_code_is_not_a_label` asserts
  exactly what `test_malformed_parts_are_refused` asserts; it belongs as one parametrized row there.

### R3 — The guide's worked example shows the old design form

`devpro/definitions/skills/guide.py`, the worked example's step 3: the design offered holds a SPEC
entry and an ARCHITECTURE entry "describing the export code" and no `## Code delta` entry; step 4's
P2 "writes the export and its tests". It contradicts the same file's *A request becomes a design*,
the development skill's *Design* and `PROJECT_DOCS/SPEC/plan-status-form.md`, and a model learning
the form from the example reproduces it. Step 3 needs a Code delta entry with its `**CODE:**` and
`**TEST:**` parts, and the test review before the prompt-engineer review; P2 implements that entry.

### R4 — The design reference names only one mocking threshold

`devpro/definitions/skills/development/design.py` interpolates `clauses.MOCKING_THRESHOLD_GENERAL`
and says the coding seats carry the criteria too. The seven platform-expert definitions carry
`clauses.MOCKING_THRESHOLD_PLATFORM` instead, so a test entry designed to the reference can be
flagged by a platform expert in its test review. `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` names
the general threshold alone and changes with it.

### R5 — subsystem-map.md names the wrong constant for the reporting duties

`PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` places both Verification-reporting duties in the
test-precondition clause. In the code, `clauses.TEST_PRECONDITION` holds only the
add/change/delete limit and the Blocker sentence; the reporting is in `clauses.DONE_FORMAT`'s
Verification bullet. What the leaf says the seat does is true; the constant it names is not.

### R6 — Test-entry and review wording

- `design.py`: a test entry "names each existing test the change makes obsolete or changes" but not
  what becomes of each, while *Dispatchability* puts "changing them as that entry directs" in scope.
  The entry gives no direction to follow. The leaf carries the same text.
- `skill.py` *Design*: the test review is for an entry "with tests" and goes to the coder for each
  language the `**TEST:**` parts "write tests in". A `**TEST:**` part that only deletes tests
  triggers a review but names no language, so no dispatch goes out.
- `clauses.py`: the Blocker for a named test that cannot be written is stated in both
  `TEST_PRECONDITION` and `DONE_FORMAT`'s Blockers bullet, in all 17 coding seats.
- Wording only, no wrong act expected: `guide.py`'s "reviewed once"; `design.py`'s parts sentence
  omits "leading spaces aside".

### R7 — Findings against settled decisions

Recorded, not routed to a fix; each cuts against a decision the accepted design records.

- The test review's input is only the `**CODE:**` part, the `**TEST:**` part and the statement
  shown, while `clauses.TEST_REVIEW` also asks about duplicate coverage and "every test already ...
  written", which needs the existing suite.
- No reader checks a `**TEST:**` part's per-test fields (behavior, tier, oracle, setup, wrong
  implementation); `check-design` deliberately reads no part content.
- "Unit only for an interface" is read by the reviewer as having no clear referent.
- `TEST_PRECONDITION`'s "your brief" assumes a dispatch; a coder invoked directly with no brief
  writes no tests.
- A plan written without a design states its own test entries, and nothing gives them a test
  review.
