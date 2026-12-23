# Uninstall

`devpro uninstall TARGET [--harness=NAME] [--subdir=DIR] [--dry-run]` removes the devpro
installations standing at TARGET: the installed trees are what it acts on. For each supported
harness it resolves the harness directory, the project root and the install directory as Install
destination states for an install of that harness into TARGET, with `--subdir` as given. A harness
has an **installed tree** there where its install directory holds the harness-rendered file every
install of the plugin writes, carrying its ownership marker (Installed tree) — the plugin manifest
under claude and mage, `registry.json` under opencode, `plugin.json` under a0lite — or where its
install directory is a symlink, which is refused below. It uninstalls each harness that has an installed tree, in name
order, each as its own uninstall: the run stops at the first refusal, naming the harness that
refused, and earlier harnesses' uninstalls stand, as an install's loop does. `--harness` narrows the
run to that harness. An uninstall whose target is the home directory, or would put a0lite's
harness directory at or inside `~/.a0lite`, finds no a0lite tree there, a0lite taking no install
there, and uninstalls the other harnesses' trees it finds; with `--harness=a0lite` it reports
`not installed: <target> — nothing removed`.

Each harness's uninstall removes two things and nothing else:

- the install directory, whole — every file and directory below it, whatever wrote them, and the
  directory itself — save, where they sit inside the install directory (mage), the agents file the
  install writes there and its rolling backup, which stay, with the directories that hold them;
- the agents-file block from the agents file the install writes (Agents File): the project's
  `AGENTS.md` on a project install of a nested plugin, the global agents file on a user-level
  install, and under mage the `CLAUDE.md` in the plugin's directory. Only the block goes, its marker
  lines included: every other byte of the file
  stays, one rolling backup is made beside it, and the file stays even if emptied. A block that an
  installed tree of another harness, left standing after the run, keeps in the same file — the
  project's `AGENTS.md` that every project install of a nested plugin shares — stays with that tree.

It leaves everything else an install wrote or prepared: the redirect file, the runner include lines
and a runner file an install created (a line does nothing where its snippets are absent; Plugins),
the scratch directory and everything in it, earlier rolling backups, and the hook entries
`profiler init` wrote into a settings file.

Within a harness's uninstall every check runs before the first removal, and a refusal removes
nothing there. It is refused, naming the path, before any harness is judged: where TARGET is not an
existing directory, with the unexpanded-`~` hint, and where `--subdir` leaves it, as Install
destination refuses them; and where TARGET is the running devpro package's source or inside it,
whose files it would remove. A harness's uninstall is refused, naming the path: where the install
directory is a symlink; where the agents file's marker lines are not one ordered pair; and where it
runs from the
installation's own copy of devpro, which it would remove — that refusal says to run the `devpro`
command on `PATH` (Shipped files). A project uninstall runs beside a user-level install of the
plugin: it is how a project's installation is superseded by the user-level one.

A run with no installed tree to act on reports it, exits 0 and touches nothing, so uninstalling twice
changes nothing: `not installed: <target> — nothing removed`, or with `--harness`
`not installed: <harness-dir> — nothing removed`. `--dry-run` writes nothing and prints what the uninstall would change, grouped and
named as an install's dry run prints them (Write Safety). The verb exits as Package and Command
states.
