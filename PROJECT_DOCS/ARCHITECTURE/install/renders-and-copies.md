# Renders and copies

An install renders every definition its plugin ships — for a skill, its skill entry file and then
each supporting file it lists — and every harness-rendered file whose owner ships (the plugin
manifest and `.mcp.json` under claude and mage, `registry.json` under opencode), replaces
the destination of each `SHIPPED_PACKAGES` row whose owner ships whole with a copy — copies each
harness resource the installing harness ships into the install directory as it stands — bar a
guardrail script whose probe fails (below) — and writes the rendered definitions. The fresh tree is
made in one step: after every check and before the first write, the install removes the install
directory's contents — every file and subdirectory below it, whatever wrote them — save the two
pass-overs it takes by path, never by content: on a re-entry run, the devpro copy's own files under
`tools/devpro/` — the set its `SHIPPED_PACKAGES` row stages — and the wrapper `tools/devpro.sh`
stand while everything else inside the copy's tree, stale bytecode included, goes; and the agents
file's path stands where it sits inside the install directory (mage). Then the copies, the
resources and the renders fill the emptied directory. Nothing inside the install directory is read
to decide its fate: no generated banner, no installed header, no ownership marker gates a write or
a removal, no stale list is kept, no removal is exempt and no file is judged ours or foreign — the
install directory is the plugin's own, and what a consumer left inside it goes with the tree. A
user-level install's product is the plugin's definitions, the harness-rendered files, the devpro
tools package and, under opencode, the entry and the guardrail resource beside it, each rewritten
by the run that ships it. The install directory is refused where it is a symlink, beside the devpro
copy's own symlink refusal — both decided on the real paths, before anything is written — for the
same hazard: the replacement would clear and write through the link into whatever it names. Every
definition is rendered before the first write.

Both staging paths stage from the built wheel: the package copy writes the files the running
package holds, and the harness resource copy copies its files as the resource trees stand. The
wheel's content, once built, is what a consumer install writes: it is the install's whole file set,
and the build is the one filter over it — `.dist-info/RECORD` that content's manifest, and
`just check-wheel` holds the declared package data equal to the tree and fails on any of this
repository's own project documents in the wheel (Packaging). An install run from a checkout
(`PYTHONPATH=<clone>`) has no build under it and stages the clone's tree as it stands. Every copy writes each file with the mode the process umask gives a new file plus the source's
execute bits.

A copied file outside the devpro copy (`tools/devpro/`, copied byte-verbatim) takes the installed
banner when its suffix is in `STAMPED_SUFFIXES` (`.py`, `.sh`, `.mk`, `.just`) or its name
is in `STAMPED_NAMES`; `stamped` places the banner below a shebang. Any other file — a package's
`.gitignore`
among them — is copied byte-verbatim.

The development scripts package, `devpro/development-tools/`, takes the same package copy and adds
no code path: one row, `("development-tools", DEVELOPMENT_SCRIPTS_PACKAGE, "development")`, in
`SHIPPED_PACKAGES`. Its one file, `cold-read.sh`, is stamped by suffix and keeps its execute bits under the umask's
mode, and the package is replaced whole. It is one script for both harnesses, never rendered. It
finds its harness by name, from the nearest ancestor of its own resolved path called `.claude` or
`.opencode`. Under claude its run directory stays empty and the plugin loads by `--plugin-dir`, from
the nearest ancestor holding `.claude-plugin/`; under opencode it finds the nearest ancestor holding
`registry.json`, reads the named agent's record there with `python3 -I`'s `json` module, never by
matching the JSON text, and composes the run directory's agent file, `.opencode/agents/<plugin>-<name>.md`:
frontmatter holding the record's description, its model where present, the mode and
`permission: "*": deny`, then the body file with its banner lines stripped. It restates the two
directory names and the instruction names. Mage's install of the devpro plugin ships the
file too, since `development` ships there, and there it refuses.

**The scratch directory.** A project install of a nested plugin — claude's, or opencode's — prepares
the project's scratch directory for the work the hooks and the agents write into it: it creates
`.devpro-temp/` under the project root when it is missing, and writes `.devpro-temp/.gitignore`
holding the one line `*` where the directory holds no such file, so the directory ignores itself and
the project's own `.gitignore` is never read or written. A `.gitignore` the directory already holds
is left as it stands, whatever it holds. The preparation is the install's and not the runner file's:
an install whose runner file already holds every include line it writes still prepares, and its
idempotence is what leaves a prepared directory as it stands. A mage install and a user-level install prepare
neither: `_is_project_install_of_a_nested_plugin` excludes both, so neither creates the directory
nor writes its `.gitignore`.

The devpro tools package takes the same package copy for its two rows — `runner-snippets` to
`tools/runner-snippets/`, and the running package, `PACKAGE_ROOT` — the wheel content the run
stages from — to `tools/devpro/` unstamped — and adds one written file, the wrapper `tools/devpro.sh`: a bash
script carrying the installed banner below its shebang, holding the path of the running
interpreter's base executable — the Python a virtual environment was made from, where the install
runs in one — and running the copy as SPEC.md, Shipped files states. A changed interpreter path is
a changed file to the preflight's comparison, as any other. The version change the install report
names is read from the replaced copy's `tools/devpro/__init__.py` and the running package's
`__version__`.

**Re-entry.** An install whose devpro-copy destination resolves to the package it runs from
(`is_the_running_copy`) is a re-entry run — an install from an installation's own copy into the
installation holding it — and it passes over that copy and the wrapper that runs it: the wholesale
replacement removes everything below the install directory except the copy's own files — the set
its `SHIPPED_PACKAGES` row stages — and the wrapper, everything else inside the copy's tree going
with the tree; the copy's
`SHIPPED_PACKAGES` row is dropped before the copies are built, the wrapper's write is skipped, and
the sentence naming the copy's destination in the report is skipped with it, so neither passed-over
path is written or reported and the copy the run executes from stays whole. Everything else the
install does, it does as any install does. A symlinked copy destination refuses the install before
either read (`_refuse_symlinked_copy`): the pass-over reads that destination resolved and the copy
writes it as it resolves, so a link there would let the two passed-over paths be cleared and
rewritten through it.

The harness resource copy borrows nothing from the package path:
`harness_resource_copies` reads `resources/<harness>/` — the wheel's own copy of it — and writes
each file into the install
directory with `copyfile` and `copymode`, so it lands as the harness ships it — no suffix is
stamped, whatever the file's type, and an installed banner a file already holds travels with it as
the file's own text. No harness's list reaches another harness's resources: opencode's capture is its
plugin's own, and `_CROSS_HARNESS_SOURCES` is gone with the profiler payload's cross-harness entry.
A guardrail script is the exception to copying every file: it joins the
copies only when the probe below passes; its registration joins the rendered definitions on every
install, and the tuning table `tuning.md` is written at ROOT's root beside them. An
opencode user-level install's resource copies are the harness's entry (`Harness.entry_resource`,
opencode's `index.ts`) and the guardrail resource beside it: the plugin cannot register without the
entry, and the entry imports the guardrail only where `guardrail.ts` stands beside it — the
guardrail running at user level through the entry, as it does in a project. The harness resources join the same `copies` list as the packages', and the install report counts
them. What stands is only what this release ships — nothing is retired by name and no destination
is cleared apart from the replacement. The changing install's report does not enumerate removals;
the dry run is the enumeration surface.

**Preflight.** Both routes into the install, `install_selected`'s loop and the CLI's single-harness
path, reach `install.preflighted_install` through `install.install_for_harness`. `preflighted_install`
runs the unchanged install into a scratch copy of the paths it manages and compares the
scratch copy with the real paths (`devpro/preflight.py`). The install decides what is written,
run where its writes cannot reach the real paths; `_install_managed_paths` is a hand-kept list of
where it may write and remove. Nothing recorded from an earlier install takes
part.

- **The managed set** (`_install_managed_paths`) is named from what the install writes by, never from
  a listing of a directory, which in a user harness directory holds the operator's own trees. The
  bases are the project root, the harness directory, the install directory and the harness's user
  harness directory, the install directory keeping its position below the harness directory. Under
  the user harness directory, on a claude or opencode project install: the paths of the
  `checked_followed_agents_file` decision that fall outside the project (Agents File, Placement).
  Under the harness directory: where
  the run writes an agents file, the `paths` of the `checked_agents_file` call made to decide that,
  writing nothing. Under the install directory: the install directory managed whole — the managed set is every entry
  below it, the re-entry pass-over trees and, under mage, the agents file's path among them, each
  staged as it stands, a link staged as the link it is and never followed — so the scratch run's
  replacement meets what the real tree holds, passes over what it passes over, and the comparison
  reads the removals it makes against that whole staging. The bases outside the install directory
  keep the managed paths they name — the runner file and the runner-file names, the scratch
  directory's `.gitignore`, the agents files, the stores' rename pairs — so every write outside the
  replacement stays predicted. Under the project root, on a project install of a nested plugin
  (`_is_project_install_of_a_nested_plugin`), never on a mage or a user-level install: the justfile
  and Makefile names, and `.devpro-temp/.gitignore`, the file the installation prepares
  (The scratch directory). That file is managed, not left to the preparation alone, so the scratch
  copy holds it where the project does: a run that finds it standing writes nothing there and the
  up-to-date judgment holds. Beyond that file and the stores' rename pairs, nothing inside the scratch
  directory is managed, and the comparison does not read what else the project holds there. Also under the
  project root, on the same condition: every path of the `checked_followed_agents_file` decision that
  falls inside the
  project — the project's `AGENTS.md` among them
  — taken from that call's `paths`, so the check writes nothing; a path of that decision falling
  outside the project
  is managed under the user harness directory instead, as above. The project's
  own settings files are not named: no install writes one.
- **The scratch copy** (`preflight.preflight`) lives in a `tempfile.TemporaryDirectory`, each
  managed path at its position below its base. A base nested in another keeps its position below the outer
  one.
- **The run** calls `install` on the scratch copy with `real_harness_dir` and `real_project` naming
  the real paths, because two decisions compare a written path with a fixed location and a
  scratch copy would decide them differently: whether the harness directory is user-level, and the
  agents file's
  user-harness-directory test and title, which `checked_agents_file` reads from its
  `real_directory` parameter. It runs inside `log.py`'s `held()`
  ([Logging](../../../PROJECT_DOCS/ARCHITECTURE/logging.md)), so none of its records reaches the
  console. Each held record is logged again at `DEBUG` as it stands. What the install leaves alone
  or skips, a held `WARNING`-and-above record, is also logged again at its own level, each scratch
  base replaced by the real one, on the up-to-date and dry-run outcomes. An `InputError` or `OSError` from the scratch copy or the run is raised as an
  `InputError` with each scratch base replaced by the real one, so no refusal and no printed path
  names the scratch copy.
- **The comparison** is of files and of the directories the run removes. A file in the scratch copy
  only is created, in the real paths only is removed, and in both is changed when
  `filecmp.cmp(shallow=False)` is false or `stat.S_IMODE` differs. A directory the run made is the
  files it holds, named by them alone. A directory in the scratch copy before the run
  and gone after it is removed, and a store the install renamed reads as its old directory removed and each of its files created under the new name, the new directory named by its files alone. The scratch
  copy never creates a directory the real tree does not hold: the run makes it, and the files the
  run writes there are what the comparison reads.
- **The outcome** (`run_preflighted`): with no difference it returns before the real install, and
  with `--dry-run` it prints the comparison and the
  captured reports, then returns. Otherwise the real install runs as `install` always has.
- **Obstacles.** A regular file where a directory on the way to a managed path should be
  (`.opencode` as a file) is copied in the directory's place (`_copy_managed`), so the scratch
  install meets the obstacle the real one does.

**No tool install.** `install` runs no shipped package's script and takes no callable for one. The
install manages no dependencies across
packages, and needs no network.

**The user-level plugin refusal.** Among `install`'s pre-write checks, a project install of a
nested plugin (`_is_project_install_of_a_nested_plugin`) is refused with an `InputError`
(`_refuse_beside_user_level_plugin`) where a user-level plugin is present (SPEC.md, Deployed
Surfaces, Install destination): each `harness_files` entry with no `owner` stands at
`<user_harness_dir>/<plugin_dir>`, carrying its marker (`_is_our_harness_file`). A component's own
file, such as `.mcp.json`, is not read. The check reads the operator's real home, not the
preflight's scratch copy, so a dry run reports the refusal as a real run does.

**Shadow report and reload sentence.** The last two steps of `install`: on a user-level install,
for a harness whose `user_plugin_shadows` is set — claude alone, the one whose user-level plugin
loads in place of a project's of its name — `_report_shadowing` reports through
`report_left_alone` that it takes precedence over every project's copy, so its `WARNING` record
reaches the up-to-date and dry-run outcomes; and `reload_rule`. `Harness.reload_rule`, where
non-empty, is printed to stdout after the writes; an up-to-date run returns at the preflight before
the real install and prints none.

