# Install integration tests and a scratch directory that ignores itself

A maintainer or agent changing `devpro install` learns from `just test` when an install outcome
SPEC.md states breaks. An integration suite runs the `install` verb in-process, through
`devpro.cli.main`, against real project trees under a scratch home. It takes its signal from the
log: a warning-or-above record a test did not expect fails that test. The report of a profiler store left in place moves to `warning`, as
every left-alone report SPEC.md states already is. A project install stops touching the project's
`.gitignore` and instead writes a `.gitignore` holding `*` inside the scratch directory, so the
directory ignores itself. Render and the profiler get suites of their own later, and nothing here
constrains them.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The
summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Installed tree](PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)

**As it stands:**

```markdown
A project install of a nested plugin — claude's, or opencode's — prepares it:
that install creates it when it is missing, and a `.devpro-temp/` line sits in the project's
`.gitignore`, the file created holding that line where the project has none. The preparation is
the install's, not the runner file's: an install whose runner file is already up to date still
prepares a missing scratch directory. A mage install and a
user-level install prepare neither: a mage install is no project install of a nested plugin, and a
user-level install places nothing relative to a project, so the scratch directory and its `.gitignore`
line are the work the agent's rule or the operator leaves them.
```

**Becomes:**

```markdown
A project install of a nested plugin — claude's, or opencode's — prepares it:
that install creates it when it is missing, holding a `.gitignore` of the single line `*`, so git
ignores the directory and everything in it, and adds that file where the directory stands without
one. A `.gitignore` the directory already holds is left as it stands. The install neither reads nor
writes the project's own `.gitignore`: a `.devpro-temp/` line an earlier install wrote there stays,
and no later install removes it. The preparation is the install's, not the runner file's: an
install whose runner file is already up to date still prepares a missing scratch directory, or one
missing its `.gitignore`. A mage install and a user-level install prepare neither: a mage install is
no project install of a nested plugin, and a user-level install places nothing relative to a
project, so the scratch directory and its `.gitignore` are the work the agent's rule or the
operator leaves them.
```

### [Write Safety](PROJECT_DOCS/SPEC/write-safety.md)

**As it stands:**

```markdown
the scratch
directory and its `.gitignore` line;
```

**Becomes:**

```markdown
the scratch
directory and the `.gitignore` inside it;
```

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md)

**As it stands:**

```markdown
lines to add to `.gitignore`, each harness's own — the project's `.devpro-temp/` line the
    install adds itself;
```

**Becomes:**

```markdown
lines to add to `.gitignore`, each harness's own — the project's scratch directory needing
    none, since it ignores itself;
```

## ARCHITECTURE delta

### [Renders and copies](PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**As it stands:**

```markdown
it creates
`.devpro-temp/` under the project root when it is missing, and it adds a `.devpro-temp/` line to the
project's `.gitignore`, creating the file holding that one line where the project has none. A
`.gitignore` already carrying the line is left as it stands. The preparation is the install's and not
the runner file's: an install whose project already holds every line it writes still prepares, and its
idempotence is what leaves a prepared `.gitignore` as it stands. A mage install and a user-level install
prepare neither: `_is_project_install_of_a_nested_plugin` excludes both, so neither creates the
directory nor writes a `.gitignore`.
```

**Becomes:**

```markdown
it creates
`.devpro-temp/` under the project root when it is missing, and writes `.devpro-temp/.gitignore`
holding the one line `*` where the directory holds no such file, so the directory ignores itself and
the project's own `.gitignore` is never read or written. A `.gitignore` the directory already holds
is left as it stands, whatever it holds. The preparation is the install's and not the runner file's:
an install whose project already holds every line it writes still prepares, and its idempotence is
what leaves a prepared directory as it stands. A mage install and a user-level install prepare
neither: `_is_project_install_of_a_nested_plugin` excludes both, so neither creates the directory
nor writes its `.gitignore`.
```

**As it stands:**

```markdown
the scratch
  `.gitignore`, the agents files, the stores' rename pairs
```

**Becomes:**

```markdown
the scratch
  directory's `.gitignore`, the agents files, the stores' rename pairs
```

**As it stands:**

```markdown
and the `.gitignore` the installation prepares
  (The scratch directory) — the scratch directory itself is not managed: the install creates it
  where missing and the comparison does not read what the project holds inside it.
```

**Becomes:**

```markdown
and `.devpro-temp/.gitignore`, the file the installation prepares
  (The scratch directory). That file is managed, not left to the preparation alone, so the scratch
  copy holds it where the project does: a run that finds it standing writes nothing there and the
  up-to-date judgment holds, while a missing directory or file reads as the file created, the
  directory named by that file. Beyond the stores' rename pairs, nothing inside the scratch
  directory is managed, and the comparison does not read what else the project holds there.
```

**As it stands:**

```markdown
A directory the run made and left
  holding nothing is created — the project's scratch directory is one — while a directory made to hold
  a file the run wrote is that file's, named by the file alone.
```

**Becomes:**

```markdown
A directory the run made and left
  holding nothing is created, while a directory made to hold
  a file the run wrote is that file's, named by the file alone.
```

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```markdown
prepares the project's scratch directory and writes the `.gitignore` line for it;
```

**Becomes:**

```markdown
prepares the project's scratch directory and the `.gitignore` inside it;
```

## Code delta

### [Write Safety](PROJECT_DOCS/SPEC/write-safety.md)

**CODE:** A fix. Where a profiler store's new name is already taken, the install logs the line
naming the old store it leaves in place at `INFO`: that line goes to stdout, and on an up-to-date
run and a dry run it is held and never printed. The leaf states that what the install leaves alone
is reported on stderr on those outcomes as on a changing one. The install now logs that line
through `install_base.report_left_alone`, at `WARNING`, and the preflight's re-logging of held
`WARNING` records carries it to the up-to-date and dry-run outcomes. A rename stays `INFO`.
`profiler.stores.rename_stores` returns the renames and the stores it left in place as two kinds
that its callers tell apart by type, never by the line's text. `profiler init` prints the same text
as before, in the same order.

**TEST:**

Setup common to every entry of this delta:

- **Scratch home.** A new `tests/install/conftest.py` holds an autouse fixture that points `HOME`
  at an empty directory `tmp_path_factory` makes for each test, as CONVENTIONS.md, *Scratch for
  tests and recipes*, requires of anything that installs. The install compares its target with
  `Path.home()`, takes the global agents file and the user-level plugin from `HOME`, and reads the
  default settings file under it.
- **`run_verb`.** `tests/conftest.py`'s `run_verb` changes: a return from `cli.main` reads as exit
  status 0. `main` raises `SystemExit` only on a refusal, on a fatal error, or from a verb that
  calls `sys.exit` itself; it returns from a successful install (`devpro/cli.py:259-273`), so
  `run_verb` as it stands fails every successful install with pytest's "DID NOT RAISE". Every
  existing caller runs a verb that exits through `SystemExit`, and none is affected.
- **The shared claude project.** One module-scoped fixture in `tests/install/conftest.py` builds
  the project most tests read, installs into it once, and checks that install's log:
  - It builds a directory named `project` holding an empty `.claude/`,
    `.devpro-temp/claude-profiler/session.jsonl`, an empty `.devpro-temp/.profiler-claude/` and
    `.devpro-temp/opencode-profiler/session.jsonl`, and no `.gitignore` anywhere. Each store file
    holds one JSON line of the test's own. Beside the project it writes a settings file holding the
    two empty tables `[claude]` and `[opencode]`.
  - It runs `install <project> --config-file=<file>` through `cli.main`, under its own scratch
    `HOME` and its own `DEVPRO_LOG` file, both set with `pytest.MonkeyPatch.context()`.
  - It fails its setup where the exit status is not 0, or where the log, reconciled with
    `tests/logcheck.py`'s `Logged` and `reconcile`, holds a warning-or-above record beyond one:
    the left-store warning, found as *Messages* below states. That expectation shows this entry's
    fix on a changing run.
  - It yields the project's path, the argv and its scratch `HOME`, which stays empty after the
    install. A test that reruns the install sets `HOME` to that directory with `monkeypatch`, so
    the rerun's inputs are the fixture's.

  A test that only reads the tree uses it in place. A test that runs the install again, or
  changes the tree, first copies it with `shutil.copytree(..., symlinks=True)` to
  `tmp_path / "project"`, keeping the directory name the agents file's title is taken from. A
  failing write then lands in the copy, never in the tree the read-only tests read. The copy
  takes about 0.05 s. Nothing the install writes names the project's absolute path, so the copy
  is the same install. It does not use `run_verb` or `logged`: both are function-scoped, and
  module scope is what lets six tests share one install. It adds one changing claude install,
  about 0.45 s. It needs `perl` with core `JSON::PP` on `PATH`, which the claude install-time
  probe runs. Without them the install logs the guardrail skip as a warning, and the fixture
  fails, naming it.
- **Messages.** Where SPEC.md gives a line's form, a test asserts the line in that form, with the
  values it carries, held as a constant copied from SPEC.md. Where SPEC.md states only what a
  line names, as a refusal names its path or the left-store warning names its stores, a test finds
  the one record of the stated level whose message contains each named value. It asserts there is
  exactly one, and passes that message to `logged.expect`, as `tests/dicing/test_dicing.py:452`
  does. One helper in `tests/install/conftest.py` makes that find over a `Logged` and serves the
  fixture and the tests alike. The left-store warning names `.devpro-temp/claude-profiler` and
  `.devpro-temp/.profiler-claude` under the project. Every run in this suite over the shared tree,
  or a copy of it with its stores in place, expects it.
- **Nothing written.** A helper in `tests/install/conftest.py` snapshots every path below a root:
  for a file its bytes, mode and `st_mtime_ns`; for a directory its mode and `st_mtime_ns`.
- **Added run time.** The figures are estimates, from ARCHITECTURE.md's measured install run of
  about 218 ms (*Opencode entry*), not measurements: a changing install verb runs the preflight's
  scratch install and the real one. They come to about 2.4 s beside today's 1.0 s. The package
  that lands the suite records the measured figures from `just test-durations`.

Tests, every one in `tests/install/test_install.py`:

- **`test_rerun_is_up_to_date_and_touches_nothing`** — new; integration. Shows: "An up-to-date
  run reports `up to date: <harness-dir> — nothing written`, exits 0 and touches nothing: no file
  written, no mode or modification time changed". Also shows that what the install leaves alone
  "is reported on stderr on an up-to-date run", the outcome this entry's fix reaches. Oracle: those
  statements, and Installed tree's "A `.gitignore` the directory already holds is left as it
  stands". Setup: a copy of the shared project, as the common setup states, whose
  `.devpro-temp/.gitignore` the test then rewrites to two lines of its own, `*` and `!notes/`;
  `HOME` set to the fixture's scratch home; the fixture's argv, with the copy as target, run again
  through `run_verb`; nothing faked. Asserts exit 0, a stdout line `up to date: <copy>/.claude — nothing
  written`, with `<copy>` the copy's absolute path, and a snapshot of the copy equal before and
  after. It expects the left-store warning. Fails on: a render that embeds a value varying
  between runs; a preflight that judges by modification time; a run that rewrites files whose
  bytes already match; the left-store warning logged at `INFO`, which leaves the expectation
  unmet; a `.devpro-temp/.gitignore` left out of the managed set, which the scratch run creates
  afresh on every run; an existing scratch `.gitignore` overwritten. Setup cost: the copy and one up-to-date run, about 0.3 s.
- **`test_dry_run_lists_stray_files_as_removed_and_writes_nothing`** — new; integration. Shows:
  `--dry-run` "writes nothing", and "a file standing in the install directory that the install
  would not write is listed there [the removed group], whatever wrote it". Oracle: those
  statements and "each path relative to the project root". It also shows Installed tree's "an
  install whose runner file is already up to date still prepares a missing scratch directory".
  Setup: a copy of the shared project, holding also `.claude/skills/devpro/notes.md` and
  `.claude/skills/devpro/agents/stale.md`, each with text of the test's own, and with
  `.devpro-temp/` deleted whole, so nothing else stands between the copy and an up-to-date one;
  the fixture's argv with `--dry-run`, through `run_verb`; nothing faked. Asserts exit 0 and no
  stdout line opening `up to date:`. Asserts a stdout line whose stripped text is `created:`,
  followed before the next group line by a line whose stripped text is
  `.devpro-temp/.gitignore`. Asserts a stdout line whose stripped text is `removed:`, followed
  before the next group line by lines whose stripped texts are `.claude/skills/devpro/notes.md`
  and `.claude/skills/devpro/agents/stale.md`. Asserts a snapshot of the copy equal before and
  after. It expects no left-store warning: the copy holds no stores. Fails on: a replacement that
  spares files it did not write, by banner, by name or by kind; a dry run that does not enumerate
  removals; a dry run that writes; a missing scratch directory left unprepared where everything
  else is up to date. The dry run is the install run into a scratch copy, so its removed group is the real
  replacement's (ARCHITECTURE.md, *Install*), and no second, real run is needed to show the
  removal; the mage test below shows a real one. Setup cost: the copy and one dry run, about
  0.3 s.
- **`test_install_renames_an_old_store_and_leaves_a_taken_name_alone`** — new; integration.
  Shows: the install renames an old profiler store in place and leaves the old store alone where
  the new name already stands, "never merging or deleting either". Oracle: that statement.
  Setup: the shared project, read only. The fixture's own expectation of the left-store warning
  is the changing-run half of this entry's fix. Asserts `.devpro-temp/.profiler-opencode/session.jsonl`
  holds the seeded bytes and `.devpro-temp/opencode-profiler` does not exist. Asserts
  `.devpro-temp/claude-profiler/session.jsonl` holds its seeded bytes, and
  `.devpro-temp/.profiler-claude/` stands and is empty. Fails on: a merge into the taken name; a
  deleted old store; no rename; a rename into the taken name. Adds no install run.
- **`tests/profiler/test_profiler.py::test_non_hook_output_prints_on_stdout`** — changes an
  existing test; integration; its `init` case alone. Shows: `profiler init` renames the two
  old-pattern stores, "and the move is printed"; "where a store's new name is already taken, the
  old one is left in place and named instead" (ARCHITECTURE.md, *The stores and their rename*).
  It also shows the CODE part's claim that `init` prints the same text in the same order, the
  stores in their old names' order, as `rename_stores` walks them. Oracle: those statements.
  Setup: the case's `tmp_path`, which already holds `.git`, also gets
  `.devpro-temp/claude-profiler/session.jsonl` beside an empty `.devpro-temp/.profiler-claude/`,
  and `.devpro-temp/opencode-profiler/session.jsonl` alone; nothing faked. Besides the case's
  existing assertions, it asserts:
  - exactly one stdout line contains both `.devpro-temp/claude-profiler` and
    `.devpro-temp/.profiler-claude`;
  - exactly one contains both `.devpro-temp/opencode-profiler` and `.devpro-temp/.profiler-opencode`;
  - no line names both old stores;
  - the claude line comes before the opencode line.

  Fails on: a store result printed as its `repr`, which puts both on one line or neither path
  plainly; the left-in-place line dropped from `init` once it is its own kind; the two kinds
  printed in a new order, renames first. Its existing `out != ""` assertion stays. Setup cost: a
  few milliseconds.

### [Installed tree](PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)

**CODE:** New behavior.
- `runner_file.prepare_scratch_directory` creates `.devpro-temp/` where it is missing and writes
  `.devpro-temp/.gitignore` holding the line `*` where that file does not exist. It leaves an
  existing one as it stands, and it no longer reads, writes or creates the project's
  `.gitignore`.
- `install._install_managed_paths` names `.devpro-temp/.gitignore` under the project root, on a
  project install of a nested plugin, in place of `.gitignore`.
- `preflighted_install` passes no `prepared_directories`. A missing scratch directory now reads as
  its `.gitignore` created, so the difference is never empty where the run would create the
  directory. `preflight.run_preflighted`'s `prepared_directories` parameter, with no caller left, is
  deleted (CONVENTIONS.md, *Obviated code is deleted, not parked*).
- The comments and docstrings that state the old preparation are rewritten to the new one: in
  `install.py`, at the include-line condition, at the preparation call and in
  `_install_managed_paths`; and in `runner_file.py`'s module and `prepare_scratch_directory`
  docstrings.

**TEST:**

The setup is the common setup the Write Safety entry of this delta states.

- **`test_project_install_prepares_a_self_ignoring_scratch_directory`** — new; integration.
  Shows: a project install "adds that file [a `.gitignore` of the single line `*`] where the
  directory stands without one", and "neither reads nor writes the project's own `.gitignore`".
  Oracle: those statements. Setup: the shared project, read only. It held `.devpro-temp/` with
  its stores and no `.gitignore` before the install. Asserts `.devpro-temp/.gitignore`'s lines
  are exactly `*`, and the project root holds no `.gitignore`. Fails on: the old preparation,
  which writes the project's `.gitignore`; a preparation that runs only where it creates the
  directory. Adds no install run.
- **`test_opencode_install_includes_its_snippets_in_the_justfile`**, the Plugins entry's test,
  also shows this leaf's other two statements. The directory is created where missing, holding
  its `.gitignore`. A `.devpro-temp/` line an earlier install wrote in the project's `.gitignore`
  stays. Its setup also seeds the project's `.gitignore` with two lines, `.devpro-temp/` and
  `node_modules/`; the project holds no `.devpro-temp/` directory. It also asserts that `.gitignore`'s bytes are unchanged,
  and that `.devpro-temp/.gitignore`'s lines are exactly `*`. Fails on: an install that removes
  or rewrites the old line; one that creates the directory without its `.gitignore`. Adds no
  install run.
- `test_rerun_is_up_to_date_and_touches_nothing`, in the Write Safety entry, is the test of the
  managed path: with `.devpro-temp/.gitignore` unmanaged, its rerun is not up to date.
- The user-level and mage tests' assertions that no `.gitignore` and no `.devpro-temp` stand hold
  unchanged.

No test in the repository asserts the project's `.gitignore`: `git grep -n -i gitignore -- tests
devtools/tests` returns nothing. `tests/install/test_install.py::test_held_records_are_logged_again_under_their_source`
calls `preflight`, not `run_preflighted`, and is unaffected by the deleted parameter.

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md)

**CODE:** `README.md`'s install section stops saying the install writes the `.devpro-temp/` line
into the project's `.gitignore`. It drops the sentence telling the reader to leave that line to
the install, and drops the `# the install wrote:` and `.devpro-temp/` lines from its example
block. In their place it says the scratch directory ignores itself, so the project's `.gitignore`
needs no line for it. The change is the tech-writer seat's, which authors the README.

**TEST:** none

### [Install destination](PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md)

**CODE:** none

**TEST:**

The setup is the common setup the Write Safety entry of this delta states.

- **`test_install_refusals_write_nothing`** — new; integration; parametrized. Shows the leaf's
  refusals, each "with nothing written". Setup: real directories under `tmp_path`; each case
  first runs `monkeypatch.chdir(tmp_path)`; nothing faked. The cases:
  - a target that does not exist, given as an absolute path with no `..`, so the case does not
    depend on how a relative target is spelled: the refusal names that path;
  - the literal target `~/missing-project`: the refusal "says the shell did not expand it", so
    its message contains the word stem `expand`;
  - an existing target holding `.claude/`, with `--subdir=../outside`: the refusal names
    `--subdir` as typed, so its message contains `../outside`;
  - an existing target holding both `.claude/` and `.opencode/`: the refusal names `--harness`;
  - an existing target holding no harness directory and not itself one: the refusal names
    `--harness`;
  - an existing target holding `.claude/`, whose `.claude/skills/devpro` is a symlink to a
    sibling directory holding one file: the refusal names the link's absolute path. Oracle:
    Write Safety's refusal of an install directory that is a symlink.

  Each case asserts exit 2 and one `error` record found as *Messages* states, then expects it.
  Each asserts snapshots of `tmp_path` and of the scratch `HOME` equal before and after, so the
  linked directory's file is untouched and nothing is written under the home either. Oracle:
  the leaf's statements for each case. Fails on: a refusal that comes after a write, such as a
  scratch directory or a `Makefile` made first; the program expanding `~` itself; a harness taken
  from the first harness directory found; a replacement that follows the link. Each case refuses
  before any render, in a few milliseconds.
- **`test_user_level_install_writes_nothing_beside_the_plugin`** — new; integration. Shows: a
  user-level install "renders the definitions the install carries", writes the devpro tools
  package, "and writes nothing else". It makes no install-time probe or guardrail registration
  and ships no other package, writes no runner include line and no runner file, and prepares no
  scratch directory. A claude user-level install "says it takes precedence over every project's
  copy of that plugin". Oracle: those statements, and SPEC.md, *Installed tree*, on the scratch
  directory. Setup: the scratch `HOME` holding `.claude/`; `install <HOME>` through `run_verb`;
  nothing faked. Asserts exit 0. Asserts `<HOME>/.claude/skills/devpro/tools/devpro.sh` is a
  file, and the install directory holds no `hooks/` and no `skills/development/scripts/`. Asserts
  `HOME` holds `.claude` alone and `HOME/.claude` holds `skills` alone. Expects the one `warning`
  record naming `<HOME>/.claude/skills/devpro`. Fails on: user-level judged from the target's
  spelling instead of the resolved directory; a user-level install run as a project install, which
  leaves a `Makefile`, a `.gitignore`, `.devpro-temp/` or an agents file in `HOME` and a `hooks/`
  registration in the plugin. Setup cost: one install, about 0.4 s. The shared project cannot
  serve: a user-level install's target is the home directory itself.
- **`test_settings_file_installs_only_the_harness_the_target_holds`** — new; integration. Shows:
  `detect`, the default where the file names a harness but sets no `install` key, "installs where
  the harness's own harness directory is one the target holds". Oracle: that statement. Setup:
  the shared project, read only: its settings file names `[claude]` and `[opencode]`, and it holds
  `.claude/` alone. Asserts `.claude/skills/devpro/` stands and `.opencode` does not exist.
  Fails on: `detect` read as `always`. Adds no install run. An install that never reads
  `--config-file` passes this test, since detection alone picks claude here; the next test
  catches that.
- **`test_settings_file_naming_no_harness_installs_nothing`** — new; integration. Shows: "A file
  naming no harness installs nothing, and says so: the report names the settings file". Oracle:
  that statement. The exit status comes from SPEC.md, *Package and Command*: the install verbs
  exit 0 on success and 2 on a refusal, and this is no refusal, so 0. The level comes from the
  same leaf: a finding the run proceeds past is a `warning`. Setup: a project directory holding
  `.claude/`, and an empty settings file beside it; `install <project> --config-file=<file>`
  through `run_verb`; nothing faked. Asserts exit 0. Asserts snapshots of the project and of the
  scratch `HOME` equal before and after. Asserts one `warning` record whose message contains the
  settings file's path, found as *Messages* states, and expects it. Fails on: an install that
  never reads `--config-file`, which detects claude and installs it; a run that writes before it
  judges the file; a report that does not name the file. Setup cost: a few milliseconds, with no
  render.

No existing test changes.

### [Plugins](PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md)

**CODE:** A fix. The leaf says a line already naming a set's snippets under this install's
top-level directory "is updated in place". It names only two cases as "reported and left": a line
naming another top-level directory's snippets, and more than one line for the same set.
`runner_file._with_include_line` also reports a line that is already canonical, at `WARNING`
through `report_left_alone`, in its `if rewritten == prior:` branch, so every rerun of a correct
install logs a left-alone warning. In that branch it now returns `text, None` with no report: an
update that changes nothing. The two other `report_left_alone` calls stay as they are.

**TEST:**

The setup is the common setup the Write Safety entry of this delta states.

- The over-report fails `test_rerun_is_up_to_date_and_touches_nothing` and
  `test_dry_run_lists_stray_files_as_removed_and_writes_nothing`, in the Write Safety entry. Both
  run the install over a tree whose `Makefile` already holds the canonical line, and the `logged`
  reconcile fails on the unexpected `warning`. Neither test changes.
- **`test_include_lines_report_only_a_line_naming_another_tree`** — new; unit. The
  line-recognition logic is tricky logic with four outcomes for an existing line: more than one
  line for the set, a line naming another tree, a stale line under this install's tree rewritten,
  and the canonical line left as it is. The install runs above reach only the last. This test
  covers three: another tree, the rewrite and the canonical line. Shows: a line already naming
  this install's snippets "is updated in place", and "a line naming another top-level directory's
  snippets … is reported and left". Oracle: those statements. Setup: three project directories
  under `tmp_path`, each holding a `Makefile` with a line of the test's own text above the
  include line:
  - one holds the canonical line
    `-include .claude/skills/devpro/tools/runner-snippets/devpro.mk`;
  - one holds `-include .opencode/plugins/devpro/tools/runner-snippets/devpro.mk`;
  - one holds `-include .claude/old/runner-snippets/devpro.mk`.

  For each, `runner_file.install_include_lines(project, [<the devpro set below the install
  directory>], harness_relpath=".claude/skills/devpro")` runs; nothing is faked. Asserts the first
  two `Makefile`s' bytes are unchanged. Asserts the third's include line is now the canonical
  line, and its other line unchanged. Asserts one `warning` record names the second `Makefile`,
  found as *Messages* states, and expects it. The autouse reconcile then fails on any warning for
  the first or the third. Fails on:
  - a fix that drops every report;
  - the canonical line still reported;
  - a canonical line rewritten or appended twice;
  - a stale line under this install's tree left unrewritten, as a fix returning `text, None` for
    every line under that tree would leave it. The set passed is the one `install.SHIPPED_PACKAGES`' runner-snippets
  row gives through `installed_snippets()`, read from that row, not restated. Setup cost: a few
  milliseconds, with no install run.

- **`test_opencode_install_includes_its_snippets_in_the_justfile`** — new; integration. Shows:
  every project install of a nested plugin writes the `devpro` runner include line, `import?
  '<path>'` in a justfile, naming the snippets below `.opencode/plugins/devpro/`. A line naming a
  set no install ships any more is "left as written". Oracle: those statements. Setup: a project
  directory holding `.opencode/` and a `justfile`. The justfile holds a recipe of the test's own
  and the line `import? '.claude/skills/devpro/tools/docdicer-tools/runner-snippets/docdicer.just'`.
  The project also holds the `.gitignore` the Installed tree entry gives this test. It runs
  `install <project>` through `run_verb`; nothing faked. Asserts exit 0. Asserts the justfile's
  new text starts with its prior text, and exactly one of its lines is
  `import? '.opencode/plugins/devpro/tools/runner-snippets/devpro.just'`. Asserts the path that
  line names is a file below the project. Asserts no `Makefile` exists. The Installed tree entry
  adds its own assertions. Fails on: the line's path built from the wrong base; a line naming the
  `.claude` tree; the retired set's line rewritten or removed; a `Makefile` created beside a
  justfile; snippets copied to a place the line does not name. Setup cost: one install, about
  0.4 s. The shared project cannot serve: it is claude's, and it holds no runner file.

No existing test changes.

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**CODE:** none

**TEST:**

The setup is the common setup the Write Safety entry of this delta states.

- **`test_project_agents_file_holds_one_block_read_through_a_redirect`** — new; integration.
  Shows: on a project install where the global agents file holds no marker line, the install
  keeps the block in the project's `AGENTS.md`, creating it. A harness that reads another name gets
  that file as the one-line redirect file `@AGENTS.md`. Oracle: those statements, and the marker
  lines' fixed ends this leaf gives. Setup: the shared project, read only; its scratch `HOME` holds
  no agents file. Asserts `AGENTS.md` holds exactly one line opening `<!-- vvv-devpro` and ending
  `devpro-vvv -->`, and after it exactly one opening `<!-- ^^^-devpro` and ending `devpro-^^^ -->`.
  Asserts `CLAUDE.md`'s stripped text is `@AGENTS.md`. Fails on: the block written into
  `CLAUDE.md`; two blocks; no redirect. Adds no install run.
- **`test_mage_install_keeps_the_agents_file_and_removes_a_stray`** — new; integration. Shows:
  for mage installed below its project root, `install` writes the agents file "inside that
  plugin's own directory". The install "appends the block at the end of a file with no marker
  line, every existing byte kept". The agents file inside the install directory is passed over
  by the replacement while everything else in it goes (SPEC.md, Write Safety). A mage install
  writes no runner include line, creates no `Makefile` (Plugins), and prepares no scratch
  directory (Installed tree). Oracle: those statements. Setup: `tmp_path/Mage/Skills/devpro/`
  holding `CLAUDE.md`, with operator text of the test's own and no marker line, and `stray.md`.
  It runs `install <tmp_path>/Mage/Skills` through `run_verb`; nothing faked. Asserts exit 0 and
  that `stray.md` is gone. Asserts `CLAUDE.md`'s bytes start with the operator's bytes, and that
  it holds exactly one begin marker line and, after it, one end marker line, by the fixed ends.
  Asserts `Mage/Skills` holds no `Makefile`, `justfile`, `.gitignore` or `.devpro-temp`. Fails
  on: a replacement that deletes the agents file; the block written to `Mage/Skills/CLAUDE.md`;
  the operator's text replaced; the stray kept; an include line or a `Makefile` written for mage.
  Setup cost: one install, about 0.4 s. The shared project cannot serve: mage installs into a
  harness directory of its own.

The project install that keeps the block in the global agents file is not tested here. It calls
`uncommitted_sources`, which runs from this checkout in-process, so its outcome would follow the
working tree's commit state.

No existing test changes.
