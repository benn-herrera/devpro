# Active plan — A user-level install writes the agents file; a check for new behavior is seen to fail

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted at `2dea4454`. Each package cites the
entries it implements by their heading's anchor; the plan does not restate them. A package that
implements a SPEC or ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**`
part is its package's code scope. The package writes the tests its `**TEST:**` part designs, as
that part designs them, and no others.

The design repeats five headings across its sections, so those anchors carry a suffix:

- `#agents-file` is the SPEC delta's, `#agents-file-1` the ARCHITECTURE delta's, and
  `#agents-file-2` the Code delta's;
- `#package-and-command` and `#guide-and-readme` are the SPEC delta's, and `#package-and-command-1`
  and `#guide-and-readme-1` the Code delta's;
- `#recipes` and `#packaging` are the ARCHITECTURE delta's, and `#recipes-1` and `#packaging-1` the
  Code delta's.

The other anchors are unique: `#install-destination`, `#shipped-files`, `#install-entry`,
`#renders-and-copies`, `#installing-this-repository`, `#repo-layout` and `#subsystem-map`.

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

### U5 — Post-plan burndown: draft U4's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
