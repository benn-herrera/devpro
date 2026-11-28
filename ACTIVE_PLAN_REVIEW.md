# Post-plan review — selection, resumed runs, install grouping, execution

The panel: `devpro-python-coder`, `devpro-typescript-coder`, `devpro-architect`,
`devpro-prompt-engineer` — the domains the plan changed substantively. No `devpro-tech-writer`
seat: no README or human-facing guide changed. Each seat judged the shipped changes
(`e5854f78`, `9b7e88fd`, `6a188a7a`, `f54346e2`) against the project documents and fitness for
purpose, independently, in the scratch directory. This document is the de-duplicated account: one
ID per defect, naming every seat that reported it. The burndown items cite these IDs.

## Findings

### R1 — `resumed()`'s eligibility test is a path check, not a records check

*Seats: typescript (Critical).*

`profiler.ts`'s `resumed()` decides on `existsSync(sessionFile(root, child))` — whether a store
*path* exists, which is true precisely when the store *directory* exists, and the directory is
created by the project's first dispatch acknowledgment for every later child. The design's words
are "where the child's id already names records in the stores" — a condition the implementation
never reads. Consequences, probed: for any ordinary project's second dispatch, a genuinely new
child's acknowledgment is misclassified as a resume — no dispatch record is written (the parent's
call vanishes from its store; `read.py` opens no dispatch; nothing reaches the board or the tree),
the resume record would reopen a *sibling's* dispatch, and `sessionStamp` returns `UNSTAMPED` for a
brand-new store. The contract runner's own store creation masks the condition — the saved defect
run is red because the *old runner* lacked the follow-up case, not because the old `resumed()`
would have failed it — and the runner re-run over the same directory reclassifies its own first
acknowledgment (three `resume` records for one follow-up, probed). Two docstring claims ride on the
same root: `resumed()`'s first sentence is false, and `test_capture.py:603-604`'s "the runner
writes no store the case reads" reads against its own case.

Fix: `resumed()`'s body decides by the child's own records (the store's listing holds a file named
for the child, or its records name the child); the discriminating test — a fresh root, two
acknowledged dispatches with distinct children, each acknowledgment writing the parent's dispatch
record; the two docstrings restated.

### R2 — the resume record's harness scope is unsettled: SPEC harness-generic, producer opencode-only

*Seats: prompt-engineer (HIGH), architect (Warning), python (Note).*

The SPEC agents-column sentence states the resume record with no harness qualifier, but only the
opencode plugin writes one (`grep` over `devpro/`: `profiler.ts` and `read.py` alone;
`capture.py`'s claude side records `SubagentStop` only) — SPEC promises an outcome claude does not
deliver. Correspondingly, `read.py`'s `_ended` claude-branch reopen is reachable only from a
hand-authored record: no live claude run writes a resume, and the reopen test builds only opencode
stores — its third assertion passes even with `_reopened` stubbed out, so it pins nothing about the
resumed run's close. Two readings exist and nothing written settles them: scope the sentences, or
add a claude producer — where the claude read branch would otherwise render duplicate cards, the
exact defect the design closed for opencode. Routed here as a SPEC gap: the burndown item decides
in the open, and the minimal written-consistent shape is scope the SPEC sentence and the
ARCHITECTURE close rule to opencode, and retire the unreachable claude reopen branch (keeping the
stop's own end) until a producer exists.

### R3 — the resume event name is agreed in prose only

*Seats: python (Warning), typescript (contract gap).*

`profiler.ts:613` and `read.py:46` each define `RESUME = "resume"`; no machine holds them
together. The tests pin the literal's value on each side, so a rename on either side passes
everything — probed: with `read.RESUME` rebound, a mid-run resumed store reads the dispatch
*ended*. Fix: one contract assertion that reads both constants and fails where they differ (not a
third test of the value), and propose to CONVENTIONS' *a sentence two resources carry is one text*
the widening to record-name constants one side writes and the other matches.

### R4 — pre-move path spellings the searches could not catch

*Seats: architect (Warning), python (Warning).*

Two references to the install modules' old location survive because neither the design's
reference search nor the doc closing search can reach them: `install.py`'s wrapper origin stamp is
a format string — `origin=f"{PACKAGE_ROOT.name}/install.py"` — so every installed `devpro.sh`
carries `!INSTALLED! from devpro/install.py` (confirmed in all seven reference slots); and
`ARCHITECTURE/packaging.md:62-65` still says `PACKAGE_ROOT`/`REPO_ROOT` are "defined in
`install_base.py` alone" and names `install_base.checkout_root`. Fix: the origin spelling and the
leaf's three names, plus the reference retake the stamp change requires.

### R5 — the stale-reference ticket under-covers its class and over-records its surroundings

*Seats: architect (Warning), python (Note), prompt-engineer (LOW).*

`9b7e88fd`'s ticket fixes two of at least seven stale sites: the skeptical search
(`git grep -n 'test_devpro' -- PROJECT_DOCS ROADMAP.md`) finds five more naming the file deleted
in `beef4a9f` — `packaging.md:31`, `rendering/structural-rules.md:27,34`,
`composed-text-is-never-rescanned.md:6` (its named test is now `tests/render/test_families.py:358`),
`clause-paragraphs.md:11`, and `ROADMAP.md:131,187` — which the ticket's own evidence grep cannot
match. Three precision defects ride with it: the ticket cites `test_runner_file.py:178-188` where
the fact should be recorded by the test's name (lines rot; it sits at `:176-186`); its "nothing is
dropped" assertion gives the executor no observation (the leaf names six properties, the ticket
homes for five, `test_frontmatter.py` omitted — the post-fix observation is one sentence listing
six file names and a grep returning nothing); and the vacuous test the ticket records
(`test_runner_file.py:176-186` — patch target inert post-move, assertion duplicated by a sibling
case) should be retired, in a commit stating no behaviour is left unexercised by it.

### R6 — the real-tree-case leaf's citation is off and its new rule reads as violated

*Seats: prompt-engineer (MEDIUM ×2), architect (Note).*

The amended CONVENTIONS leaf cites `check-wheel.sh:47-49`: `:47` is `in_wheel`, `:48` the
`in_tree` assignment the claim rests on, `:49` an awk continuation — and `the-gates.md` already
cites `:48` under the same claim, so the two leaves disagree by one line. The leaf's other new
rule, "no test plants files in the regular source tree", is a bare prohibition nothing observes
and one a reader reads as violated by the surviving `_plant_file` — whose call sites stage into
`tmp_path`-rooted trees. Fix: cite `:48, the `in_tree` assignment`, matching `the-gates.md`; narrow
the rule to the observable failure it came from — a probe lives in scratch or a temp directory,
never under the checkout's `devpro/` or `PROJECT_DOCS/` — so `_plant_file` reads compliant at a
glance. (The alternative, a mechanical `git status` check, contradicts the design's settled state:
no enforcement was ruled.)

### R7 — the surface-names docstring states the homes backwards

*Seats: python (Note).*

`devtools/tests/test_changed_map.py:6-8` states the map as the surface names' one home, while
`_surfaces` takes the *set of legal names* from `test.sh`'s case arms and holds the map's rows to
them — a new surface is added in `test.sh` first. The split is sound; the docstring words it the
other way round and sends the next reader to the wrong file. Fix: state the two places and what
each holds — `test.sh` defines the names, the map assigns paths to them.

## Notes and watch items — recorded, no defect this round

- **The resume's `at` is the follow-up acknowledgment's moment** (typescript): a child whose first
  call precedes its reopen's record has a call the read's ordering places before the reopen;
  `read.py` orders by `at` alone. Design-conformant; recorded so the read's assumption is visible.
- **The derived `ALL`'s coverage is load-bearing on the justfile's rows with no test** (python):
  the derived set excludes `cold-read`/`slow` exactly as the old hand-kept list did, but a later
  justfile row dropping a surface would silently reduce every `ALL` selection.
- **Watch: the "one home of the surface names" claim must not migrate into a CONVENTIONS leaf**
  (prompt-engineer) — it would become the third prose restatement beside `justfile:302-323` and
  `the-gates.md:24`.
- **`directives.py`'s absolute import spelling is deliberate-consistent** (python) — a coder
  restoring the old relative form would undo a harmless, settled choice; do not "fix" it back.
- **Pre-existing, outside this plan's diff — roadmap candidates:** the `clip()` drift
  (`profiler.ts:118` emits `limit` code points against `values.py`'s `limit + 1`, probed on Node);
  `read.py`'s never-idling child never entering `_ended()`; no tsconfig program type-checks
  `profiler_contract_runner.ts`; `_reopened`'s moment-returning shape would read better as a
  boolean helper (python F8, folding into whichever resume item touches it).
- **Reconciled:** the typescript seat's note that the design's Repo Layout citation "points at a
  leaf that does not exist" is a misreading — `PROJECT_DOCS/ARCHITECTURE/repo-layout.md` exists
  and the pair is landed (`--deltas-applied`: 13 landed, 0 drifted).

## What the panel verified clean

The one-way split under `devpro/install/`, clause by clause; the corrected subsystem-map sentence
true at every clause; the resume model coherent across producer, reader and the three leaves;
the parity pytest's retirement complete with `check-wheel` carrying the comparison; the import
re-pointing complete with no stale spelling in code or documents; all thirteen design pairs
landed (`--deltas-applied` 13/0/0); every done-line target green on the committed tree.
