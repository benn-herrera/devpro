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

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, one per finding group that needs a fix,
R2 to R5. R1 gets no item: where the network-API defaults live awaits the owner's decision. Each
item names its group. The review's "Recorded, no fix proposed" findings get no item. These items
correct the doc set and the tests. None of them is a design delta, and none edits
`ACTIVE_DESIGN.md`.

The Kickoff's rules, its **Commits** paragraph and its **Dispatch** paragraph apply to every item,
with these changes:

- **Base.** HEAD `2afec444`. Every `file:line` below is HEAD's. An item that runs after another may
  find lines moved. The quoted text and the named symbol are the locators.
- **Battery cost.** `just test` takes about 9 s. pytest's 249 tests take about 3.4 s of that.
  `just lint` takes about 2 s, `just sweep-python` under 1 s, and each document check about 0.2 s.
  Each executor reports the measured time beside each run, and pytest's own `N passed in X.XXs`
  line.
- **The `ACTIVE_*` documents.** The shasum rule covers three files here:
  `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md ACTIVE_PLAN_REVIEW.md`.
- **Commits.** An item that adds a file runs `git add -- <that file>` before its
  `git commit -- <paths>`, since `git commit -- <paths>` takes no untracked file. No item here adds
  one.
- **The design checks.** RT5 rewrites text RT1's SPEC pair wrote, and RT6 rewrites text RT2's
  ARCHITECTURE pair wrote. After either, `just dev-check-design` reports that pair and
  `just dev-check-design-deltas-applied` reads it as `drifted`. That is expected: these are
  corrections, and the landing commit deletes the design. No item's done-line runs either check.
- **Reference retakes.** None. No item edits a file under `devpro/`, so no item changes rendered
  output, and no item runs `just render`, `just render-diff` or `just retake-reference`.
- **Order.** All four run serially, in table order, each after the one before it lands. RT7 and RT8
  share one build: `just test` runs pytest over all of `tests/`, and `just lint` covers `tests/`.
  Both edit `tests/render/test_render.py`, and RT8 builds on the helper RT7 adds. RT5 and RT6 edit
  only documents, but `just test` runs `check-links` over every document, so they land before RT7's
  gate runs. RT6's text cites the SPEC statement RT5 corrects.

| ID | Group | Title | Agent | Lifetime | Rating |
| --- | --- | --- | --- | --- | --- |
| RT5 | R2 | SPEC *No passage twice in one prompt*: its three lost precisions | the session | persistent | mechanical |
| RT6 | R3 | ARCHITECTURE structural rules: the repeat check, not a per-clause count | the session | persistent | mechanical |
| RT7 | R4 | Render-suite assertions held to what SPEC states | `devpro:python-coder` | persistent | mechanical |
| RT8 | R5 | Render-suite tests read their oracle, not restated facts | `devpro:python-coder` | persistent | expert |

### RT4 — Post-plan burndown: draft RT3's items

**Lifetime.** persistent. **Rating.** expert.

Drafts RT5 to RT8 from `ACTIVE_PLAN_REVIEW.md`. Then one `devpro:prompt-engineer` usability review
covers them together, the revision is applied, and the session sets each item's row by its state.

### RT5 — SPEC *No passage twice in one prompt*: its three lost precisions

**Agent.** The session, applying the text below verbatim. **Group.** R2.

**Lifetime.** persistent. **Rating.** mechanical: the edit's text is given below.

**The fix.** The statement RT1 applied lost three precisions the old SPEC and ARCHITECTURE text
held. Taken with the installed agents file, the agents file's own rendered definition pairs with
itself and every passage in it reads as repeated (F2). "Banner carrier" is defined in Bodies usable
without frontmatter by harness, while a skill's supporting file carries a banner comment under every
harness (F5). How an `@<path>` line names the definition it reaches is stated nowhere (F6).

**Scope.** `PROJECT_DOCS/SPEC/rendering.md`, lines `:21` to `:29`, and nothing else.

**Facts.**

1. The term's one statement. `sed -n 3,6p PROJECT_DOCS/SPEC/bodies-usable-without-frontmatter.md`
   → "The banner carrier is what the file opens with: the frontmatter block under claude and mage,
   the banner comment lines and the blank line after them under opencode." Its scope is "every
   rendered definition under `agents/`".
2. A supporting file's banner. `sed -n 20,21p PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md`
   → "A skill's supporting file has no frontmatter, so it carries the banner as an HTML comment — its
   first line, above a blank line and the body".
3. The text the precisions came from. `git show edc47751:PROJECT_DOCS/SPEC/rendering.md` → "the
   agents file's own rendered definition is a prompt alone".
   `git show edc47751:PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md` → "A line names a
   rendered definition when its path ends in that definition's rendered path."

**Edit.** `PROJECT_DOCS/SPEC/rendering.md`, lines `:21` to `:29`.

**As it stands:**

```markdown
- **No passage twice in one prompt.** A prompt is one rendered file's text after its banner
  carrier — a definition's own file or a skill's supporting file alike — taken together with the
  installed agents file, and for a command or skill also every rendered definition reached from it
  through `@<path>` lines, following on from each reached command or skill (an agent or supporting
  file reached loads nothing further). No prompt repeats a passage: with the prompt's text
  case-folded, every character that is not a letter or a digit read as a space, and each run of
  whitespace read as one space, no run of 15 consecutive words occurs twice in it. The whole
  rendered text counts: a family's tuning text and every value a rendering fills in are held to the
  rule as the base text is.
```

**Becomes:**

```markdown
- **No passage twice in one prompt.** A prompt is one rendered file's text after its banner
  carrier — the frontmatter block, or under opencode and for a supporting file the banner comment
  and the blank line after it — a definition's own file or a skill's supporting file alike — taken
  together with the installed agents file, and for a command or skill
  also every rendered definition reached from it through `@<path>` lines, following on from each
  reached command or skill (an agent or supporting file reached loads nothing further). An
  `@<path>` line reaches the rendered definition whose rendered path its path ends in. The agents
  file's own rendered definition is a prompt alone, never taken together with itself. No prompt
  repeats a passage: with the prompt's text case-folded, every character that is not a letter or a
  digit read as a space, and each run of whitespace read as one space, no run of 15 consecutive
  words occurs twice in it. The whole rendered text counts: a family's tuning text and every value
  a rendering fills in are held to the rule as the base text is.
```

**Doc-set search.** After the edit, run
`git grep -n -i -e 'banner carrier' -e 'prompt alone' -e 'twice in one prompt' -- PROJECT_DOCS`.
At this base it answers `ARCHITECTURE/agents-file.md:39`,
`SPEC/bodies-usable-without-frontmatter.md:3` and `:4`, and `SPEC/rendering.md:21`. Expected after
the edit: the same three outside `rendering.md`, each left as it stands, and `rendering.md`'s hits
inside the new block alone. Report each hit, and whether it matches.

**Test.** None. The statement's outcome is unchanged for every file the render suite reads:
`test_no_prompt_repeats_a_passage` already splits a supporting file at its comment
(`carrier_and_body`, `tests/render/test_render.py:52` to `:67`), and pairs no agents file with
itself.

**Done.** Run `just dev-check-links` once, after the edit.

**Commit.** `git commit -- PROJECT_DOCS/SPEC/rendering.md`.

### RT6 — ARCHITECTURE structural rules: the repeat check, not a per-clause count

**Agent.** The session, applying the text below verbatim. **Group.** R3.

**Lifetime.** persistent. **Rating.** mechanical: every edit's text is given below.

**The fix.** `structural-rules.md` says an authoring rule, one count per shared clause, is how a
definition's source meets SPEC's *No passage twice in one prompt*. It is not: RT1's two repeats were
a module's own text, which no clause count reaches, and `test_no_prompt_repeats_a_passage` found
them. The rule is also stricter than SPEC, and nothing checks it. So it is retired, and the leaf
names the test that checks the outcome. The `VALUE_CONSTANTS` exemption goes with the rule it
exempted from: SPEC now holds every filled value to the 15-word rule, so the exemption read as
license to repeat one. What the tuple is for is restated where the substitution-depth bullet names
it.

**Why the per-clause count goes.** A rule earns its place by catching what the check does not, or
by catching it sooner. This one does neither. A shared clause under 15 words reached twice breaks
no SPEC statement. At 15 words or more, the test fails on it over the rendered text, in a suite
that runs in about 3.4 s. Keeping the rule also costs a reader an enumeration with no tool behind
it: every clause, counted through every clause that composes it, across every prompt.

**Precondition.** The retirement is safe because the replacement has done the job while the rule
stood. RT2's done-line run at `06f3a2e8` passed `test_no_prompt_repeats_a_passage` with the rule in
place. Per the review's R3, the test is what caught the two repeats RT1 removed.

**Scope.** `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`, three passages, and nothing
else.

**Facts.**

1. `VALUE_CONSTANTS`' readers. `git grep -n 'VALUE_CONSTANTS' -- devpro devtools tests` →
   `devpro/clauses.py:54` (the tuple) and `devtools/clause_join_sites.py:14`, `:64` and `:69`.
   Its docstring at `:13` to `:14` reads a member's characters as the module's own text, a rule
   about clause joins, not about repeats.
2. Nothing checks the per-clause count.
   `git grep -n -i -e 'once per prompt' -e 'shared clause' -- devtools tests devpro justfile` →
   nothing, exit 1.
3. The test the leaf names. `git grep -n 'def test_no_prompt_repeats_a_passage' -- tests` →
   `tests/render/test_render.py:364`. Its `:373` to `:375` fail on a rendered body carrying an
   `@<path>` line.

**Edits.**

1. The opening paragraph, lines `:3` to `:5`.

   **As it stands:**

   ```markdown
   The substitution-depth, shared-paragraph and prompt rules fix the properties in SPEC.md, Rendering;
   clause groups carry its *Kind membership* — every definition of a kind carries the clauses that kind
   carries.
   ```

   **Becomes:**

   ```markdown
   The substitution-depth and shared-paragraph rules fix the properties in SPEC.md, Rendering, save
   *No passage twice in one prompt*, which a test checks (below); clause groups carry its *Kind
   membership* — every definition of a kind carries the clauses that kind carries.
   ```

2. The substitution-depth bullet, lines `:8` to `:10`.

   **As it stands:**

   ```markdown
     a string literal or an f-string over
     constants in the same module or imported by name from a sibling module of its definition package (below), never a call, save a definition package module's body constant (below); the text module's one tuple of constant names is
     `clauses.VALUE_CONSTANTS`. The only calls in a definition module are
   ```

   **Becomes:**

   ```markdown
     a string literal or an f-string over
     constants in the same module or imported by name from a sibling module of its definition package (below), never a call, save a definition package module's body constant (below); the text module's one tuple is
     `clauses.VALUE_CONSTANTS`, which holds the values of its constants that carry a value rather than
     a clause, and whose members, interpolated into a definition body, `devtools/clause_join_sites.py`
     counts as that module's own text; a new value constant is added to it. The only calls in a
     definition module are
   ```

3. The prompt rule, lines `:37` to `:43`.

   **As it stands:**

   ```markdown
   - **A shared clause is reached once per prompt.** The rule serves SPEC.md's *No passage twice in
     one prompt*, and reads its prompt as that statement gives it. The render suite checks that outcome
     over the rendered text; this rule is how a definition's source is written to meet it.
     - Each shared clause is reached once, counted through the clauses that compose it. A clause passed
       to a text function counts once for each time the function interpolates it.
     - A `clauses.py` constant carrying a value rather than a clause is not a shared clause;
       `clauses.VALUE_CONSTANTS` declares the set, and a new value constant is added there.
   ```

   **Becomes:**

   ```markdown
   - **Repeats are found in the rendered text.** `test_no_prompt_repeats_a_passage`, in
     `tests/render/test_render.py`, checks SPEC.md's *No passage twice in one prompt* over the
     rendered text. No rule on how a definition's source is written meets the statement alone: a module's own text can repeat a passage as a shared clause can, and the test
     finds either. The test follows no `@<path>` line, and fails on a rendered body that carries one.
   ```

**Doc-set search.** After the edits, run
`git grep -n -i -e 'shared clause' -e 'reached once' -e 'render suite' -e 'VALUE_CONSTANTS' -- PROJECT_DOCS`.
At this base it answers `ARCHITECTURE/rendering/structural-rules.md:10`, `:37`, `:38`, `:40`, `:42`
and `:43`, and `entry-point.md:57`. Expected after the edits: two hits in `structural-rules.md`, the
substitution-depth bullet's `VALUE_CONSTANTS` line and the new bullet's "shared clause" line, and
`entry-point.md:57`, THESIS's statement that two copies of a shared
clause cannot disagree, which is about single-sourcing and stays. Report each hit, and whether it
matches.

**Test.** None. The edits change no code, and the test the leaf names exists unchanged.

**Done.** Run `just dev-check-links` once, after the last edit.

**Commit.** `git commit -- PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md`.

### RT7 — Render-suite assertions held to what SPEC states

**Agent.** `devpro:python-coder`. **Group.** R4.

**Lifetime.** persistent. **Rating.** mechanical: every edit is given below.

**Scope.** `tests/render/test_render.py` only: the two constants' comments, `_refusal`, `REFUSALS`,
`test_render_refusals_write_nothing`, `_changes`, a new helper `_below_banner`,
`test_tuning_text_only_adds_at_anchors` and `test_a_component_only_adds`.

**Facts.**

1. The SPEC statements. `sed -n 54,56p PROJECT_DOCS/SPEC/rendering.md` → "An entry matching no
   category is refused, and a table leaving a category unnamed at its end is refused, with no
   fallback to the family." No naming is stated for either. `sed -n 71,74p` of the same file → a
   no-pin entry is refused "naming the table, the entry and what makes it no pin: for a value that is
   neither a string nor a table, its type". `sed -n 31,33p` → a definition whose anchors the family
   does not fill "is byte-identical, below its banner, to its base text".
2. What the code writes for a no-pin value. `sed -n 401p devpro/context.py` →
   `return f"this one is of type {type(value).__name__}"`, Python's spelling. TOML's own name for
   that type is `integer`.
3. The comments. `sed -n 27,30p tests/render/test_render.py` → `# SPEC.md, Rendering: the run length
   of *No passage twice in one prompt*.` above `REPEAT_RUN_WORDS = 15`, and `# SPEC.md, Generated
   files: the rendered-line cap.` above `LINE_CAP = 500`. AGENTS.md, *Coding*: a comment never cites a
   project document.
4. Every reference to a changed name.
   `git grep -n -e 'names_a_category' -e '_changes(' -e '_below_banner' -- tests` →
   `tests/render/test_render.py:82` (`_changes`), `:103`, `:106`, `:107`, `:122`, `:147`, `:152`,
   `:170`, and `_changes` calls at `:212` and `:229`. No other file names any of them.

**Edits.**

1. Lines `:27` to `:30`.

   **As it stands:**

   ```python
   # SPEC.md, Rendering: the run length of *No passage twice in one prompt*.
   REPEAT_RUN_WORDS = 15
   # SPEC.md, Generated files: the rendered-line cap.
   LINE_CAP = 500
   ```

   **Becomes:**

   ```python
   # A run of this many consecutive words found twice in one prompt is a repeated passage.
   REPEAT_RUN_WORDS = 15
   # The most lines a rendered definition, a supporting file aside, holds after its banner line.
   LINE_CAP = 500
   ```

2. `_refusal`'s keyword `names_a_category: bool = False` becomes `names_one_of: tuple[str, ...] = ()`.
   Its docstring's last clause becomes "`names_one_of` asks the record, case-folded, to name at least
   one of them as a whole word too." The parametrize names and the test's parameter follow the
   rename. The test's check at `:170` to `:171` becomes: where `names_one_of` is non-empty,
   `any(re.search(rf"\b{re.escape(name)}\b", message.casefold()) for name in names_one_of)`, with the
   message as the assertion's text.
3. `REFUSALS`:
   - `map-entry-matches-nothing` and `map-leaves-a-category`: values `()`;
   - `map-model-misshapen`: `names_one_of=CATEGORIES` in place of `names_a_category=True`;
   - `pin-of-a-type`: values `("[claude.agent-pins]", "architect")`, and
     `names_one_of=("int", "integer")`.
4. `_changes` takes two line lists, `before: list[str], after: list[str]`, and drops its own
   `splitlines()` calls. Its docstring becomes "The `difflib` opcodes that turn the lines `before`
   into the lines `after`, `equal` ones left out." In
   `test_a_component_only_adds`, its call passes `base[path].splitlines()` and `lines`.
5. Add `_below_banner(text: str, where: object) -> list[str]` beside `_mark_line`, docstring: "The
   lines of `text` after the one holding the generated banner." It asserts such a line exists, with
   `where` as the assertion's text.
6. `test_tuning_text_only_adds_at_anchors` builds `base` and `tuned` as maps from each path to
   `_below_banner(text, path)`, so `differing` and the opcodes read below the banner only. The rest of
   the test stays as it is.

**Test.** The changes, in the form a test entry takes:

- `test_render_refusals_write_nothing` — changes; integration, through `dev-render` with `run_verb`,
  as now. Shows: SPEC.md, Rendering's refusals (Fact 1), each record naming what SPEC says it names
  and nothing SPEC does not. Oracle: the SPEC text. Setup unchanged. Fails on: an input accepted, an
  exit other than 2, a file written, a record count other than one; for `pin-of-a-type`, a record
  naming no type. It no longer fails on a map refusal that does not name the settings path, or on a
  type spelled `integer` or `Integer`.
- `test_tuning_text_only_adds_at_anchors` — changes; integration over the shared renders, as now.
  Shows: *Additive-only tuning text*, byte-identical "below its banner". Oracle: the claude render
  of the same set. Fails on: a family's render changing or removing any line below the banner. It no
  longer fails on a banner line that differs between families.
- `test_a_component_only_adds` — its assertions do not change; only its `_changes` call does.

**Done.** Run the checkpoint gate once, after the last edit: `just test`, then `just lint`, then
`just sweep-python`. pytest reports 249 passed: RT7 adds and removes no test. Read the sweep's
list. For each pair that names a file this item changed, give a verdict: one idea, or not.

**Commit.** `git commit -- tests/render/test_render.py`.

### RT8 — Render-suite tests read their oracle, not restated facts

**Agent.** `devpro:python-coder`. **Group.** R5.

**Lifetime.** persistent. **Rating.** expert: the fixture's shape for a slot's harness and
components is the executor's, within Edit 6.

**Base.** RT7 landed. RT7's `_below_banner` and line-list `_changes` are this item's to use.

**Scope.**

- `tests/render/test_render.py`: the helper `rendered_definitions(root)` renamed, `_agents`
  replaced, `_mark_line`, `test_tuning_text_only_adds_at_anchors`,
  `test_dispatch_fields_sit_in_frontmatter_or_registry`, `test_no_prompt_repeats_a_passage`,
  `test_every_banner_names_its_source`, `test_no_rendered_definition_passes_the_line_cap`, and its
  imports.
- `tests/render/conftest.py`: `_slot_argvs`, `AGENTS_FILE_HARNESSES`, `SharedRenders`' docstring
  and `shared_renders`.
- Nothing under `devpro/`. A test that fails against definition text is a Blocker, under the
  Kickoff rule on a new test and a landed package's code.

**Facts.**

1. The overlays. `sed -n 17,27p devpro/families/gemma_4.py` → one overlay,
   `Anchor.ASK_VS_STIPULATE`, family-wide `text` and no `members`. An `Overlay`'s texts are its
   `text` and its `members` values (`devpro/family.py:69` to `:74`). A definition carries an anchor
   as `vocabulary.hole(anchor)` in its body (`devpro/vocabulary.py:140` to `:153`).
   `git grep -n 'ask-vs-stipulate' -- devpro/definitions` →
   `devpro/definitions/agents/applied_mathematician.py:108:@!fam-ask-vs-stipulate!@`.
2. The shipped set. `sed -n 251,254p devpro/render.py` → `rendered_definitions(ctx)`, the
   definitions a render ships. Each has `output_path`, and a skill's files `file_output_path(file)`
   (`devpro/definition.py:126` to `:138`). `build_render(harness=..., components=..., family=...)`
   (`devpro/context.py:429`) builds a `Render`. `DEFAULT_FAMILY` is `devpro/context.py:23`.
   `build_render(harness="claude", components="kbase", family="gemma-4")` is refused: with no
   settings supply, the claude harness takes the gemma-4 family's models, which fail the claude
   model shape. So every `Render` this item builds uses `family=DEFAULT_FAMILY`. The shipped set
   does not depend on the family.
3. The inherit text. `harness_named(name).inherit_text`: claude and mage `"inherit"`
   (`devpro/harnesses/claude.py:206`, `devpro/harnesses/mage.py:73`), opencode `""`
   (`devpro/harnesses/opencode.py:145`). opencode's `default_category_spec` is `"inherit"`
   (`:105`), and the suite's settings name no opencode table (`tests/render/conftest.py:14` to
   `:25`). So every opencode agent renders the inherit text. SPEC.md, Rendering, `:93` to `:94`: "an
   empty rendering leaves the definition without a model line".
4. The helper sharing a package function's name. `git grep -n 'rendered_definitions' -- tests` →
   `tests/render/test_render.py:40`, `:71` and `:400`.
5. `discover` and `_agents`. `git grep -n -e 'discover' -e '_agents()' -- tests/render` →
   `tests/render/test_render.py:17` (import), `:74`, `:75` and `:327`.
6. The bare `next()` calls. `sed -n 78,79p tests/render/test_render.py` → `_mark_line`'s
   `next(line for ...)`, and `sed -n 404p` → the line-cap test's
   `mark = next(index for index, line in enumerate(lines) if GENERATED_MARK in line)`.
7. The slots and agents files. `sed -n 37,46p tests/render/conftest.py` → `opencode` and `mage`
   extend the `claude` tail, which already holds `--harness=claude`, so their argvs pass `--harness`
   twice. `:27` and `:62` to `:67` render one agents file per harness, always with
   `--components=kbase`. `git grep -n -e 'agents_files' -e 'harness_of' -- tests` →
   `tests/render/conftest.py:34`, `:62`, `:66`, `:67`, `:81`, and `tests/render/test_render.py:366`,
   `:368` and `:369`. The `claude-no-kbase` slot is in no test's repeat loop.

**Edits.**

1. N2. Rename the helper `rendered_definitions(root)` to `rendered_files(root)`, at its three
   references (Fact 4). Do this first, so `render.rendered_definitions` reads unambiguously after it.
2. N3. Replace `_agents()` with a helper returning the agents a slot ships:
   `render.rendered_definitions(build_render(harness=<the slot's harness>, components="kbase",
   family=DEFAULT_FAMILY))`, agents only. The dispatch-field test reads it per slot, and reads each
   agent's rendered file at the slot root joined with its `output_path` (`devpro/definition.py:126`
   to `:133`), never at a path built as `agents/<name>.md`. Drop the `discover` import.
3. N4. In `test_dispatch_fields_sit_in_frontmatter_or_registry`, the model each agent renders is
   computed per slot as now, and for opencode it is `harness_named("opencode").inherit_text` (Fact 3).
   The field set required becomes `{"name", "description"}`. For every slot, the `model` field, or for
   opencode the registry record's `model` key, is present exactly where that model is non-empty, and
   where present under claude and mage equals it. Under claude and mage, each agent's fields are read
   from its file at its `output_path`, as Edit 2 gives it.
4. N5 (python). `_mark_line` takes `where: object`, uses `next(..., None)`, and asserts a line was
   found with `where` as the assertion's text. The line-cap test counts
   `len(_below_banner(text, (slot, entry.path)))`, in place of its own `next()`.
5. W3. `test_tuning_text_only_adds_at_anchors` keeps its insert-only check and adds two, read from
   `families()["gemma-4"].overlays` and the shipped set (Fact 2), never from copied text:
   - each inserted block, its leading and trailing blank lines dropped and its lines joined with
     `"\n"`, equals one text of one of the family's overlays;
   - the files that differ are exactly the rendered paths whose source body carries `hole(anchor)`
     for an anchor the family's overlays hold, and each such file holds one insert per occurrence. A
     source body is a definition's `body` at its `output_path`, and each skill file's `body` at
     `file_output_path(file)`.
6. N7 and N5 (architect). Each slot's harness and components are stated once in `conftest.py`, and
   both its `dev-render` argv and its agents-file argv are built from that statement. Every argv
   passes `--harness` once. `shared_renders.agents_files` is keyed by slot: each slot's agents file is
   rendered for its harness and with its components, `--components=kbase` only where the slot's own
   argv passes it. `SharedRenders`' docstring says so. `test_no_prompt_repeats_a_passage` loops over
   every slot in `shared_renders.slots`, pairing each with `shared_renders.agents_files[slot]`. The
   `harness_of` map and its comment go, and `AGENTS_FILE_HARNESSES` goes.

**Test.** The changes, in the form a test entry takes:

- `test_tuning_text_only_adds_at_anchors` — changes; integration over the shared renders. Shows:
  *Additive-only tuning text* — tuning text extends the base text at anchors, and nothing else.
  Oracle: `families()["gemma-4"].overlays`, and the anchor placeholders in the source bodies of the
  shipped set. Setup: unchanged. Fails on: a render inserting text that is not an overlay's; a
  render inserting overlay text in a file whose source carries no anchor; a render inserting it
  twice, or not at all, where the source carries it once. It does not pin which line of the file the
  anchor's text lands on: an empty anchor leaves no trace in the base render to compare against.
- `test_dispatch_fields_sit_in_frontmatter_or_registry` — changes; integration over the shared
  renders. Shows: SPEC.md, Rendering, an empty model rendering leaves no model line, and every agent
  a render ships carries its dispatch fields. Oracle: the shipped set from
  `render.rendered_definitions`, and each harness's `inherit_text`. Fails on: a shipped agent with no
  rendered file, or no registry record; a non-empty model rendered with no model field; an empty
  one rendered as a field.
- `test_no_prompt_repeats_a_passage` — changes; integration over the shared renders. Shows: SPEC.md,
  Rendering, *No passage twice in one prompt*, now under the `claude-no-kbase` slot too, each slot
  with the agents file its own install would write. Oracle: SPEC's 15-word rule. Setup: two more
  agents-file renders in the shared fixture, one per slot where there was one per harness. Fails on:
  a passage repeated only where an optional component is off.
- `test_every_banner_names_its_source` and `test_no_rendered_definition_passes_the_line_cap` — their
  assertions do not change. A file with no banner line now fails naming the file, where it raised a
  bare `StopIteration`.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest reports 249
   passed: RT8 adds and removes no test. Read the sweep's list. For each pair that names a file this
   item changed, give a verdict: one idea, or not.
2. `just test-durations`, once. Report from that run the shared fixture's first-test setup time,
   the render suite's total and the times of the five tests named under **Test**. RT2's run measured
   the shared fixture's first-test setup at about 0.15 s and the render suite at 0.58 s; those are
   the baseline.

**Commit.** `git commit -- tests/render/test_render.py tests/render/conftest.py`.
