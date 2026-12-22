# Active plan — The agents file is the file the install names

Release: 0.20.3

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted at `5dc9125a`. Each package cites the
entries it implements by their heading's anchor; the plan does not restate them. A package that
implements a SPEC or ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**`
part is its package's code scope. The package writes the tests its `**TEST:**` part designs, as
that part designs them, and no others.

The design repeats three headings across its sections, so those anchors carry a suffix:

- `#agents-file` is the SPEC delta's, `#agents-file-1` the ARCHITECTURE delta's, and
  `#agents-file-2` the Code delta's;
- `#uninstall` is the SPEC delta's, and `#uninstall-1` the Code delta's;
- `#the-operational-context-stamp` is the ARCHITECTURE delta's, and
  `#the-operational-context-stamp-1` the Code delta's.

## Kickoff

**Base.** The commit that adds this plan and `ACTIVE_PLAN_STATUS.md`, whose parent is `5dc9125a`;
at drafting, `git status --porcelain` → nothing beyond the untracked `ACTIVE_PLAN.md` and
`ACTIVE_PLAN_STATUS.md`, which the session commits before P1 is dispatched. That commit touches no
cited file, so every `file:line` below is `5dc9125a`'s and the base's alike. P2 runs after P1 and may find lines moved; the quoted text and
the named symbol are the locators. B2 to B4 cite `f344ff0d`'s lines; an item that runs after
another that moved them locates by the quoted text and the named symbol.

**The design.** At drafting, `just dev-check-design` read `entries: 7, problems: 0`.
`just dev-check-design-deltas-applied` read
`pairs: 8, landed: 0, pending: 7, drifted: 0, conflicting: 1, problems: 1` and exited 1. The
conflicting pair is the first at `ACTIVE_DESIGN.md:14`: its Becomes is the opening of its As, so
before application both are found in `PROJECT_DOCS/SPEC/agents-file.md`; once the As's last
sentence is gone, the pair reads `landed`. P1 applies the six pairs at `ACTIVE_DESIGN.md:14`, `:29`,
`:43`, `:58`, `:72` and `:90`; P2 applies the two at `:108` and `:123`. No other package applies a
pair. Each package applies the pairs its code change makes true, so no leaf states the removed
mechanism past the commit that removes it.

**A removal stays a removal.** The design removes the follow of a one-line `@<path>` agents file,
and the directives digest's exclusion of an `AGENTS.md` that is one. A site that handles either
is code, a docstring, a comment, log text, a refusal, guide text or a project-document sentence.
Delete every such site in the package's **Scope**. Report a site outside it, including a
project-document sentence no pair covers, with its `file:line`. A site survives only where you show it is about the `CLAUDE.md` redirect file `@AGENTS.md`
that the install writes, or about `@<path>` lines in rendered definitions (SPEC Rendering). A
removed mechanism leaves no statement that it is absent: each sentence about it is deleted, or
rewritten to what the system does, and no replacement says a redirect is not followed. No test is
written to pin the absence.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte. None of the eight blocks holds a link: `sed -n 10,137p ACTIVE_DESIGN.md | grep -n ']('`
lists the four entry headings alone (lines 3, 32, 79 and 97 of that range), so no block needs rebasing
([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
Then run the package's doc-set search
([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)).
A hit the search leaves that still states a removed mechanism is reported, with its `file:line`,
not rewritten.

**Reference retakes.** P1, P2 and B2 each edit `devpro/`, so each changes rendered output. After the
session accepts each of them, and before the next package is dispatched, the session:

1. from the project root, runs `just render`, then
   `just render latest-gemma --family=gemma-4 --config-file="$PWD/devtools/reference-maps/claude.toml"`;
2. runs `just render-diff` and `just render-diff reference-gemma latest-gemma`, and reads both
   against the package's **Expected render-diff** list. Each listed path is below the slot's
   `devpro/skills/devpro/`, as `render-diff` prints it. A file outside the list differing is a
   finding, which the session raises before the retake;
3. runs `just retake-reference`
   ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).

`rendered/` is untracked (`git check-ignore -v rendered/latest` → `.gitignore:15:rendered/`), so a
retake commits nothing.

**Battery cost.** `just test` runs pytest, then bun, `check-links` and `check-wheel`; the 0.20.2
landing gate's pytest read `277 passed in 9.94s`. `just lint` takes about 2 s, `just sweep-python`
under 1 s, and each document check about 0.2 s. Each executor reports the measured time beside
each run and pytest's own `N passed in X.XXs` line; the count is reported, not held to a figure.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. The done-line
  runs once, at the package's end, apart from the runs the package's **Check** requires.
- **A failing test this package does not state it changes is a Blocker.** Report the test, the
  assertion or record it failed on, and what the code did. Do not edit code or the test to make it
  pass.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **P1, P2 and B2 to B4 leave the real `ACTIVE_*` documents untouched.** Record `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md ACTIVE_PLAN_REVIEW.md`
  at the package's start, before any recipe run, and again after the done-line run. The two outputs
  match. Report both.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No agent edits or stages `ACTIVE_PLAN_STATUS.md`. The
  session alone writes the status table. Scratch goes under `.devpro-temp/` only.
- **Commits.** No executor commits or stages anything. The executor leaves its edits in the
  working tree and reports. The session audits the package's diff, then commits the package's work
  in one commit, together with the package's status row: the paths the package's **Commit** line
  names and `ACTIVE_PLAN_STATUS.md`. A package that reports a Blocker is not committed, and its
  edits stay in place.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.

**Landing.** The plan lands once the last burndown item's row is `landed`. The landing commit is
the session's. It runs `just bump-version p`, so `devpro/__init__.py`'s `__version__` moves from
`0.20.2` to `0.20.3` (`grep -n __version__ devpro/__init__.py` → `76:__version__ = "0.20.2"`), and
carries that one edit
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).
It deletes `ACTIVE_DESIGN.md`, `ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md` and
`ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs over that landing commit: `just test`, then
`just lint`, then `just sweep-python`
([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)). The user cuts the
release tag; no package runs `just tag`.

## Order

All packages share one build: `just test` runs pytest over all of `tests/` and `check-links` over
`PROJECT_DOCS/` and the top-level `*.md`, and `just lint` covers `tests/`, `devpro/` and
`devtools/`. They run serially, in the order below, each after the one before it lands and, where
it edits `devpro/`, its reference is retaken. No two packages run at once; P3's four reviewers
run at once, at the cap of 4. B2, B3 and B4 depend on no earlier item. They run in this order
only because no two packages run at once.

The removals have no replacement to show first: the follow's job goes away, and the agents file
the install names is written by the code that stays.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| P1 | The install and the uninstall act on the agents file the install names | shipped | expert | first |
| P2 | The directives digest covers the project's `AGENTS.md` whenever it stands | shipped | mechanical | after P1 lands and its reference is retaken |
| P3 | Post-plan review of P1 and P2 | persistent | expert | after P2 lands and its reference is retaken |
| P4 | Post-plan burndown: draft P3's items | persistent | expert | after P3 lands |
| B2 | The `@AGENTS.md` line is one constant, and the removed form's residue goes | shipped | mechanical | after P4 lands |
| B3 | SPEC Agents File drops the sentence that forbids an unproposed write | persistent | mechanical | after B2 lands and its reference is retaken |
| B4 | A test holds that the directives digest covers an ordinary `AGENTS.md` | persistent | mechanical | after B3 lands |

## P1 — The install and the uninstall act on the agents file the install names

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** expert: the predicate's name and shape, and the restructured
`checked_block_removal`, are the executor's to fit, and a dropped native-file check or a wrong keep
set passes lint.

**Implements**

- [Agents File](ACTIVE_DESIGN.md#agents-file-2), the Code delta entry: its `**CODE:**` part, and
  the one new refusal case its `**TEST:**` part designs.
- [Uninstall](ACTIVE_DESIGN.md#uninstall-1), the Code delta entry: its `**CODE:**` part, and the
  two test deletions its `**TEST:**` part designs.
- The SPEC delta entries [Agents File](ACTIVE_DESIGN.md#agents-file) and
  [Uninstall](ACTIVE_DESIGN.md#uninstall), and the ARCHITECTURE delta entry
  [Agents File](ACTIVE_DESIGN.md#agents-file-1): their six pairs, applied as *Applying a delta*
  directs.

**Scope.**

- `devpro/install/agents_file.py`: the module docstring's sentence at `:9` to `:10`, "A destination whose
  only content is `@<path>` is followed one hop, within the directory that holds it.", deleted; `import os`
  (`:26`); `_redirect` (`:114`), replaced by the predicate the entry states; `_redirect_target`
  (`:122`), `_refuse_second_hop` (`:133`), `_followed` (`:141`) and `_followed_leniently` (`:270`),
  deleted; `AgentsFileWrite` (`:155`), its `destination` field, the docstring's clause naming it,
  and `paths`; `agents_file_destination`'s docstring (`:177` to `:178`); `checked_agents_file`
  (`:186`), its native-file check (`:200`), its `_followed` call (`:206`) and the refusal at `:207`
  to `:208`; `write_agents_file`'s `via` (`:246`, used at `:250` and `:258`); `BlockRemoval`
  (`:283`) and `checked_block_removal` (`:301`).
- `devpro/install/uninstall.py`: `_agents_file`'s docstring (`:47` to `:48`), and the two
  `checked_block_removal` calls (`:119`, `:154` to `:156`).
- `devpro/__init__.py`: the `agents_file.py` layout line (`:29` to `:30`).
- `devpro/definitions/skills/guide.py`: *Uninstalling* (`:131` to `:132`) and *Install refusals*
  (the bullet at `:220` to `:221`).
- `tests/install/test_install.py`: a case function beside `_linked_install_directory` (`:180`) and
  its `REFUSAL_CASES` entry (`:191` to `:199`); `test_uninstall_refuses_an_agents_file_redirect_outside_the_project`
  with its parametrize decorator (`:738` to `:775`) and `test_uninstall_removes_the_block_through_a_redirect`
  (`:777` to `:795`), deleted.
- `PROJECT_DOCS/SPEC/agents-file.md`, `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md` and
  `PROJECT_DOCS/ARCHITECTURE/agents-file.md`: the six pairs.
- `devpro/install/install.py` changes nowhere: its uses are `AgentsFileWrite`,
  `checked_agents_file`, `write_agents_file` and `.paths` (fact 3).

**Facts.** Run each search at the package's start and report its answer against the one below.

1. The follow's sites. `git grep -n -w -e _followed -e _followed_leniently -e _redirect_target -e _refuse_second_hop -- devpro tests`
   → `devpro/install/agents_file.py:122`, `:133`, `:141`, `:149`, `:151`, `:206`, `:270`, `:271`,
   `:277`, `:279`, `:305`, `:309`. After: nothing.
2. The removed messages, and their pins. `git grep -n -e 'redirects to' -e 'followed)' -- devpro tests`
   → `devpro/install/agents_file.py:127`, `:129`, `:137`, `:208`, `:246`. No test pins any of them.
   After: nothing.
3. The changed types and signature, and every referencing file.
   `git grep -n -w -e AgentsFileWrite -e BlockRemoval -e checked_block_removal -- devpro tests`
   → `devpro/install/agents_file.py`, `devpro/install/install.py:66`, `:591`,
   `devpro/install/uninstall.py:17`, `:119`, `:154`. The removed field's readers:
   `git grep -n '\.destination\b' -- devpro/install/agents_file.py` → `:173`, `:246`, `:298`. The
   `paths` readers: `git grep -n -e 'agents_file.paths' -e 'write.paths' -e 'removal.paths' -- devpro`
   → `devpro/install/install.py:605`, `:699`, `devpro/install/uninstall.py:120`, `:160`, each
   reading `paths` alone, so none changes. No test constructs either type or calls
   `checked_block_removal`.
4. `os` has one use. `git grep -n -w os -- devpro/install/agents_file.py` → `:26` (the import) and
   `:126` (`_redirect_target`).
5. No other test writes an `@<path>` agents file. `git grep -n -E "[\"']@[A-Za-z./]" -- tests`
   → `tests/install/test_install.py:423` (the `@AGENTS.md` assertion), `:742` and `:787`, `:795`
   (the two deleted tests). After: `:423`'s line alone, wherever it then sits.
6. The tests that keep the redirect file's rules, and pass unchanged:
   `test_project_agents_file_holds_one_block_read_through_a_redirect` (`:420`),
   `test_rerun_is_up_to_date_and_touches_nothing` (`:64`),
   `test_mage_uninstall_keeps_the_agents_file_inside_the_plugin` (`:539`),
   `test_project_uninstall_removes_the_plugin_and_the_block` (`:465`) and
   `test_uninstall_refuses_a_malformed_agents_file_and_removes_nothing` (`:560`).
7. The refusal test the case joins. `test_install_and_uninstall_refusals_write_nothing` (`:229`)
   runs each `REFUSAL_CASES` entry under `install` and asserts exit 2, one `error` record naming
   each of the case's named strings (`expect_one`), and `snapshot(tmp_path)` and
   `snapshot(scratch_home)` unchanged. `UNINSTALL_REFUSAL_CASES` (`:202`) is not changed.
8. The guide sentences this package edits. `git grep -n -e 'the file a redirect there names' -e 'redirect to another redirect' -- devpro/definitions`
   → `devpro/definitions/skills/guide.py:132`, `:220`. After: nothing.

**Check.**

1. Write the new case first and run `just test -k hand-written-claude-md` before any edit under
   `devpro/`. It passes: today's native-file check refuses that `CLAUDE.md`, and the case holds the
   refusal the change keeps. The refusal is raised before the preflight's scratch copy exists:
   `preflighted_install` computes `_install_managed_paths` (`devpro/install/install.py:744`), whose
   `checked_agents_file` call (`:697`) runs on the real project directory, so the error names
   `<project>/CLAUDE.md` as the case builds it, with no scratch path for `_in_real_terms`
   (`devpro/preflight.py:142`) to map. A failure on collection or setup is the case's to fix; a failure on
   exit status or the error record is a Blocker. Report the output.
2. Run `just dev-check-design-deltas-applied` before the first pair is applied. It reads
   `pairs: 8, landed: 0, pending: 7, drifted: 0, conflicting: 1` and exits 1. Report the line.

**Doc-set search.** After the pairs are applied:
`git grep -n -e 'one hop' -e 'redirect there' -e '_followed' -e 'redirect target' -e '@<path>' -- PROJECT_DOCS`
→ at drafting, `PROJECT_DOCS/ARCHITECTURE/agents-file.md:41`,
`PROJECT_DOCS/SPEC/agents-file.md:51`, `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md:19`, `:23`,
and `PROJECT_DOCS/SPEC/rendering.md:25`, `:27` and
`PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md:43`. After: the three rendering hits
alone, which are about `@<path>` lines in rendered definitions. Then
`git grep -n -i redirect -- PROJECT_DOCS/SPEC/agents-file.md PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md PROJECT_DOCS/ARCHITECTURE/agents-file.md`,
and read each hit: every one is about the redirect file SPEC Agents File defines,
`PROJECT_DOCS/SPEC/agents-file.md:33`'s user-level "no redirect file is written" included.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest passes;
   report its count. Read the sweep's list. For each sweep candidate that names a file this package
   changed, give a verdict: one idea, or not.
2. `just dev-check-design-deltas-applied` reads
   `pairs: 8, landed: 6, pending: 2, drifted: 0, conflicting: 0` and exits 1: the two pending pairs
   are `ACTIVE_DESIGN.md:108` and `:123`, which P2 applies. Any other reading is a Blocker.
3. `just dev-check-design` reads `problems: 0`.
4. `just dev-check-links` passes.
5. The searches in facts 1, 2, 5 and 8 and the doc-set search return their after answers.

**Expected render-diff.** In both `render-diff` comparisons: `tools/devpro/install/agents_file.py`,
`tools/devpro/install/uninstall.py`, `tools/devpro/__init__.py`,
`tools/devpro/definitions/skills/guide.py` and `skills/guide/references/installing.md`.

**Commit.** The session commits `devpro/install/agents_file.py`, `devpro/install/uninstall.py`,
`devpro/__init__.py`, `devpro/definitions/skills/guide.py`, `tests/install/test_install.py`,
`PROJECT_DOCS/SPEC/agents-file.md`, `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md` and
`PROJECT_DOCS/ARCHITECTURE/agents-file.md`.

## P2 — The directives digest covers the project's `AGENTS.md` whenever it stands

**Agent.** `devpro:python-coder`.

**Lifetime.** shipped. **Rating.** mechanical: every edit is a deletion or a wording change the
entry names — in the TypeScript, the `isRedirect` test goes; the file guard stays — and the two
pairs are given.

**Implements**

- [The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp-1), the Code
  delta entry: its `**CODE:**` part. Its `**TEST:**` part is none.
- [The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp), the
  ARCHITECTURE delta entry: its two pairs, applied as *Applying a delta* directs.

**Scope.**

- `devpro/profiler/directives.py`: the comment above `AGENTS_FILE` (`:25` to `:27`) and
  `directive_files`' docstring's last sentence (`:46` to `:47`), edited as the entry states; the
  `and not is_redirect(read_text(agents_file))` clause at `:56`, the `REDIRECT_PREFIX` import
  (`:15`) and `is_redirect` (`:61` to `:65`), deleted. The `agents_file.is_file()` guard stays.
- `devpro/harnesses/resources/opencode/profiler.ts`: `REDIRECT_PREFIX` and its comment (`:478` to
  `:480`), `isRedirect` and its comment (`:539` to `:544`), deleted; in `readStamp` (`:578` to
  `:583`), the `isRedirect` test goes and the `existsSync(agentsFile) && statSync(agentsFile).isFile()`
  guard at `:578` stays, so the pair is pushed wherever the file stands.
- `devpro/identity.py`: the comment above `REDIRECT_PREFIX` (`:40` to `:42`).
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md`: the two pairs.

**Facts.** Run each search at the package's start and report its answer against the one below.

1. The exclusion's sites. `git grep -n -w -e is_redirect -e isRedirect -e REDIRECT_PREFIX -- devpro tests`
   → `devpro/harnesses/resources/opencode/profiler.ts:479`, `:480`, `:539`, `:541`, `:543`, `:580`;
   `devpro/identity.py:43`; `devpro/install/agents_file.py` (P1's sites); `devpro/profiler/directives.py:15`,
   `:56`, `:61`, `:65`. After: `devpro/identity.py:43` and `devpro/install/agents_file.py` alone.
2. No test reads the digest's file set. `git grep -n -i -E "agents|directive|stamp" -- tests/profiler`
   → nothing. No bun test reads `profiler.ts` (`git grep -n -e isRedirect -e readStamp -- tests` →
   nothing).
3. The two symbols the applied ARCHITECTURE text names exist.
   `grep -n 'def write_manifest' devpro/profiler/directives.py` → `122:def write_manifest(root: Path, digested: Json) -> None:`;
   `grep -n 'function writeManifest' devpro/harnesses/resources/opencode/profiler.ts` →
   `713:function writeManifest(root: string, stamp: Stamp, pairs: [string, string][]): void {`.

**Check.** Run `just dev-check-design-deltas-applied` before the first pair is applied. It reads
`pairs: 8, landed: 6, pending: 2` and exits 1. Report the line. The code edits have no check of
their own: no test reads the digest's file set (fact 2). `just lint` depends on `_lint-typescript`
(`justfile:229`), whose `bunx tsc --noEmit` reads the root `tsconfig.json`, which includes
`devpro/harnesses/resources/opencode/*.ts`; so the type check holds that the edited `profiler.ts`
compiles. That `tsconfig.json` sets `strict` and no `noUnusedLocals`, so a leftover unused
`REDIRECT_PREFIX` passes it; fact 1's after answer is what shows the deletion complete.

**Doc-set search.** After the pairs are applied:
`git grep -n -i -e 'is a redirect' -e 'no redirect' -e 'the digest omits' -- PROJECT_DOCS` → at
drafting, `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md:12`,
`PROJECT_DOCS/SPEC/agents-file.md:33` and `:51` (P1 removes `:51`). After:
`PROJECT_DOCS/SPEC/agents-file.md`'s "no redirect file is written" alone, about a user-level
install.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest passes;
   report its count. `just lint`'s type check passes over `profiler.ts`. Read the sweep's list. For
   each sweep candidate that names a file this package changed, give a verdict: one idea, or not.
2. `just dev-check-design-deltas-applied` reads `pairs: 8, landed: 8` and exits 0.
3. `just dev-check-design` reads `problems: 0`.
4. `just dev-check-links` passes.
5. The search in fact 1 and the doc-set search return their after answers.

**Expected render-diff.** In both `render-diff` comparisons: `tools/devpro/profiler/directives.py`,
`tools/devpro/harnesses/resources/opencode/profiler.ts` and `tools/devpro/identity.py`.

**Commit.** The session commits `devpro/profiler/directives.py`,
`devpro/harnesses/resources/opencode/profiler.ts`, `devpro/identity.py` and
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md`.

## P3 — Post-plan review of P1 and P2

**Lifetime.** persistent. **Rating.** expert.

- **Reviewers.** The post-plan reviewers for what P1 and P2 changed substantively, four at once, at
  the cap:
  - `devpro:python-coder`: P1's and P2's changes under `devpro/` and `tests/`;
  - `devpro:typescript-coder`: P2's change to `devpro/harnesses/resources/opencode/profiler.ts`,
    where the `isRedirect` test goes and the file guard stays;
  - `devpro:architect`: the install and uninstall structure after P1, and the applied SPEC and
    ARCHITECTURE passages as claims about the code;
  - `devpro:prompt-engineer`: P1's guide text, read as rendered in `rendered/reference-claude` and
    `rendered/reference-gemma` after P1's retake, and the applied project-document passages.

  Each reviewer gets the project documents and the design, not this plan, and writes their own
  review under `.devpro-temp/`. Each reviewer's brief carries the Kickoff's *A removal stays a
  removal* as a criterion. The session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes P1 and P2 landed, judged against the project documents and fitness for
  purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp' ':!ACTIVE_PLAN_STATUS.md'` is taken before the
    reviewers are dispatched and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with P3's status row, which the session writes.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, one per root-cause group: B2 from R3,
B3 from R2 and B4 from R4. R1 gets no item: the preflight's `checked_agents_file` and
`checked_block_removal` runs against the real tree are what give the operator the first refusal,
and they keep `--dry-run` refusing what the real run refuses. P4 is done when each item stands as a
package and, once the session has added each item's status row, `just dev-check-plan` reads
`problems: 0`, the prompt-engineer review has returned, and `devpro:architect`'s revision has
answered each of its findings, applied or declined.

Every item holds to the Kickoff's *A removal stays a removal*. No item writes a test of the
removed follow or of the removed exclusion.

### P4 — Post-plan burndown: draft P3's items

One `devpro:architect` dispatch drafted B2 to B4 below. One `devpro:prompt-engineer` usability
review over them follows, then the revision.

### B2 — The `@AGENTS.md` line is one constant, and the removed form's residue goes

**Agent.** `devpro:python-coder`. The one TypeScript edit is a deletion, and `just lint`'s
`tsc` reads it.

**Lifetime.** shipped. **Rating.** mechanical: each edit is named below.

**Review finding.** `ACTIVE_PLAN_REVIEW.md`, R3.

**The change.** Behavior is kept.

- `devpro/install/agents_file.py`: a module constant `REDIRECT_LINE = f"@{STANDARD_AGENTS_FILE}"`
  beside `STANDARD_AGENTS_FILE`. It replaces `REDIRECT_PREFIX + STANDARD_AGENTS_FILE` in
  `_is_agents_file_redirect` and the two f-string uses: `'{REDIRECT_PREFIX}{STANDARD_AGENTS_FILE}'`
  in `checked_agents_file`'s refusal and `f"{REDIRECT_PREFIX}{STANDARD_AGENTS_FILE}\n"` in
  `write_agents_file`. `REDIRECT_PREFIX` leaves the `devpro.identity` import.
- `devpro/identity.py`: `REDIRECT_PREFIX` and the two-line comment above it, deleted.
- `devpro/install/agents_file.py`: `path = destination` in `checked_agents_file` (`:165`) gives one
  object two names. The alias goes, and the function uses one name throughout.
- `devpro/install/agents_file.py`: `existing = _read(path) or ""` in `checked_block_removal`. The
  absent file has returned before it, so the fallback is unreachable. It is there only to give
  mypy a `str`. `_read` splits in two. `_text(path) -> str` holds the decode and its
  `not UTF-8 text` refusal. `_read` returns None for an absent file, and otherwise `_text(path)`.
  `checked_block_removal` calls `_text`.
- `devpro/harnesses/resources/opencode/profiler.ts`: in `readStamp`,
  `AGENTS_FILE.split("\\").join("/")` becomes `AGENTS_FILE`. The constant is the literal
  `"AGENTS.md"` (`:462`).

**TEST:** none. No existing test is expected to break. The done-line run confirms it.

**Scope.** `devpro/install/agents_file.py` (`REDIRECT_LINE`, the import, `_read`, `_text`,
`_is_agents_file_redirect`, `checked_agents_file`'s refusal message and alias, `write_agents_file`,
`checked_block_removal`), `devpro/identity.py` (`REDIRECT_PREFIX`) and
`devpro/harnesses/resources/opencode/profiler.ts` (`readStamp`).

**Facts.** Run each search at the item's start and report its answer against the one below.

1. `git grep -n -w REDIRECT_PREFIX -- devpro tests devtools PROJECT_DOCS` →
   `devpro/identity.py:42`, and in `devpro/install/agents_file.py` the import and the three uses.
   No project document names it. After: nothing.
2. `grep -n -B2 '^REDIRECT_PREFIX' devpro/identity.py` → the comment
   `# The prefix of a redirect file's only line, `@AGENTS.md`: ...` on the two lines above it.
3. `git grep -n -F '_read(path) or ""' -- devpro` → one line, in `checked_block_removal`. After:
   nothing. `git grep -n -w _read -- devpro/install/agents_file.py` lists every `_read` caller;
   each but `checked_block_removal` keeps `_read`.
4. `git grep -n -F 'split("\\")' -- devpro/harnesses/resources/opencode/profiler.ts` → `:487`
   (`relative`'s, which stays) and `:569`. After: `:487` alone.
5. `git grep -n -F 'path = destination' -- devpro` → `devpro/install/agents_file.py:165`. After:
   nothing.

**Done.** Run these once, after the last edit, in this order:

1. The checkpoint gate: `just test`, then `just lint`, then `just sweep-python`. pytest passes;
   report its count. `just lint`'s mypy passes over `agents_file.py`, and its type check passes
   over `profiler.ts`. For each sweep candidate that names a file this item changed, give a
   verdict: one idea, or not.
2. The searches in facts 1, 3, 4 and 5 return their after answers.

**Expected render-diff.** In both `render-diff` comparisons: `tools/devpro/install/agents_file.py`,
`tools/devpro/identity.py` and `tools/devpro/harnesses/resources/opencode/profiler.ts`.

**Commit.** The session commits `devpro/install/agents_file.py`, `devpro/identity.py` and
`devpro/harnesses/resources/opencode/profiler.ts`.

### B3 — SPEC Agents File drops the sentence that forbids an unproposed write

**Agent.** `devpro:prompt-engineer`.

**Lifetime.** persistent. **Rating.** mechanical: one sentence and the blank line before it are
deleted.

**Review finding.** `ACTIVE_PLAN_REVIEW.md`, R2.

**Scope.** `PROJECT_DOCS/SPEC/agents-file.md`: line `:24`,
`  The block never goes into the redirect file an install writes.`, and the blank line `:23` before
it, deleted. Nothing replaces them. The bullets above already name every file the block goes into.

**Facts.** Run each search at the item's start and report its answer against the one below.

1. `git grep -n -F 'The block never goes into the redirect file' -- PROJECT_DOCS` →
   `PROJECT_DOCS/SPEC/agents-file.md:24`. After: nothing.
2. `sed -n 21,26p PROJECT_DOCS/SPEC/agents-file.md` → the last bullet's two lines
   (`- on every claude or opencode project install, …` and `  absent.`), a blank line, `:24`, a
   blank line, and `For any other install it never writes the agents file. …`. After the
   deletion, `  absent.` is followed by one blank line and then that sentence.
3. The sentence is the Becomes of a landed design pair (`ACTIVE_DESIGN.md`, *SPEC delta*,
   *Agents File*, its second pair). Once it is deleted, `just dev-check-design-deltas-applied`
   reads that pair `drifted` and exits 1. This item does not run it. The landing deletes
   `ACTIVE_DESIGN.md`, and no later item or gate runs that check.

**Done.** `just dev-check-links` passes, and fact 1 returns its after answer.

**Commit.** The session commits `PROJECT_DOCS/SPEC/agents-file.md`.

### B4 — A test holds that the directives digest covers an ordinary `AGENTS.md`

**Agent.** `devpro:python-coder`.

**Lifetime.** persistent. **Rating.** mechanical: the test entry below settles the test.

**Review finding.** `ACTIVE_PLAN_REVIEW.md`, R4. Parity between the two captures predates this plan
and is out of scope.

**TEST:**

- New: `test_directive_files_cover_an_ordinary_agents_file`, in `tests/profiler/test_profiler.py`.
- Behavior: the digest covers the project root's `AGENTS.md` whenever it is a file, and each file's
  digest is sha256 of its bytes
  ([The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md)).
- Tier: unit, at `directive_files` and `read_stamp` (`devpro/profiler/directives.py`), the
  interface both stamp paths in Python read.
- Oracle: that leaf's statement. The file is in the set, and different bytes give a different
  digest. No expected digest is copied from the code's output.
- Setup: a `tmp_path` project root holding only `AGENTS.md`, written as
  `"# Project\n\nOrdinary directives.\n"`. Nothing is faked. The test asserts that
  `tmp_path / "AGENTS.md"` is in `directive_files(tmp_path)`. It takes `read_stamp(tmp_path)[0]["directives"]`,
  writes `"# Project\n\nOther directives.\n"` to the file, and asserts the second `directives`
  differs from the first.
  The fixture question: no existing fixture builds a profiler project root. The one profiler
  test's setup (`test_non_hook_output_prints_on_stdout`) builds stores for `profiler init`, which
  this test does not need. The run-time cost is two small file writes.
- Wrong implementations it fails on: a `directive_files` that omits `AGENTS.md`; one that includes it
  only when the agents-file block is in it; a digest over paths alone.
- Existing tests made obsolete or changed: none.

**Scope.** `tests/profiler/test_profiler.py`: the one test above, and the imports it needs.

**Facts.** Run each search at the item's start and report its answer against the one below.

1. No test reads the digest's file set. `git grep -n -w -e directive_files -e read_stamp -- tests`
   → nothing.
2. The interface. `grep -n -E '^def (directive_files|read_stamp)' devpro/profiler/directives.py` →
   `39:def directive_files(root: Path) -> list[Path]:` and
   `103:def read_stamp(root: Path) -> tuple[Json, Json]:`.

**Done.** Run these once, after the last edit, in this order:
`just test -k test_directive_files_cover_an_ordinary_agents_file` reports 1 passed; then `just test`
passes, and report its count; then `just lint`.

**Commit.** The session commits `tests/profiler/test_profiler.py`.
