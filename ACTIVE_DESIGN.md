# A user-level install writes the agents file, and a plan's check is shown able to fail

An operator who installs devpro at user level gets the agents-file block in the harness's global
agents file from that same `devpro install`, as a project install and a mage install already write
theirs, so the rules the shipped agents and skills point to are in place wherever the plugin loads.
The separate `install-agents-file` verb, whose only remaining case `install` now covers, is removed
with everything that states it. No install is refused any longer for the commit state of devpro's
own sources, and the check that refused is deleted. Separately, the `development` skill's
*Dispatchability* requires that each check command a package names for new behavior states the non-trivial failure
it gives while the change is incomplete, and that the executor observes that failure before the
edit that completes the change, so a check that cannot fail never passes a wrong change.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**As it stands:**

```markdown
recognized by their fixed ends alone, whether or not they carry a version. `install-agents-file`
into a user harness directory leaves a project's copy in place; the next project install removes it.
```

**Becomes:**

```markdown
recognized by their fixed ends alone, whether or not they carry a version. A user-level install
leaves a project's copy in place; the next project install removes it.
```

**As it stands:**

```markdown
`devpro install-agents-file DIR [--harness=NAME]` installs the devpro plugin's agents file into the
directory the operator names — the harness's user harness directory or a project's own — and is the
only way the agents-file block first reaches a user harness directory. `install`
also writes it, under the same rules as `install-agents-file`, in two cases:

- for mage installed below its project root, whose agents file belongs in its harness directory,
  inside that plugin's own directory;
```

**Becomes:**

```markdown
`devpro install` writes the devpro plugin's agents file in three cases:

- on every user-level install (Deployed Surfaces, Install destination), into the harness's user
  harness directory, as the global agents file;
- for mage installed below its project root, whose agents file belongs in its harness directory,
  inside that plugin's own directory;
```

**As it stands:**

```markdown
The block names the `development` skill. `install-agents-file` installs no skill, so a
harness directory that holds only the agents file lacks the skill it names.
```

**Becomes:**

```markdown
The block names the `development` skill, which every install that writes the block also installs.
```

**As it stands:**

```markdown
takes the name that harness reads there — `CLAUDE.md` for Claude Code, `AGENTS.md` for opencode —
and nothing else is written. Mage has no user harness directory: its agents file is `CLAUDE.md`
```

**Becomes:**

```markdown
takes the name that harness reads there — `CLAUDE.md` for Claude Code, `AGENTS.md` for opencode —
and no redirect file is written. Mage has no user harness directory: its agents file is `CLAUDE.md`
```

**As it stands:**

```markdown
nothing. `install-agents-file` says so: where the run would change nothing it reports the agents
file up to date and touches no file, a backup and a redirect file included. With `--dry-run` it
prints whether the agents file, and any redirect file it would create, would be created or changed,
writes nothing and exits 0; its paths are relative to the directory named. Run from a checkout,
two writes are refused while the generator's sources carry uncommitted changes:
`install-agents-file` into a harness's user harness directory, and a project install's write of the
block into the global agents file. Where the commit state cannot be read, those writes are
refused too. No other project write is refused: the project's
`AGENTS.md` and its redirect are not, nor is `install-agents-file` into a project directory, a mage
plugin below a project included. An installed package has no uncommitted state and is not refused
(Package and Command).
```

**Becomes:**

```markdown
nothing. An install run from a checkout of this repository writes the agents file as one run from
an installed package does (Package and Command).
```

### [Install destination](PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md)

**As it stands:**

```markdown
(SPEC.md, Write Safety), and writes nothing else but the devpro tools package (Shipped files) and,
```

**Becomes:**

```markdown
(SPEC.md, Write Safety), and writes nothing else but the agents-file block in the global agents file
and its rolling backup (SPEC.md, Agents File), the devpro tools package (Shipped files) and,
```

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```markdown
`devpro install`, `devpro install-agents-file` and `devpro --version`, which install, update by
installing again, and report the version that would install, and so name the `devpro` command on
`PATH`. The `devpro` command on `PATH` never hands off to an installation's copy, and only an
```

**Becomes:**

```markdown
`devpro install` and `devpro --version`, which install, update by installing again, and report the
version that would install, and so name the `devpro` command on `PATH`. The `devpro` command on
`PATH` never hands off to an installation's copy, and only an
```

### [Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)

**As it stands:**

```markdown
The install verbs — `install` and `install-agents-file` — and the maintainer verbs exit 0 on success
```

**Becomes:**

```markdown
The `install` verb and the maintainer verbs exit 0 on success
```

**As it stands:**

```markdown
as the install verbs do. Every command that
```

**Becomes:**

```markdown
as `install` does. Every command that
```

**As it stands:**

```markdown
install …` (Deployed Surfaces). The install product is the same from a checkout or from an installed package.

The command also carries the dicing and check surface: `devpro dice`, `devpro undice`,
`devpro check-links`, `devpro check-tree`, `devpro check-plan`,
`devpro check-design` and `devpro check-roadmap` (Dicing and Checks), and the
`devpro dashboard [<project-dir>] [--port <number>]` verb — devpro's one loopback server for the
web interface: its profiler view the rendering the retired `devpro profiler serve` drove, its board
panel the board the retired `devpro kanban` served. The verbs run wherever the `devpro` command
runs, and from an installation's own copy of devpro (Deployed Surfaces, Shipped files).

A check that protects or assumes a checkout holds only when devpro runs from one. A worktree and
an editable install of a clone count as one. The devpro package installed into a Python
environment does not, wherever the environment sits, including inside another project's repository.
Run from an installed package:

- A project install writes its runner include lines for any project (Deployed
  Surfaces, Plugins).
- Installing the agents file is not refused for uncommitted changes (Agents File).

From a checkout, every one of these checks holds; the uncommitted-changes refusal there covers only
the writes Agents File names.
```

**Becomes:**

```markdown
install …` (Deployed Surfaces). The install product is the same from a checkout or from an
installed package, and no install is refused for the commit state of devpro's own sources.

The command also carries the dicing and check surface: `devpro dice`, `devpro undice`,
`devpro check-links`, `devpro check-tree`, `devpro check-plan`,
`devpro check-design` and `devpro check-roadmap` (Dicing and Checks), and the
`devpro dashboard [<project-dir>] [--port <number>]` verb — devpro's one loopback server for the
web interface: its profiler view the rendering the retired `devpro profiler serve` drove, its board
panel the board the retired `devpro kanban` served. The verbs run wherever the `devpro` command
runs, and from an installation's own copy of devpro (Deployed Surfaces, Shipped files).
```

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md)

**As it stands:**

```markdown
  - global setup: a user-level install, and `install-agents-file` for a user harness directory;
```

**Becomes:**

```markdown
  - global setup: a user-level install, which also keeps the agents-file block in the global agents
    file;
```

## ARCHITECTURE delta

### [Agents File](PROJECT_DOCS/ARCHITECTURE/agents-file.md)

**As it stands:**

```markdown
block appended instead. Every check runs before the first write. `checked_agents_file` makes the
checks of the destination and carries no commit-state check. The git-status refusal over
`devpro/` is `agents_file.refuse_uncommitted`, applied by the callers only where the destination
is the agents file in a user harness directory, so a project directory is never refused.
```

**Becomes:**

```markdown
block appended instead. Every check runs before the first write; `checked_agents_file` makes the
checks of the destination.
```

**As it stands:**

```markdown
`install` uses it in two places. For a harness-directory plugin (mage) installed below its project root,
it writes into the harness directory (`_installs_agents_file`). On every project install of a
```

**Becomes:**

```markdown
`install` uses it in three places. On a user-level install, and for a harness-directory plugin
(mage) installed below its project root, it writes into the harness directory
(`_installs_agents_file`). On every project install of a
```

**As it stands:**

```markdown
rendered definitions, so a refusal leaves the install unwritten. It calls `refuse_uncommitted` only
where the placement lands in the global agents file, so the plugin below a project and the
project's `AGENTS.md` are not refused. Where the file's text is identical to what the destination
```

**Becomes:**

```markdown
rendered definitions, so a refusal leaves the install unwritten. Where the file's text is
identical to what the destination
```

**As it stands:**

```markdown
current as `_block_plugin` reads it from its begin line (`install-agents-file` into the user harness
directory is what changes it). A block of no plugin's content matches the render's, so it is left as
```

**Becomes:**

```markdown
current as `_block_plugin` reads it from its begin line (a user-level install is what changes it).
A block of no plugin's content matches the render's, so it is left as
```

**As it stands:**

```markdown
recognized by their fixed ends, so a stamped, an unstamped and a non-version-stamped line all parse.

The `install-agents-file` verb is reached through `agents_file.preflighted_agents_file_install`, the
agents-file counterpart of the install preflight (Install, Renders and copies).
After the directory check and the git-status refusal, which applies only when
`install_target.user_dir_harnesses(directory)` names a harness (it matches absolute user harness
directories, so mage's relative `.` never matches), a first `checked_agents_file` call, which
writes nothing, yields the `path`, `destination`, `backup` and `native` of the run. Those paths,
relative to the directory, are the managed set of `preflight.run_preflighted`, whose scratch copy
takes the directory's basename. The real `install_agents_file` runs on the scratch copy with
`real_directory` set to the real directory, which `checked_agents_file` reads for the
user-harness-directory test and for the scope name the file is titled with, since a scratch copy
would answer both differently. Its outcomes are `run_preflighted`'s.
```

**Becomes:**

```markdown
recognized by their fixed ends, so a stamped, an unstamped and a non-version-stamped line all parse.

On a user-level install the harness directory is the user harness directory, so the paths of the
`checked_agents_file` call that decides the write — the global agents file and its rolling backup —
are managed under the harness directory base of the install preflight (Install, Renders and
copies), and a dry run and an up-to-date run judge the global agents file as they judge the plugin.
```

### [Install entry](PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

**As it stands:**

```markdown
install directory. `install.py` writes the agents file in the harness directory for a harness-directory
plugin whose harness directory is not the project root. A claude or opencode project install also
```

**Becomes:**

```markdown
install directory. `install.py` writes the agents file in the harness directory on a user-level
install and for a harness-directory plugin whose harness directory is not the project root. A
claude or opencode project install also
```

### [Renders and copies](PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**As it stands:**

```markdown
  — taken from that call made with `uncommitted` naming no change and returning its `paths`, so the
  check writes nothing; a path of that decision falling outside the project
```

**Becomes:**

```markdown
  — taken from that call's `paths`, so the check writes nothing; a path of that decision falling
  outside the project
```

**As it stands:**

```markdown
  user-harness-directory test and title, which `checked_agents_file` and `install_agents_file` read
  from their `real_directory` parameter. It runs inside `log.py`'s `held()`
```

**Becomes:**

```markdown
  user-harness-directory test and title, which `checked_agents_file` reads from its
  `real_directory` parameter. It runs inside `log.py`'s `held()`
```

### [Recipes](PROJECT_DOCS/ARCHITECTURE/recipes.md)

**As it stands:**

```markdown
`just dev-dashboard` reach `python3 -m devpro`; no recipe stands in front of `install` or
`install-agents-file`, which are reached as verbs of the command alone (Install, Install entry).
```

**Becomes:**

```markdown
`just dev-dashboard` reach `python3 -m devpro`; no recipe stands in front of `install`, which is
reached as a verb of the command alone (Install, Install entry).
```

### [Packaging](PROJECT_DOCS/ARCHITECTURE/packaging.md)

**As it stands:**

```markdown
  before that venv is made. With `PYTHONPATH` unset and
  `GIT_CEILING_DIRECTORIES` at that scratch directory, it checks that `devpro` imports from the
```

**Becomes:**

```markdown
  before that venv is made. With `PYTHONPATH` unset, it checks that `devpro` imports from the
```

**As it stands:**

```markdown
**The checkout premise.** devpro runs from a checkout when `PACKAGE_ROOT.parent` holds a `.git` entry: a directory in a
clone, a file in a worktree. `devpro/identity.py`'s `checkout_root` tests for it
without running a subprocess, and `REPO_ROOT` is that parent, or `None` outside a checkout.
An editable install's `PACKAGE_ROOT` is inside the clone. A wheel's, in site-packages, is not,
and `git` there would answer for the surrounding project. `PACKAGE_ROOT` and `REPO_ROOT` are
defined in `devpro/identity.py` alone.

| check | in a checkout | outside |
|---|---|---|
| `uncommitted_sources`, before an agents-file write into a user harness directory | refuses on uncommitted sources; a failed `git status` refuses with `InputError` | returns `()` without running git |
| the refused write — the no-write paths (`.claude/settings*`, `opencode.json`, `opencode.jsonc`) | refuses the install, naming each path | the same refusal; git is not run |

Only a missing premise stands a check down: in a checkout nothing changes.
```

**Becomes:**

```markdown
**No commit-state check.** No install runs `git` or asks whether devpro runs from a checkout of
this repository (SPEC.md, Package and Command).
`PACKAGE_ROOT` is defined in `devpro/identity.py` alone.
```

### [Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)

**As it stands:**

```markdown
harnesses left to the install's own resolution. The unpacked copy stands in the build product's own
directory, there to inspect, and its parent holds no `.git` entry, so by the checkout premise
(Packaging) `PACKAGE_ROOT` resolves outside any checkout: the install stages from wheel content,
as every install does (Renders and copies), and no `git` check answers for this repository.
```

**Becomes:**

```markdown
harnesses left to the install's own resolution. The unpacked copy stands in the build product's own
directory, there to inspect, and an install run from it stages from wheel content (Renders and
copies).
```

### [Repo Layout](PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```markdown
  identity.py           where the running package and its checkout sit (Packaging), the installed wrapper's path inside the plugin's install directory, and the marks by which devpro recognizes the text it wrote; it imports nothing from the package, so every module and package under `devpro/` may import it
```

**Becomes:**

```markdown
  identity.py           where the running package sits (Packaging), the installed wrapper's path inside the plugin's install directory, and the marks by which devpro recognizes the text it wrote; it imports nothing from the package, so every module and package under `devpro/` may import it
```

## Code delta

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**CODE:** In `devpro/install/install.py`, `_installs_agents_file` takes `user_level` and answers
true on a user-level install as well as for a harness-directory plugin installed below its project
root; its docstring says both. `install` passes `user_level` to it, so the existing
`checked_agents_file(harness_dir, …, real_directory=real_harness_dir)` call among its pre-write
checks and `write_agents_file` after its renders write the block into the user harness directory:
the file is named and titled as the user harness directory's, and the replacement's pass-over is
unchanged, the file lying outside the install directory. `_install_managed_paths` passes
`user_level` to the same predicate, so the paths of its `checked_agents_file` call — the agents file
and its rolling backup — are managed under the harness directory base, which on a user-level
install is the user harness directory: the preflight's scratch copy holds the file as it stands, a
dry run lists it as created or changed, and a rerun is up to date.

**TEST:**

- Changes `test_user_level_install_writes_nothing_beside_the_plugin` in
  `tests/install/test_install.py`, renamed `test_user_level_install_writes_the_agents_file_beside_the_plugin`.
  - Behavior: a user-level install writes the agents-file block into the user harness directory under
    the name the harness reads there, titled `Global` (SPEC.md, Agents File), and a rerun is up to
    date and touches nothing (SPEC.md, Write Safety).
  - Tier: integration, through `run_verb` as today.
  - Oracle: SPEC.md — the marker lines' fixed ends (`BEGIN_MARKER`, `END_MARKER` through
    `_assert_one_block`), the `CLAUDE.md` name and `Global` title from Agents File, and the
    `UP_TO_DATE` line from Write Safety.
  - Setup: the `scratch_home` fixture and its `.claude/`, as today; everything runs real.
  - Expectations: status 0; the existing assertions on the plugin's wrapper, its absent `hooks/` and
    its absent development scripts, and that the home holds `.claude` alone, stay; `.claude` holds
    `CLAUDE.md` and `skills`; `CLAUDE.md` holds one block and its first line contains `Global`. A
    second run of the same argv exits 0, prints the `UP_TO_DATE` line for `scratch_home / ".claude"`,
    and leaves `snapshot(scratch_home)` as the first run left it. The shadowing warning naming the
    plugin is expected once per run.
  - Fails on: a user-level install that writes no agents file (today's behavior); one that writes
    `AGENTS.md` or a redirect there; one that titles the file with the scratch copy's directory name;
    a managed set that omits the agents file, whose rerun creates it again and is not up to date.
  - Cost: one more in-process user-level install than today.
- No other existing test changes or becomes obsolete: no test runs `install-agents-file`.

### [Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)

**CODE:** The `install-agents-file` verb is removed. `devpro/cli.py` loses its subparser, its
`_run` branch and its mention in `build_parser`'s docstring. `devpro/__init__.py` loses its usage
line. `devpro/install/agents_file.py` loses `install_agents_file`, `preflighted_agents_file_install`,
`_refuse_unless_directory`, `_refuse_uncommitted_in_user_dir` and the imports only they used
(`run_preflighted`, `user_dir_harnesses`); its module docstring opens on the agents-file install
itself rather than the verb. `devpro/install/install_target.py` loses
`agents_file_harness`, whose one caller was the verb. `devpro/preflight.py`'s module docstring
names `install` alone. The plan carries the CONVENTIONS edit this change needs, which is not a
design delta: *Agents file changes explicitly* takes a user-level install as its adopt step and
drops its sentence on the refusal while `devpro/` has uncommitted changes.
Removal check: `git grep -n "install-agents-file\|install_agents_file\|preflighted_agents_file_install\|agents_file_harness\|_refuse_unless_directory\|_refuse_uncommitted_in_user_dir" -- . ':!rendered/' ':!ROADMAP_DESIGNS/' ':!ACTIVE_DESIGN.md'`
returns 40 lines at the tree this design is written from — `devpro/__init__.py:47`;
`devpro/cli.py:92,131,220,221,223,225,226`; `devpro/definitions/skills/guide.py:47,117,128`;
`devpro/install/agents_file.py:1,168,183,190,202,203,207,210,216,218,222`;
`devpro/install/install_target.py:191`; `devpro/preflight.py:1`;
`PROJECT_DOCS/SPEC/agents-file.md:12,16,19,40,79,84,87`;
`PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md:70`; `PROJECT_DOCS/SPEC/guide-and-readme.md:31`;
`PROJECT_DOCS/SPEC/package-and-command.md:52`; `PROJECT_DOCS/ARCHITECTURE/agents-file.md:61,73,80`;
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:152`; `PROJECT_DOCS/ARCHITECTURE/recipes.md:5`;
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md:6` — and
nothing once this design's deltas and the plan's CONVENTIONS edits have landed.

**TEST:** none. No existing test reaches the removed verb or functions (the removal check's base
answer lists no file under `tests/`), so none is expected to break; the package's done-line run
confirms it.

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md)

**CODE:** In `devpro/definitions/skills/guide.py`, the `references/installing.md` body:

- the opening's grammar sentence names `devpro install --help` alone;
- *Global setup* drops the sentence describing `devpro install-agents-file <dir>` and the sentence
  "Both verbs take `--dry-run`.", and states instead that a user-level install also keeps the
  agents-file block current in the global agents file (`~/.claude/CLAUDE.md`,
  `~/.config/opencode/AGENTS.md`) and takes `--dry-run`;
- *The agents file*'s first bullet replaces "Only `install-agents-file` into the user harness
  directory puts the block in the global agents file first." with the statement that a user-level
  install puts it there first;
- the refusal list drops its bullet on a write of the global agents file from a checkout with
  uncommitted changes or an unreadable commit state.

**TEST:** none. The rendered guide is held by the render suite's existing checks
(`test_no_prompt_repeats_a_passage`, `test_no_rendered_definition_passes_the_line_cap`), which the
package's done-line run confirms still pass; the reference renders are retaken after acceptance.

### [Packaging](PROJECT_DOCS/ARCHITECTURE/packaging.md)

**CODE:** The commit-state check is deleted whole; no install is refused for the commit state of
`devpro/`.

- `devpro/install/install.py` loses `uncommitted_sources`, the `REPO_ROOT` import, and the
  `uncommitted` parameter of `install`, `preflighted_install`, `install_for_harness` and
  `install_selected`, with every argument passing it on and the docstring sentence describing it.
- `devpro/install/agents_file.py` loses `refuse_uncommitted`, the `uncommitted` parameter of
  `checked_followed_agents_file` and its call there, the docstring clauses naming the refusal, and
  the module docstring's sentence on it; `Callable` goes from its imports where nothing else uses
  it. `install._install_managed_paths` drops the `uncommitted=lambda: ()` it passes.
- `devpro/cli.py`'s `install` branch drops the `uncommitted_sources` import and the
  `uncommitted=` arguments.
- `devpro/identity.py` loses `checkout_root` and `REPO_ROOT`, whose one reader was
  `uncommitted_sources`, and its module docstring and `devpro/__init__.py`'s module listing no
  longer say it locates the checkout.
- `devtools/scripts/check-wheel.sh`: with the package running no `git` once `uncommitted_sources`
  is gone (`git grep -n '"git"' -- devpro/` answers only `devpro/install/install.py:102` now, and
  nothing after), the ceiling guards nothing. `from_wheel` drops `GIT_CEILING_DIRECTORIES="${scratch}"`,
  and the header comment drops "GIT_CEILING_DIRECTORIES at the scratch directory" and the
  repository around the tree as something that could answer for the wheel, keeping PYTHONPATH unset
  and no bytecode written so the working tree cannot answer for it and no import leaves a
  `__pycache__` in a tree either install stages from.

Check: `git grep -n -i uncommitted -- . ':!rendered/' ':!ROADMAP_DESIGNS/' ':!ACTIVE_DESIGN.md'`
returns 57 lines at the tree this design is written from. Once this design and the plan's
CONVENTIONS edits have landed it returns only the `just tag` refusal's lines —
`devtools/scripts/tag.sh` (its comment and its error message), the `tag` recipe's note in
`justfile`, `PROJECT_DOCS/ARCHITECTURE/recipes.md` and
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md` — and the
`ROADMAP.md` ticket on `just test-changed`, which is about the working tree's paths, not this
check. `git grep -n "REPO_ROOT\|checkout_root" -- devpro` returns `devpro/identity.py:10,23` and
`devpro/install/install.py:51,100,102` now, and nothing after.

**TEST:** none. `git grep -n -i "uncommitted\|REPO_ROOT\|checkout_root" -- tests` returns nothing:
no test passes `uncommitted=`, fakes the reader or pins the refusal, so none is expected to break;
the package's done-line run confirms it. No test reaches the branch of
`checked_followed_agents_file` that keeps the block in the global agents file
(`devpro/install/agents_file.py:402`), so a refusal left there is caught by the Check's
`git grep -i uncommitted`, not by the suite.

### [Recipes](PROJECT_DOCS/ARCHITECTURE/recipes.md)

**CODE:** `devtools/scripts/tag.sh`'s header comment stops citing `install.uncommitted_sources`:
it says the script refuses while `devpro/` is uncommitted, because a tag names a commit whose own
files carry its version, and prints the `git status --porcelain` lines that show it. The refusal
itself is unchanged, and the leaf stays true.

**TEST:** none. A comment changes; no test reads it.

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**CODE:** In `devpro/definitions/skills/development/skill.py`, *Dispatchability* gains this bullet
directly before the done-line bullet ("its done-line names, from the project's runner targets, …"),
its neighbor in subject: both govern the checks that show a package's change, and this one orders
an observation before the done-line's run, while the package's change is still incomplete. The
skill's process for the main session stays one development process, as the map states:

```markdown
- each check command it names for new behavior states the failure it gives once enough of the
  change stands that it cannot fail trivially — such as on a missing file or function — and the
  package requires that failure observed before the edit that completes the change. *Purpose:* a
  check that cannot fail reports success on a wrong change;
```

The done-line bullet's run is then marked as not that observation. As it stands:

```markdown
  check), run once, at the package's end; the package is done when that run passes, or fails only
```

Becomes:

```markdown
  check), run once, at the package's end, apart from observing the failure the bullet above
  requires; the package is done when that run passes, or fails only
```

The architect and prompt-engineer definitions are unchanged. The plan carries the CONVENTIONS edit
this change needs, which is not a design delta: *Evidence commands run before they ship* is
deleted, with its entries in `CONVENTIONS/entry-point.md` and `planning-and-execution/index.md`.

**TEST:** none. The bullet is instruction text for a model; a test pinning it would fail only on
its wording. The render suite's existing checks (`test_no_prompt_repeats_a_passage`,
`test_no_rendered_definition_passes_the_line_cap`) hold the rendered skill, and the package's
done-line run confirms they still pass; the reference renders are retaken after acceptance.
