# Post-plan review — Install integration tests and a scratch directory that ignores itself

Reviewed: the changes T1 to T3 landed, `git diff 9c3eebfd..045862db`, judged against the project
documents and `ACTIVE_DESIGN.md`. Seats: `devpro:python-coder` (code and tests), `devpro:architect`
(ARCHITECTURE's claims about the code, and structure), `devpro:prompt-engineer` (the applied SPEC and
ARCHITECTURE passages), `devpro:tech-writer` (README). No seat found a Critical issue. The architect
found every ARCHITECTURE leaf touching the scratch directory, the preflight, include lines and the
store rename true to the code, bar the wording findings in R4.

Findings are grouped by root cause. Each names its evidence; the seats' full reviews were scratch.

## R1 — A left-store warning repeats once per harness on reruns and dry runs

- Seats: python-coder (Warning), architect (Note N1).
- An install over two harnesses of one project logs the left-store warning once per harness on an
  up-to-date rerun and on a dry run. `_one_project_renamed_once` (`devpro/install/install.py`, the
  closure `install_selected` builds per project) suppresses only the second real rename call; each
  harness's preflight scratch run still returns `StoreLeftInPlace`, and `run_preflighted` re-logs the
  held warning for each harness. Its docstring says "the report names each rename once".
- Evidence: a probe of a project holding `.claude/` and `.opencode/` with a taken claude store name
  counted left-store warning records: first install 1, rerun 2, dry run 2. Before T1 the line was
  `INFO` and dropped on those outcomes, so the repeat is new with the move to `WARNING`.
- Test gap: the shared fixture's settings name both harnesses, but its project holds only
  `.claude/`, so no test runs an install over two harnesses.
- Fix direction: report a store left in place once per invocation per project, and a test that
  installs both harnesses into one project and expects the warning once on a rerun.

## R2 — The scratch `.gitignore`'s path is spelled in two places

- Seat: architect (Warning W2).
- `prepare_scratch_directory` builds `project / clauses.PROJECT_TEMP_DIR / ".gitignore"`
  (`devpro/install/runner_file.py`), and `_install_managed_paths` names
  `f"{clauses.PROJECT_TEMP_DIR}/.gitignore"` (`devpro/install/install.py`). The preflight predicts
  the write only while the two agree. Fix: one constant in `runner_file.py`, imported by `install.py`
  as `JUSTFILE_NAMES` and `MAKEFILE_NAMES` already are.

## R3 — Code the change obviated

- Seat: architect (Warning W1). `appended_paragraph`'s `ending` keyword (`devpro/render.py`) was
  passed only by the old project `.gitignore` append. `git grep -n 'ending=' -- devpro devtools tests`
  answers nothing. Delete the keyword (CONVENTIONS, *Obviated code is deleted, not parked*).
- Seat: python-coder (Note). `left_empty` and `created_directories` in `devpro/preflight.py` were
  added for the scratch directory, which now always holds its `.gitignore`. Unproven: whether any
  install path still leaves a directory it made empty. Settle it from the code; delete the branch
  and its ARCHITECTURE sentence if nothing does, else name the case in the comment.

## R4 — Applied ARCHITECTURE wording and one code comment

- Seat: prompt-engineer. In `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`:
  - the managed-set bullet's "unless the harness is a harness-directory plugin" binds to the
    runner-file names alone, but `_install_managed_paths` puts the runner files, the scratch
    `.gitignore` and the stores under `_is_project_install_of_a_nested_plugin`; a reader takes the
    scratch `.gitignore` as managed on a mage install. Name the condition for the whole list;
  - "Beyond the stores' rename pairs, nothing inside the scratch directory is managed" contradicts
    the managed `.devpro-temp/.gitignore` the same bullet names. Read "Beyond that file and the
    stores' rename pairs";
  - in the scratch-directory paragraph, "every line it writes" has lost its referent. Read "every
    include line its runner file holds", as SPEC says;
  - optional: the managed-set bullet restates a rule the comparison bullet gives.
- Seat: architect (Note N3). The comment at `devpro/install/install.py` above
  `nested_project_install` ("a project already holding the line writes nothing here") says "the
  line" with no referent now; name the include line.

## R5 — The tests' exit-status read is written twice

- Seat: python-coder (Note). `run_verb` (`tests/conftest.py`) and `shared_install`
  (`tests/install/conftest.py`) each turn a return from `cli.main` into status 0 and a `SystemExit`
  into its code. `SystemExit.code` can be `str` or `None`, so `run_verb`'s `int` annotation is wrong.
  Fix: one helper in `tests/conftest.py` both call.

## R6 — README install section

- Seat: tech-writer, `README.md`:
  - Warning: the sentence "…and no install removes it:" ends in a colon that introduces a block
    holding no `.devpro-temp/` line, so it reads as if the block shows that line. End it with a
    period and give the block its own lead-in;
  - Warning: nothing tells the reader the old `.devpro-temp/` line is harmless and theirs to delete,
    as the section says of include lines;
  - Note: "`.devpro-temp/` stores beside the project" (the profiler passage) reads better as "the
    scratch directory at the project root".

## Recorded, no fix proposed

- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md` says a project install "prepares and
  gitignores" the scratch directory. The prompt-engineer read it as suggesting a project `.gitignore`
  line (low); the architect found it true. The directory is gitignored, by its own file.
- `PROJECT_DOCS/SPEC/write-safety.md` lists the scratch directory among an install's writes without
  citing Installed tree (prompt-engineer, low).
- The scratch directory is spelled `clauses.PROJECT_TEMP_DIR` and, in `devpro/profiler/values.py`,
  as a literal `.devpro-temp`. This predates the change (architect, N2).
- `StoreRenamed` and `StoreLeftInPlace` carry identical fields; no change is needed (architect, N4).
