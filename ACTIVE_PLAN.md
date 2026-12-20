# Active plan — A user-level install writes the agents file; a check for new behavior is seen to fail

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted at `2dea4454`. Each package cites the
entries it implements by their heading's anchor; the plan does not restate them. A package that
implements a SPEC or ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**`
part is its package's code scope. The package writes the tests its `**TEST:**` part designs, as
that part designs them, and no others.

The design repeats six headings across its sections, so those anchors carry a suffix:

- `#agents-file` is the SPEC delta's, `#agents-file-1` the ARCHITECTURE delta's, and
  `#agents-file-2` the Code delta's;
- `#package-and-command`, `#guide-and-readme` and `#install-destination` are the SPEC delta's, and
  `#package-and-command-1`, `#guide-and-readme-1` and `#install-destination-1` the Code delta's;
- `#recipes` and `#packaging` are the ARCHITECTURE delta's, and `#recipes-1` and `#packaging-1` the
  Code delta's.

The other anchors are unique: `#shipped-files`, `#install-entry`, `#renders-and-copies`,
`#guardrail-hook`, `#installing-this-repository`, `#repo-layout` and `#subsystem-map`.

## Kickoff

**Base.** HEAD `2dea4454`, clean working tree at drafting (`git status --porcelain` → nothing).
Every `file:line` below is HEAD's. A package that runs after another may find lines moved; the
quoted text and the named symbol are the locators.

**The design.** At drafting, `just dev-check-design` read `entries: 18, problems: 0`.
`just dev-check-design-deltas-applied` read
`pairs: 24, landed: 0, pending: 24, drifted: 0, conflicting: 0, problems: 0` and exited 1. U2
applies all 24 pairs; after U2 it reads `landed: 24` and exits 0. U1 and U3 apply none.

**Docs lag U1 by one package.** U1 makes a user-level install write the agents file. Until U2
lands, `PROJECT_DOCS/SPEC/agents-file.md:38` ("For any other install it never writes the agents
file.") and `:16` to `:19` still describe the old behavior. No check reads them against the code,
so no done-line fails on it. U2's pairs make them true.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte, then run the doc-set search U2 names
([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)).
No block holds a link.

**Reference retakes.** U1, U2 and U3 each edit `devpro/`, so each changes rendered output. After
the session accepts each of them, and before the next package is dispatched, the session:

1. from the project root, runs `just render`, then
   `just render latest-gemma --family=gemma-4 --config-file="$PWD/devtools/reference-maps/claude.toml"`;
2. runs `just render-diff` and `just render-diff reference-gemma latest-gemma`, and reads both
   against the package's **Expected render-diff** list. Each listed path is below the slot's
   `devpro/skills/devpro/`, as `render-diff` prints it: `tools/devpro/install/install.py` is
   `rendered/reference-claude/devpro/skills/devpro/tools/devpro/install/install.py` against
   `rendered/latest/devpro/skills/devpro/tools/devpro/install/install.py`. A file outside the list
   differing is a finding, which the session raises before the retake;
3. runs `just retake-reference`
   ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).

`rendered/` is untracked (`git check-ignore -v rendered/latest` → `.gitignore:15:rendered/`), so a
retake commits nothing.

**No version bump.** `devpro/__init__.py:74` holds `__version__ = "0.20.1"`, and
`git tag --sort=-v:refname | head -1` answers `v0.20.0`
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

**Battery cost.** `just test` takes about 9 s: pytest's 249 tests take about 3.4 s of that, then
bun, `check-links` and `check-wheel`. `just lint` takes about 2 s, `just sweep-python` under 1 s,
and each document check about 0.2 s. The test count stays 249 through the plan: U1 rewrites one
test in place, and no package adds or deletes one. Each executor reports the measured time beside
each run, and pytest's own `N passed in X.XXs` line.

**A check for new behavior is seen to fail.** Each package's **Check** names the command that shows
its new behavior, the non-trivial failure it gives while the change is incomplete, and the edit
before which the executor observes that failure. The executor reports the observed output.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. The done-line
  runs once, at the package's end, apart from observing the failure the **Check** requires.
- **A failing test this package does not state it changes is a Blocker.** Report the test, the
  assertion or record it failed on, and what the code did. Do not edit code or the test to make it
  pass.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **The real `ACTIVE_*` documents stay untouched.** Record `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md`
  at the package's start, before any recipe run, and again after the done-line run. The two outputs
  match. Report both.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No agent edits or stages `ACTIVE_PLAN_STATUS.md`. The
  session alone writes the status table. Scratch goes under `.devpro-temp/` only.
- **Commits.** A package that reports no Blocker closes in one commit of its own, made by its
  executor over its own paths only: `git commit -- <paths>`, with the paths its **Commit** line
  names. A new file is `git add`ed first, since `git commit -- <paths>` takes no untracked file;
  a deleted file is named among the paths. The commit has a body. As its own paragraph, last, it
  carries this attribution line, verbatim:

  ```
  ai assisted by [devpro](https://github.com/benn-herrera/devpro) on claude code. submitter takes full responsibility.
  ```

  No `Co-Authored-By` trailer, and no other attribution. The session commits the package's status
  row in the commit immediately after. A package that reports a Blocker commits nothing and leaves
  its edits in place.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.

**Landing.** The plan lands once the last burndown item's row is `landed`, or once U5 lands having
drafted no items. The landing commit is the session's. It deletes `ACTIVE_DESIGN.md`,
`ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md` and `ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs
over that landing commit: `just test`, then `just lint`, then `just sweep-python`
([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)).

## Order

All packages share one build: `just test` runs pytest over all of `tests/`, and `just lint` covers
`tests/`, `devpro/` and `devtools/`. They run serially, in table order, each after the one before
it lands and its reference is retaken.

U1 adds the user-level write. U2 retires `install-agents-file` only after U1's done-line run shows
a user-level install writing the block, and in the same package deletes the commit-state check,
whose job goes away. U3 lands the *Dispatchability* text. U4 reviews U1 to U3, and U5 drafts U4's
findings into items under *Post-plan burndown*.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| U1 | A user-level install writes the agents file | shipped | mechanical | first |
| U2 | Retire `install-agents-file` and the commit-state check | shipped | expert | after U1 lands and its reference is retaken |
| U3 | A check for new behavior is seen to fail | shipped | mechanical | after U2 lands and its reference is retaken |
| U4 | Post-plan review of U1 to U3 | persistent | expert | after U3 lands and its reference is retaken |
| U5 | Post-plan burndown: draft U4's items | persistent | expert | after U4 lands |

## U1 — A user-level install writes the agents file

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** mechanical: the `**CODE:**` part names each edit and the
`**TEST:**` part designs the one test.

**Implements**

- [Agents File](ACTIVE_DESIGN.md#agents-file-2), the Code delta entry: its `**CODE:**` and
  `**TEST:**` parts.

**Scope.**

- `devpro/install/install.py`: `_installs_agents_file` (`:354` to `:357`) and its two calls, in
  `install` (`:585`) and `_install_managed_paths` (`:699`).
- `tests/install/test_install.py`: `test_user_level_install_writes_nothing_beside_the_plugin`
  (`:205` to `:219`), rewritten and renamed as the entry designs.
- Nothing else. The `uncommitted` parameter and every commit-state site are U2's.

**Facts.**

1. The predicate and its callers. `git grep -n '_installs_agents_file' -- devpro tests` →
   `devpro/install/install.py:354` (the definition), `:585` and `:699`. No test calls it.
2. The test to rewrite. `sed -n 205,206p tests/install/test_install.py` →
   `def test_user_level_install_writes_nothing_beside_the_plugin(` /
   `    scratch_home: Path, run_verb: RunVerb, logged: Logged`. It asserts the home's `.claude`
   holds `["skills"]` alone at `:218`.
3. The helpers the rewritten test uses already stand in the file: `UP_TO_DATE` (`:19`),
   `_assert_one_block` (`:54`) and `snapshot`, imported from `tests.install.conftest` (`:12`).

**Check.** `just test -k test_user_level_install_writes_the_agents_file_beside_the_plugin`. Write
the rewritten test first, then run the check before editing `install.py`. It fails on the
assertion that `.claude` holds `CLAUDE.md` and `skills`: the install runs and writes no agents
file. A failure on collection, an import or a name is the trivial failure: fix the test until it
fails on that assertion. Then make the `install.py` edits; the done-line run shows it passing.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports
   249 passed, the rewritten test among them. Read the sweep's list. For each pair that names a
   file this package changed, give a verdict: one idea, or not.
2. `just dev-check-design` reads `problems: 0`.

**Expected render-diff.** `tools/devpro/install/install.py`, in both pairs.

**Commit.** `git commit -- devpro/install/install.py tests/install/test_install.py`.

## U2 — Retire `install-agents-file` and the commit-state check

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: the docstrings that lose the removed concern are
rewritten by the executor, and the CONVENTIONS leaf's text is given but its fit is checked.

**Precondition.** U1's done-line run passed, showing a user-level install writing the block.

**Implements**

- Every SPEC delta pair: [Agents File](ACTIVE_DESIGN.md#agents-file),
  [Install destination](ACTIVE_DESIGN.md#install-destination),
  [Shipped files](ACTIVE_DESIGN.md#shipped-files),
  [Package and Command](ACTIVE_DESIGN.md#package-and-command),
  [Guide and README](ACTIVE_DESIGN.md#guide-and-readme).
- Every ARCHITECTURE delta pair: [Agents File](ACTIVE_DESIGN.md#agents-file-1),
  [Install entry](ACTIVE_DESIGN.md#install-entry),
  [Renders and copies](ACTIVE_DESIGN.md#renders-and-copies), [Recipes](ACTIVE_DESIGN.md#recipes),
  [Packaging](ACTIVE_DESIGN.md#packaging),
  [Installing this repository](ACTIVE_DESIGN.md#installing-this-repository),
  [Repo Layout](ACTIVE_DESIGN.md#repo-layout).
- Code delta entries: [Package and Command](ACTIVE_DESIGN.md#package-and-command-1),
  [Guide and README](ACTIVE_DESIGN.md#guide-and-readme-1),
  [Packaging](ACTIVE_DESIGN.md#packaging-1) and [Recipes](ACTIVE_DESIGN.md#recipes-1). Each
  `**TEST:**` part is none.
- The CONVENTIONS edit the Package and Command entry assigns to the plan, below.

**Scope.**

- `devpro/cli.py`, `devpro/__init__.py`, `devpro/identity.py`, `devpro/preflight.py`,
  `devpro/install/install.py`, `devpro/install/agents_file.py`,
  `devpro/install/install_target.py`, `devpro/definitions/skills/guide.py`.
- `devtools/scripts/check-wheel.sh` (`:4` to `:7` and `:103`) and `devtools/scripts/tag.sh`
  (`:2` to `:5`, the header comment only).
- The pairs' target leaves: `PROJECT_DOCS/SPEC/agents-file.md`,
  `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`,
  `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`, `PROJECT_DOCS/SPEC/package-and-command.md`,
  `PROJECT_DOCS/SPEC/guide-and-readme.md`, `PROJECT_DOCS/ARCHITECTURE/agents-file.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`, `PROJECT_DOCS/ARCHITECTURE/recipes.md`,
  `PROJECT_DOCS/ARCHITECTURE/packaging.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md`,
  `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md`.
- No test file: no test reaches what this package removes (fact 6).

**Facts.** Run each search at the package's start and report its answer against the one below.

1. The verb's sites. `git grep -n "install-agents-file\|install_agents_file\|preflighted_agents_file_install\|agents_file_harness\|_refuse_unless_directory\|_refuse_uncommitted_in_user_dir" -- . ':!rendered/' ':!ROADMAP_DESIGNS/' ':!ACTIVE_*'`
   → 40 lines, the list the [Package and Command](ACTIVE_DESIGN.md#package-and-command-1) entry
   gives. After: nothing.
2. The commit-state sites. `git grep -n -i uncommitted -- . ':!rendered/' ':!ROADMAP_DESIGNS/' ':!ACTIVE_*'`
   → 57 lines. After: only `devtools/scripts/tag.sh` (its header comment and its error message),
   `justfile:103`, `PROJECT_DOCS/ARCHITECTURE/recipes.md:28`,
   `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md:5` and
   `ROADMAP.md:150`, `:152` and `:157`, all about `just tag` or `just test-changed`.
3. The same concern in other words. `git grep -n -i "commit state\|commit-state\|checkout premise" -- PROJECT_DOCS devpro`
   → `PROJECT_DOCS/ARCHITECTURE/agents-file.md:23`,
   `PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md:7`,
   `PROJECT_DOCS/ARCHITECTURE/packaging.md:61`, `PROJECT_DOCS/SPEC/agents-file.md:85`,
   `devpro/definitions/skills/guide.py:199`, `devpro/install/agents_file.py:235` and `:395`,
   `devpro/install/install.py:99` and `:106`. After: only the two lines the pairs write,
   `PROJECT_DOCS/SPEC/package-and-command.md` ("no install is refused for the commit state of
   devpro's own sources") and `PROJECT_DOCS/ARCHITECTURE/packaging.md` ("**No commit-state
   check.**"). The `agents_file.py:235` and `:395` docstring clauses go with the concern.
4. The checkout reader. `git grep -n "REPO_ROOT\|checkout_root" -- devpro` →
   `devpro/identity.py:10`, `:23`, `devpro/install/install.py:51`, `:100`, `:102`. After: nothing.
   `git grep -n '"git"' -- devpro/` → `devpro/install/install.py:102`. After: nothing.
5. The ceiling. `git grep -n "GIT_CEILING" -- . ':!rendered/' ':!ROADMAP_DESIGNS/' ':!ACTIVE_*'` →
   `PROJECT_DOCS/ARCHITECTURE/packaging.md:53`, `devtools/scripts/check-wheel.sh:5`, `:103`. After:
   nothing.
6. Every caller of a signature that loses `uncommitted`. `git grep -n "uncommitted=" -- devpro tests devtools`
   → `devpro/cli.py:206`, `:218`, `:227`; `devpro/install/agents_file.py:223`;
   `devpro/install/install.py:594`, `:706`, `:767`, `:839`, `:900`. No file under `tests/` or
   `devtools/`. `git grep -n -i "uncommitted\|REPO_ROOT\|checkout_root" -- tests` → nothing.

**Check.** The searches in facts 1 to 5 are this package's checks: each returns its base answer
before the first edit, which the executor observes and reports, and its after answer at the end.

**Edits.**

1. The code removals the four Code delta entries name, and the guide's text.
2. Apply the 24 pairs, as *Applying a delta* directs.
3. Replace `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md`
   whole with:

   ```markdown
   # Agents file changes explicitly

   The agents file reaches the operator's global configuration by explicit act, and its content
   changes by explicit act: publishing is a manual edit, never generated. Publish by hand: edit
   `devpro/definitions/harness_agents_file.py`, then commit. Adopt with a user-level install of the
   installed devpro, `devpro install ~ --harness=<name>`, which replaces only the agents-file block
   between the `devpro` marker lines and appends it to a file that has none. Machine-local sections
   (an auth sandbox, host-specific paths) live outside the agents-file block in the live file and
   are never published.
   ```

4. The doc-set search: rerun facts 1 to 5 and read each hit against its after answer. A statement
   one of them leaves false outside this package's scope is reported, not rewritten.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 24, landed: 24` and exits 0.
2. `just dev-check-design` reads `problems: 0`.
3. `just dev-check-links` passes.
4. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports
   249 passed. `check-wheel` passes without the ceiling. Read the sweep's list. For each pair that
   names a file this package changed, give a verdict: one idea, or not.

**Expected render-diff.** In both pairs: `tools/devpro/` copies of `__init__.py`, `cli.py`,
`identity.py`, `preflight.py`, `install/install.py`, `install/agents_file.py`,
`install/install_target.py` and `definitions/skills/guide.py`; and
`skills/guide/references/installing.md`.

**Commit.** `git commit -- devpro/cli.py devpro/__init__.py devpro/identity.py devpro/preflight.py
devpro/install/install.py devpro/install/agents_file.py devpro/install/install_target.py
devpro/definitions/skills/guide.py devtools/scripts/check-wheel.sh devtools/scripts/tag.sh
PROJECT_DOCS/SPEC/agents-file.md PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md
PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md PROJECT_DOCS/SPEC/package-and-command.md
PROJECT_DOCS/SPEC/guide-and-readme.md PROJECT_DOCS/ARCHITECTURE/agents-file.md
PROJECT_DOCS/ARCHITECTURE/install/install-entry.md
PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md PROJECT_DOCS/ARCHITECTURE/recipes.md
PROJECT_DOCS/ARCHITECTURE/packaging.md PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md
PROJECT_DOCS/ARCHITECTURE/repo-layout.md
PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md`.

## U3 — A check for new behavior is seen to fail

**Agent.** `devpro:prompt-engineer`.

**Lifetime.** shipped. **Rating.** mechanical: the design gives the bullet and the done-line
replacement exactly, and the CONVENTIONS deletion is enumerated.

**Implements**

- [Subsystem Map](ACTIVE_DESIGN.md#subsystem-map), the Code delta entry: the new *Dispatchability*
  bullet, the done-line bullet's edit, and the CONVENTIONS deletion it assigns to the plan. Its
  `**TEST:**` part is none.

**Scope.**

- `devpro/definitions/skills/development/skill.py`: the new bullet, inserted directly before the
  done-line bullet (`:337`, "- its done-line names, from the project's runner targets, …"), and the
  done-line bullet's line `:339`, replaced as the entry gives it.
- `PROJECT_DOCS/CONVENTIONS/planning-and-execution/evidence-commands-run-before-they-ship.md`:
  deleted.
- `PROJECT_DOCS/CONVENTIONS/entry-point.md:54` and
  `PROJECT_DOCS/CONVENTIONS/planning-and-execution/index.md:16`: the leaf's contents entries,
  deleted.

**Facts.**

1. The line the entry replaces. `sed -n 339p devpro/definitions/skills/development/skill.py` →
   `  check), run once, at the package's end; the package is done when that run passes, or fails only`.
2. The leaf's references. `git grep -n "evidence-commands-run-before-they-ship" -- . ':!rendered/' ':!ACTIVE_*'`
   → `PROJECT_DOCS/CONVENTIONS/entry-point.md:54`,
   `PROJECT_DOCS/CONVENTIONS/planning-and-execution/index.md:16`. After: nothing.
3. No test pins the text. `git grep -n -e 'cannot fail trivially' -e 'run once, at the package' -- tests devtools`
   → nothing.

**Check.** `just dev-check-links`. Delete `evidence-commands-run-before-they-ship.md` first and run
it before removing the contents entries: it fails, reporting broken links at
`PROJECT_DOCS/CONVENTIONS/entry-point.md:54` and `planning-and-execution/index.md:16`. The
`skill.py` edits are instruction text no check observes; the done-line's render-suite tests hold
the rendered skill.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-links` passes.
2. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports
   249 passed; `test_no_prompt_repeats_a_passage` and
   `test_no_rendered_definition_passes_the_line_cap` among them hold the rendered skill. Read the
   sweep's list. For each pair that names a file this package changed, give a verdict.

**Expected render-diff.** In both pairs: `skills/development/SKILL.md` and
`tools/devpro/definitions/skills/development/skill.py`.

**Commit.** `git commit -- devpro/definitions/skills/development/skill.py
PROJECT_DOCS/CONVENTIONS/planning-and-execution/evidence-commands-run-before-they-ship.md
PROJECT_DOCS/CONVENTIONS/entry-point.md PROJECT_DOCS/CONVENTIONS/planning-and-execution/index.md`.

## U4 — Post-plan review of U1 to U3

**Lifetime.** persistent. **Rating.** expert.

- **Reviewers.** The post-plan reviewers for what U1 to U3 changed substantively:
  - `devpro:python-coder`: U1's and U2's changes under `devpro/` and `tests/`;
  - `devpro:architect`: the install's structure after U1 and U2, and the applied SPEC and
    ARCHITECTURE passages as claims about the code;
  - `devpro:prompt-engineer`: U3's *Dispatchability* text and U2's guide text, read as rendered in
    `rendered/reference-claude` and `rendered/reference-gemma` after U3's retake, the applied
    project-document passages, and the two CONVENTIONS changes.

  No shell reviewer: U2's shell edits drop one variable assignment and reword two comments, and
  `check-wheel` runs in `just test`. Each reviewer gets the project documents and the design, not
  this plan, and writes their own review under `.devpro-temp/`. The session synthesizes the
  reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes U1 to U3 landed, judged against the project documents and fitness for
  purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp' ':!ACTIVE_PLAN_STATUS.md'` is taken before the
    reviewers are dispatched and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with U4's status row, which the session writes.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, one per file group, and each names the
findings it closes: U6 R1, R7 and R8; U7 R3, R4 and R5; U8 R2 and R6. The review's Dismissed item
gets none. U9 is not a finding: it implements a requirement entered in the design while the plan
runs, the user-level plugin refusal.

The Kickoff's rules, its **Commits** paragraph and its **Dispatch** paragraph apply to every item,
with these changes:

- **Base.** HEAD `13170350`. Every `file:line` below is HEAD's. An item that runs after another may
  find lines moved; the quoted text and the named symbol are the locators.
- **The `ACTIVE_*` documents.** The shasum rule covers `ACTIVE_PLAN.md` and `ACTIVE_PLAN_REVIEW.md`:
  `shasum ACTIVE_PLAN.md ACTIVE_PLAN_REVIEW.md`. U6, U7 and U9 retouch leaves an applied design pair
  wrote, so each amends that pair in `ACTIVE_DESIGN.md` as
  [A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)
  directs: the pair's `**Becomes:**` block is re-pointed to the leaf's final wording, and its
  `**As it stands:**` block already holds what stood when the pair was written, so it does not
  move. Code delta entries are not amended. U8 leaves `ACTIVE_DESIGN.md` untouched, and adds it to
  its shasum.
- **Checks for new behavior.** U6 and U8 change text, and U7's refactor keeps behavior: none of
  them has a **Check**, and each done-line is its verification. U9 adds behavior and has one.
- **Tests.** U6 to U8 add, change or delete no test, and pytest stays at 249. U9 adds three
  parametrized cases and changes one test, so pytest reports 252 after it.
- **Reference retakes.** Each item edits `devpro/`, so the Kickoff's retake runs after each item is
  accepted, against the item's **Expected render-diff** list.
- **Order.** U6 to U9 share one build and run serially, in table order, each after the one before
  it lands and its reference is retaken.

| ID | Findings | Title | Agent | Lifetime | Rating |
| --- | --- | --- | --- | --- | --- |
| U6 | R1, R7, R8 | The agents file's redirect bound, order and restatements | `devpro:prompt-engineer` | shipped | mechanical |
| U7 | R3, R4, R5 | The install's docstrings, its ARCHITECTURE leaves, and a boolean user-directory test | `devpro:python-coder` | shipped | mechanical |
| U8 | R2, R6 | Adopting the agents file, and acceptance names the observed failure | `devpro:prompt-engineer` | shipped | mechanical |
| U9 | — | A project install is refused beside a user-level plugin | `devpro:python-coder` | shipped | expert |

### U5 — Post-plan burndown: draft U4's items

**Lifetime.** persistent. **Rating.** expert.

Drafts U6 to U8 from `ACTIVE_PLAN_REVIEW.md`. Then one `devpro:prompt-engineer` usability review
covers them together, the revision is applied, and the session sets each item's row by its state.

### U6 — The agents file's redirect bound, order and restatements

**Findings.** R1, R7, R8.

**Lifetime.** shipped. **Rating.** mechanical: every replacement is given below.

**Edits.**

1. `PROJECT_DOCS/SPEC/agents-file.md:64` to `:66` (R1). As it stands:

   ```markdown
   destination whose only content is one `@<path>` import is a redirect followed one hop, within the
   named directory, and never rewritten itself; a longer chain, or a redirect target outside that
   directory, is refused with nothing written.
   ```

   Becomes:

   ```markdown
   destination whose only content is one `@<path>` import is a redirect followed one hop, within the
   directory that holds the destination, and never rewritten itself; a longer chain, or a redirect
   target outside that directory, is refused with nothing written.
   ```

2. `PROJECT_DOCS/SPEC/agents-file.md:77` to `:79` (R8). As it stands:

   ```markdown
   backup of the prior content beside it; identical output writes nothing, so installing twice changes
   nothing. An install run from a checkout of this repository writes the agents file as one run from
   an installed package does (Package and Command).
   ```

   Becomes:

   ```markdown
   backup of the prior content beside it; identical output writes nothing, so installing twice changes
   nothing.
   ```

3. `devpro/install/agents_file.py:10`, the module docstring (R1): "is followed one hop, within DIR."
   becomes "is followed one hop, within the directory that holds it.", rewrapped to the docstring's
   width.
4. `devpro/definitions/skills/guide.py`, the `references/installing.md` body:
   - `:194` (R1): "or to a file outside the directory named" becomes "or to a file outside the
     directory that holds it";
   - `:116` to `:117` (R8): "It also keeps the agents-file block current in the global agents file
     (`~/.claude/CLAUDE.md`, `~/.config/opencode/AGENTS.md`), and takes `--dry-run`." becomes "It
     also keeps the agents-file block current in the global agents file (`~/.claude/CLAUDE.md`,
     `~/.config/opencode/AGENTS.md`).";
   - `:126` to `:127` (R7): "A user-level install puts the block in the global agents file first."
     becomes "A user-level install puts the block in the global agents file; a project's own copy
     stays until that project's next install removes it."
5. `ACTIVE_DESIGN.md:102` to `:103`, the [Agents File](ACTIVE_DESIGN.md#agents-file) SPEC pair whose
   `**Becomes:**` reads "nothing. An install run from a checkout of this repository writes the agents
   file as one run from / an installed package does (Package and Command).": that `**Becomes:**`
   block becomes `nothing.` alone.

**Facts.**

1. `git grep -n -e 'within DIR' -e 'outside the directory named' -e '^named directory' -- devpro PROJECT_DOCS`
   → `PROJECT_DOCS/SPEC/agents-file.md:65`, `devpro/definitions/skills/guide.py:194`,
   `devpro/install/agents_file.py:10`. After: nothing.
2. The code bounds a redirect by the directory holding the destination:
   `sed -n 132,133p devpro/install/agents_file.py` → the `is_relative_to(... directory ...)` test and
   the refusal "…which is outside {directory} — nothing written".
3. No test pins the changed text. `git grep -n -e 'directory named' -e 'puts the block' -e 'and takes `--dry-run`' -- tests devtools`
   → nothing.
4. The R8 sentence. `git grep -n 'An install run from a checkout' -- PROJECT_DOCS/SPEC/agents-file.md`
   → `:77`. After: nothing.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 24, landed: 24` and exits 0.
2. `just dev-check-links` passes.
3. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports 249
   passed. Read the sweep's list. For each pair that names a file this item changed, give a
   verdict: one idea, or not.

**Expected render-diff.** In both pairs: `skills/guide/references/installing.md`,
`tools/devpro/definitions/skills/guide.py` and `tools/devpro/install/agents_file.py`.

**Commit.** `git commit -- PROJECT_DOCS/SPEC/agents-file.md devpro/install/agents_file.py
devpro/definitions/skills/guide.py ACTIVE_DESIGN.md`.

### U7 — The install's docstrings, its ARCHITECTURE leaves, and a boolean user-directory test

**Findings.** R3, R4, R5.

**Lifetime.** shipped. **Rating.** mechanical: every edit is enumerated below.

**Edits.**

1. `devpro/install/install.py:21` to `:22`, the module docstring (R3): "A harness-directory install
   below its project root also gets its agents file in its harness directory." becomes "A
   user-level install, and a harness-directory install below its project root, also get their
   agents file in the harness directory."
2. `devpro/install/install.py:341` to `:342`, `_installs_agents_file`'s docstring (R3): "a user-level
   install, or a harness-directory plugin installed below its project root, judged as both are
   spelled." becomes "a user-level install, or a harness-directory plugin installed below its project
   root, the harness directory and the project root compared as spelled."
3. R5, a refactor that keeps behavior. `devpro/install/install_target.py:180`,
   `user_dir_harnesses(directory) -> list[str]`, becomes
   `is_user_dir(harness: Harness, directory: Path) -> bool`: whether `harness`'s absolute user
   harness directory is `directory`, both resolved, false where the user directory is relative. Its
   one caller, `devpro/install/install.py:763`, `harness.name in user_dir_harnesses(user_level_dir)`,
   becomes `is_user_dir(harness, user_level_dir)`, and the import at `:81` names `is_user_dir`.
   `_absolute_user_dir` stays, read by `is_user_dir`. `render.in_user_dir`
   (`devpro/render.py:309`) is not a substitute: it reads mage's relative `.` as matching any
   directory, which the user-level test must not.
4. `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md:37` (R5): "`user_dir_harnesses(real_dir)`
   naming the harness" becomes "`install_target.is_user_dir(harness, real_dir)`".
5. `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:184` to `:189` (R4): "`agents_file.py` does the same
   for the agents file (Agents File)." becomes "`agents_file.py` checks and writes the agents file
   (Agents File)."; and "`agents_file.py` imports `install_base.py`, `install_target.py` and
   `preflight.py`;" becomes "`agents_file.py` imports `install_base.py`;".
6. `PROJECT_DOCS/ARCHITECTURE/agents-file.md` (R4):
   - `:25`: "`install` uses it in three places." becomes "`install` uses it in two places.";
   - the last paragraph, "On a user-level install the harness directory is the user harness
     directory, … as they judge the plugin.", moves whole, unchanged, to follow the paragraph ending
     "holds, `write_agents_file` writes nothing, so no backup is made." (`:34`), before
     **Placement.**
7. `ACTIVE_DESIGN.md`, the [Agents File](ACTIVE_DESIGN.md#agents-file-1) ARCHITECTURE pairs:
   - at `:251`, the `**Becomes:**` opening "`install` uses it in three places." reads "`install` uses
     it in two places.";
   - at `:256` to `:269`, the pair whose `**Becomes:**` reads "rendered definitions, so a refusal
     leaves the install unwritten. Where the file's text is / identical to what the destination":
     its `**As it stands:**` block gains, as its last line, the line that followed it when the pair
     was written, "holds, `write_agents_file` writes nothing, so no backup is made."
     (`git show 2dea4454:PROJECT_DOCS/ARCHITECTURE/agents-file.md`, line `:36`); its `**Becomes:**`
     block gains that same line, then a blank line, then the whole moved paragraph "On a user-level
     install the harness directory is the user harness directory, … as they judge the plugin.", so
     the moved paragraph keeps a witness;
   - at `:305` to `:311`, the `**Becomes:**` block keeps its first line, "recognized by their fixed
     ends, so a stamped, an unstamped and a non-version-stamped line all parse.", alone.

**Facts.**

1. Every reference to the renamed function. `git grep -n 'user_dir_harnesses' -- devpro tests devtools PROJECT_DOCS`
   → `devpro/install/install_target.py:180` (the definition), `devpro/install/install.py:81` (the
   import), `:763` (the call), `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md:37`. After:
   nothing. `ACTIVE_DESIGN.md:293` and `:497` also name it and stay: each records what stood.
2. `agents_file.py`'s install-module imports. `grep -n '^from \.' devpro/install/agents_file.py` →
   `from .install_base import untranslated_text` alone.
3. The "two places" count. `sed -n 25,30p PROJECT_DOCS/ARCHITECTURE/agents-file.md` → the
   paragraph naming `_installs_agents_file` and `checked_followed_agents_file`, `install`'s two
   uses.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 24, landed: 24` and exits 0.
2. `just dev-check-links` passes.
3. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports 249
   passed. `test_user_level_install_writes_the_agents_file_beside_the_plugin` exercises the
   refactored test's true case, and `test_mage_install_keeps_the_agents_file_and_removes_a_stray`
   (`tests/install/test_install.py:319`) its false case, mage's relative user directory `.`. Read
   the sweep's list. For each pair that names a file this item changed,
   give a verdict.

**Expected render-diff.** In both pairs: `tools/devpro/install/install.py` and
`tools/devpro/install/install_target.py`.

**Commit.** `git commit -- devpro/install/install.py devpro/install/install_target.py
PROJECT_DOCS/ARCHITECTURE/install/install-entry.md PROJECT_DOCS/ARCHITECTURE/subsystem-map.md
PROJECT_DOCS/ARCHITECTURE/agents-file.md ACTIVE_DESIGN.md`.

### U8 — Adopting the agents file, and acceptance names the observed failure

**Findings.** R2, R6.

**Lifetime.** shipped. **Rating.** mechanical: both texts are given below.

**Edits.**

1. Replace `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md`
   whole with (R2):

   ```markdown
   # Agents file changes explicitly

   The agents file's content changes by explicit act: publishing is a manual edit, never generated.
   Publish by hand: edit `devpro/definitions/harness_agents_file.py`, then commit. Adopt with
   `just agents`, the project install of this repository from its built wheel
   ([Installing this repository](../../ARCHITECTURE/install/installing-this-repository.md)), which
   replaces only the block between the `devpro` marker lines. Machine-local sections (an auth sandbox, host-specific paths) live outside the agents-file block
   in the live file and are never published.
   ```

2. `devpro/definitions/skills/development/skill.py`, *Acceptance*'s last bullet (R6). As it stands:

   ```markdown
   - An acceptance claim names which done-line items and audit classes it checked; a green run alone is
     not acceptance. *Purpose:* a skipped check shows as a missing name.
   ```

   Becomes:

   ```markdown
   - An acceptance claim names which done-line items and audit classes it checked, and the failure
     each check command for new behavior gave before the edit that completes the change; a green
     run alone is not acceptance. *Purpose:* a skipped check shows as a missing name.
   ```

**Facts.**

1. The bullet to replace. `git grep -n 'An acceptance claim names' -- devpro/definitions` →
   `devpro/definitions/skills/development/skill.py`, one line.
2. No test pins the changed text. `git grep -n 'An acceptance claim names' -- tests devtools` →
   nothing.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-links` passes, the new leaf link among them.
2. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports 249
   passed; `test_no_prompt_repeats_a_passage` and `test_no_rendered_definition_passes_the_line_cap`
   among them hold the rendered skill. Read the sweep's list. For each pair that names a file this
   item changed, give a verdict.

**Expected render-diff.** In both pairs: `skills/development/SKILL.md` and
`tools/devpro/definitions/skills/development/skill.py`.

**Commit.** `git commit -- PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md
devpro/definitions/skills/development/skill.py`.

### U9 — A project install is refused beside a user-level plugin

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: the refusal's function and message are the executor's
to write within the entry.

**Base.** HEAD `27d34d3c` (U7's commit). The `file:line`s below are that tree's; U8 edits neither
file this item's code touches.

**Implements**

- SPEC pairs: the second pair of [Agents File](ACTIVE_DESIGN.md#agents-file) ("leaves a project's
  copy in place; the next project install removes it."), the second pair of
  [Install destination](ACTIVE_DESIGN.md#install-destination) ("A user-level claude install and a
  project's of the same plugin share a name, …"), and the second, third and fourth pairs of
  [Guide and README](ACTIVE_DESIGN.md#guide-and-readme).
- ARCHITECTURE pairs: the third pair of [Renders and copies](ACTIVE_DESIGN.md#renders-and-copies)
  ("**Shadow report and reload sentence.** …") and [Guardrail hook](ACTIVE_DESIGN.md#guardrail-hook).
- Code delta: [Install destination](ACTIVE_DESIGN.md#install-destination-1), its `**CODE:**` and
  `**TEST:**` parts; and the paragraph of [Guide and README](ACTIVE_DESIGN.md#guide-and-readme-1)
  that opens "With the user-level plugin refusal", the guide edits.
- The amendment of the first [Agents File](ACTIVE_DESIGN.md#agents-file) SPEC pair and the first
  [Guide and README](ACTIVE_DESIGN.md#guide-and-readme) SPEC pair, below.

**Scope.**

- `devpro/install/install.py`: a new `_refuse_beside_user_level_plugin`, its call beside
  `check_runner(project)` (`:568` to `:569`); `_report_shadowing` (`:470` to `:487`) and its call
  (`:639`); `own_files` (`:546`); `_is_our_harness_file`'s docstring (`:283` to `:286`).
- `devpro/definitions/skills/guide.py`: *Global setup* (`:108` to `:117`), *Install refusals*
  (`:182`), *The agents file*'s first bullet (`:124` to `:127`), and the claude shadowing paragraph
  (`:217` to `:219`).
- `tests/install/test_install.py`: the new parametrized test, and
  `test_mage_install_keeps_the_agents_file_and_removes_a_stray` (`:319`), which gains the
  `monkeypatch` fixture.
- The pairs' target leaves: `PROJECT_DOCS/SPEC/agents-file.md`,
  `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`,
  `PROJECT_DOCS/SPEC/guide-and-readme.md`, `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`,
  `PROJECT_DOCS/ARCHITECTURE/install/guardrail-hook.md`.
- `ACTIVE_DESIGN.md`, the amendment below.

**Facts.**

1. The shadow report's callers and readers.
   `git grep -n '_report_shadowing\|_is_our_harness_file\|user_plugin_shadows' -- devpro tests devtools`
   → `devpro/install/install.py:283` and `:285`, `:470`, `:475`, `:483`, `:639`; `devpro/harness.py:202`;
   `devpro/harnesses/claude.py:184`. No test reads any of them.
2. `own_files`' one reader. `grep -n 'own_files' devpro/install/install.py` → `:546` (the
   assignment) and `:639` (the call).
3. The ownerless harness files. `devpro/harness.py:95` (`PLUGIN_MANIFEST`, no owner),
   `devpro/harness.py:154` (`.mcp.json`, `owner=KBASE_OWNER`), `devpro/harnesses/opencode.py:91`
   (`REGISTRY`, no owner); `Harness.harness_files` (`devpro/harness.py:280` to `:284`) holds the
   rendered files then the registry.
4. The shadow-warning expectations. `git grep -n 'shadow' -- tests` →
   `tests/install/test_install.py:222` and `:230`, both in the user-level test, which keeps them.
5. No render slot meets the refusal: `devtools/scripts/_render-slot.sh:28` exports `HOME` as an
   empty scratch home, so no user-level plugin stands beside a slot's project install.
6. The pairs' targets at drafting. `just dev-check-design-deltas-applied` reads
   `pairs: 31, landed: 24, pending: 7`; its seven `pending:` lines are this item's.
7. No devpro verb uninstalls. `git grep -n -i uninstall -- devpro/cli.py devpro/install` →
   nothing; the guide's *Global setup* edit says so.
8. The mage test's plugin directory stands before its install: the test creates
   `tmp_path / "Mage" / "Skills" / "devpro"` (`tests/install/test_install.py:320` to `:322`), so
   `monkeypatch.chdir(plugin)` has a directory to enter, and the replacement keeps the directory
   itself.

**Check.** `just test -k test_project_install_is_refused_beside_a_user_level_plugin`. Write the test
first and run the check before adding the refusal: the `claude-kbase` and `opencode` cases fail on
the dry run's assertion that the status is 2, the project install having exited 0, under claude
with a shadow warning; `other-harness` passes. A failure on collection, an import or a name is the
trivial one: fix the test until it fails on the status. Then add the refusal; the done-line run
shows all three cases passing.

**Edits.**

1. The test, then the code the [Install destination](ACTIVE_DESIGN.md#install-destination-1) entry
   gives, then the guide edits.
2. Apply the seven pairs, as *Applying a delta* directs.
3. Amend two applied SPEC pairs whose leaves this item retouches, each `**Becomes:**` block
   becoming the leaf's final wording as the leaf wraps it:
   - the first [Agents File](ACTIVE_DESIGN.md#agents-file) pair, its `**Becomes:**` at
     `ACTIVE_DESIGN.md:31` to `:32`:

     ```markdown
     recognized by their fixed ends alone, whether or not they carry a version. A user-level install
     leaves a project's copy in place, and that project's next install is refused while the user-level
     install is present (Deployed Surfaces, Install destination).
     ```

   - the first [Guide and README](ACTIVE_DESIGN.md#guide-and-readme) pair, its `**Becomes:**` at
     `ACTIVE_DESIGN.md:259` to `:260`:

     ```markdown
       - global setup: a user-level install, which also keeps the agents-file block in the global agents
         file; while it stands, a project install of the same plugin under that harness is refused; and
         superseding a project's installation with a user-level one, which means uninstalling the
         project's installation by hand — its plugin directory and the devpro block in its `AGENTS.md` —
         since no devpro verb uninstalls;
     ```
4. The doc-set search:
   `git grep -n -i -e 'shadowed by' -e 'next install removes' -e 'next project install removes' -e 'never refuses over it' -- PROJECT_DOCS devpro`.
   At drafting it answers `PROJECT_DOCS/SPEC/agents-file.md:13`,
   `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md:63`,
   `devpro/definitions/skills/guide.py:127` and `:219`, and `devpro/install/install.py:485`. After:
   nothing. Report each hit.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 31, landed: 31` and exits 0.
2. `just dev-check-design` reads `problems: 0`.
3. `just dev-check-links` passes.
4. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports 252
   passed: the three new cases added to 249. The design's `**TEST:**` part names the added
   install runs. Read the sweep's list. For each pair that names a file
   this item changed, give a verdict.

**Expected render-diff.** In both pairs: `tools/devpro/install/install.py`,
`tools/devpro/definitions/skills/guide.py` and `skills/guide/references/installing.md`.

**Commit.** `git commit -- devpro/install/install.py devpro/definitions/skills/guide.py
tests/install/test_install.py PROJECT_DOCS/SPEC/agents-file.md
PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md PROJECT_DOCS/SPEC/guide-and-readme.md
PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md
PROJECT_DOCS/ARCHITECTURE/install/guardrail-hook.md ACTIVE_DESIGN.md`.
