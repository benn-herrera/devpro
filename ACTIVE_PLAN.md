# Active plan — A test justifies setup it does not share

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted. Each package cites the entries it implements
by their heading's anchor; the plan does not restate them. A package that implements an
ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**` part is its package's
code scope. Its `**TEST:**` part is none, so the package writes no tests.

The design's two entries share one heading, so their anchors carry suffixes: the ARCHITECTURE
delta's entry is `#subsystem-mapmd`, and the Code delta's is `#subsystem-mapmd-1`.

## Kickoff

**Base.** HEAD `f2417288`, clean working tree at drafting. Every `file:line` below is HEAD's.

**The design.** At drafting, `just dev-check-design` read `entries: 2, problems: 0`.
`just dev-check-design-deltas-applied` read
`pairs: 2, landed: 0, pending: 2, drifted: 0, conflicting: 0, problems: 0` and exited 1. U1
applies both pairs. After U1 the run reads `landed: 2` and exits 0.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte. Neither block holds a link. After each pair, run the doc-set search that
[A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)
requires, and report each hit. Edit no leaf the entry does not target.

**Rendered definitions change.** U1 changes `devpro/clauses.py` and
`devpro/definitions/skills/development/design.py`, so its first edit renders the before slots, its
done-line renders the after slots, and the done-line runs `just render-diff` over each harness's two
slots. The reference slots trail HEAD:
`rendered/reference-claude/devpro/skills/devpro/tools/devpro/log.py` does not exist, and
`devpro/log.py` does. So `just render-diff` against a `reference-*` slot would also list the
logging plan's accepted changes
([`render-diff` slots and output](PROJECT_DOCS/CONVENTIONS/planning-and-execution/render-diff-slots-and-output.md)).
U1's own before and after slots isolate its change.

**Reference retake.** After the session accepts U1, and before U2 is dispatched, the session runs
`just retake-reference`, as
[Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)
directs. `rendered/` is gitignored (`git check-ignore -v rendered/latest` →
`.gitignore:15:rendered/`), so the retake commits nothing. No package runs it.

**No version bump.** `devpro/__init__.py` holds `__version__ = "0.20.1"`, and
`git tag --sort=-v:refname | head -1` answers `v0.20.0`. This release cycle has bumped once already
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

**Battery cost.** `just test` takes about 6 s: pytest's 202 tests take about 1.0 s, then bun,
`check-links` and `check-wheel`. `just lint` takes about 1.4 s, and `just sweep-python` under 1 s.
Each document check takes about 0.2 s. `just render`, `just render-diff` and
`just retake-reference` are unmeasured. Each executor reports the measured time beside each run,
and pytest's own `N passed in X.XXs` line.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. The done-line
  runs once, at the package's end, never between edits.
- **The real `ACTIVE_*` files stay untouched.** Record
  `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md ACTIVE_PLAN_STATUS.md` at the package's start, before any
  recipe run, and again after the done-line run. The two outputs match. Report both.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No package edits `ACTIVE_PLAN_STATUS.md`. Scratch goes under
  `.devpro-temp/` only.
- **Commits.** A package that reports no Blocker closes in one commit of its own, made by its
  executor over its own paths only: `git commit -- <paths>`, with the paths its **Commit** line
  names. The commit has a body and the attribution line from the development skill's *Commits and
  pull requests*. The executor never stages `ACTIVE_PLAN_STATUS.md`. The session commits the
  package's status row in the commit immediately after. A package that reports a Blocker commits
  nothing and leaves its edits in place.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.
- **Post-plan burndown items.** U3 writes the *Post-plan burndown* section's opening; an item under
  it follows that opening, which adds to these rules and changes some of them.

## Order

The packages run serially, in table order. U1 lands both entries. The session accepts it, then
runs `just retake-reference`. U2 reviews U1. U3 drafts U2's findings into items under
*Post-plan burndown*. U4 carries U3's one item.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| U1 | The design reference and the test review ask why setup is not shared | shipped | mechanical | first |
| U2 | Post-plan review of U1 | persistent | expert | after U1 lands and the reference is retaken |
| U3 | Post-plan burndown: draft U2's items | persistent | expert | after U2 lands |
| U4 | Fixtures are read beside tests, and the leaf's fixture sentences stand alone | shipped | mechanical | after U3 lands |

## U1 — The design reference and the test review ask why setup is not shared

**Agent.** `devpro:python-coder`.

**Implements**

- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd), the ARCHITECTURE delta's two pairs, in
  `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`.
- [subsystem-map.md](ACTIVE_DESIGN.md#subsystem-mapmd-1), the Code delta entry's `**CODE:**`
  part. Its `**TEST:**` part is none.

**Scope.** `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`, `devpro/clauses.py` (`TEST_REVIEW`) and
`devpro/definitions/skills/development/design.py` (`DESIGN_BODY`).

**Facts.**

1. The two pairs' targets. `git grep -n -e 'each fake at a' -e 'existing tests it read' --
   PROJECT_DOCS` → `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:125` and `:150`, and no other file.
2. The design reference's sentence. `sed -n 48,50p devpro/definitions/skills/development/design.py`
   →

   ```
       is faked, each fake at a collaborator's public interface; and the wrong implementation it fails
       on. After the tests, it names each existing test the change makes obsolete or changes, and what
       becomes of it: deleted, or its new expectation.
   ```

   `DESIGN_BODY` is an f-string (`:7`). The new sentence holds no brace.
3. The clause. `sed -n 223p devpro/clauses.py` → `TEST_REVIEW = """**Reviewing tests, name what to
   cut.** …`, one line. It is a plain string, not an f-string. The item goes after the `*Form pins*`
   item's last words, `or delete it.`, and before `A missing test is a finding`.
4. Who carries the clause. `git grep -n 'TEST_REVIEW' -- devpro` → `devpro/clauses.py:223` (the
   definition), `:245` (inside `WHEN_REVIEWING_SECTION`), `devpro/definitions/agents/architect.py:219`
   and `devpro/definitions/agents/shell_dsl_coder.py:134`. `git grep -n 'WHEN_REVIEWING_SECTION' --
   devpro` → `devpro/clauses.py:235`, and one line each in `android_app_expert.py`, `c_coder.py`,
   `cpp_coder.py`, `generalist_coder.py`, `go_coder.py`, `ios_app_expert.py`, `linux_app_expert.py`,
   `linux_kernel_driver_expert.py`, `lua_coder.py`, `macos_app_expert.py`, `python_coder.py`,
   `rust_coder.py`, `typescript_coder.py`, `web_app_expert.py` and `windows_app_expert.py`, all under
   `devpro/definitions/agents/`. No signature changes, so none of these files is edited.
5. No test pins the changed text. `git grep -n -e 'wrong implementation' -e 'TEST_REVIEW' -e
   'WHEN_REVIEWING' -e 'name what to cut' -- tests devtools` → nothing, exit 1.
6. The rendered files that carry the text. `grep -rl -F '*Form pins*' rendered/reference-claude` and
   `grep -rl -F "The test part is the entry's test entry" rendered/reference-claude` → the 20 files
   listed under **Done**. `reference-opencode` and `reference-mage` hold the same 20 under their own
   prefixes.

**Edits.**

1. Before any edit, and after the start `shasum`, render the three before slots:
   `just render u1-before-claude --harness=claude`, `just render u1-before-opencode --harness=opencode`,
   `just render u1-before-mage --harness=mage`.
2. Apply the two pairs to `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`, as *Applying a delta*
   directs.
3. In `design.py`, lines 48 to 50 become these lines, byte for byte:

   ```
       is faked, each fake at a collaborator's public interface; and the wrong implementation it fails
       on. A test whose setup resembles an existing fixture states why it does not use that fixture,
       and what its own setup adds to the suite's run time. After the tests, it names each existing
       test the change makes obsolete or changes, and what becomes of it: deleted, or its new
       expectation.
   ```

4. In `clauses.py`, `TEST_REVIEW` gains the item the Code delta entry gives, word for word, with
   one space on each side: `… loosen it to the effect, or delete it. *Unshared setup*: a test whose
   setup resembles an existing fixture, with no stated reason — move it onto the fixture, or state
   the reason. A missing test is a finding …`. The constant stays on one line.

**Doc-set searches.** After the first pair, `git grep -n -e 'each fake at a' -e 'fixture' --
PROJECT_DOCS`. After the second, `git grep -n -e 'existing tests it read' -e 'TEST_REVIEW' --
PROJECT_DOCS`. After the first pair it answers `subsystem-map.md:125`, `:126`, `:127`,
`PROJECT_DOCS/ARCHITECTURE/logging.md:57`, `:63`, `:67`, and
`PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md:3`,
`:4`, `:5`. After the second, `subsystem-map.md:150` and `:152`. Report each hit, and whether it states a test entry's
or the test review's criteria. Edit none outside the entry's target.

**Done.** Run these once, after the last edit, in this order. Each render logs to
`.devpro-temp/U1-render-<slot>.log`, and each render-diff to `.devpro-temp/U1-render-diff-<h>.log`.

1. Render the after slots: `u1-after-claude`, `u1-after-opencode`, `u1-after-mage`, each with its
   `--harness=`.
2. `just render-diff u1-before-<h> u1-after-<h>` for each of `claude`, `opencode` and `mage`. Each
   run lists exactly these 20 pairs, below the harness's prefix (`devpro/skills/devpro/` for claude,
   `devpro/plugins/devpro/` for opencode, `devpro/` for mage):
   - `agents/<name>.md` for the 17 agents `android-app-expert`, `architect`, `c-coder`, `cpp-coder`,
     `generalist-coder`, `go-coder`, `ios-app-expert`, `linux-app-expert`,
     `linux-kernel-driver-expert`, `lua-coder`, `macos-app-expert`, `python-coder`, `rust-coder`,
     `shell-dsl-coder`, `typescript-coder`, `web-app-expert` and `windows-app-expert`;
   - `skills/development/references/design.md`;
   - `tools/devpro/clauses.py`;
   - `tools/devpro/definitions/skills/development/design.py`.

   `diff -u` each pair's two files under `rendered/<slot>/`. In each agent file and in
   `tools/devpro/clauses.py`, the only change is the `*Unshared setup*` item. In `design.md` and
   `tools/.../design.py`, the only change is the new sentence and the rewrapped lines around it.
   Report each run's pair list, and one `diff -u` span per file kind. Any other pair, or any other
   change in a listed pair, is a Blocker: report it with its span.
3. `just dev-check-design-deltas-applied` reads `pairs: 2, landed: 2` and exits 0.
4. `just dev-check-design` reads `problems: 0`.
5. `just dev-check-links` passes.
6. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. Read the sweep's
   list. For each pair that names `devpro/clauses.py` or `design.py`, give a verdict: one idea, or
   not.

**Commit.** The executor runs `git commit -- PROJECT_DOCS/ARCHITECTURE/subsystem-map.md
devpro/clauses.py devpro/definitions/skills/development/design.py`, with a body and the attribution
line, and never stages `ACTIVE_PLAN_STATUS.md`. The session commits U1's status row in the commit
immediately after.

## U2 — Post-plan review of U1

- **Reviewers.** These are the post-plan reviewers for what U1 changed substantively:
  - `devpro:prompt-engineer`: the two added sentences, read in
    `rendered/reference-claude/devpro/skills/devpro/` after the retake: `agents/python-coder.md`
    (*When Reviewing*), `agents/architect.md` (test-review clause), and
    `skills/development/references/design.md` (test-entry bullet) — and the two applied
    passages in `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`;
  - `devpro:architect`: the two `subsystem-map.md` passages, as claims about the code, against
    `devpro/clauses.py` (`TEST_REVIEW`) and `devpro/definitions/skills/development/design.py`.

  The Python edits change string constants only, and `just test` and `just lint` cover their syntax,
  so there is no `devpro:python-coder` seat. No README or human-facing guide changes, so there is no
  `devpro:tech-writer` seat. Each reviewer gets the project documents and the design, not this
  plan, and writes their own review under `.devpro-temp/`. The session synthesizes the reviews into
  `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes U1 landed, judged against the project documents and fitness for purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp'` is taken before the reviewers are dispatched
    and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with U2's status row, which the session writes.

## Post-plan burndown

U4 is drafted from `ACTIVE_PLAN_REVIEW.md`, one item for its one root-cause group: R1, R2 and R3
each find text around U1's fixture rule that the rule's arrival left unfitted. R1 is the reading the
rule needs, which the design reference and the test-review brief do not direct. R2 and R3 are the
two `subsystem-map.md` sentences that sit beside the rule's restatement. The review's *Seen, not
burndown* items are not burndown work. Every `file:line` in U4 is HEAD `6d1e79ec`'s.

The Kickoff's rules hold for U4, with these additions and changes:

- **Passages.** U4 gives each passage it changes, in a definition module or a document, as it
  stands and what it becomes. Write each **Becomes** block over its **As it stands** block, byte for
  byte. Each **As it stands** block occurs once in its file. Neither block holds a link. Change
  nothing else in the passage. The doc-set search runs once, after the last edit, as U4's
  **Doc-set search** gives it, in place of the Kickoff's search after each pair.
- **Rendered definitions change.** U4 changes `devpro/definitions/skills/development/design.py` and
  `devpro/definitions/skills/development/skill.py`. So before its first edit it renders the before
  slots, its done-line renders the after slots, and the done-line runs `just render-diff` over each
  harness's two slots, as U1 did.
- **Reference retake.** After the session accepts U4, the session runs `just retake-reference`. No
  package runs it.
- **The design's pairs.** The design's `subsystem-map.md` entry carries U4's Edits 4, 5 and 6 as
  pairs. At drafting, `just dev-check-design-deltas-applied` reads
  `pairs: 4, landed: 1, pending: 3, drifted: 0, conflicting: 0, problems: 0` and exits 1. U4's
  done-line runs it.
- **Battery cost.** `just test` takes about 7 s: pytest's 202 tests take about 1.1 s, then bun,
  `check-links` and `check-wheel`. `just lint` takes about 1.9 s, and `just sweep-python` under
  1 s. Each `just render` takes about 0.6 s, each `just render-diff` about 0.2 s, and each document
  check about 0.2 s.

### U3 — Post-plan burndown: draft U2's items

### U4 — Fixtures are read beside tests, and the leaf's fixture sentences stand alone

**Agent.** `devpro:python-coder`.

**Finding.** R1, R2 and R3 in `ACTIVE_PLAN_REVIEW.md`. The design reference's test entry has the
designer look for existing tests only, and the test-review brief lets the coder read existing tests
only. A fixture outside the tests (`conftest.py`) is then missed, and the fixture rule never fires.
`subsystem-map.md` restates both passages. It names the tier rule as the design reference's own,
though the fixture rule is its own too. And its fixture-finding clause first reads as one more item
of the missing-test rule's list.

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.** `devpro/definitions/skills/development/design.py` (`DESIGN_BODY`, the test-entry bullet),
`devpro/definitions/skills/development/skill.py` (`SKILL_BODY`, the *Design* section's test-review
bullet) and `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` (three passages). No test is added,
changed or deleted.

**Facts.**

1. The sites.

   ```
   git grep -n -e 'existing tests near' -e 'reads tests to' -e 'tier rule' -- devpro PROJECT_DOCS
   ```

   It answers `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:120`, `:134`, `:147` and `:149`,
   `devpro/definitions/skills/development/design.py:42`, and
   `devpro/definitions/skills/development/skill.py:152` and `:154`.
2. Both modules' bodies are f-strings. `sed -n 7p devpro/definitions/skills/development/design.py`
   → `DESIGN_BODY = f"""…`. `sed -n 32p devpro/definitions/skills/development/skill.py` →
   `SKILL_BODY = f"""## Route`. No new text holds a brace.
3. No test pins the changed text.

   ```
   git grep -n -e 'existing tests' -e 'reads tests to' -e 'tier rule' -e 'fixture rule' -- tests devtools
   ```

   It answers nothing, exit 1.
4. The rendered files that carry the text.

   ```
   grep -rl -F -e 'look up and read existing tests' -e 'look for the existing tests near' rendered/reference-claude
   ```

   It answers the four files listed under **Done**, below the claude prefix.
5. "The existing tests it read among those already written" (`skill.py:155`) and "the existing tests
   it read among them" (`subsystem-map.md:152`) stay. They count the tests read toward the
   missing-test rule, and a fixture is not a test.

**Edits.**

1. Before any edit, and after the start `shasum`, render the three before slots:
   `just render u4-before-claude --harness=claude`, `just render u4-before-opencode --harness=opencode`,
   `just render u4-before-mage --harness=mage`.
2. In `design.py`, lines 42 to 45.

   **As it stands:**

   ```
     - The test part is the entry's test entry. Before designing it, look for the existing tests near
       the code the change touches. For each test, it gives: whether it is new, changes a named
       existing test, or splits a named larger existing test that covers it; the behavior the test
       shows, as a SPEC.md or ARCHITECTURE.md statement gives it; its tier, unit only for an
   ```

   **Becomes:**

   ```
     - The test part is the entry's test entry. Before designing it, look for the existing tests and
       fixtures near the code the change touches. For each test, it gives: whether it is new, changes
       a named existing test, or splits a named larger existing test that covers it; the behavior the
       test shows, as a SPEC.md or ARCHITECTURE.md statement gives it; its tier, unit only for an
   ```

3. In `skill.py`, lines 152 to 157.

   **As it stands:**

   ```
     look up and read existing tests near the code the `**CODE:**` part changes, to judge whether a
     designed test overlaps one, whether changing an existing test serves better than adding one, or
     whether a larger existing test should be split; it reads tests to settle those questions, never
     to survey the suite. It judges by the test-review clause its definition carries, the existing
     tests it read among those already written. A design whose every `**TEST:**` part is none has no
     test review. A `{CODE_DELTA_TERM}` entry whose `**TEST:**` part is not none, added to an
   ```

   **Becomes:**

   ```
     look up and read existing tests and fixtures near the code the `**CODE:**` part changes, to judge
     whether a designed test overlaps one, whether changing an existing test serves better than adding
     one, or whether a larger existing test should be split; it reads them to settle those questions,
     never to survey the suite. It judges by the test-review clause its definition carries, the
     existing tests it read among those already written. A design whose every `**TEST:**` part is none
     has no test review. A `{CODE_DELTA_TERM}` entry whose `**TEST:**` part is not none, added to an
   ```

4. In `subsystem-map.md`, lines 120 to 122 (R1).

   **As it stands:**

   ```markdown
     part holds, which its author designs after looking for the existing tests near the code the
     change touches: for each test, whether it is new, changes a named existing test, or splits a
     named larger existing test that covers it; the behavior it shows, as a SPEC.md or
   ```

   **Becomes:**

   ```markdown
     part holds, which its author designs after looking for the existing tests and fixtures near the
     code the change touches: for each test, whether it is new, changes a named existing test, or
     splits a named larger existing test that covers it; the behavior it shows, as a SPEC.md or
   ```

5. In `subsystem-map.md`, lines 134 to 136 (R2).

   **As it stands:**

   ```markdown
     never updated to the new code. The tier rule is the design reference's own; the other criteria
     a test entry is designed to are the coding seats' clauses `clauses.TESTS_PROTECT_LOGIC`,
     `clauses.INTEGRATION_ARTIFACT` and the two mocking thresholds,
   ```

   **Becomes:**

   ```markdown
     never updated to the new code. The tier rule and the fixture rule are the design reference's
     own; the other criteria a test entry is designed to are the coding seats' clauses
     `clauses.TESTS_PROTECT_LOGIC`, `clauses.INTEGRATION_ARTIFACT` and the two mocking thresholds,
   ```

6. In `subsystem-map.md`, lines 147 to 156 (R1 and R3).

   **As it stands:**

   ```markdown
     tests show. The coder may look up and read existing tests near the code the `**CODE:**` part
     changes, to judge whether a designed test overlaps one, whether changing an existing test serves
     better than adding one, or whether a larger existing test should be split; it reads tests to
     settle those questions, never to survey the suite. It judges by `clauses.TEST_REVIEW`, under
     which a missing test is a finding only where a plausible wrong implementation passes every test
     already designed or written, the existing tests it read among them, and a test whose setup
     resembles an existing fixture, with no stated reason, is a finding. A design whose every
     `**TEST:**` part is none has no test review. A Code delta entry whose `**TEST:**` part is not
     none, added to an accepted design, gets a test review of that entry alone, followed by the
     author's one revision. *Roadmap tickets* has it run `check-roadmap` after
   ```

   **Becomes:**

   ```markdown
     tests show. The coder may look up and read existing tests and fixtures near the code the
     `**CODE:**` part changes, to judge whether a designed test overlaps one, whether changing an
     existing test serves better than adding one, or whether a larger existing test should be split;
     it reads them to settle those questions, never to survey the suite. It judges by
     `clauses.TEST_REVIEW`, under which a missing test is a finding only where a plausible wrong
     implementation passes every test already designed or written, the existing tests it read among
     them. It also finds a test whose setup resembles an existing fixture, with no stated reason. A
     design whose every `**TEST:**` part is none has no test review. A Code delta entry whose
     `**TEST:**` part is not none, added to an accepted design, gets a test review of that entry
     alone, followed by the author's one revision. *Roadmap tickets* has it run `check-roadmap` after
   ```

**Doc-set search.** After the last edit, run:

```
git grep -n -e 'existing tests near' -e 'reads tests to' -e 'tier rule is' -- PROJECT_DOCS devpro
```

It answers nothing, exit 1. Then run `git grep -n -e 'fixture' -- PROJECT_DOCS`. It answers `subsystem-map.md:120`, `:126`, `:127`,
`:134`, `:147` and `:153`, `PROJECT_DOCS/ARCHITECTURE/logging.md:57`, `:63` and `:67`, and
`PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md:3`,
`:4` and `:5`. Report each hit, and whether it states a test entry's or the test review's criteria.
Edit none outside U4's scope.

**Done.** Run these once, after the last edit, in this order. Each render logs to
`.devpro-temp/U4-render-<slot>.log`, and each render-diff to `.devpro-temp/U4-render-diff-<h>.log`.

1. Render the after slots: `u4-after-claude`, `u4-after-opencode`, `u4-after-mage`, each with its
   `--harness=`.
2. `just render-diff u4-before-<h> u4-after-<h>` for each of `claude`, `opencode` and `mage`. Each
   run lists exactly these four pairs, below the harness's prefix (`devpro/skills/devpro/` for
   claude, `devpro/plugins/devpro/` for opencode, `devpro/` for mage):
   - `skills/development/SKILL.md`;
   - `skills/development/references/design.md`;
   - `tools/devpro/definitions/skills/development/design.py`;
   - `tools/devpro/definitions/skills/development/skill.py`.

   `diff -u` each pair's two files under `rendered/<slot>/`. In `SKILL.md` and `tools/.../skill.py`,
   the only change is Edit 3's. In `design.md` and `tools/.../design.py`, the only change is Edit 2's.
   Report each run's pair list, and one `diff -u` span per file kind. Any other pair, or any other
   change in a listed pair, is a Blocker: report it with its span.
3. `just dev-check-links` passes.
4. `just dev-check-design-deltas-applied` reads
   `pairs: 4, landed: 4, pending: 0, drifted: 0, conflicting: 0, problems: 0` and exits 0. Any
   other count is a Blocker.
5. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. Read the sweep's
   list. For each pair that names `design.py` or `skill.py`, give a verdict: one idea, or not.

**Commit.** The executor runs `git commit -- PROJECT_DOCS/ARCHITECTURE/subsystem-map.md
devpro/definitions/skills/development/design.py devpro/definitions/skills/development/skill.py`,
with a body and the attribution line, and never stages `ACTIVE_PLAN_STATUS.md`. The session commits
U4's status row in the commit immediately after.
