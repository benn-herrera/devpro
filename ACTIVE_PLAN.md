# Active plan — Tests are designed with the change they test

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted. Each package cites the entries it implements
by their heading's anchor. The package that implements a SPEC or ARCHITECTURE entry applies each
`**As it stands:**`/`**Becomes:**` pair verbatim. A Code delta entry's `**CODE:**` part is its
package's scope. Where its `**TEST:**` part designs tests, the package writes those tests and no
others.

## Kickoff

**Base.** HEAD `c61fc924`, with a clean working tree at drafting. Every `file:line` in T1 to T8 is
HEAD's. A package that runs after another may find lines moved; the quoted text and the named
symbol are the locators.

**The design's pairs.** The design holds 9 pairs. `just dev-check-design-deltas-applied` read
`pairs: 9, landed: 0, pending: 9, drifted: 0, conflicting: 0, problems: 0` at drafting. No Becomes
holds a link, so no pair needs a link rebased. T1 applies all 9.

**The design passes its own coming check.** `just dev-check-design` read
`entries: 6, problems: 0` at drafting. Each of its three Code delta entries holds exactly one
`**CODE:**` line followed by exactly one `**TEST:**` line, both at the start of a line and outside
fenced code: `awk 'NR>=199' ACTIVE_DESIGN.md | grep -n -E '^ *\*\*(CODE|TEST):\*\*'` →
lines 5, 17, 21, 35, 39 and 44 of that range, alternating `**CODE:**` and `**TEST:**`. Nothing
stands between any of those entry headings and its `**CODE:**` line except a blank line. So the
design keeps passing once T2 makes `check-design` enforce the parts. T2's done-line shows it does.

**Tests are stubs.** Each file under `tests/` and `devtools/tests/` holds one `assert True`, except
`tests/render/test_render.py`, whose one test pins a tools refusal. No test reads `check-design`,
`planform` or `plancheck`:
`git grep -n -i 'check.design\|planform\|plancheck' -- tests devtools/tests` → nothing. No test or
fixture pins rendered text. Rendered text is verified by `just render` slots compared with
`just render-diff`.

**Battery cost.** An earlier plan measured `just lint` at 1 s and `just test` at 5 s
(`git show 6ba3e7ce^:ACTIVE_PLAN.md`, *Battery cost*). `just dev-check-design` and
`just dev-check-design-deltas-applied` each took under 0.2 s at drafting. `just sweep-python` and
`just render` are unmeasured. Executors report the figure beside each run. The done-line runs once,
at the package's end, never between edits.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. A test runs only
  where an edit's correctness is genuinely in doubt, and then it is the smallest test that could
  fail.
- **Pin before you edit.** A package that renders takes its `before` slot on the unchanged tree,
  before its first edit, and its `after` slot once its edits are done. A slot first taken after an
  edit meets no done-line.
- **Slots.** A package's slots are `<id>-before-claude` and `<id>-after-claude`, where `<id>` is the
  package's ID in lowercase. Render each with `just render <slot>`. Never run
  `just retake-reference`: the session runs it after accepting each of T3, T4, T5, T12, T13 and T14
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **A failing test** on behavior the package does not state it changes is reported, never edited
  to pass.
- **The status document is not yours.** No package edits `ACTIVE_PLAN_STATUS.md`. Scratch goes under
  `.devpro-temp/` only.
- **Commits.** Each package closes in one commit that carries its work and its own paths. The commit
  has a body and the attribution line from the development skill's *Commits and pull requests*.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.

## Order

Every package from T1 to T5, and every burndown item, shares one build: `just test` runs
`check-links` over `PROJECT_DOCS`, and `just lint` covers all of `devpro/`. So they run serially,
in table order.

The documents lead the code. After T1 lands, the applied leaves describe what T2 to T5 then build:
`check-design`'s part breaches (T2), the coding seats' test rules (T3), and the development skill's
design form, test review and test-entry citation (T4, T5). That breakage is T1's, and T2 to T5
resolve it.

T6 reviews T1 to T5. T7 drafts T6's findings into items T9 to T14 under *Post-plan burndown*. The
burndown, too, puts the documents first: T9 applies the design's amended pairs to
`subsystem-map.md`, and the leaf then describes what T13 and T14 build. That breakage is T9's, and
T13 and T14 resolve it. T10 applies the three pairs the design adds to `check-design.md` together
with the code that makes them true, in one commit, so that leaf never describes a check the code
lacks. T8, the version bump, runs last, after T9 to T14 have landed, so the bumped
version ships all of this plan's work.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| T1 | The contract documents take the design's pairs | persistent | mechanical | first |
| T2 | `check-design` reports a Code delta entry's part breaches | shipped | expert | after T1 lands |
| T3 | The coding seats write only the tests their brief names | shipped | mechanical | after T2 lands |
| T4 | The development skill and the guide state the design form, the test review and the test entry | shipped | mechanical | after T3 lands |
| T5 | The architect revises to a test review; the prompt engineer's *Delta form* splits by delta | shipped | mechanical | after T4 lands |
| T6 | Post-plan review of T1 to T5 | persistent | expert | after T5 lands |
| T7 | Post-plan burndown: draft T6's items | persistent | expert | after T6 lands |
| T9 | `subsystem-map.md` takes the design's amended pairs | persistent | mechanical | after T7 lands |
| T10 | `check-design` refuses a design diced below its entries | shipped | expert | after T9 lands |
| T11 | The order breach's accepted text and the fenced-label row | shipped | mechanical | after T10 lands |
| T12 | The guide's walkthrough and worked example show the design form | shipped | mechanical | after T11 lands |
| T13 | The design reference and the test review complete the test entry | shipped | mechanical | after T12 lands |
| T14 | The test precondition states the acts alone | shipped | mechanical | after T13 lands |
| T8 | Minor version bump, 0.19.2 to 0.20.0 | shipped | mechanical | last, after T9 to T14 land |

## T1 — The contract documents take the design's pairs

**Agent.** `devpro:prompt-engineer`. The project documents are that seat's.

**Implements** every pair in the design, 9 in all:

- [plan-status-form.md](ACTIVE_DESIGN.md#plan-status-formmd): two pairs, in
  `PROJECT_DOCS/SPEC/plan-status-form.md`;
- [check-design.md](ACTIVE_DESIGN.md#check-designmd): three pairs, in
  `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`;
- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd): four pairs, in
  `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

**Scope.** Those three leaves alone. Each Becomes is applied verbatim, over its As it stands. No
Becomes holds a link (Kickoff), and no heading changes, so no anchor moves.

**Done-line.** Run once, at the package's end:

- `just dev-check-design-deltas-applied` exits 0 and reports
  `pairs: 9, landed: 9, pending: 0, drifted: 0, conflicting: 0, problems: 0`.
- `just dev-check-links` passes.
- The doc-set search
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
  `git grep -n -i -E 'names what it protects|names the defect|the defect a fix closes|fails before the change|reviewed once|design.s one review|for a fix, what the code|code changes that leave' -- PROJECT_DOCS`.
  At drafting it returned only the three replaced lines of `subsystem-map.md`, at `:15`, `:16` and
  `:136`, so after the application it returns nothing. Report any hit, and any other statement you
  find that the application leaves false, without editing it.

**Commit.** The three leaves.

## T2 — `check-design` reports a Code delta entry's part breaches

**Agent.** `devpro:python-coder`.

**Precondition.** T1 is `landed`: `just dev-check-design-deltas-applied` reports `landed: 9`.

**Implements** [check-design.md](ACTIVE_DESIGN.md#check-designmd-1), its `**CODE:**` and its
`**TEST:**` parts. The behavior is SPEC's, as T1 applied it:
`PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md` (the **part label** and **parts** terms, the
two breach rows and their two `<problem>` rows) and `PROJECT_DOCS/SPEC/plan-status-form.md` (the
reader's new bullet).

**Scope.**

- `devpro/doccheck/planform.py`: `BreachKind` and `design_from_files`, plus whatever helper the
  part reading needs.
- `devpro/doccheck/plancheck.py`: `_PROBLEMS`.
- `tests/dicing/test_check_design_parts.py`: a new file holding the tests the entry's `**TEST:**`
  part designs.

**Facts.**

1. The entry branch reads heading links and pairs only.
   `sed -n 834,847p devpro/doccheck/planform.py` → the `elif in_delta:` branch of
   `design_from_files`. It reduces the heading's links (`links = link_targets(part.heading)`),
   reports `BreachKind.MULTI_LINK`, and reads pairs through `_entry_pairs` where the entry has a
   target. Which delta a part sits in is read at `:819`, `in_delta = part.heading in DELTA_HEADINGS`.
   The delta's own heading text is `"Code delta"` (`:44`,
   `DELTA_HEADINGS = ("SPEC delta", "ARCHITECTURE delta", "Code delta")`).
2. An entry's body is `lines[part.first + 1 : part.last + 1]` of its file. `Part.last` is "the last
   non-blank line before the next heading of level 3 or less" (`planform.py`, the `Part` dataclass).
   Per-line fence flags are `fenced[part.path]`, read as `_entry_pairs` reads them (`not fenced[i]`).
3. The two new kinds go after `MULTI_LINK`:
   `grep -n 'MULTI_LINK = ' devpro/doccheck/planform.py` → `91:    MULTI_LINK = "multi-link"`.
   Add `PARTS_PREFACE = "parts-preface"` and `PARTS_ORDER = "parts-order"`.
4. Problem wording lives in `_PROBLEMS`, one entry per kind:
   `grep -n 'BreachKind.MULTI_LINK:' devpro/doccheck/plancheck.py` →
   `55:    BreachKind.MULTI_LINK: "entry heading carries more than one link",`. Add, after it,
   `BreachKind.PARTS_PREFACE: "entry holds text before its parts",` and
   `BreachKind.PARTS_ORDER: "entry parts are not CODE then TEST",`. These are the leaf's
   `<problem>` texts, exactly.
5. Referencing files. `git grep -l 'BreachKind' -- devpro devtools tests` →
   `devpro/doccheck/plancheck.py`, `devpro/doccheck/planform.py`. Both are in scope. The board
   reads `design_from_files` too (`devpro/kanban/board.py:387`), but it keeps only
   `b.kind in LAYOUT_BREACHES` (`:389`), so the new kinds do not reach it, and the board needs no
   change.

**The rules, as the leaf states them.**

- A **part label** is a line in a Code delta entry, outside fenced code, that opens with
  `**CODE:**` or `**TEST:**` once its leading spaces are set aside. Nothing after a label is read.
- `PARTS_ORDER`: the entry's part labels, in order, are not exactly `**CODE:**` then `**TEST:**`.
  This covers an entry with no labels at all. It is reported at the entry heading's line, and
  `found` is the heading line. `accepted`:
  `one **CODE:** part label, then one **TEST:** part label, each opening a line outside fenced code`.
- `PARTS_PREFACE`: the entry has at least one part label, and a non-blank line sits between its
  heading and the first label. It is reported once per entry, at the first such line, and `found`
  is that line. `accepted`:
  `nothing between a Code delta entry's heading and its first part label: move this line into a part`.
- One entry can breach both rules. SPEC and ARCHITECTURE entries are never read for labels.

**Tests.** Write the three tests [the entry's `**TEST:**` part](ACTIVE_DESIGN.md#check-designmd-1)
designs, as it designs them, and no others:

- **Well-formed parts pass.**
- **Malformed parts are refused**, parametrized over its six cases.
- **A label inside fenced code is not a label.**

Each test calls `devpro.cli.main(["check-design", str(design)])` on a design written under
`tmp_path`. It reads the exit status from the `SystemExit` that call raises: `cli.py:244` is
`sys.exit(run_checks(args, parser=parser))`, so a pass raises it too, with code 0. It reads the
output through `capsys`. The breach lines are stderr; the summary is stdout. The defect the tests
fail on: `check-design` today reads no part label, so a malformed Code delta entry passes. Before
editing `planform.py`, run `just test < /dev/null > .devpro-temp/T2-test-before.log 2>&1`. There is
no narrower target: `just test` runs the whole battery — pytest over `tests/` and `devtools/tests/`,
then bun, `check-links` and `check-wheel` (`devtools/scripts/test.sh`) — and a path argument only
adds to pytest's collection, so pass none. The run exits non-zero. Read its pytest lines for
`tests/dicing/test_check_design_parts.py`: 7 failed — the six malformed cases and the fenced case —
and 1 passed, the well-formed case; every other test passes. Report that run under Verification.
If a test cannot be written as the entry designs it, report it as a Blocker; do not redesign it.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict:
  one idea, or not.
- `just dev-check-design` exits 0 and reports `entries: 6, problems: 0`. This is the new check's
  real-tree case: the active design, whose Code delta entries are in the new form.

**Commit.** `devpro/doccheck/planform.py`, `devpro/doccheck/plancheck.py` and
`tests/dicing/test_check_design_parts.py`.

## T3 — The coding seats write only the tests their brief names

**Agent.** `devpro:python-coder`.

**Implements** [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), its `devpro/clauses.py`
part: `TEST_PRECONDITION`, the Verification and Blockers bullets of `DONE_FORMAT`, and the closing
sentence of `TEST_REVIEW`. Its `**TEST:**` is none.

**Scope.** `devpro/clauses.py`: those three constants, and nothing else in them. No type, signature
or test double changes.

**Carriers.** No definition module is edited. The constants reach their carriers by interpolation:

- `TEST_PRECONDITION` reaches 16 carriers.
  `git grep -l 'clauses.TEST_PRECONDITION' -- devpro/definitions` → `android_app_expert.py`,
  `c_coder.py`, `cpp_coder.py`, `generalist_coder.py`, `go_coder.py`, `ios_app_expert.py`,
  `linux_app_expert.py`, `linux_kernel_driver_expert.py`, `lua_coder.py`, `macos_app_expert.py`,
  `python_coder.py`, `rust_coder.py`, `shell_dsl_coder.py`, `typescript_coder.py`,
  `web_app_expert.py`, `windows_app_expert.py`.
- `DONE_FORMAT` reaches the same 16, through `CODER_OUTPUT_FORMAT` (`clauses.py:487`).
- `TEST_REVIEW` reaches the same 16 and `architect.py`: through `WHEN_REVIEWING_SECTION`
  (`clauses.py:245`), and directly in `shell_dsl_coder.py:134` and `architect.py:218`.

**Facts and edits.** Each edit replaces the quoted text exactly, and everything else stands.

1. `TEST_PRECONDITION`.
   - Fact: `grep -n '^TEST_PRECONDITION = ' devpro/clauses.py` →
     `183:TEST_PRECONDITION = """**Test precondition.** A test you add names what it protects: a stated invariant or acceptance criterion no test exercises, or the defect a fix closes, and for a defect, the run that fails before the change."""`
   - Edit: line 183 becomes:

     ```text
     TEST_PRECONDITION = """**Test precondition.** Add, change or delete only the tests your brief names. A test your brief names that you find cannot be written as designed is a Blocker, not a redesign."""
     ```

     The constant states the acts only. Where each is reported — a test judged needed beyond the
     brief under Verification, a test that cannot be written under Blockers — is `DONE_FORMAT`'s
     (edits 2 and 3), and is not restated here.

2. `DONE_FORMAT`'s Verification bullet.
   - Fact: `sed -n 479p devpro/clauses.py` holds
     `for each test you added, what it protects, as the test precondition names it;`.
   - Edit: that span becomes
     `for each test you added, changed or deleted, the test in your brief it implements; each test you judge needed beyond those your brief names, which you did not write;`.
     The rest of the line stands.
3. `DONE_FORMAT`'s Blockers bullet.
   - Fact: `sed -n 482p devpro/clauses.py` →
     `- **Blockers**: any issues that prevent completing the task or that require human/coordinator decision"""`
   - Edit: line 482 becomes:

     ```text
     - **Blockers**: any issues that prevent completing the task or that require human/coordinator decision, a test your brief names that cannot be written as designed among them"""
     ```

4. `TEST_REVIEW`'s closing sentence.
   - Fact: `sed -n 223p devpro/clauses.py` ends
     `Propose a new test only for a stated invariant or acceptance criterion that no test exercises, or for the defect a fix claims to close — the one test that must fail before it."""`
   - Edit: that sentence becomes
     `A missing test is a finding only where a plausible wrong implementation passes every test already designed or written: name that implementation and the test that would fail on it."""`.
     The rest of the line stands.

**Verification.** Render `t3-before-claude` before the first edit and `t3-after-claude` after the
last. Then `just render-diff t3-before-claude t3-after-claude` lists exactly 18 files. Seventeen
are under `devpro/skills/devpro/agents/`: `android-app-expert.md`, `architect.md`, `c-coder.md`,
`cpp-coder.md`, `generalist-coder.md`, `go-coder.md`, `ios-app-expert.md`, `linux-app-expert.md`,
`linux-kernel-driver-expert.md`, `lua-coder.md`, `macos-app-expert.md`, `python-coder.md`,
`rust-coder.md`, `shell-dsl-coder.md`, `typescript-coder.md`, `web-app-expert.md` and
`windows-app-expert.md`. The eighteenth is the copy of the edited source each slot carries,
`devpro/skills/devpro/tools/devpro/clauses.py`. Each `diff -u` changes only the texts above:
`architect.md` changes only `TEST_REVIEW`'s closing sentence. Report the output and the slot paths.

**Done-line.** Run once, at the package's end:

- `just lint` passes.
- `just test` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- `just spellings` runs. Report any hit in a changed line.

**Commit.** `devpro/clauses.py`.

## T4 — The development skill and the guide state the design form, the test review and the test entry

**Agent.** `devpro:python-coder`.

**Implements:**

- [plan-status-form.md](ACTIVE_DESIGN.md#plan-status-formmd-1), its `skill.py`, `design.py` and
  `guide.py` parts;
- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), its `skill.py`, `design.py` and
  `guide.py` parts.

Each entry's `**TEST:**` is none.

**Scope.**

- `devpro/definitions/skills/development/skill.py`: `SKILL_BODY`'s *Design*, *Plans* and
  *Dispatchability* sections, at the sites below.
- `devpro/definitions/skills/development/design.py`: its imports and `DESIGN_BODY`.
- `devpro/definitions/skills/guide.py`: the `references/using.md` body's *A request becomes a
  design* section, at the sites below.

No type or signature changes. Every passage below is model-facing text, given exactly: apply it as
written. Each site is located by its quoted text, never by line number: edits 2, 3 and 8 add lines
and edit 6 adds two, so every later site in the same file moves. The HEAD line numbers given are
orientation only; the `grep` that finds each anchor is given beside it. The design form's markdown literals (`**CODE:**`, `**TEST:**`) hold no braces, so they
are safe inside the f-strings.

### skill.py

1. The architect's revision.
   - Fact: `grep -n 'which also makes the one revision that follows' devpro/definitions/skills/development/skill.py`
     → one hit, the second line of this four-line bullet (HEAD `:114-117`):

     ```text
     - A design the session dispatches an agent to draw up goes to `{clauses.ref(name="architect")}`,
       which also makes the one revision that follows the design's one
       `{clauses.ref(name="prompt-engineer")}` review (*Plans*). *Purpose:* the design is drafted and
       revised by one seat, as the plan is.
     ```

   - Edit: that bullet becomes:

     ```text
     - A design the session dispatches an agent to draw up goes to `{clauses.ref(name="architect")}`,
       which also makes the revision that follows each of the design's reviews: its test review and
       its one `{clauses.ref(name="prompt-engineer")}` review (*Plans*). *Purpose:* the design is
       drafted and revised by one seat, as the plan is.
     ```

2. The final form.
   - Fact: ``grep -n 'are written. Its only `##` sections are' devpro/definitions/skills/development/skill.py``
     → one hit, the first of these six lines; the span ends at the next line holding
     `translate into it.` (HEAD `:124-129`):

     ```text
       are written. Its only `##` sections are `{SPEC_DELTA_TERM}`, `{ARCHITECTURE_DELTA_TERM}` and
       `{CODE_DELTA_TERM}`, spelled exactly so, in that order; it carries each one its change has entries
       for, and at least one. Scope, sequencing and release belong to the plan, and a decision finer than
       SPEC.md and ARCHITECTURE.md record is the executing agent's call. *Purpose:* what the user accepts
       is the change the work lands in the documents and the code, not a description a later step must
       translate into it.
     ```

   - Edit: those six lines become:

     ```text
       are written. Its only `##` sections are `{SPEC_DELTA_TERM}`, `{ARCHITECTURE_DELTA_TERM}` and
       `{CODE_DELTA_TERM}`, spelled exactly so, in that order; it carries each one its change has entries
       for, and at least one. Every code change the design makes is a `{CODE_DELTA_TERM}` entry, a change
       that implements one of its `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` entries included,
       holding two parts: `**CODE:**`, the code change, then `**TEST:**`, the design of the tests that
       show it. `{SPEC_DELTA_TERM}` and `{ARCHITECTURE_DELTA_TERM}` entries change only their documents.
       Scope, sequencing and release belong to the plan. A decision finer than SPEC.md and
       ARCHITECTURE.md record is the executing agent's call: how the code inside a `{CODE_DELTA_TERM}`
       entry is written, never whether a code change or a test exists. *Purpose:* what the user accepts
       is the change the work lands in the documents, the code and its tests, not a description a later
       step must translate into it.
     ```

3. The review order: a new bullet.
   - Fact: `grep -n 'complete, so no plan is written from a design still deciding.' devpro/definitions/skills/development/skill.py`
     → one hit, the last line of the bullet opening
     `- A design is offered for acceptance only in its final form, with no open question, and the user`
     (HEAD `:136-139`).
   - Edit: directly after that line, insert:

     ```text
     - Once the final form passes `check-design` and before it is offered, the design has two reviews,
       each followed by one revision by the design's author: first a test review, then its one
       `{clauses.ref(name="prompt-engineer")}` review (*Plans*). The test review is one dispatch to the
       coder for each language the design's `**TEST:**` parts write tests in, and its revision follows
       once all of its dispatches have returned. Its brief gives, for each `{CODE_DELTA_TERM}` entry
       with tests, only the entry's `**CODE:**` part, its `**TEST:**` part and the SPEC.md or
       ARCHITECTURE.md statement its tests show, and the coder judges them by the test-review clause
       its definition carries. A design whose every `**TEST:**` part is none has no test review. A
       `{CODE_DELTA_TERM}` entry with tests added to an accepted design gets a test review of that
       entry alone, followed by the author's one revision. *Purpose:* the tests are judged for test
       quality alone, by the seat that will write them, while a sentence of the design can still
       change them.
     ```

4. *Plans*: the design's one review.
   - Fact: ``grep -n "A design's one review is of its final form" devpro/definitions/skills/development/skill.py``
     → one hit, the first of these two lines (HEAD `:224-225`):

     ```text
       reopened unless the change targets them. A design's one review is of its final form, before the
       user accepts it; rewriting in-progress sections into entries does not trigger a review.
     ```

   - Edit: those two lines become:

     ```text
       reopened unless the change targets them. A design's one `{clauses.ref(name="prompt-engineer")}`
       review is of its final form, after its test review (*Design*) and before the user accepts it;
       rewriting in-progress sections into entries does not trigger a review.
     ```

5. *Dispatchability*: the two test bullets.
   - Fact: `grep -n 'a package that changes a stated behavior names the tests' devpro/definitions/skills/development/skill.py`
     → one hit, the first of these seven lines; the span ends at the line holding
     `defect is refused before a dispatch exists;` (HEAD `:305-311`):

     ```text
     - a package that changes a stated behavior names the tests and fixtures pinning it, and updating
       them is in scope; a test failing on behavior the package does not state it changes is reported as
       a finding, never edited to pass. *Purpose:* an expectation moves only with its requirement, so an
       invariant test still stops wrong work;
     - a package that adds a test names the defect the test fails on, by the test-precondition clause
       the coder and platform-expert definitions carry. *Purpose:* an order for a test with no named
       defect is refused before a dispatch exists;
     ```

   - Edit: those seven lines become:

     ```text
     - a package that changes a stated behavior names the tests and fixtures pinning it — the existing
       tests its test entry lists — and changing them as that entry directs is in scope; a test failing
       on behavior the package does not state it changes is reported as a finding, never edited to pass.
       *Purpose:* an expectation moves only with its requirement, so an invariant test still stops wrong
       work;
     - a package that adds, changes or deletes a test cites the test entry it implements: its design's
       `**TEST:**` part, or, for a plan written without a design, one the plan states beside the package
       in the same form (`references/design.md`). A package implementing a settled test entry is rated
       as any other: mechanical where the entry leaves no choice. *Purpose:* the coder writes the tests
       designed with the change, and decides none of them;
     ```

### design.py

6. The import.
   - Fact: `grep -n '^from .skill import' devpro/definitions/skills/development/design.py` → one hit,
     `from .skill import ARCHITECTURE_DELTA_TERM, CODE_DELTA_TERM, DESIGN_SUMMARY_LINE_TERM, SPEC_DELTA_TERM`,
     after the docstring and a blank line (HEAD `:3`).
   - Edit: insert `from devpro import clauses` and a blank line before the `from .skill` line, as
     `post_plan_review.py:3-5` orders its imports. A body may name `clauses`
     (`PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`, *A definition package is one
     definition*: the body is "the one module-level constant that may name `clauses`").
7. The Code delta bullet and the test entry.
   - Fact: ``grep -n 'holds one `###` entry per leaf or section the code is held to, for code changes' devpro/definitions/skills/development/design.py``
     → one hit, the bullet opening
     ``- `{CODE_DELTA_TERM}` holds one `###` entry per leaf or section the code is held to, for code changes``;
     the span runs from that line through the body's end, the line `  lands code they do not describe."""`
     (HEAD `:26-39`; edit 6 moves it down two lines).
   - Edit: that span becomes:

     ```text
     - `{CODE_DELTA_TERM}` holds every code change the design makes, a change that implements one of its
       `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` entries included; those entries change only
       their documents. It holds one `###` entry per leaf or section the code is held to. Code that no
       leaf or section describes gets an entry under `{ARCHITECTURE_DELTA_TERM}` describing it, and its
       change a `{CODE_DELTA_TERM}` entry held to that description.
       - The heading names the leaf or section whose statements the entry's code change must keep true,
         as for the other deltas: a link where it exists, plain text where this design creates it.
       - The body holds two parts, each opened by its label at the start of a line, with nothing before
         the first: `**CODE:**`, the code change, then `**TEST:**`, the design of the tests that show
         it. What a part holds is the design's own; `**TEST:** none` is a test part.
       - The code part states, for new behavior, what the code does to meet the leaf or section; for a
         fix, what the code does against what the leaf or section says; for a refactor, what changes in
         the code and that the leaf or section stays true. Nothing is applied to the leaf or section.
       - The test part is the entry's test entry. For each test, it gives: the behavior the test shows,
         as a SPEC.md or ARCHITECTURE.md statement gives it; its tier, unit only for an interface,
         tricky logic or tricky math, and otherwise an integration test; its oracle, the source of its
         expected answer, never the code's own output; its setup, what runs real and what is faked,
         each fake at a collaborator's public interface; and the wrong implementation it fails on.
         After the tests, it names each existing test the change makes obsolete or changes.
       - Two cases are called out. An entry whose `**CODE:**` is none may have tests that make an
         existing behavior an invariant. A change that keeps behavior has a `**TEST:**` of none where no
         existing test is expected to break, which the package's done-line run confirms; otherwise its
         `**TEST:**` names each existing test the change would break as over-catching, to be loosened
         or deleted, never updated to the new code.

       *Purpose:* each designed code change answers to a statement the documents make and arrives with
       its tests designed, so no design lands code the documents do not describe and no executor
       decides what a test shows.

     A test entry is designed to these criteria, which the coding seats carry too:

     {clauses.TESTS_PROTECT_LOGIC}

     {clauses.INTEGRATION_ARTIFACT}

     {clauses.MOCKING_THRESHOLD_GENERAL}"""
     ```

   Interpolate the three constants, never a copy
   ([Shared text is one constant](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shared-text-is-one-constant.md)).
   None of them is in any other file the rendered `references/design.md` loads with it:
   `git grep -n -e TESTS_PROTECT_LOGIC -e INTEGRATION_ARTIFACT -e MOCKING_THRESHOLD_GENERAL -- devpro/definitions/harness_agents_file.py devpro/definitions/skills`
   → nothing.

### guide.py

8. The walkthrough's final form.
   - Fact: `grep -n 'When no question is open' devpro/definitions/skills/guide.py` → one hit, the first
     of these eight lines; the span ends at the line `  true.` after
     `what the document says, or, for a refactor,` (HEAD `:308-315`):

     ```text
     - **When no question is open** the session puts it in final form, checks it with `check-design`,
       has it reviewed once, and offers it. The final form: a title; a few sentences of intent; a fixed
       line saying that summary is lossy and the entries are authoritative; then `## SPEC delta`,
       `## ARCHITECTURE delta` and `## Code delta`, those it needs, in that order. Each entry names the
       document leaf or section it changes and holds the exact passage and its replacement, the whole
       of a new text, or a removal; a Code delta entry states, for a fix, what the code does against
       what the document says, or, for a refactor, what changes in the code and that the document stays
       true.
     ```

   - Edit: those eight lines become:

     ```text
     - **When no question is open** the session puts it in final form, checks it with `check-design`,
       has its tests reviewed, where it designs any, by the coder for each language they are written
       in, then has it reviewed once, and offers it. The final form: a title; a few sentences of
       intent; a fixed line saying that summary is lossy and the entries are authoritative; then
       `## SPEC delta`, `## ARCHITECTURE delta` and `## Code delta`, those it needs, in that order. A
       SPEC or ARCHITECTURE entry names the document leaf or section it changes and holds the exact
       passage and its replacement, the whole of a new text, or a removal; it changes only that
       document. Every code change is a Code delta entry, which names the leaf or section the code
       must keep true and holds two parts: `**CODE:**`, the code change, and `**TEST:**`, the design
       of the tests that show it — for each test, what it shows, how, and the wrong code it catches —
       or none.
     ```

9. The user's acceptance.
   - Fact: `grep -n 'entries are the change the work makes to SPEC.md, ARCHITECTURE.md and the code:' devpro/definitions/skills/guide.py`
     → one hit,
     `  entries are the change the work makes to SPEC.md, ARCHITECTURE.md and the code: they reach the`
     (HEAD `:317`; edit 8 moves it down three lines).
   - Edit: `and the code:` on that line becomes `and the code and its tests:`.

**Verification.** Render `t4-before-claude` before the first edit and `t4-after-claude` after the
last. Then `just render-diff t4-before-claude t4-after-claude` lists exactly six files: the three
rendered bodies, `devpro/skills/devpro/skills/development/SKILL.md`,
`devpro/skills/devpro/skills/development/references/design.md` and
`devpro/skills/devpro/skills/guide/references/using.md`; and the copy of each edited source each
slot carries, `devpro/skills/devpro/tools/devpro/definitions/skills/development/skill.py`,
`devpro/skills/devpro/tools/devpro/definitions/skills/development/design.py` and
`devpro/skills/devpro/tools/devpro/definitions/skills/guide.py`. Each `diff -u` changes only the
passages above. In `design.md`, the three clauses appear rendered whole, each as its own paragraph. Report
the output and the slot paths.

**Done-line.** As T3's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the package's end.

**Commit.** `devpro/definitions/skills/development/skill.py`,
`devpro/definitions/skills/development/design.py` and `devpro/definitions/skills/guide.py`.

## T5 — The architect revises to a test review; the prompt engineer's *Delta form* splits by delta

**Agent.** `devpro:python-coder`.

**Implements:**

- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), its `architect.py` part;
- [plan-status-form.md](ACTIVE_DESIGN.md#plan-status-formmd-1), its `prompt_engineer.py` part.

Each entry's `**TEST:**` is none.

**Scope.** `devpro/definitions/agents/architect.py`: the *Revision* seat bullet.
`devpro/definitions/agents/prompt_engineer.py`: the *Delta form* paragraph. Nothing else changes in
either file.

1. The *Revision* seat.
   - Fact: `sed -n 79,81p devpro/definitions/agents/architect.py` →

     ```text
     - **Revision**: a plan or a design revised to a `{clauses.ref(name="prompt-engineer")}` review's
       findings — the skill's *Plans*, and the sections that state the revised artifact's form. The
       review is that seat's to run; the revision is yours.
     ```

   - Edit: those lines become:

     ```text
     - **Revision**: a plan or a design revised to a `{clauses.ref(name="prompt-engineer")}` review's
       findings, or a design revised to its test review's — the skill's *Design* and *Plans*, and the
       sections that state the revised artifact's form. The review is the reviewing seat's to run; the
       revision is yours.
     ```

2. *Delta form*.
   - Fact: `sed -n 215,218p devpro/definitions/agents/prompt_engineer.py` →

     ```text
     **Delta form** — a design whose `##` sections are delta sections (`## SPEC delta`,
     `## ARCHITECTURE delta`, `## Code delta`) holds only entries, each of which applies to its target
     with nothing left to interpret. A violation is an entry an executor would have to interpret (quote
     it; name what is missing).
     ```

   - Edit: those lines become:

     ```text
     **Delta form** — a design whose `##` sections are delta sections (`## SPEC delta`,
     `## ARCHITECTURE delta`, `## Code delta`) holds only entries. A SPEC or ARCHITECTURE entry applies
     to its target with nothing left to interpret. A Code delta entry is held to its target, the leaf or
     section whose statements its code change must keep true, and carries its `**CODE:**` and
     `**TEST:**` parts. A violation is a SPEC or ARCHITECTURE entry an executor would have to interpret,
     or a Code delta entry whose change its target does not describe (quote it; name what is missing).
     ```

**Verification.** Render `t5-before-claude` before the first edit and `t5-after-claude` after the
last. Then `just render-diff t5-before-claude t5-after-claude` lists exactly four files:
`devpro/skills/devpro/agents/architect.md` and `devpro/skills/devpro/agents/prompt-engineer.md`,
and the copy of each edited source each slot carries,
`devpro/skills/devpro/tools/devpro/definitions/agents/architect.py` and
`devpro/skills/devpro/tools/devpro/definitions/agents/prompt_engineer.py`. Each `diff -u` changes
only its passage above. Report the output and the slot paths.

**Done-line.** As T3's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the package's end.

**Commit.** `devpro/definitions/agents/architect.py` and
`devpro/definitions/agents/prompt_engineer.py`.

## T6 — Post-plan review of T1 to T5

- **Reviewers.** These are the post-plan reviewers for what T1 to T5 changed substantively:
  - `devpro:python-coder`: T2's part reading in `planform.py`, its wording in `plancheck.py`, and
    the tests in `tests/dicing/test_check_design_parts.py`;
  - `devpro:architect`: the structure of the part check, and the claims the three applied leaves
    make about the code;
  - `devpro:prompt-engineer`: the model-facing text of T3, T4 and T5, and the three applied leaves.

  No README or human-facing guide changes, so there is no `devpro:tech-writer` seat. Each reviewer
  gets the project documents and the design, not this plan, and writes their own review under
  `.devpro-temp/`. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes T1 to T5 landed, judged against the project documents and fitness for
  purpose. T6 is dispatched once all five are `landed`.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp'` is taken before the reviewers are dispatched
    and again when they return, and the two outputs match.

## T8 — Minor version bump, 0.19.2 to 0.20.0

**Agent.** `devpro:python-coder`.

**Why minor.** `devpro check-design` now refuses designs it accepted before: a Code delta entry
without its parts. The shipped process also changes the design form that every project running it
writes.

**Scope.** `devpro/__init__.py`'s `__version__` line alone. The version has one home there
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).
This plan carries no `Release:` line, so the bump is not a formal release, and no tag is cut.

**Precondition.** The burndown items T9, T10, T11, T12, T13 and T14 are each `landed`.

- Fact: `grep -n '__version__ = ' devpro/__init__.py` → `74:__version__ = "0.19.2"`.
- Edit: run `just bump-version m`, which rewrites that line to `__version__ = "0.20.0"`. Edit the
  file by no other means.

**Verification.** Render `t8-before-claude` before the bump and `t8-after-claude` after it. Then
`just render-diff t8-before-claude t8-after-claude` lists exactly four files: the plugin manifest,
`devpro/skills/devpro/.claude-plugin/plugin.json`; the two agents files that carry the begin
marker, `devpro/AGENTS.md` and `devpro/harness/claude/CLAUDE.md`; and the copy of the edited source
each slot carries, `devpro/skills/devpro/tools/devpro/__init__.py`. Their `diff -u` changes only the
manifest's `version` line, each agents file's begin marker line and the copy's `__version__` line. Report the output and the slot paths.

**Done-line.** `just test` passes, once, at the package's end. Its `check-wheel` builds and proves
the wheel at the new version.

**Commit.** `devpro/__init__.py`.

## Post-plan burndown

### T7 — Post-plan burndown: draft T6's items

The items below are drafted from [ACTIVE_PLAN_REVIEW.md](ACTIVE_PLAN_REVIEW.md), one per root-cause
group of its findings R1 to R6. R7 is recorded there and routed to no item. Each item implements
what the design's entries now state for those findings, with the user's decision on designing and
reviewing a test entry, and, for T10, the user's decision that a design diced below its entries is
refused. Facts are read at `71391bc9`, with T7's edits to the design and this plan on top, except
T10's, which were redrafted later and state their own base. An item that runs after another may find lines moved; the quoted text and the named symbol
are the locators. The Kickoff's rules hold for every item.

| Item | Findings |
| --- | --- |
| T9 | R4, R5 and R6's first three bullets, the leaf's side, with the user's decision |
| T10 | R1, with the user's decision that a design diced below its entries is refused |
| T11 | R2 |
| T12 | R3, and R6's "reviewed once" |
| T13 | R4, R6's first two bullets and its parts-sentence wording, the code's side, with the user's decision |
| T14 | R6's third bullet |

### T9 — `subsystem-map.md` takes the design's amended pairs

**Agent.** `devpro:prompt-engineer`. The project documents are that seat's.

**Implements** three of the four pairs of
[subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd), in `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`:
the first (the test-precondition clause), the second (the design reference's test entry) and the
third (the *Design* section's test review). Each pair's As it stands is the leaf's text as T1
applied it; its Becomes is the final text. The fourth pair (*Dispatchability*) landed in T1 and
stands.

**Scope.** That leaf alone. Each Becomes is applied verbatim, over its As it stands. No Becomes
holds a link, and no heading changes, so no anchor moves.

**Facts.**

1. `just dev-check-design-deltas-applied` →
   `pairs: 9, landed: 6, pending: 3, drifted: 0, conflicting: 0, problems: 0`, exit 1. The three
   pending pairs are this item's: design lines 107, 131 and 177, each
   `pending: …/PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.
2. Each As it stands occurs once in the leaf: the first at `subsystem-map.md:13-18`, from
   `  platform-expert groups carry the test-precondition clause` to `test it added, changed or
   deleted implements.`; the second at `:115-129`, from `` `references/design.md` carries a `` to
   `` `clauses.MOCKING_THRESHOLD_GENERAL`, interpolated, not restated. ``; the third at
   `:129-140`, from `The *Design*` to `followed by the author's one revision.` Line 129 holds the
   end of the second and the start of the third; line 140 runs on into `*Roadmap tickets* has it
   run`, which stands.

**Done-line.** Run once, at the item's end:

- `just dev-check-design-deltas-applied` exits 0 and reports
  `pairs: 9, landed: 9, pending: 0, drifted: 0, conflicting: 0, problems: 0`.
- `just dev-check-links` passes.
- The doc-set search
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
  ``git grep -n -E 'Blocker, not a redesign|write tests in|entry with tests|MOCKING_THRESHOLD_GENERAL`, interpolated|obsolete or changes\. ' -- PROJECT_DOCS``.
  At drafting it returned six lines, all in `subsystem-map.md`: `:17`, `:122`, `:129`, `:134`,
  `:135` and `:139`, each inside a replaced passage. After the application it returns nothing.
  Report any hit, and any other statement you find that the application leaves false, without
  editing it.

**Commit.** `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.

### T10 — `check-design` refuses a design diced below its entries

**Agent.** `devpro:python-coder`.

**Implements**, with the user's decision that a design diced below its entries is refused rather
than read across its files:

- [check-design.md](ACTIVE_DESIGN.md#check-designmd), its last three pairs, in
  `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`: the *runs on* term, its breach-table row
  and its wording-table row. Its first three pairs landed in T1 and stand.
- [check-design.md](ACTIVE_DESIGN.md#check-designmd-1): its `**CODE:**` paragraph *A design diced
  below its entries is refused*, and its `**TEST:**` paragraph *The test of a design diced below
  its entries*.

The three pairs land with the code that makes them true, in one commit. Each is an addition,
applied verbatim, with nothing to interpret.

**Scope.**

- `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`: the three pairs. Each Becomes is applied
  verbatim over its As it stands. No Becomes holds a link, and no heading changes, so no anchor
  moves.
- `devpro/doccheck/planform.py`: one new `BreachKind` member, `ENTRY_RUNS_ON = "entry-runs-on"`,
  and the entry branch of `design_from_files`. `_entry_pairs`, `_entry_part_breaches` and
  `LAYOUT_BREACHES` do not change.
- `devpro/doccheck/plancheck.py`: one `_PROBLEMS` line.
- `tests/dicing/test_check_design_parts.py`: one new test, parametrized over three cases,
  `test_design_diced_below_its_entries_is_refused`, placed between `test_malformed_parts_are_refused`
  and `test_label_inside_fenced_code_is_not_a_label`, with the SPEC delta design text it uses as a
  module constant beside `DESIGN_HEAD`; and the module docstring, which today reads
  ``"""`devpro check-design` over a Code delta entry's part labels, run as the verb."""`` and
  becomes ``"""`devpro check-design` over a design entry's parts and an entry that runs on, run as
  the verb."""``. Nothing else in the file.

**Facts.** Read at `b8de42db`, with this item's edits to the design and this plan on top.

1. The three pairs are pending. `just dev-check-design-deltas-applied` →
   `pairs: 12, landed: 9, pending: 3, drifted: 0, conflicting: 0, problems: 0`, exit 1. The three
   pending pairs are this item's: design lines 103, 123 and 136, each
   `pending: …/PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`.
2. Each As it stands occurs once in the leaf.
   `grep -n -F -e '- **parts**: an entry inside' -e '| a `Code delta` entry whose part labels' -e '| part labels not' PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`
   → `48` (the *parts* bullet, which runs to `:49`), `68` and `125`. Each Becomes is its As it
   stands with lines added after it. So the As stays in the leaf, and the Becomes of the first
   three pairs, which end at those lines, stay whole.
3. The run-on mark exists, and the design reader does not use it.
   `git grep -n 'runs_on' -- devpro` → `devpro/doccheck/planform.py:171`, `runs_on: bool = False`
   (`Part`); `:649`, `ticket.runs_on = True` (`read_layout`, set where a non-blank line in a later
   file comes before any heading of level 3 or less); and `devpro/kanban/board.py:318`, where the
   board refuses to move a ticket that runs on. No incumbent reports a run-on entry in
   `check-design`.
4. The entry branch. `grep -n '_entry_pairs(\|_entry_part_breaches(' devpro/doccheck/planform.py`
   → `758` and `802`, the two definitions; `875` and `879`, their calls in `design_from_files`. The
   `MULTI_LINK` breach is appended at `:870`, before both calls.
5. Where the kind goes. `grep -n 'PARTS_ORDER' devpro/doccheck/planform.py devpro/doccheck/plancheck.py`
   → `plancheck.py:57`, `BreachKind.PARTS_ORDER: "entry parts are not CODE then TEST",`;
   `planform.py:96`, the member; `planform.py:821`, its breach.
6. The board is unchanged. `grep -n 'LAYOUT_BREACHES' devpro/kanban/board.py` → `34`, the import,
   and `389`, where the board keeps only `LAYOUT_BREACHES` from `design_from_files`; the new kind
   is not one of them.
7. Pairs are read in any delta, part labels only in the Code delta. In `design_from_files`, the
   `_entry_pairs` call (`planform.py:875`) runs for every entry with a target; the
   `_entry_part_breaches` call (`:879`) sits under `if in_code_delta:` (`:878`). Without
   `--deltas-applied`, `_design_report` (`plancheck.py:303`) adds `from not found` for a pair whose
   from and becomes both match none of its target (`:318`).
8. The dice resolves a monolith's links against the working directory.
   `grep -n 'run_dir = os.getcwd\|root=run_dir' devpro/dicing/cli.py` → `112` and `120`; `dicedoc.py:59`,
   "Links in a monolith are relative to the run directory root". An entry's target is resolved
   relative to the entry's own file: `grep -n 'def _entry_target' devpro/doccheck/planform.py` →
   `750`, its docstring "resolved relative to path's directory". `design_files` ignores a link to
   anything not beneath the entry point's directory:
   `grep -n 'def design_files\|if beneath(linked)' devpro/doccheck/planform.py` → `240` and `273`.
   So a `target.md` beside the diced directory is a target, never a design file. A breach's path is
   the entry point's directory as passed, joined with the Contents link and normalized:
   `grep -n 'linked = os.path.normpath' devpro/doccheck/planform.py` → `272`,
   `linked = os.path.normpath(os.path.join(os.path.dirname(p), target.split("#", 1)[0]))`. So it is
   absolute where the argument is.
9. `--split-level` takes `2`, `3` or `4`, default `4`.
   `grep -n 'choices=\|default="4"' devpro/dicing/cli.py` → `63`, `choices=["2", "3", "4"],`, and
   `64`, `default="4",`.
10. The type change reaches two files. `git grep -l 'BreachKind' -- devpro devtools tests` →
    `devpro/doccheck/plancheck.py` and `devpro/doccheck/planform.py`, both in scope. No other file
    names the enum.

**Edits.**

1. Apply the three pairs, then run `just dev-check-design-deltas-applied`. It reports `landed: 12`.
2. `planform.py`: add `ENTRY_RUNS_ON = "entry-runs-on"` to `BreachKind`, after `PARTS_ORDER`. In
   `design_from_files`, for each entry part whose `runs_on` is set, in any delta, append
   `Breach(BreachKind.ENTRY_RUNS_ON, part.path, part.first + 1, heading_line, accepted)`, where
   `accepted` is ``"each entry whole in its own file: dice a design with `--split-level 3`"``. For
   that entry, call neither `_entry_pairs` nor `_entry_part_breaches`. Its `MULTI_LINK` check
   stands, and a run-on entry with a multi-link heading reports both breaches.
3. `plancheck.py`: after `:57`, add `BreachKind.ENTRY_RUNS_ON: "design diced below its entries",`.

**Tests.** Write the one test the `**TEST:**` paragraph designs, as it designs it, after edit 1 and
before edits 2 and 3: `test_design_diced_below_its_entries_is_refused`, in
`tests/dicing/test_check_design_parts.py`, where the scope places it, parametrized over the
paragraph's three cases: the Code delta design and the SPEC delta design at the default split
level, and the Code delta design with `--split-level 3`. The Code delta design is `DESIGN_HEAD`
followed by a `**CODE:**` line, a `#### Detail` heading, a text line and `**TEST:** none`. The SPEC
delta design is a level-1 title and a `## SPEC delta` holding `### [The target leaf](target.md)`,
one pair, a `#### Detail` heading and a text line; the SPEC delta case writes `target.md` under `tmp_path`,
holding one line neither of the pair's passages matches. The test runs under
`monkeypatch.chdir(tmp_path)` (fact 8). It calls `devpro.cli.main` in-process, first with
`["dice", <design>, "--out", <dir>]`, adding `"--split-level", "3"` in the third case only, then
with `["check-design", <dir>/entry-point.md]`, `<dir>` an absolute path under `tmp_path`. Each call
raises `SystemExit` (`cli.py:240` and `:244`). Assert the dice's code is 0, then read its own output
off `capsys` and discard it before the check runs. Read the expected `<file>:<line>` from the diced
tree, as the paragraph states, `<file>` built as `<dir>` joined with the file's path relative to
it; never write a file name by hand. Do not assert the breach's `accepted` text. `run_check_design`
writes and checks a monolith, so the test does not call it.

Before edits 2 and 3, run `just test < /dev/null > .devpro-temp/T10-test-before.log 2>&1`. The run
exits non-zero. Its pytest lines for `tests/dicing/test_check_design_parts.py` show two failures,
both cases of the new test at the default split level, and its `--split-level 3` case passing
(whole in its file, the Code delta entry runs to the next heading of level 3 or less,
`planform.py:624`, past its `####` heading, so it reads `**CODE:**` then `**TEST:**`). The Code delta
case's one breach line reads `entry parts are not CODE then TEST` at the entry heading; the SPEC
delta case's reads `from not found` at the pair's `**As it stands:**` line (fact 7); neither reads
`design diced below its entries`. Every other test passes. Report that run under Verification. If
the test cannot be written as the paragraph designs it, report a Blocker; do not redesign it.

**Done-line.** Run once, at the item's end:

- `just dev-check-design-deltas-applied` exits 0 and reports
  `pairs: 12, landed: 12, pending: 0, drifted: 0, conflicting: 0, problems: 0`.
- `just dev-check-links` passes.
- The doc-set search
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
  `git grep -n -i -w -e 'runs on' -e 'diced into' -- PROJECT_DOCS` (`-w`, so `runs one` is not a
  hit). At drafting it returned eleven lines, each under `PROJECT_DOCS/`:
  - `SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md:92` and `:94`, the board's
    refusal to move a ticket that runs on. That refusal still holds.
  - Nine that use *runs on* in its ordinary sense, of code or a harness, and say nothing of a
    design: `ARCHITECTURE/agents-file.md:80`,
    `ARCHITECTURE/harness-profiler/the-operational-context-stamp.md:10`,
    `ARCHITECTURE/harness-profiler/wiring.md:22`, `ARCHITECTURE/install/opencode-entry.md:111`,
    `CONVENTIONS/code-definitions-and-install/no-version-conditional-code-paths.md:3`,
    `SPEC/deployed-surfaces/shipped-files.md:35` and `:238`, `SPEC/guide-and-readme.md:100` and
    `entry-point.md:19`.

  After the application, the search also returns the new lines of
  `SPEC/dicing-and-checks/check-design.md`: the *runs on* term and its two rows. Report any other
  hit, and any other statement you find that the application leaves false, without editing it.
- `just test` passes. Its pytest lines show each of the three cases of
  `test_design_diced_below_its_entries_is_refused` passed.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict:
  one idea, or not.
- `just dev-check-design` exits 0 and reports `entries: 6, problems: 0`: the real-tree case
  ([A repository-wide check runs a real-tree case](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md)).
  The real tree `check-design` polices is this monolith design. It holds no level-4 heading
  (`grep -n '^####' ACTIVE_DESIGN.md` → nothing), so no entry of it runs on, diced at any level. A
  diced copy would reach the run-on path no more than the monolith does, so none is run. The test
  above is that path's case.

**Commit.** `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md`, `devpro/doccheck/planform.py`,
`devpro/doccheck/plancheck.py` and `tests/dicing/test_check_design_parts.py`.

### T11 — The order breach's accepted text and the fenced-label row

**Agent.** `devpro:python-coder`.

**Implements** [check-design.md](ACTIVE_DESIGN.md#check-designmd-1): its `**CODE:**` paragraph
*The order breach's accepted text is built from the labels*, and its `**TEST:**` paragraph *The
fenced-label test becomes a row*.

**Scope.** `devpro/doccheck/planform.py`: the `PARTS_ORDER` `accepted` text in
`_entry_part_breaches`. `tests/dicing/test_check_design_parts.py`: the parameter list of
`test_malformed_parts_are_refused`, and `test_label_inside_fenced_code_is_not_a_label`. Nothing
else in either file.

1. The accepted text.
   - Fact: `grep -n 'accepted = "one \*\*CODE' devpro/doccheck/planform.py` →
     `820:        accepted = "one **CODE:** part label, then one **TEST:** part label, each opening a line outside fenced code"`.
     `grep -n '^PART_LABELS' devpro/doccheck/planform.py` →
     `50:PART_LABELS = ("**CODE:**", "**TEST:**")`.
   - Edit: that line becomes these four, the parenthesized concatenation the file uses for its other
     long `accepted` texts, each line within `just lint`'s 120 columns:

     ```text
             accepted = (
                 f"one {PART_LABELS[0]} part label, then one {PART_LABELS[1]} part label, each opening a line outside"
                 " fenced code"
             )
     ```

     The text it builds is the text it replaces, character for character.
2. The row.
   - Fact: `grep -n 'id="text-before-parts"' tests/dicing/test_check_design_parts.py` → `63`, the
     last parameter of `test_malformed_parts_are_refused`, whose `pytest.param(` call closes at
     `:64`.
   - Edit: after that call, add this call, in the split form `black` gives a call too long for one
     line, as the `code-twice` parameter at `:54-56` has it:

     ````text
             pytest.param(
                 "\n**CODE:** Change the thing.\n\n```\n**TEST:** none\n```\n", 0, ORDER_PROBLEM, id="fenced-test-label"
             ),
     ````

     The entry body is the one `test_label_inside_fenced_code_is_not_a_label` uses.
3. The deleted test.
   - Fact: `grep -n 'def test_label_inside_fenced_code_is_not_a_label' tests/dicing/test_check_design_parts.py`
     → `76` before T10; the function runs to the file's end, `:81` before T10. T10 adds its test
     just above this function, so the line numbers move down and the function still ends the file.
   - Edit: delete the function and the blank lines above it, so the file ends with T10's
     `test_design_diced_below_its_entries_is_refused`.

No test reads a breach's `accepted` text. Before T10, `grep -n 'accepted' tests/dicing/*.py` →
nothing. T10's test does not assert one (its design).

**Done-line.** Run once, at the item's end:

- `just test` passes. Its pytest lines show `test_malformed_parts_are_refused` with seven cases, the
  new `fenced-test-label` among them, and no `test_label_inside_fenced_code_is_not_a_label`.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.

**Commit.** `devpro/doccheck/planform.py` and `tests/dicing/test_check_design_parts.py`.

### T12 — The guide's walkthrough and worked example show the design form

**Agent.** `devpro:python-coder`.

**Implements:**

- [plan-status-form.md](ACTIVE_DESIGN.md#plan-status-formmd-1), its `**CODE:**` paragraph *The
  guide's worked example and the parts sentence*, the `guide.py` part;
- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), its `**CODE:**` paragraph *The test
  entry, the test review and the test precondition, completed*, its `guide.py` bullet.

Each entry's `**TEST:**` is none.

**Scope.** `devpro/definitions/skills/guide.py`: the `references/using.md` body's *A request
becomes a design* and *Worked example* sections, at the sites below. No type or signature changes.
Every passage below is model-facing text, given exactly: apply it as written. Edit 1 adds a line,
so locate each site by its quoted text; the HEAD line numbers are orientation only. The passages
hold no braces, so they are safe inside the f-string.

1. The walkthrough's reviews.
   - Fact: `grep -n 'has its tests reviewed, where it designs any' devpro/definitions/skills/guide.py`
     → `309`, the second of these three lines (`:308-310`):

     ```text
     - **When no question is open** the session puts it in final form, checks it with `check-design`,
       has its tests reviewed, where it designs any, by the coder for each language they are written
       in, then has it reviewed once, and offers it. The final form: a title; a few sentences of
     ```

   - Edit: those three lines become:

     ```text
     - **When no question is open** the session puts it in final form, checks it with `check-design`,
       has its tests reviewed, where any `**TEST:**` part is not none, by the coder for each language
       those parts add, change or delete tests in, then has it reviewed by a prompt engineer, and
       offers it. The final form: a title; a few sentences of
     ```

2. The worked example's step 3.
   - Fact: `grep -n '3. The session offers the final form' devpro/definitions/skills/guide.py` →
     `522`, the first of these three lines (`:522-524`):

     ```text
     3. The session offers the final form: a `## SPEC delta` entry adding the export to SPEC.md's orders
        section, a `## ARCHITECTURE delta` entry describing the export code. "I accept the design. Write
        the plan."
     ```

   - Edit: those three lines become:

     ```text
     3. The session puts the design in final form: a `## SPEC delta` entry adding the export to
        SPEC.md's orders section, a `## ARCHITECTURE delta` entry describing the export code, and a
        `## Code delta` entry held to that orders section, whose `**CODE:**` part writes the export and
        whose `**TEST:**` part designs one integration test: export a user's orders, and check the file
        holds the order id, date and total of every order that user can see. The coder for the app's
        language reviews the test, then a prompt engineer reviews the design, and the session offers
        it. "I accept the design. Write the plan."
     ```

3. The worked example's step 4.
   - Fact: `grep -n 'P1 applies the two entries, P2 writes the export and its tests' devpro/definitions/skills/guide.py`
     → `525`, one line:

     ```text
     4. `ACTIVE_PLAN.md` and its `ACTIVE_PLAN_STATUS.md` appear: P1 applies the two entries, P2 writes the export and its tests, P3 the
     ```

   - Edit: that line becomes:

     ```text
     4. `ACTIVE_PLAN.md` and its `ACTIVE_PLAN_STATUS.md` appear: P1 applies the SPEC and ARCHITECTURE
        entries, P2 implements the Code delta entry, writing the export and the test its `**TEST:**`
        part designs, P3 the
     ```

     The line after it, `   post-plan review, and a `## Post-plan burndown` section holding its
     drafting ticket P4.`, stands.

**Verification.** Render `t12-before-claude` before the first edit and `t12-after-claude` after the
last. Then `just render-diff t12-before-claude t12-after-claude` lists exactly two files: the
rendered body, `devpro/skills/devpro/skills/guide/references/using.md`, and the copy of the edited
source each slot carries, `devpro/skills/devpro/tools/devpro/definitions/skills/guide.py`. Each
`diff -u` changes only the passages above. Report the output and the slot paths.

**Done-line.** As T3's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the item's end.

**Commit.** `devpro/definitions/skills/guide.py`.

### T13 — The design reference and the test review complete the test entry

**Agent.** `devpro:python-coder`.

**Implements:**

- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), its `**CODE:**` paragraph *The test
  entry, the test review and the test precondition, completed*, its first three bullets (the
  `design.py` and `skill.py` parts);
- [plan-status-form.md](ACTIVE_DESIGN.md#plan-status-formmd-1), its `**CODE:**` paragraph *The
  guide's worked example and the parts sentence*, the `design.py` part.

Each entry's `**TEST:**` is none.

**Scope.**

- `devpro/definitions/skills/development/design.py`: `DESIGN_BODY`, at the three sites below.
- `devpro/definitions/skills/development/skill.py`: `SKILL_BODY`'s *Design* section, at the one
  site below.

No type or signature changes. Every passage below is model-facing text, given exactly: apply it as
written. Edits 1, 2 and 3 add lines, so locate each site by its quoted text; the HEAD line numbers
are orientation only. The passages hold no braces but the interpolations shown, so they are safe
inside the f-strings.

#### design.py

1. The parts sentence.
   - Fact: `grep -n 'The body holds two parts, each opened by its label' devpro/definitions/skills/development/design.py`
     → `35`, the first of these three lines (`:35-37`):

     ```text
       - The body holds two parts, each opened by its label at the start of a line, with nothing before
         the first: `**CODE:**`, the code change, then `**TEST:**`, the design of the tests that show
         it. What a part holds is the design's own; `**TEST:** none` is a test part.
     ```

   - Edit: those three lines become:

     ```text
       - The body holds two parts, each opened by its label at the start of a line, leading spaces
         aside, with nothing before the first: `**CODE:**`, the code change, then `**TEST:**`, the
         design of the tests that show it. What a part holds is the design's own; `**TEST:** none` is a
         test part.
     ```

2. The test entry.
   - Fact: ``grep -n "The test part is the entry's test entry" devpro/definitions/skills/development/design.py``
     → `41`, the first of these six lines (`:41-46`):

     ```text
       - The test part is the entry's test entry. For each test, it gives: the behavior the test shows,
         as a SPEC.md or ARCHITECTURE.md statement gives it; its tier, unit only for an interface,
         tricky logic or tricky math, and otherwise an integration test; its oracle, the source of its
         expected answer, never the code's own output; its setup, what runs real and what is faked,
         each fake at a collaborator's public interface; and the wrong implementation it fails on.
         After the tests, it names each existing test the change makes obsolete or changes.
     ```

   - Edit: those six lines become:

     ```text
       - The test part is the entry's test entry. Before designing it, look for the existing tests near
         the code the change touches. For each test, it gives: whether it is new, changes a named
         existing test, or splits a named larger existing test that covers it; the behavior the test
         shows, as a SPEC.md or ARCHITECTURE.md statement gives it; its tier, unit only for an
         interface, tricky logic or tricky math, and otherwise an integration test; its oracle, the
         source of its expected answer, never the code's own output; its setup, what runs real and what
         is faked, each fake at a collaborator's public interface; and the wrong implementation it fails
         on. After the tests, it names each existing test the change makes obsolete or changes, and what
         becomes of it: deleted, or its new expectation.
     ```

3. The mocking thresholds.
   - Fact: `grep -n '{clauses.MOCKING_THRESHOLD_GENERAL}' devpro/definitions/skills/development/design.py`
     → `63`, the body's last line, `{clauses.MOCKING_THRESHOLD_GENERAL}"""`, after
     `{clauses.INTEGRATION_ARTIFACT}` and a blank line.
   - Edit: that line becomes:

     ```text
     Its mocking threshold is the one the seat that writes its tests carries. The coders carry this one:

     {clauses.MOCKING_THRESHOLD_GENERAL}

     The platform experts carry this one:

     {clauses.MOCKING_THRESHOLD_PLATFORM}"""
     ```

   Interpolate the constant, never a copy
   ([Shared text is one constant](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shared-text-is-one-constant.md)).
   It is in no other file the rendered `references/design.md` loads with it:
   `git grep -n -e MOCKING_THRESHOLD_PLATFORM -- devpro/definitions/harness_agents_file.py devpro/definitions/skills`
   → nothing. `design.py` already imports `clauses` (`:3`).

#### skill.py

4. The test review.
   - Fact: `grep -n 'parts write tests in, and its revision follows' devpro/definitions/skills/development/skill.py`
     → `148`, the fourth of these twelve lines (`:145-156`):

     ```text
     - Once the final form passes `check-design` and before it is offered, the design has two reviews,
       each followed by one revision by the design's author: first a test review, then its one
       `{clauses.ref(name="prompt-engineer")}` review (*Plans*). The test review is one dispatch to the
       coder for each language the design's `**TEST:**` parts write tests in, and its revision follows
       once all of its dispatches have returned. Its brief gives, for each `{CODE_DELTA_TERM}` entry
       with tests, only the entry's `**CODE:**` part, its `**TEST:**` part and the SPEC.md or
       ARCHITECTURE.md statement its tests show, and the coder judges them by the test-review clause
       its definition carries. A design whose every `**TEST:**` part is none has no test review. A
       `{CODE_DELTA_TERM}` entry with tests added to an accepted design gets a test review of that
       entry alone, followed by the author's one revision. *Purpose:* the tests are judged for test
       quality alone, by the seat that will write them, while a sentence of the design can still
       change them.
     ```

   - Edit: those twelve lines become:

     ```text
     - Once the final form passes `check-design` and before it is offered, the design has two reviews,
       each followed by one revision by the design's author: first a test review, then its one
       `{clauses.ref(name="prompt-engineer")}` review (*Plans*). The test review is one dispatch to the
       coder for each language the design's `**TEST:**` parts add, change or delete tests in, and its
       revision follows once all of its dispatches have returned. Its brief gives, for each
       `{CODE_DELTA_TERM}` entry whose `**TEST:**` part is not none, only the entry's `**CODE:**` part,
       its `**TEST:**` part and the SPEC.md or ARCHITECTURE.md statement its tests show. The coder may
       look up and read existing tests near the code the `**CODE:**` part changes, to judge whether a
       designed test overlaps one, whether changing an existing test serves better than adding one, or
       whether a larger existing test should be split; it reads tests to settle those questions, never
       to survey the suite. It judges by the test-review clause its definition carries, the existing
       tests it read among those already written. A design whose every `**TEST:**` part is none has no
       test review. A `{CODE_DELTA_TERM}` entry whose `**TEST:**` part is not none, added to an
       accepted design, gets a test review of that entry alone, followed by the author's one revision.
       *Purpose:* the tests are judged for test quality alone, by the seat that will write them, while
       a sentence of the design can still change them.
     ```

**Verification.** Render `t13-before-claude` before the first edit and `t13-after-claude` after the
last. Then `just render-diff t13-before-claude t13-after-claude` lists exactly four files: the two
rendered bodies, `devpro/skills/devpro/skills/development/SKILL.md` and
`devpro/skills/devpro/skills/development/references/design.md`; and the copy of each edited source
each slot carries, `devpro/skills/devpro/tools/devpro/definitions/skills/development/skill.py` and
`devpro/skills/devpro/tools/devpro/definitions/skills/development/design.py`. Each `diff -u`
changes only the passages above. In `design.md`, the platform threshold appears rendered whole, as
its own paragraph. Report the output and the slot paths.

**Done-line.** As T3's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the item's end.

**Commit.** `devpro/definitions/skills/development/design.py` and
`devpro/definitions/skills/development/skill.py`.

### T14 — The test precondition states the acts alone

**Agent.** `devpro:python-coder`.

**Implements** [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), its `**CODE:**` paragraph
*The test entry, the test review and the test precondition, completed*, its
`clauses.TEST_PRECONDITION` bullet. Its `**TEST:**` is none.

**Scope.** `devpro/clauses.py`: `TEST_PRECONDITION` alone. `DONE_FORMAT`'s Blockers bullet, which
already names a test the brief names that cannot be written as designed, stands. No definition
module is edited; no type, signature or test double changes.

- Fact: `grep -n '^TEST_PRECONDITION = ' devpro/clauses.py` →
  `183:TEST_PRECONDITION = """**Test precondition.** Add, change or delete only the tests your brief names. A test your brief names that you find cannot be written as designed is a Blocker, not a redesign."""`.
  The Blocker it states is also `DONE_FORMAT`'s:
  `grep -n 'cannot be written as designed among them' devpro/clauses.py` → one hit, the Blockers
  bullet (`:482`).
- Edit: line 183 becomes:

  ```text
  TEST_PRECONDITION = """**Test precondition.** Add, change or delete only the tests your brief names, and write each as your brief designs it, never redesigning one."""
  ```

**Carriers.** `git grep -l 'TEST_PRECONDITION' -- devpro devtools tests` → `devpro/clauses.py` and
16 definition modules: `android_app_expert.py`, `c_coder.py`, `cpp_coder.py`,
`generalist_coder.py`, `go_coder.py`, `ios_app_expert.py`, `linux_app_expert.py`,
`linux_kernel_driver_expert.py`, `lua_coder.py`, `macos_app_expert.py`, `python_coder.py`,
`rust_coder.py`, `shell_dsl_coder.py`, `typescript_coder.py`, `web_app_expert.py` and
`windows_app_expert.py`, all under `devpro/definitions/agents/`.

**Verification.** Render `t14-before-claude` before the edit and `t14-after-claude` after it. Then
`just render-diff t14-before-claude t14-after-claude` lists exactly 17 files: the 16 carriers'
rendered agents under `devpro/skills/devpro/agents/`, each named for its module with `-` for `_`
and `.md` for `.py`, and the copy of the edited source each slot carries,
`devpro/skills/devpro/tools/devpro/clauses.py`. Each `diff -u` changes only the precondition's
text. Report the output and the slot paths.

**Done-line.** As T3's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the item's end.

**Commit.** `devpro/clauses.py`.
