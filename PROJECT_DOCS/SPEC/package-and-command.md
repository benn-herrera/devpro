# Package and Command

The devpro package installs on Python 3.11 or later, with no third-party runtime dependency. It has
three install sources: the README's line, the repository's unpinned git URL
`git+https://github.com/benn-herrera/devpro`; a release tag's git URL; or a built wheel. No package
index publishes it. A Homebrew tap is a distribution channel for that release archive, not a
package index.

The installed package provides the `devpro` command. `python3 -m devpro` is the same command:
both print the same `--help`, and the same arguments under the same Python install the same
product, byte for byte: the interpreter the installation's wrapper records is the one value that
varies with the Python running the install (Deployed Surfaces, Shipped files).

Three maintainer verbs — `dev-render`, `render-agents-file` and `harness` — exist only where the
environment variable `DEVPRO_DEV` is `1`. Elsewhere they are absent from `--help` and refused as an
invalid choice, as any verb the command does not have is; no README, guide or installed definition
names them.

**Output levels.** Every line the command prints, apart from those this paragraph ends by naming,
has a level: `debug`, `info`, `warning`, `error` or `fatal`. A `warning` is a finding about what the
verb examined, which the run proceeds past, such as a breach line or a broken link. An `error` says
the verb could not do what it was asked, such as a refusal, a usage error the verb reports itself,
or a file it cannot read or write. A verb that catches a failure of its own and reports it, as the
profiler's hook subcommands do, reports it as an `error`. A `fatal` reports a failure of devpro
itself that escapes the verb: the run prints the line `fatal: <failure>`, then the failure's
traceback, and exits 1. Here and wherever a line names a failure as `<failure>`, it is the error's
type name, `: ` and its text, as in `RuntimeError: boom`. An `info` line is anything else the
command prints: a result, a summary or progress. A `debug` line is one the command records in the log
and never prints, such as a server's request line. `info` lines go to stdout, and `warning`, `error`
and `fatal` lines go to stderr. A run that serves a harness hook — `devpro profiler capture`,
`devpro profiler gate` and `devpro profiler report` — prints every line to stderr, because the hook's
host reads its stdout. The command's help and `--version` text, the usage message it prints when its
arguments cannot be parsed, and the refusal of a Python below 3.11 have no level.

**The log.** Where the environment variable `DEVPRO_LOG` names a file, each run also appends every
line it has a level for to that file, `debug` lines included. The file is created if absent, and
holds one JSON object per line, in the order the lines were produced, with these members:

- `time`: when the line was produced, in UTC, as ISO 8601 with milliseconds and a `Z` suffix;
- `level`: one of `debug`, `info`, `warning`, `error` and `fatal`;
- `pid`: the process id of the run;
- `source`: the part of devpro that produced the line;
- `message`: the line as printed, without its final newline. A `fatal` record's message is its
  `fatal: <failure>` line alone;
- `traceback`: on a `fatal` record alone, the traceback the run printed after that line.

What the command prints is the same with `DEVPRO_LOG` set or unset. Concurrent runs that share the
file, as hooks do, each append whole lines. A file that cannot be opened or written is reported
once on stderr, as the `warning` `cannot write the log: <file>: <reason>`. The run continues without
the log, and its output and exit status are otherwise unchanged.

The install verbs — `install` and `install-agents-file` — and the maintainer verbs exit 0 on success
and 2 on a refusal or an operating-system failure, printing `error: <message>` on stderr; the dicing and check verbs of Dicing and Checks exit 0, 1 and 2 as that section
states; the `dashboard` verb exits 0 whenever it ends a server that was serving — an interrupt and
the page's stop alike — and 2 on a refusal before it serves, printing `error: <message>` on stderr
as the install verbs do. Every command that
takes components takes them as `--components=CSV`, with the default
Deployed Surfaces, Plugins states.

devpro also runs from a checkout of this repository, as `PYTHONPATH=<clone> python3 -m devpro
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
