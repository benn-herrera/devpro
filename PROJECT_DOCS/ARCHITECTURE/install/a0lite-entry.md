# a0lite entry

`devpro/harnesses/resources/a0lite/extensions/devpro.py` is a0lite's plugin entry (SPEC.md,
Deployed Surfaces, Shipped files): a harness resource, copied to `<install-dir>/extensions/devpro.py`
as it stands and never rendered, carrying its `!INSTALLED! … devpro` banner as a comment in its
first ten lines. a0lite imports it once per process, at start or `/reload`, once the project folder
is trusted. It keeps a0lite's rules for an extension file: it registers its hooks and its tool at
import and does nothing else there, and writes to the user through `core.ui.write` alone, each
message opening `devpro: `. It
imports a0lite (`core`, `extensions`), the standard library, and two modules of the devpro copy the
install ships in the plugin's `tools/devpro/`, `profiler/address.py` and `profiler/values.py`, both
standard library alone, by relative import: a0lite mounts each plugin folder as the package
`plugins.<author>.<repo>` (`core/extensions.py`'s `package()`), so `..tools.devpro.profiler` is the
installed copy the plugin's own wrapper runs, and no constant those modules hold is restated here
and no import path is altered. No other devpro module is imported: the rest import `devpro.*`
absolutely, which resolves nowhere in a0lite's process. It runs devpro only as the installation's
wrapper, `<plugin>/tools/devpro.sh`, in a subprocess (*The capture*, below). It finds the plugin from its own path: the plugin folder is the parent of its `extensions/`
directory, and that folder's name is the plugin's name, the `<plugin>` of every reference the
rendered set spells.

**The agent section.** A hook `@after("extensions.agent.sections")` reads `devpro.agent` from
`core.config.load()`, the process's merged settings, into which a launch's `--config` merges its
JSON object for that process alone. Where the key is absent it adds nothing. Where it holds
`<plugin>-<name>`, the hook reads the one file `<name>.md` below the plugin's `agents/` — searched
recursively, as the agent kind's output path `agents/<folder>/<name>.md` allows — drops its
frontmatter, every line through the second `---` line, and sets `call.result["devpro-agent"]` to the
rest, which a0lite wraps as a `<devpro-agent>` section of the system prompt. A value without the
prefix, or one naming no file or more than one, raises from the hook, naming the value and the
agents directory: a0lite catches no exception a hook raises, so the child's first request fails
before the model is asked anything. a0lite builds the system prompt again on a compaction, so the
section outlives one.

**The skill reload.** A hook `@after("extensions.compact.summary")` runs while the conversation
being compacted is still `extensions.agent.messages`. Where any message but the system message
(`role` `system`), read as its JSON text, names `skills/development/SKILL.md`, it appends that
file's text below the plugin folder, frontmatter dropped, to the summary, after one sentence saying
the `development` skill was in force before the compaction and is restated below. The system
message is not read: its skill listing names every skill's path, so it would match every
compaction. It catches every failure of its own — an unreadable file, a
message of an unexpected shape — names it on stderr through `core.ui.write(..., error=True)` and
returns the summary unchanged, since an exception there would fail the compaction.

**The dispatch tool.** `extensions.tools.tool` registers `dispatch`, its parameters `agent` and
`brief`, both required strings, `model`, a string, and `background`, a boolean; its description
states the form each takes. A call is judged before anything runs. The brief's first non-blank
line must be a header line, read by `values.first_line` and `values.header_line_target`, the
pattern the captures and the claude gate read. The agent must name one file below `agents/`,
found by the agent section's own lookup, one function the hook and the tool both call. The model, where given, must hold
a `/` with text on either side. Where the header line yields a target, the tool runs the installed
wrapper as `profiler gate a0lite --target <target>` in a worker thread, before it generates the
dispatch's id or records or reports anything. The gate applies the claude gate's package-target rule
to the active plan's status table: a package ID or one of `design`, `plan` and `no-doc-or-ticket`
passes, and any other target is refused, naming the target, the accepted form and the valid
targets. It judges no description. The entry imports no devpro module for this check: the wrapper
runs it in its own process. A target refusal joins every other failure of the call. A gate that
cannot start, runs past the bound or returns a failure is a refusal too, naming the gate's failure.
A call that fails any of these returns `Result(<refusal>, ok=False)`, naming each failure and the
accepted form, and starts, records and reports nothing.

Otherwise the tool generates the dispatch's id, a hex token unique to the dispatch, then records
the launch (*The capture*) and reports the running set (*The bridge*). Then it takes the lowest
terminal session number above every number `extensions.terminal.shells` holds and calls
`extensions.terminal.terminal(command=..., session=<number>, background=<background>)` with it,
nothing awaited between the two: a0lite runs every tool call of one reply at once, and the terminal
function enters a new session's shell in `shells` before its first await, so each dispatch runs in
a fresh bash of its own, in the session's working directory, never in a session the model's own
commands or another dispatch use. Since the call is the terminal tool's own function, the shell,
the background flag, the status line's count, `/terminals` and an interrupt's Ctrl+C apply to the
child as to any command the model runs, and a dispatch in the background gets the completion
message `extensions.background` gives. A foreground dispatch that outlasts the call gets none: the
terminal call sets a shell's background flag from its own `background` alone. The command is
`$A0LITE --session= --config=<settings> message --wait <brief>`, where `<settings>` is the JSON
object `{"devpro":{"agent":<agent>}}`, holding `"provider"` and `"model"` beside `"devpro"`, split at
the model's first `/`, where a model is given; the settings and the brief are each shell-quoted
(`shlex.quote`), so no scratch file is written and nothing in the brief runs as shell. The tool
returns the terminal call's result, its text opening with the terminal session's number, so a
dispatch still running is waited on, read or ended through the terminal tool by that number. A
step's title (`@after("extensions.tools.title")`) is the agent and the header line, never the
brief.

**The end of a dispatch.** A dispatch ends when its terminal session's command does: `Shell.busy`
false or `Shell.exited()` not None, the states `extensions.background.ended`
reads; or when its shell is gone from `extensions.terminal.shells`, as `/terminals kill` leaves it.
Where that holds as the terminal call returns, the tool records the end and reports before it
returns. That is the case for a foreground dispatch that finished inside the call. In every other
case — a dispatch in the background, one still running when the call hands back, one an interrupt
or a failed launch cut off — a task started through `extensions.chat.start` checks the shell every
half second, as `extensions.background.wake` does, and records the end and reports once it holds.
The task reads the shell's state alone and takes none of its output, which the terminal tool and
the background message hand the model. `extensions.chat.end` cancels that task at exit and before
`/reload`, which keeps the process, so a hook `@after("extensions.chat.end")`, the place a0lite
names for releasing what outlives a turn, records the end of every dispatch whose end no run has
begun to record, and then, where it recorded any, reports an empty running set once. It runs the
wrapper and posts synchronously, since no event loop runs there, and raises nothing. A dispatch is
pending from before its launch is recorded until its end's run begins, so exactly one of the tool,
the task and the hook records and reports its end.

**The bridge.** After each launch and each end the entry reports the session's running set
([the agents column](../harness-profiler/the-agents-column.md#the-agents-column), *The a0lite
bridge*), each report from the tool or its end task posted by a task started through
`extensions.chat.start`, which the tool does not await; the end hook posts its one report
synchronously.

**The capture.** The launch and the end are recorded by running the installed wrapper,
`<plugin>/tools/devpro.sh profiler dispatch a0lite start|end ...`
([the a0lite capture](../harness-profiler/the-a0lite-capture.md#the-a0lite-capture)), through one
function that runs it with `subprocess.run` under a time bound, which the tool and its end task call
in a worker thread (`asyncio.to_thread`) and the end hook calls directly: its `--session` the session's id the bridge reports, so the store
and the card's session page are one, its `--agent` the call's `agent`, and its `--target` the
header line's target. Its stdout is discarded, and its stderr, where it writes any, goes
to `core.ui.write(..., error=True)`; a wrapper that cannot be started is named the same way. The
tool awaits the launch's run before it starts the child, so the record and the note stand before
the child runs, and awaits the end's run before it reports the end. A run that outlasts the bound is
killed and named the same way. A failed run leaves the dispatch running and never fails the tool
call.

**What it does not do.** It registers no command and no hook on `tools.invoke`, and records nothing
of a session but its dispatches. It holds no copy of a definition's text; the bodies it reads are
the rendered files beside it.

**The host as tested.** The entry is tested against the pinned real a0lite the `dev` group carries
(Recipes), never against a stand-in for `core.extensions`; the only stand-in its tests use is the
model provider a0lite calls over HTTP.
