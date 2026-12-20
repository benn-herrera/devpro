# Active plan — Render integration tests, a checkable no-repeat rule, and an anchor in its own paragraph

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted at `afe0dd5f`. Each package cites the
entries it implements by their heading's anchor; the plan does not restate them. A package that
implements a SPEC or ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**`
part is its package's code scope. The package writes the tests its `**TEST:**` part designs, as
that part designs them, and no others.

The design repeats one heading across its sections, so that anchor carries a suffix. The SPEC
delta's entry is `#rendering`, and the Code delta's is `#rendering-1`. The other anchors are
unique: `#agents-file` and `#structural-rules` in the ARCHITECTURE delta, and `#placeholders`,
`#plugins`, `#package-and-command`, `#bodies-usable-without-frontmatter`, `#installed-tree` and
`#generated-files` in the Code delta.

## Kickoff

**Base.** HEAD `afe0dd5f`, clean working tree at drafting (`git status --porcelain` → nothing).
Every `file:line` below is HEAD's. A package that runs after another may find lines moved; the
quoted text and the named symbol are the locators.

**The design.** At drafting, `just dev-check-design` read `entries: 10, problems: 0`.
`just dev-check-design-deltas-applied` read
`pairs: 3, landed: 0, pending: 3, drifted: 0, conflicting: 0, problems: 0` and exited 1, its
`pending:` lines naming `PROJECT_DOCS/SPEC/rendering.md`,
`PROJECT_DOCS/ARCHITECTURE/agents-file.md` and
`PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`. RT1 applies the first two. After RT1 the
run reads `landed: 2, pending: 1` and exits 1, its one `pending:` line naming
`structural-rules.md`. That breakage is RT2's to resolve: that pair's text says the render suite
checks the outcome, which is true only once RT2's tests exist. After RT2 the run reads `landed: 3`
and exits 0.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte. No block holds a link. After the package's pairs, run the doc-set search
that
[A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)
requires: `git grep -n -i -e 'shared clause' -e 'twice in one prompt' -- PROJECT_DOCS`. At drafting
it answered `ARCHITECTURE/agents-file.md:39` (RT1's pair),
`ARCHITECTURE/rendering/structural-rules.md:37`, `:44` and `:47` (RT2's pair),
`SPEC/rendering.md:21` (RT1's pair) and `entry-point.md:57`. The last is THESIS's statement that
two copies of a shared clause cannot disagree, which is about single-sourcing and stays. The
expected verdicts:

- After RT1: `SPEC/rendering.md:21` and `ARCHITECTURE/agents-file.md:39` state the new rule,
  *No passage twice in one prompt*, so neither matches the search any more.
  `ARCHITECTURE/rendering/structural-rules.md:37` still states the old rule, which is expected
  until RT2. Its `:44` and `:47` and `entry-point.md:57` stay.
- After RT2: the hits left are "shared clause" in the authoring rule's sub-bullets in
  `structural-rules.md` and in `entry-point.md:57`. No hit names *No shared clause twice in one
  prompt*.

Report each hit, and whether it matches its expected verdict. Edit no leaf the entry does not
target.

**Reference retakes.** RT1 edits `devpro/definitions/` and `devpro/families/`, so it changes
rendered output. After the session accepts RT1, and before RT2 is dispatched, the session:

1. from the project root, runs `just render`, which renders the `latest` slot under claude, and
   `just render latest-gemma --family=gemma-4 --config-file="$PWD/devtools/reference-maps/claude.toml"`.
   These are the reference-gemma slot's own flags, with the absolute path
   `devtools/scripts/retake-reference.sh:10` and `:13` produce, so the slots' `RENDER-FLAGS.txt`
   files match;
2. runs `just render-diff` and `just render-diff reference-gemma latest-gemma`, and reads both.
   Expected:
   - `skills/development/SKILL.md` and `agents/prompt-engineer.md` change in both pairs;
   - `agents/applied-mathematician.md` changes in the gemma pair alone;
   - the slot's copy of each changed `.py` file under `tools/devpro/` changes in both.

   A file outside that list differing is a finding, which the session raises before the retake;
3. runs `just retake-reference`
   ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).

`rendered/` is untracked (`git check-ignore -v rendered/latest` → `.gitignore:15:rendered/`), so a
retake commits nothing. RT2 changes nothing under `devpro/` and gets no retake.

**No version bump.** `devpro/__init__.py:74` holds `__version__ = "0.20.1"`, and
`git tag --sort=-v:refname | head -1` answers `v0.20.0`. This release cycle has bumped once already
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

**Battery cost.** `just test` takes about 9 s; pytest's 220 tests take about 3.2 s of that, then
bun, `check-links` and `check-wheel`. After RT2 the design estimates pytest at about 0.8 s more.
`just lint` takes about 2 s, and `just sweep-python` under 1 s. Each document check takes about
0.2 s. Each executor reports the measured time beside each run, and pytest's own
`N passed in X.XXs` line.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. The done-line
  runs once, at the package's end, never between edits.
- **A failing test this package does not state it changes is a Blocker.** Report the test, the
  assertion or record it failed on, and what the code did. Do not edit code or the test to make it
  pass.
- **A new test that fails against code a landed package wrote is a Blocker.** Report the test, the
  assertion and what the code did. Edit neither the code nor the test.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **The real `ACTIVE_*` documents stay untouched.** Record `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md`
  at the package's start, before any recipe run, and again after the done-line run. The two outputs
  match. Report both. `ACTIVE_PLAN_STATUS.md` is left out: the session and the dispatch-note hook
  write it during a run.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No agent edits `ACTIVE_PLAN_STATUS.md`, and no executor
  stages it. The session alone writes the status table. Scratch goes under `.devpro-temp/` only.
- **Commits.** A package that reports no Blocker closes in one commit of its own, made by its
  executor over its own paths only: `git commit -- <paths>`, with the paths its **Commit** line
  names. The commit has a body. As its own paragraph, last, it carries this attribution line,
  verbatim:

  ```
  ai assisted by [devpro](https://github.com/benn-herrera/devpro) on claude code. submitter takes full responsibility.
  ```

  No `Co-Authored-By` trailer, and no other attribution. The session commits the package's status
  row in the commit immediately after. A package that reports a Blocker commits nothing and leaves
  its edits in place.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.
- **Post-plan burndown items.** An item under *Post-plan burndown* also follows that section's
  opening, which adds to these rules and changes some of them.

**Landing.** The plan lands once the last burndown item's row is `landed`, or once RT4 lands
having drafted no items. The landing commit is the session's. It deletes `ACTIVE_DESIGN.md`,
`ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md` and `ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs
over that landing commit: `just test`, then `just lint`, then `just sweep-python`
([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)).

## Order

RT1 and RT2 share one build: `just test` runs pytest over all of `tests/`, and `just lint` covers
`tests/`, `devpro/` and `devtools/`. They run serially, in table order.

RT1 lands the definition-text fixes first, with the SPEC and ARCHITECTURE pairs that state the rule
they meet. Two of RT2's tests fail against today's definitions, as RT2 states, so landing the fixes
first keeps every done-line green: RT1 changes no test, and RT2 adds its tests over fixed text. The
structural-rules pair renames an authoring rule and cites
the outcome RT2's tests check, so it lands with those tests. RT3 reviews RT1 and RT2. RT4 drafts
RT3's findings into items under *Post-plan burndown*.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| RT1 | The anchor in its own paragraph, and no passage twice in one prompt | shipped | mechanical | first |
| RT2 | The render integration suite | persistent | expert | after RT1 lands and the reference is retaken |
| RT3 | Post-plan review of RT1 and RT2 | persistent | expert | after RT2 lands |
| RT4 | Post-plan burndown: draft RT3's items | persistent | expert | after RT3 lands |

## RT1 — The anchor in its own paragraph, and no passage twice in one prompt

**Agent.** `devpro:prompt-engineer`.

**Lifetime.** shipped. **Rating.** mechanical: the design gives every replacement text exactly.

**Implements**

- [Rendering](ACTIVE_DESIGN.md#rendering), the SPEC pair, in `PROJECT_DOCS/SPEC/rendering.md`.
- [Agents File](ACTIVE_DESIGN.md#agents-file), the ARCHITECTURE pair, in
  `PROJECT_DOCS/ARCHITECTURE/agents-file.md`.
- [Rendering](ACTIVE_DESIGN.md#rendering-1), the Code delta entry's `**CODE:**` part, fixes 1, 2
  and 3. Its `**TEST:**` part is RT2's.

**Scope.**

- `devpro/definitions/agents/applied_mathematician.py`, the anchor line `@!fam-ask-vs-stipulate!@`
  at `:107`, between the *Ask for what you need* bullet (`:103` to `:106`) and the *Cooperative
  critique* bullet (`:108`). It gains a blank line before it and a blank line after it.
- `devpro/families/gemma_4.py`, the comment at `:17` to `:21`, replaced by fix 1's text.
- `devpro/definitions/skills/development/skill.py`, the *Dispatch* bullet at `:401` to `:404`,
  replaced by fix 2's text.
- `devpro/definitions/agents/prompt_engineer.py`, the *Doc review* opening paragraph's last
  sentence, at `:166` to `:169`, replaced by fix 3's text.
- The two pairs' target leaves named under **Implements**.
- `devpro/definitions/harness_agents_file.py` is not in scope: fix 2 leaves the agents file
  unchanged.

**Facts.**

1. The anchor is written once. `git grep -n 'ask-vs-stipulate' -- devpro/definitions` →
   `devpro/definitions/agents/applied_mathematician.py:107:@!fam-ask-vs-stipulate!@`.
2. The texts the fixes replace. `sed -n 17,21p devpro/families/gemma_4.py` → the comment opening
   `# ask-vs-stipulate: observed behavior` and ending `# one with a channel to ask on.`
   `sed -n 401,404p devpro/definitions/skills/development/skill.py` → the bullet opening
   `- A package whose code calls a network API` and ending `limits it was never given.`
   `sed -n 166,169p devpro/definitions/agents/prompt_engineer.py` → `nothing. Two findings under
   *Definitions, commands and skills* …` through `derived view.`. Line `:166` is unchanged, since it
   already matches the replacement block's first line after `nothing. `. Lines `:167` to `:169`
   become the block's second and third lines.
3. The rule fix 2 points at. `sed -n 140p devpro/definitions/harness_agents_file.py` →
   `- **Code that calls a network API follows the usage guidelines provided for it** — rate limits,`.
4. No test pins the changed text. `git grep -n -e 'derivation close' -e '3 seconds' -e 'own words
   do not' -e 'ask-vs-stipulate' -- tests devtools` → nothing, exit 1.
5. The pairs' targets at drafting. `just dev-check-design-deltas-applied` lists them as `pending:`
   at `ACTIVE_DESIGN.md:22` and `:52`.

**Edits.**

1. Apply the two pairs, as *Applying a delta* directs, then run its doc-set search.
2. Make fixes 1, 2 and 3 as the [Rendering](ACTIVE_DESIGN.md#rendering-1) Code delta entry gives
   them. Each replacement block is the source text, byte for byte. Each sits inside the module's
   triple-quoted string at the indentation the replaced text had, except fix 1's comment, which
   sits at the replaced comment's indentation in `gemma_4.py`.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 3, landed: 2, pending: 1` and exits 1. Its
   one `pending:` line names `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`, which RT2
   applies.
2. `just dev-check-links` passes.
3. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports
   220 passed, the count at drafting: RT1 changes no test. Read the sweep's list. For each pair
   that names a file this package changed, give a verdict: one idea, or not.

**Commit.** `git commit -- devpro/definitions/agents/applied_mathematician.py
devpro/families/gemma_4.py devpro/definitions/skills/development/skill.py
devpro/definitions/agents/prompt_engineer.py PROJECT_DOCS/SPEC/rendering.md
PROJECT_DOCS/ARCHITECTURE/agents-file.md`.

## RT2 — The render integration suite

**Agent.** `devpro:python-coder`.

**Lifetime.** persistent. **Rating.** expert: the fixture's and helpers' shapes are the
executor's.

**Implements**

- [Structural rules](ACTIVE_DESIGN.md#structural-rules), the ARCHITECTURE pair, in
  `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`.
- [Rendering](ACTIVE_DESIGN.md#rendering-1), the `**TEST:**` part: its common setup, its five
  tests and its two existing-test dispositions. Its `**CODE:**` part is RT1's.
- [Placeholders](ACTIVE_DESIGN.md#placeholders), the `**TEST:**` part.
- [Plugins](ACTIVE_DESIGN.md#plugins), the `**TEST:**` part.
- [Package and Command](ACTIVE_DESIGN.md#package-and-command), the `**TEST:**` part.
- [Bodies usable without frontmatter](ACTIVE_DESIGN.md#bodies-usable-without-frontmatter), the
  `**TEST:**` part.
- [Installed tree](ACTIVE_DESIGN.md#installed-tree), the `**TEST:**` part.
- [Generated files](ACTIVE_DESIGN.md#generated-files), the `**TEST:**` part.

**Scope.**

- `tests/render/conftest.py` (new): the settings text and `shared_renders`.
- `tests/render/test_render.py`: the new tests and helpers, beside the kept
  `test_restricted_tools_rendering_empty_is_refused`, which stays as it is.
- `tests/logcheck.py`: `expect_one`, moved in.
- `tests/install/conftest.py`: `expect_one` removed, and imported from `tests.logcheck` for
  `expect_left_store`.
- `tests/install/test_install.py`: its import of `expect_one` comes from `tests.logcheck`.
- `tests/test_placeholder.py`: deleted.
- The pair's target leaf named under **Implements**.

**Facts.**

1. `expect_one` and every reference to it. `git grep -n 'expect_one' -- tests devtools` →
   `tests/install/conftest.py:39` (the definition), `:55` (`expect_left_store`'s call),
   `tests/install/test_install.py:12` (the import, beside `STORE_LINE`, `SharedInstall`,
   `expect_left_store` and `snapshot`, which stay imported from `tests.install.conftest`), and
   calls at `tests/install/test_install.py:98`, `:200`, `:219`, `:242` and `:299`. Its signature,
   `def expect_one(logged: Logged, level: str, *values: str) -> str:`, already finds the one
   record of a level where no value is given, so the move changes no call.
2. The placeholder to delete. `cat tests/test_placeholder.py` → `def test_placeholder() -> None:` /
   `    assert True`.
3. The tests already under `tests/render/`. `ls tests/render` → `test_render.py`, holding one test,
   `test_restricted_tools_rendering_empty_is_refused`.
4. The maintainer verbs are gated by `DEVPRO_DEV`. `sed -n 146,147p devpro/cli.py` →
   `if os.environ.get("DEVPRO_DEV") == "1":` / `_add_maintainer_verbs(verbs)`.
5. An agents file renders under the default family, whatever the invocation's. `sed -n 320,328p
   devpro/render.py` → `render_agents_file`, which loads `families` at `DEFAULT_FAMILY`.
6. The pair's target at drafting. `just dev-check-design-deltas-applied` lists it as `pending:` at
   `ACTIVE_DESIGN.md:68`.
7. A third `conftest.py` imports cleanly. `find tests -name __init__.py` → nothing, and
   `pyproject.toml`'s `[tool.pytest.ini_options]` sets only `cache_dir` and `addopts`, so the
   import mode is pytest's default, `prepend`. `tests/install/conftest.py` already stands beside
   `tests/conftest.py` with no `__init__.py`, and the 220-test run collects both. pytest imports
   each non-package `conftest.py` afresh, so `tests/render/conftest.py` needs no `__init__.py` and
   no configuration change. `tests/render/test_render.py`'s basename is unique under `tests/`.
8. Test scratch. `devtools/scripts/test.sh` exports `TMPDIR="${PROJECT_ROOT}/.devpro-temp/tmp"`, so
   `tmp_path` and `tmp_path_factory` directories sit inside this checkout but outside `devpro/`.

**Edits.**

1. Move `expect_one` and change the two install-suite imports, before writing the render suite.
2. Write `tests/render/conftest.py` and the tests, as each entry's `**TEST:**` part designs them.
   Parametrize only the tests the design calls parametrized: `test_render_refusals_write_nothing`
   (15 cases), `test_a_placeholder_drops_its_row_or_table_or_is_refused` (4 cases) and
   `test_maintainer_verbs_exist_only_under_devpro_dev` (2 cases). Every other test is one test that
   reads its slots in a loop.
3. Delete `tests/test_placeholder.py`.
4. Apply the pair, as *Applying a delta* directs, then run its doc-set search.

**The defects each test fails on** are in its entry's `**TEST:**` part. Two of them read RT1's
work: `test_tuning_text_only_adds_at_anchors` fails on the anchor inside the list, and
`test_no_prompt_repeats_a_passage` fails on the restated network-API defaults and the restated
owner-intent claim. Either test failing here is a Blocker, under the rule on new tests and a landed
package's code.

**Done.** Run these once, after the last edit, in this order:

1. `just dev-check-design-deltas-applied` reads `pairs: 3, landed: 3` and exits 0.
2. `just dev-check-design` reads `problems: 0`.
3. `just dev-check-links` passes.
4. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`.
   - pytest reports 249 passed where RT1's done-line reported 220: 30 new and one deleted. The new
     ones are 15 refusal cases, four unit cases, two maintainer-verb cases, and nine single tests:
     the tuning, step-down, namespace and no-repeat tests under Rendering, and one each under
     Plugins, Bodies usable without frontmatter and Installed tree, then two under Generated files.
   - Read the sweep's list. For each pair that names a file this package changed, give a verdict:
     one idea, or not.
5. `just test-durations`. Report the suite's total and each new test's time in the package's
   report, against the design's estimate of about 0.8 s added in all.

**Commit.** `git add -- tests/render/conftest.py`, since `git commit -- <paths>` takes no
untracked file, then `git commit -- tests/render/conftest.py tests/render/test_render.py
tests/logcheck.py tests/install/conftest.py tests/install/test_install.py tests/test_placeholder.py
PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`.

## RT3 — Post-plan review of RT1 and RT2

**Lifetime.** persistent. **Rating.** expert.

- **Reviewers.** These are the post-plan reviewers for what RT1 and RT2 changed substantively:
  - `devpro:prompt-engineer`: RT1's definition text in
    `devpro/definitions/agents/applied_mathematician.py`,
    `devpro/definitions/skills/development/skill.py` and
    `devpro/definitions/agents/prompt_engineer.py`, read as rendered in `rendered/reference-claude`
    and `rendered/reference-gemma`, which hold RT1's text after its retake, and the project-document
    passages RT1 and RT2 applied, in `PROJECT_DOCS/SPEC/rendering.md`,
    `PROJECT_DOCS/ARCHITECTURE/agents-file.md` and
    `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`;
  - `devpro:python-coder`: RT2's changes under `tests/`, and RT1's comment in
    `devpro/families/gemma_4.py`;
  - `devpro:architect`: the applied `structural-rules.md` passage, as a claim about the code and
    the suite, against `devpro/clauses.py`, `devtools/clause_join_sites.py` and
    `tests/render/test_render.py`.

  Each reviewer gets the project documents and the design, not this plan, and writes their own
  review under `.devpro-temp/`. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes RT1 and RT2 landed, judged against the project documents and fitness for
  purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp' ':!ACTIVE_PLAN_STATUS.md'` is taken before the
    reviewers are dispatched and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with RT3's status row, which the session writes.

## Post-plan burndown

### RT4 — Post-plan burndown: draft RT3's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
