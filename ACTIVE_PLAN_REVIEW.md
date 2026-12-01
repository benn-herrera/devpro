# Post-plan review — the routing, resolver and board drive plan

Reviewers: devpro-python-coder, devpro-typescript-coder, devpro-architect,
devpro-prompt-engineer (the post-plan reviewers for the domains changed). Diff base
`01adad00` (the tree before the plan's first landing); each review ran against
`git diff 01adad00..HEAD` and the current files, with the project documents and
`ACTIVE_DESIGN.md` as the statement of intent. The reviewers' full texts are
`.devpro-temp/PR1-{python-coder,architect,prompt-engineer}.md` and
`.devpro-temp/pr1-typescript-coder.md`; this document is the synthesis, de-duplicated
and reconciled. Findings are grouped by root cause, severities as the reviewers named
them.

## The findings

### One root cause: the routing's contract still has several homes, and two disagree

- **B-A1 (blocking)** — `devtools/tests/test_changed_map.py`'s `_surfaces()`
  re-derives the runner's rule instead of reading the runner's answer. The map is
  first-match-wins and `test-changed.sh` walks it first-match, while `_surfaces()` and
  `derived_dirs` both take a union — so a `.py` row placed under a broader row is
  routed only through the runner's prefix and its surface never sees it, with the
  suite green. Demonstrated with a mutant map (`.devpro-temp/pr1-verify/mutant_map.py`:
  suite `2 passed` against a routing the runner refuses). **Fix direction:** stop
  re-deriving — `test.sh` prints the surface-to-path listing it already computes (a
  `--list` branch through `derived_dirs`), and the suite and `test-changed.sh` read
  that one answer. One map, one resolver, three readers.
- **B-A2 (blocking)** — `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`'s new paragraph
  restates `test.sh`'s contract prose and contradicts it three ways: which surfaces
  derive ("the pytest surfaces" vs the five named), what a row contributes ("every row
  path" vs only directories and `.py` test files), and why the `bun` case stays (the
  filter-semantics clause stated as the reason, where `test.sh` states not-pytest as
  the reason and the spelling-beside-the-row as the separate one). A model trusting the
  leaf deletes the `bun)` arm as redundant and `just test bun` breaks twice over (empty
  run paths; `bun` drops out of `explicit_surfaces`' readers). **Fix direction:** the
  derivation's rules live once in `test.sh`'s header (already mostly there); the leaf
  keeps the statement it owns — the routing's one home is the map, with the pointer —
  and drops the restatement.
- **R-A3 (recommended)** — the paper's other half is unheld: a test file a surface
  runs whose map row is forgotten still runs (through a directory row) and routes
  elsewhere. `repo-layout.md`'s "a test file a pytest surface runs is therefore mapped
  to it" states the runner's property, not the map's. After B-A1's listing exists, one
  assertion holds it; otherwise narrow the leaf sentence.
- **R-A4 (recommended)** — nothing dies on the `explicit_surfaces` line's content in
  either direction: a name dropped from the line stops counting as known while a dozen
  rows still name it; a name kept whose case arm is gone prints in every
  unknown-surface error. One assertion each way.
- **R-A5 (recommended)** — `_surfaces()`' docstring claims the `ALL` keyword the code
  no longer adds; the test passes only via the `devtools/scripts/ ALL` row's trailing
  slash. Restore `| {"ALL"}` or correct the docstring.
- **M-A6 (minor)** — the map is parsed twice in `test.sh` in two shapes (dirs, then
  the `known` list); the row-path filter is spelled twice across two languages with no
  check holding them; the "mapped to it" invariant should live beside the map
  (justfile header), not only in the leaf. B-A1's listing subsumes the first two.
- **M-A7 (minor)** — `devtools/scripts/test-durations.sh` describes `test.sh`'s
  surfaces by the case arms that no longer exist.

### One shipped defect: `cold-read` and `slow` lost their run paths

- **B-B1 (blocking)** — `test.sh` calls `derived_dirs` unconditionally for every
  non-full run, and no map row names `cold-read` or `slow`, so their case arms'
  directories are overwritten to empty: every path argument is refused for those
  surfaces, the default run lost its directory scoping (pytest collects from the
  project root; today's identical test set is preserved only by where the
  `slow`/`cold_read` marker carriers happen to live), and the arms are dead text the
  leaf says are kept "as they stand". No executed check drives `test.sh`, which is why
  the battery was green. **Fix direction:** derive only where the case statement did
  not set `dirs` (or feed the explicit cases through the derivation), and make the
  leaf and the `test.sh` comment say which.

### One misstatement pytest itself refutes

- **R-C1 (recommended)** — "pytest collects nothing from the source paths among them"
  (`test.sh`'s header and the leaf) is false in mechanism: an explicitly-passed `.py`
  file is collected regardless of `python_files`, so `devpro/clauses.py`,
  `devtools/render_diff.py` and `devtools/clause_join_sites.py` are imported on every
  `render`/`dupe_sweep` run. Harmless today, but the sentence is the guarantee a
  future change leans on. **Fix direction:** contribute only directories and
  test-named `.py` files to the pytest targets (rows keep routing), reword the comment
  and the leaf.

### The resolver's comments still claim the retired stamps' safety

- **R-D1 (recommended)** — setup's overlap comment ("this pass's stamps make its
  discoveries no candidate for the first tick, and a store either pass has closed is
  skipped by the digest") describes the `scanned` map's safety; the map is gone and the
  safety is the close record. Restate.
- **R-D2 (recommended)** — the resolver overview's "a store is read once per stat
  digest" overstates: a store closed at the same digest is re-read, and `open()`/
  `isClose` is what skips it. Name the skip as the close record's, wherever the claim
  survives.
- **M-D3 (contract gap)** — the design enumerated the comment lines to fix by line
  number, not by rule, which is why the setup comment was missed. Proposed
  CONVENTIONS wording: "a design that retires a mechanism names every comment the
  mechanism's removal makes false, by rule, not by line number."

### The child-id read is narrower than the documents' ladder

- **B-E1 (blocking)** — CONVENTIONS' *harness resource's version claims testing* and
  the capture leaf say the floor's child-id read is `metadata.sessionID` →
  `output.sessionID` → top-level `sessionID`, plus the prose id. `childSessionOf`
  reads only the top-level field and the prose. The gap predates the plan, but the
  plan rewrote the function's contract comment and left it narrower than the
  documents. **Fix direction:** either the comment names which homes the read covers
  (and the convention's claim is corrected) or the two homes are added with a case
  each.

### Defect comments naming defects the test is not the first to die on

- **B-F1 (blocking)** — `tests/dashboard/test_board_records.py`'s two
  `TEST_PRECONDITION` comments name defects already pinned elsewhere:
  `test_record_fixtures.py` asserts the same eight running ids and reads the same
  close records through `read.py`. A maintainer deleting either dashboard test loses
  nothing observable — the comment says so. **Fix direction:** state the defect at the
  board's seam, which nothing else reaches — the served payload (a panel or server
  change that filters, caps or re-keys the served array, or a second poll that
  re-derives only on change) — or, if that claim is untrue, the module is duplicate
  coverage the coder's own rules name for deletion.
- **B-F2 (blocking)** — the self-naming bun case's defect comment leads with a wrong
  board mechanism (a name swap in `board.js`); the card's name comes from the dispatch
  record's `name`, and the mis-join's card symptom came from the dispatcher's store
  opening a dispatch of its own. State the defect at the record, the card as the
  consequence.
- **R-F3 (recommended)** — `clauses.TEST_PRECONDITION` is spelled as a Python
  identifier; the clause's rendered lead is "Test precondition" — and
  `test_board_records.py`'s docstrings omit the marker entirely. Fix the spelling, add
  the marker; a mechanical check that the marker resolves is a gap to surface to the
  architect.
- **R-F4 (recommended)** — the faulty-write case's defect comment names a stamp whose
  moment the neighboring comment contradicts; name the moment ("the write is attempted,
  `append` throws, and the stamp that follows is laid at the unchanged digest") in one
  clause.

### Coverage gaps the new tests leave

- **R-G1 (recommended)** — the `resumed` path's new self-naming behavior (a self-naming
  follow-up writes no resume) is untested; the record-level case catches it only by
  omission.
- **M-G2 (minor)** — a self-naming top-level id plus prose naming a real child returns
  the child and writes no sink line, so that mis-naming is unobservable; decide whether
  it should be, and say so in the comment.
- **M-G3 (minor)** — the faulty-write case restores `0o644` rather than the created
  `0o600`, and asserts nothing of the failed append's sink line.
- **M-G4 (minor)** — `read.py`'s two self-naming guards use different predicates
  (`_dispatched` gates on `harness == "opencode"`, `dispatcher_of` asks nothing); if a
  claude record could carry `child_agent_id == session`, the two sites disagree.

### Small correctness and consistency minors

- `derived_dirs` takes a parameter its one call site already holds (python M2).
- `test_board_records.py` says "fourteen stores"; `capture/` holds 15 (python M4).
- Two hand-copied literals of one running set (`CAPTURE_RUNNING` and
  `test_record_fixtures.py`'s) may disagree while only one fails; one should derive
  from the other (python M5).
- The module's bare `assert status == 200` names no request on failure (python M6).
- The `bun` rationale is written twice in shipped text (`test.sh` and the leaf);
  CONVENTIONS' *a sentence two resources carry is one text* applies (python M7).
- "The empty surface" is a coined name that resolves nowhere at first use in the leaf;
  name it once ("the full run — no surface, `just test`") (prompt R1).
- The leaf's last sentence restates `test_changed_map.py`'s docstring; dies with B-A1's
  fix or becomes a pointer (prompt R2).
- `test_board_records.py` names `TRACE_DIR` (the resource's spelling) where it means
  the store directory (prompt m3); the excluded `ses_output` id is unnamed in the
  docstring (prompt m2).

### Stale pointers the work left behind

- `ACTIVE_DESIGN.md` cites `profiler.ts:1338` for `isClose`; the file now ends at 1317
  (prompt-engineer, off-seat note). The claim is true; the citation dangles.
- `ACTIVE_DESIGN.md`'s line-359 reference to the `devtools/ dupe_sweep` row predates
  the new map rows.
- `ACTIVE_PLAN.md`'s PR1 section states the review's diff base as "P2's closing
  commit", written before P4 was cut; the review ran from `01adad00`, the commit before
  the plan's first landing. Corrected in the commit that lands this review.

## What the reviewers verified clean

The drift the design named is closed (the two `render` rows stand unshadowed; reverting
them alone fails the suite); the five derived surfaces' pytest targets reproduce the old
arms' test sets with the intended additions; the empty surface's run paths are untouched;
`ALL` never reaches `test.sh` from `test-changed`; the unknown-surface refusal names all
ten surfaces through the recipe; `derived_dirs` is safe under `set -euo pipefail` on an
empty map; `shellcheck` is clean. The `scanned` map and both consumers are gone whole;
the candidate set is the stat'ed read keys; a discovered store's own close keeps it out;
the faulty-write case dies on base and passes on the tree; `childSessionOf`'s dispatcher
parameter reaches every call site; no `any` or loosened assertion; the bun suite is 23/0.
The self-naming refusal holds at the reader's three sites and the leaf's stop-join
sentence states the rule; `board.js` names the dispatching session as dispatcher and
links the child. The new drive module's literals reproduce from the fixture set through
a real server with no pytest in the path; its docstrings name their subjects; no mock is
an oracle and no assertion pins a call sequence. The `explicit_surfaces` hand-off fails
loudly if the line is renamed. The annotation floor holds across the new modules.

## Where the findings point

The routing work's single home is real in code and still doubled in prose: three of the
four blocking findings are one defect — a second source (the suite's re-derivation, the
leaf's restatement) disagreeing with the runner — and their fixes share the same
direction: one answer, printed once, read everywhere; one statement of the contract,
pointed to everywhere else. The `cold-read`/`slow` defect is the derivation's own bug,
independent of the homes. The comment and coverage findings are smaller than the plan's
scope and are burndown-sized.
