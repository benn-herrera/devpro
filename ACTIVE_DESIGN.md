# A project install keeps its agents file to itself, `uninstall` removes an installation, and `undice` prints to stdout

An operator running claude or opencode gets each project's agents-file block in that project's own
`AGENTS.md`, at the devpro version that project installed. An operator removes an installation — its plugin directory and the agents-file
block it wrote — with `devpro uninstall`, at project or user level, previewed with `--dry-run`, so
superseding a project's installation with a user-level one is one command. A reviewer or a model
reads a whole one-document diced tree in one call with `devpro undice <tree-dir> -`, which prints
the document to stdout and writes no file.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**As it stands:**

```markdown
- on every claude or opencode project install, which keeps the agents-file block in exactly one
  place:
  - if the global agents file holds any marker line, the install keeps it current there, as the
    plugin named by the first word after its begin marker's opening — or the installing plugin's,
    where that word names no plugin — and removes any project copy, reporting what it removed and
    why. Only the block goes from the project: every other byte of the project's
    `AGENTS.md` stays, one rolling backup is made, and the file stays even if emptied. A global
    agents file whose marker lines are not one ordered pair refuses the project install with
    nothing written.
  - if the global agents file holds no marker line, the install keeps the installing plugin's block
    current in the project's `AGENTS.md`, creating it if absent.

  The block never goes into a redirect file. Once the global agents file holds the block, project installs
  keep it there.

For any other install it never writes the agents file.
```

**Becomes:**

```markdown
- on every claude or opencode project install, into the project's `AGENTS.md`, created where
  absent.

  The block never goes into a redirect file.

For any other install it never writes the agents file. `devpro uninstall` removes the block an
install wrote (Deployed Surfaces, Uninstall).
```

**As it stands:**

```markdown
name holding anything else is refused with nothing written: moving its content into `AGENTS.md` is
the operator's act, never the install's. On a project install this governs only the branch that
keeps the block in the project's `AGENTS.md`; the branch that keeps it in the global agents file never
reads or writes the project's file of that other name.
```

**Becomes:**

```markdown
name holding anything else is refused with nothing written.
```

### [Deployed Surfaces](PROJECT_DOCS/SPEC/deployed-surfaces/index.md)

**As it stands:**

```markdown
- [Installed tree](PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)
- [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)
```

**Becomes:**

```markdown
- [Installed tree](PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)
- [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)
- [Uninstall](PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md)
```

### Deployed Surfaces, Uninstall

New leaf `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md`:

```markdown
# Uninstall

`devpro uninstall TARGET [--harness=NAME] [--subdir=DIR] [--dry-run]` removes the devpro
installations standing at TARGET: the installed trees are what it acts on. For each supported
harness it resolves the harness directory, the project root and the install directory as Install
destination states for an install of that harness into TARGET, with `--subdir` as given. A harness
has an **installed tree** there where its install directory holds the harness-rendered file every
install of the plugin writes, carrying its ownership marker (Installed tree) — the plugin manifest
under claude and mage, `registry.json` under opencode — or where its install directory is a
symlink, which is refused below. It uninstalls each harness that has an installed tree, in name
order, each as its own uninstall: the run stops at the first refusal, naming the harness that
refused, and earlier harnesses' uninstalls stand, as an install's loop does. `--harness` narrows the
run to that harness.

Each harness's uninstall removes two things and nothing else:

- the install directory, whole — every file and directory below it, whatever wrote them, and the
  directory itself — save, where they sit inside the install directory (mage), the agents file the
  install writes there, the file a redirect there names, and its rolling backup, which stay, with the
  directories that hold them;
- the agents-file block from the agents file the install writes (Agents File): the project's
  `AGENTS.md` on a claude or opencode project install, the global agents file on a user-level
  install, and under mage the `CLAUDE.md` in the plugin's directory, a redirect there followed as an
  install follows it. Only the block goes, its marker lines included: every other byte of the file
  stays, one rolling backup is made beside it, and the file stays even if emptied. A block that an
  installed tree of another harness, left standing after the run, keeps in the same file — the
  project's `AGENTS.md` that claude and opencode project installs share — stays with that tree.

It leaves everything else an install wrote or prepared: the redirect file, the runner include lines
and a runner file an install created (a line does nothing where its snippets are absent; Plugins),
the scratch directory and everything in it, earlier rolling backups, and the hook entries
`profiler init` wrote into a settings file.

Within a harness's uninstall every check runs before the first removal, and a refusal removes
nothing there. It is refused, naming the path: where TARGET is not an existing directory, with the
unexpanded-`~` hint, and where `--subdir` leaves it, as Install destination refuses them, before any
harness is judged; where the install directory is a symlink;
where the agents file's marker lines are not one ordered pair; and where it runs from the
installation's own copy of devpro, which it would remove — that refusal says to run the `devpro`
command on `PATH` (Shipped files). A project uninstall runs beside a user-level install of the
plugin: it is how a project's installation is superseded by the user-level one.

A run with no installed tree to act on reports it, exits 0 and touches nothing, so uninstalling twice
changes nothing: `not installed: <target> — nothing removed`, or with `--harness`
`not installed: <harness-dir> — nothing removed`. `--dry-run` writes nothing and prints what the uninstall would change, grouped and
named as an install's dry run prints them (Write Safety). The verb exits as Package and Command
states.
```

### [Install destination](PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md)

**As it stands:**

```markdown
The refusal names that directory and the remedy: remove the
user-level plugin, or work from it alone.
```

**Becomes:**

```markdown
The refusal names that directory and the remedy: remove the
user-level plugin with `devpro uninstall` on the home directory for that harness, or work from it
alone.
```

### [Write Safety](PROJECT_DOCS/SPEC/write-safety.md)

**As it stands:**

```markdown
relative to the project root, or absolute for a file outside it, such as the global agents file, and
exits 0;
```

**Becomes:**

```markdown
relative to the project root, or absolute for a file outside it, and
exits 0;
```

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```markdown
devpro, runs it through the wrapper, never the `devpro` command from `PATH` — except
`devpro install` and `devpro --version`, which install, update by installing again, and report the
version that would install, and so name the `devpro` command on `PATH`.
```

**Becomes:**

```markdown
devpro, runs it through the wrapper, never the `devpro` command from `PATH` — except
`devpro install`, `devpro uninstall` and `devpro --version`, which install, update by installing
again, remove an installation and the copy it holds, and report the version that would install, and
so name the `devpro` command on `PATH`.
```

### [Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)

**As it stands:**

```markdown
The command's help and `--version` text, the usage message it prints when its
arguments cannot be parsed, and the refusal of a Python below 3.11 have no level.
```

**Becomes:**

```markdown
The command's help and `--version` text, the usage message it prints when its
arguments cannot be parsed, the refusal of a Python below 3.11, and the document `undice` prints to
stdout (Dicing and Checks, undice) have no level.
```

**As it stands:**

```markdown
The `install` verb and the maintainer verbs exit 0 on success
and 2 on a refusal or an operating-system failure,
```

**Becomes:**

```markdown
The `install` and `uninstall` verbs and the maintainer verbs exit 0 on success
and 2 on a refusal or an operating-system failure,
```

### [SPEC entry point](PROJECT_DOCS/SPEC/entry-point.md)

**As it stands:**

```markdown
  - [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)
```

**Becomes:**

```markdown
  - [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)
  - [Uninstall](PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md)
```

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md)

**As it stands:**

```markdown
  - global setup: a user-level install, which also keeps the agents-file block in the global agents
    file; while it stands, a project install of the same plugin under that harness is refused; and
    superseding a project's installation with a user-level one, which means uninstalling the
    project's installation by hand — its plugin directory and the devpro block in its `AGENTS.md` —
    since no devpro verb uninstalls;
```

**Becomes:**

```markdown
  - global setup: a user-level install, which also keeps the agents-file block in the global agents
    file; while it stands, a project install of the same plugin under that harness is refused; and
    superseding a project's installation with a user-level one by uninstalling the project's;
  - uninstalling: `devpro uninstall`, at project or user level, previewed with `--dry-run`; what it
    removes and what it leaves;
```

### [undice](PROJECT_DOCS/SPEC/dicing-and-checks/undice.md)

**As it stands:**

```markdown
level the tree was diced at; links are restored at that level. `<out-dir>` must be absent or empty.
```

**Becomes:**

```markdown
level the tree was diced at; links are restored at that level. `<out-dir>` must be absent or empty.

**To stdout.** With `-` in place of `<out-dir>`, the verb prints the tree's one document to stdout
and writes no file: a one-document tree's, or a broken-out section's. Stdout carries the document's
lines alone, each terminated as Text (shared behaviors) terminates a written file's, and every line
with a level goes to stderr, the self-check's included. Links are restored as for an `<out-dir>`
that is the current directory. The rest is as for `<out-dir>`: the refusals that do not name
`<out-dir>`, the content, the self-check and the exit status; a document that cannot be restored
prints nothing. A directory named `-` is named `./-`.
```

**As it stands:**

```markdown
| `<tree-dir>` holds neither `entry-point.md` nor `index.md` | `not a tree: <tree-dir>` | 2 |
```

**Becomes:**

```markdown
| `<tree-dir>` holds neither `entry-point.md` nor `index.md` | `not a tree: <tree-dir>` | 2 |
| `-` names stdout and the tree holds more than one document | `stdout takes one document: <tree-dir> holds <N>` | 2 |
```

## ARCHITECTURE delta

### [Agents File](PROJECT_DOCS/ARCHITECTURE/agents-file.md)

**As it stands:**

```markdown
On every project install of a
nested plugin (`_is_project_install_of_a_nested_plugin`: claude and
opencode) it keeps the agents-file block current in one place (`checked_followed_agents_file`,
`write_followed_agents_file`). Each runs its checks (`checked_agents_file`,
`checked_followed_agents_file`) among the install's own pre-write checks and writes after its
rendered definitions, so a refusal leaves the install unwritten.
```

**Becomes:**

```markdown
On every project install of a
nested plugin (`_is_project_install_of_a_nested_plugin`: claude and
opencode) it writes into the project root, with the redirect file for a harness that reads another
name. Each runs `checked_agents_file` among the install's own pre-write checks and writes after its
rendered definitions, so a refusal leaves the install unwritten.
```

**As it stands:**

```markdown
**Placement.** The block is kept in one of the global agents file and the project file, never both,
because both load into one session and no passage appears twice in one prompt (SPEC.md,
Rendering). `checked_followed_agents_file` takes the global agents file in `global_dir`,
`harness.user_dir` (`Path(user_harness_dir).expanduser()`, so `HOME` decides), unless the caller
passes a scratch copy. Where that file, or the file a redirect there names, holds any marker line
(`agents_file.is_marker_line`),
the agents-file block is kept current there and `_checked_project_copy_removal` plans the removal
of the agents-file block from the project's `AGENTS.md` (a redirect there followed). Otherwise `checked_agents_file` keeps the
agents-file block in the project's `AGENTS.md`, with the redirect file for a harness that reads
another name. A project install's preflight reads the global agents file through the same
decision (`_install_managed_paths`), so its directory is a managed base and `--dry-run` names those
paths whole.
```

**Becomes:**

```markdown
**Removal.** `checked_block_removal` plans the removal of the block from an agents file, a redirect
there followed one hop as `_followed` follows it: nothing where the file is absent or holds no marker
line, the `marker_span` refusal where its marker lines are not one ordered pair, and otherwise the
file's text with the span's lines gone and every other line kept. `write_block_removal` makes the
rolling backup and writes the text. The uninstall is its one caller (Install, Uninstall).
```

**As it stands:**

```markdown
A block of no plugin thus keeps its release, so `checked_followed_agents_file` keeps a global block
current as `_block_plugin` reads it from its begin line (a user-level install is what changes it).
```

**Becomes:**

```markdown
A block of no plugin thus keeps its release.
```

### [Install entry](PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**As it stands:**

```markdown
A
claude or opencode project install also
runs `agents_file.checked_followed_agents_file` (Agents File).
```

**Becomes:**

```markdown
A
claude or opencode project install writes it in the project root (Agents File).
```

### [Renders and copies](PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**As it stands:**

```markdown
The
  bases are the project root, the harness directory, the install directory and the harness's user
  harness directory, the install directory keeping its position below the harness directory. Under
  the user harness directory, on a claude or opencode project install: the paths of the
  `checked_followed_agents_file` decision that fall outside the project (Agents File, Placement).
  Under the harness directory: where
```

**Becomes:**

```markdown
The
  bases are the project root, the harness directory and the install directory, the install
  directory keeping its position below the harness directory. Under the harness directory: where
```

**As it stands:**

```markdown
Also under the
  project root, on the same condition: every path of the `checked_followed_agents_file` decision that
  falls inside the
  project — the project's `AGENTS.md` among them
  — taken from that call's `paths`, so the check writes nothing; a path of that decision falling
  outside the project
  is managed under the user harness directory instead, as above.
```

**Becomes:**

```markdown
Also under the
  project root, on the same condition: the `paths` of the `checked_agents_file` call that decides
  the project's agents file — its `AGENTS.md`, the rolling backup and the redirect file — so the
  check writes nothing.
```

### [Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)

**As it stands:**

```markdown
Each install also keeps the agents-file block current, in the global agents file where
that holds a marker line and else in this repository's `AGENTS.md`.
```

**Becomes:**

```markdown
Each install also keeps the agents-file block current in this repository's `AGENTS.md`.
```

### [Install](PROJECT_DOCS/ARCHITECTURE/install/index.md)

**As it stands:**

```markdown
- [Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)
```

**Becomes:**

```markdown
- [Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)
- [Uninstall](PROJECT_DOCS/ARCHITECTURE/install/uninstall.md)
```

### Install, Uninstall

New leaf `PROJECT_DOCS/ARCHITECTURE/install/uninstall.md`:

```markdown
# Uninstall

`devpro uninstall` is the uninstall's one entry, a verb of `cli.py`, and `devpro/install/uninstall.py`
holds it. `uninstall_target` refuses the target and `--subdir` with the install's own
`require_existing_target` and `require_subdir_inside`, then, for each supported harness or the one
`--harness` names, resolves the directories with `install_target.resolve_install_target` given that
harness, so the two verbs agree on every directory. A harness has an installed tree where
`_is_our_harness_file` finds each owner-less `harness_files` entry in its install directory — the
test `_refuse_beside_user_level_plugin` makes of a user-level plugin — or where that directory is a
symlink. Each such harness, in name order, runs `uninstall_for_harness`; a refusal is raised as
`harness '<name>': …` and stops the loop, as `install_selected`'s does.

Each harness's uninstall runs behind the install's preflight (`preflight.run_preflighted`; Renders and copies,
Preflight): it runs into a scratch copy of the paths it manages, and the comparison decides the
nothing-to-remove report, `--dry-run`'s listing and the real run, so the dry run cannot drift from
the uninstall. Its managed set is the install directory, managed whole as an install manages it
(`_every_entry_below`), and the `paths` of the agents file's removal check.

Every check runs before the first removal: the install directory's symlink refusal
(`_refuse_symlinked_install_directory`), the running-copy refusal (`is_the_running_copy`, read on the
real install directory) and the agents file's removal check (`agents_file.checked_block_removal`).
It then empties the install directory with the replacement's own `_replaced`, keeping the agents
file's paths where they lie inside it (mage), removes the directory where that leaves it empty, and
writes the removal. The agents file it reads is the one the install writes, decided by the install's
own predicates: in the harness directory where `_installs_agents_file` holds, and in the project
root where `_is_project_install_of_a_nested_plugin` holds. A project-root block is left where
another nested harness still has an installed tree at that project root once this harness's tree
is gone, judged before the removal is planned, so the block goes with the last tree that keeps it.
```

### [Logging](PROJECT_DOCS/ARCHITECTURE/logging.md)

**As it stands:**

```markdown
Two writers stand outside the layer: argparse, for its own help, usage and `--version` text, and
  `devpro/__init__.py`'s refusal of an unsupported Python, which runs before any other module of
  the package can load.
```

**Becomes:**

```markdown
Three writers stand outside the layer: argparse, for its own help, usage and `--version` text;
  `devpro/__init__.py`'s refusal of an unsupported Python, which runs before any other module of
  the package can load; and `undice` to stdout, whose document is the verb's data rather than a
  line with a level, written by `dicing/textfile.py`'s `write_stdout`.
```

**As it stands:**

```markdown
The profiler verb's
  dispatch calls it before running `capture`, `gate` or `report`, and for no other subcommand.
```

**Becomes:**

```markdown
The profiler verb's
  dispatch calls it before running `capture`, `gate` or `report`, and for no other subcommand. The
  dicing verbs' dispatch calls it for `undice` to stdout.
```

### [ARCHITECTURE entry point](PROJECT_DOCS/ARCHITECTURE/entry-point.md)

**As it stands:**

```markdown
  - [Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)
```

**Becomes:**

```markdown
  - [Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)
  - [Uninstall](PROJECT_DOCS/ARCHITECTURE/install/uninstall.md)
```

## Code delta

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**CODE:** A claude or opencode project install writes the block into the project's `AGENTS.md`. In
`devpro/install/agents_file.py`, `FollowedAgentsFile`, `checked_followed_agents_file`,
`write_followed_agents_file` and `_held_plugin` are deleted, with the module docstring's paragraph
on keeping the block in one place. `_checked_project_copy_removal` and `ProjectCopyRemoval` become
`checked_block_removal` and its result type, `BlockRemoval`, keeping the lenient readers it uses
(the *Deployed Surfaces, Uninstall* entry below). In
`devpro/install/install.py`, `install` runs `checked_agents_file(project, …, real_directory=real_project)`
and `write_agents_file` for a project install of a nested plugin, and loses its `global_dir`
parameter; `_install_managed_paths` takes the project's agents-file paths from that call and returns
no user-harness-directory base, so `preflighted_install` passes three bases. The ARCHITECTURE
statements of Agents File, Install entry, Renders and copies (Preflight) and Installing this
repository, as this design changes them, stay true.

**TEST:** none. No existing test exercises the deleted branch, so none breaks or becomes obsolete;
`test_project_agents_file_holds_one_block_read_through_a_redirect` and
`test_rerun_is_up_to_date_and_touches_nothing` keep holding the project's block, which the
package's done-line run confirms.

### Deployed Surfaces, Uninstall

**CODE:** `devpro uninstall TARGET [--harness=NAME] [--subdir=DIR] [--dry-run]` is added to
`devpro/cli.py`, its `--dry-run` help naming the uninstall, dispatching to a new
`devpro/install/uninstall.py` as the *Install, Uninstall* ARCHITECTURE leaf above states: the
installed trees are found per harness from the resolved directories and the ownership-marked
harness files, and `--harness` narrows the run to one harness. In `devpro/install/agents_file.py`,
`checked_block_removal` and its result type, `BlockRemoval` (the *Agents File* entry above), take
the destination the install's `checked_agents_file` resolves for the directory and the directory a
redirect must stay inside; `write_block_removal` writes the removal and reports
`removed the devpro block from <file> — prior content backed up to <backup>`. The install
directory's removal reports `removed <install-dir>`. A run that finds no installed tree reports
`not installed: <target> — nothing removed`, or `not installed: <harness-dir> — nothing removed`
with `--harness`, before any preflight. `preflight.run_preflighted` takes the verb's wording for its
dry-run header, so the install's lines stay as they are. `_refuse_beside_user_level_plugin`'s
remedy names `devpro uninstall` on the home directory for that harness (SPEC.md, Install
destination). The install's private helpers the uninstall calls (`_replaced`,
`_refuse_symlinked_install_directory`, `_every_entry_below`, `_installs_agents_file`,
`_is_project_install_of_a_nested_plugin`, `_is_our_harness_file`) are made
public or moved where both modules import them, with no second copy.

**TEST:** All new tests are integration tests in `tests/install/test_install.py`, through `run_verb`
except where stated; the oracle of each is the SPEC.md *Uninstall* leaf's statement named.

- New, `test_project_uninstall_removes_the_plugin_and_the_block`. Shows: the install directory goes
  whole, only the block leaves `AGENTS.md`, everything else stays, `--dry-run` writes nothing, and a
  second run removes nothing. Setup: the `shared_install` project copied with `_copied`, `HOME` the
  shared home as the copy tests use; an operator paragraph written above the block in the copy's
  `AGENTS.md`. Runs `uninstall <copy> --dry-run`: exit 0, the copy's snapshot unchanged, the
  `removed:` group (`_group`) listing `.claude/skills/devpro/tools/devpro.sh` and the `changed:`
  group listing `AGENTS.md`. Runs `uninstall <copy>`: exit 0; `.claude/skills/devpro` absent and
  `.claude/` present; `AGENTS.md` equal to its prior text with the lines from the begin marker line
  through the end marker line removed (computed with `_marker_lines` from the prior text, the
  SPEC's marker ends); `backup.AGENTS.md` equal to the prior bytes; every other path of the prior
  snapshot unchanged — `CLAUDE.md`, the `Makefile`, `.devpro-temp/` and its `.gitignore`. Runs it
  again: exit 0, the `not installed: <copy> — nothing removed` line on stdout, the snapshot
  unchanged. Fails on: an uninstall that deletes `AGENTS.md` or its operator bytes, leaves the
  plugin directory, removes `.claude/` or the include lines or the scratch directory, writes on a
  dry run, or is not idempotent.
- New, `test_user_level_uninstall_follows_a_project_uninstall_beside_it`. Shows: a project uninstall
  runs beside a user-level plugin, and a user-level uninstall removes the plugin directory
  and the global agents file's block alone. Setup: `scratch_home/.claude/CLAUDE.md` written with an
  operator paragraph; a user-level claude install into `scratch_home` (as
  `test_user_level_install_writes_the_agents_file_beside_the_plugin` makes it, its shadowing
  warning expected); the `shared_install` project copied; `snapshot(scratch_home)` taken. Runs
  `uninstall <copy>`: exit 0, the copy's plugin directory absent, `snapshot(scratch_home)`
  unchanged. Runs `uninstall <scratch_home>`: exit 0;
  `scratch_home/.claude/skills/devpro` absent; `CLAUDE.md` equal to its text after the user-level
  install with the marker span removed, so the operator paragraph stands. Fails on: a project
  uninstall refused beside the user-level plugin, as the project install is; a project uninstall
  that touches the global agents file or the user-level plugin; a user-level uninstall that leaves
  the global block or deletes the global file.
- New, `test_mage_uninstall_keeps_the_agents_file_inside_the_plugin`. Shows: under mage the install
  directory's contents go, save the agents file (and its rolling backup) inside it, whose block
  alone is removed. Setup: that of `test_mage_install_keeps_the_agents_file_and_removes_a_stray` —
  `Mage/Skills/devpro/CLAUDE.md` holding the operator text, the working directory the plugin —
  then `install <skills>` (exit 0). Runs `uninstall <skills>`: exit 0; `plugin/CLAUDE.md` equal to
  the operator text as the install left it with the marker span removed; `plugin/backup.CLAUDE.md`
  present; nothing else below `plugin`. Fails on: an uninstall that removes the whole install
  directory, the agents file with it; one that leaves the plugin's other files.
- New, `test_uninstall_refuses_a_malformed_agents_file_and_removes_nothing`. Shows: every check runs
  before the first removal. Setup: the `shared_install` project copied; a second begin marker line
  appended to its `AGENTS.md`. Runs `uninstall <copy>`: exit 2, an `error` record naming
  `AGENTS.md`, the copy's snapshot unchanged, the plugin directory whole. Fails on: an uninstall that
  removes the plugin directory before it checks the agents file.
- New, `test_uninstall_from_the_installations_own_copy_is_refused`. Shows: the refusal of an
  uninstall run from the copy it would remove (SPEC.md, Uninstall; Shipped files). Tier:
  integration through the delivered artifact — the copy's own wrapper, run as a subprocess
  (`bash <copy>/.claude/skills/devpro/tools/devpro.sh uninstall <copy>`), since
  `is_the_running_copy` is true only for a process that runs from the installed copy. Setup: the
  `shared_install` project copied; the subprocess run with `stdin=subprocess.DEVNULL` and a
  `timeout=`, as `tests/test_log.py` runs its subprocesses, and inheriting the test's `DEVPRO_LOG`,
  so its `error` record is expected through `logged`. Asserts exit 2, stderr naming `PATH`, the copy's snapshot
  unchanged. Fails on: an uninstall that removes the copy it runs from. It adds one Python start to
  the run.
- New, `test_uninstall_removes_every_installed_tree_and_narrows_to_one_harness`. Shows: without
  `--harness` the uninstall removes each harness's installed tree at the target, both
  trees of a two-harness target included; with `--harness` it removes that harness's tree alone; the
  project's shared `AGENTS.md` block stays while another harness's tree stands there and goes with
  the last one. Setup: the `shared_install` project copied, `HOME` the shared home; `.opencode/`
  made in the copy and `install <copy> --harness=opencode` run (exit 0, its declined include line
  expected as `test_two_harness_dry_run_reports_a_left_store_once` expects it), so the copy holds
  both trees; its snapshot taken. Runs `uninstall <copy> --harness=opencode`: exit 0,
  `.opencode/plugins/devpro` absent, `.claude/skills/devpro` whole, `AGENTS.md` unchanged. Restores
  the opencode tree by the same install, then runs `uninstall <copy>`: exit 0, both plugin
  directories absent, `.claude/` and `.opencode/` present, `AGENTS.md` equal to its prior text with
  the marker span removed (as in the project test above); snapshot taken. Runs
  `uninstall <copy> --harness=opencode` again: exit 0, the line
  `not installed: <copy>/.opencode — nothing removed` on stdout, the snapshot unchanged. Then
  reinstalls both harnesses with the
  shared argv, replaces `.opencode/plugins/devpro` with a symlink to a directory of the test's own,
  and runs `uninstall <copy>`: exit 2, an `error` record naming the link, `.claude/skills/devpro`
  absent, the link and what it names standing. Fails on: an uninstall that refuses the
  two-harness target or removes one tree of the two; one that ignores `--harness` and removes both;
  one that strips the shared block while the claude tree still stands; a narrowed run with nothing
  installed that writes or exits non-zero; one that runs every
  harness's checks before any harness's removal, against the SPEC's per-harness loop whose earlier
  uninstalls stand. It adds two opencode installs and one two-harness install to the run, the cost
  of having two trees at one target.
- Changes `test_install_refusals_write_nothing`: four of its cases — `missing-target`,
  `unexpanded-home`, `subdir-outside` and `linked-install-dir` — run also with `uninstall` in the
  argv's first place, through a second parametrization over those four; renamed
  `test_install_and_uninstall_refusals_write_nothing`. `two-harnesses` and `no-harness` stay the
  install's alone: an uninstall refuses neither, the first being the new test above and the second
  a target with no installed tree, the `not installed` result the project test's second run shows.
  Shows: the uninstall makes the install's target refusals and, without `--harness`, the
  symlinked-install-directory refusal (SPEC.md, Uninstall). Fails on: an uninstall that resolves its
  target its own way, or follows the link and clears what it names.

### [undice](PROJECT_DOCS/SPEC/dicing-and-checks/undice.md)

**CODE:** `devpro/dicing/cli.py` passes `-` through as the stdout destination — the argument
compared as the string `-`, never as a path, since `Path("./-") == Path("-")` and `./-` names a
directory — and, for it, calls
`log.console_to_stderr()` before running `undice`; the `out` argument's help names `-`.
`devpro/dicing/dicedoc.py`'s `undice` takes the stdout destination: it refuses a tree whose
`_volume_documents` hold more than one document with `stdout takes one document: <tree-dir> holds
<N>` (exit 2) before the head refusals, skips `_out_ready` and the directory's creation, takes the
current directory as `document_root` for the links and the self-check, and prints the restored
lines through a new `textfile.write_stdout(lines)` — `join_lines` written to `sys.stdout`, the
stream the dicing dispatch has already reconfigured for `surrogateescape` — in place of
`write_lines`, then runs the self-check unchanged. This keeps the Logging leaf's statements, as this
design changes them, true: the document is written outside the layer, and every leveled line of
the run goes to stderr.

**TEST:** All in `tests/dicing/test_dicing.py`, integration through the verb.

- New, `test_undice_to_stdout_prints_the_source`. Shows: `-` prints the one document, its links
  restored relative to the current directory, and writes no file (SPEC.md, undice, To stdout).
  Oracle: `RESTORE_SOURCE` itself — diced from the current directory and undiced back to it, its
  links come back as the source wrote them, unlike `test_undice_restores_the_source`'s `O/`
  rebasing. Setup: as that test's — `_write_notes`, `RESTORE_SOURCE` diced into `tree` — then
  `_contents(tmp_path)` taken. Runs `undice tree -`: exit 0, stdout equal to `RESTORE_SOURCE`,
  `_contents(tmp_path)` unchanged. Then runs `undice tree ./-`: exit 0, `-/tree.md` a file. Fails
  on: a file written by the `-` run (one named `-`, or `tree.md`); links rebased against the tree or
  another directory; a `===` or `reassemble ok` line on stdout; a destination compared as a path,
  which prints `./-` to stdout.
- New, `test_bytes_survive_undice_to_stdout`. Shows: Text's byte preservation on stdout (SPEC.md,
  shared behaviors, Text). Setup: `MONOLITH` diced as `test_bytes_survive_dice_and_undice` dices
  it. Runs `undice tree -` through `tests.conftest.cli_status` directly — `run_verb` depends on
  `capsys`, which pytest refuses beside `capfdbinary` — and reads `capfdbinary.readouterr().out`:
  exit 0, stdout equal to `MONOLITH + b"\n"`. Fails on: a stdout write that translates `\r` or drops
  or replaces the `\xff` byte. `test_bytes_survive_dice_and_undice` stays as it is.
- Changes `test_undice_refusals_write_nothing`: each case gives its destination with its expected
  message, the existing cases `out`; two cases are added, `several-documents-to-stdout` —
  `OMNIBUS_A` and `OMNIBUS_B` diced into `tree`, as the round-trip test's omnibus case does,
  expecting `stdout takes one document: tree holds 2` with `-` — and
  `prose-after-block-to-stdout`, the existing `_prose_after_block` with `-`; and every case asserts
  stdout empty (`out == ""`) beside what it asserts now. Shows: the refusal of `-` for a tree
  holding more than one document, and the head refusal holding for `-` (SPEC.md, undice). Fails on:
  an undice that prints the first volume, or both; one that prints before the head refusal.
- Changes `test_undice_reports_what_it_cannot_reproduce`: two of its cases run also with `-` —
  `unlinked-file` (written): exit 1, stdout non-empty and holding no self-check line; and
  `five-directories-deep` (not written): exit 1, stdout empty — each with the stderr assertions the
  case makes now. Shows: the self-check runs and sets the exit status with `-` as with `<out-dir>`,
  and a document that cannot be restored prints nothing. Fails on: an undice that skips the
  self-check for stdout, exiting 0 on a tree that does not re-dice; one that prints a partial
  document.

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md)

**CODE:** `devpro/definitions/skills/guide.py`'s installation reference keeps the leaf as this
design changes it. *Global setup*'s last paragraph says superseding a project installed before the
user-level install means `devpro uninstall <project>` first, run from the `devpro` on `PATH`, and
drops "by hand, since no devpro verb uninstalls" and its list of what to remove. A new
`## Uninstalling` section, after *Global setup*, states `devpro uninstall TARGET`, previewed with `--dry-run`;
that it removes every devpro installation it finds at the target, `--harness` narrowing it to one
harness; that it removes each one's plugin directory and block, at project or user level, and leaves the rest as the SPEC leaf lists it; and that it runs
from the `devpro` on `PATH`. *The agents file*'s first bullet says a claude or opencode project
install keeps the block in the project's `AGENTS.md`, created where absent, and a user-level
install keeps it in the global agents file. *Install refusals* gives the user-level plugin refusal's
remedy as SPEC.md, Install destination now words it, and names the uninstall's own refusals with
their remedies.

**TEST:** none. The rendered guide is held by the render suite's existing checks
(`test_no_prompt_repeats_a_passage`, `test_no_rendered_definition_passes_the_line_cap`), which the
package's done-line run confirms still pass.

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**CODE:** The `docdicer` skill is re-read for the changed `undice` help, as its offered surface
requires. In `devpro/definitions/skills/docdicer.py`, the *Undice* bullet of *When* gains one
sentence after "It writes into a directory you name, which must be absent or empty.": to read a
one-document tree whole without writing a file, undice it to stdout with `-` in place of the
directory. The rest of the skill restates no part of the verb's help, and the subsystem map's
docdicer paragraph stays true.

**TEST:** none. The render suite's existing checks hold the rendered skill, which the package's
done-line run confirms still pass.
