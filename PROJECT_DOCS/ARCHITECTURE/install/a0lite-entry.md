# a0lite entry

`devpro/harnesses/resources/a0lite/extensions/devpro.py` is a0lite's plugin entry (SPEC.md,
Deployed Surfaces, Shipped files): a harness resource, copied to `<install-dir>/extensions/devpro.py`
as it stands and never rendered, carrying its `!INSTALLED! … devpro` banner as a comment in its
first ten lines. a0lite imports it once per process, at start or `/reload`, once the project folder
is trusted. It keeps a0lite's rules for an extension file: it registers its hooks, its tool and its command
at import and does nothing else there, and writes to the user through `core.ui.write` alone, each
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
frontmatter as a0lite reads it, a leading `---` block alone (`extensions/skills.py`'s `frontmatter`), and sets `call.result["devpro-agent"]` to the
rest, which a0lite wraps as a `<devpro-agent>` section of the system prompt. A value without the
prefix, or one naming no file or more than one, raises from the hook, naming the value and the
agents directory: a0lite catches no exception a hook raises, so the child's first request fails
before the model is asked anything. a0lite builds the system prompt again on a compaction, so the
section outlives one.

**The child's id.** A hook `@before("extensions.chat.new")`, the function a0lite opens a
session's first chat with, reads `devpro.dispatch` through the one function the agent section reads
`devpro.agent` with, which raises, naming it, where the `devpro` setting is not an object, so a
malformed setting fails the child at its first chat. Where the key
holds a value and the call names no id, the hook names that value as the chat's id. A session
serves under its chat's id (`extensions/session.py`'s `serve`), so a dispatched child's
`A0LITE_SESSION`, its store and its page are its dispatch's id. A value that is not a nonempty
string of letters and digits, the form a0lite holds a chat id to, raises, naming the value, and the
child fails before its model is asked anything. Where the key is absent the hook does nothing.
a0lite's `--chat=<id>` cannot serve here: it opens a chat saved under that id and fails the launch
where none is (`extensions/chat.py`'s `load`).

**The skill command.** `core.commands.command` registers `skill`, so a session takes
`/skill <name>`. `<name>` is the `title` of a skill in `extensions.skills.skills`, a registry keyed by
folder name, so the lookup searches titles: the registry a0lite fills at boot and lists in the system
prompt, whose titles for the plugin's skills are the reference `<plugin>-<name>`. The
command reads that skill's `SKILL.md`, drops its frontmatter as the agent section does, and hands
the model one text part through `agent.attach`: the marker line `devpro-skill-loaded: <path>`,
`<path>` the file's path as the registry holds it, a blank line, then the text. It then records the
load (*The session's records*) and writes one line through `core.ui.write`, `devpro: loaded skill ` and the
skill's name, the one line a run from a shell prints (`extensions/session.py`'s `capture` hands a
socket command's writes back to the shell that sent it); neither the marker line nor the text is
written, so a load from the model's shell hands the model the skill once, as the attachment. A name no registered skill
carries, or more than one carries, raises, naming it, before anything is attached or recorded:
a0lite writes the error, and a run from a shell exits 1 (`extensions/session.py`'s `receive`). Where no session serves (`extensions.session.server` is
None), as for a one-shot `a0lite skill <name>` outside a session, it raises, naming that, and loads
nothing. The
model runs the command as `$A0LITE skill <name>`: `A0LITE_SESSION`, set in every shell the session's
terminal opens, routes it to the running session (`extensions/session.py`'s `launch`), so the
attachment joins that session's conversation behind the results of the tools running, as
`/image`'s does. A hook `@after("extensions.agent.sections")` appends to the `skills` section one
sentence telling the model to load a skill by running `$A0LITE skill <name>` from its shell rather
than reading its file, a skill loaded so staying in force after a compaction; where a0lite lists no
skill there is no `skills` section, and it adds none.

**The skill restatement.** A hook `@after("extensions.compact.summary")` runs while the
conversation being compacted is still `extensions.agent.messages`. It reads each message whose
`role` is `user`, the role a0lite gives an attachment and the summary that replaces a compacted
conversation, each text line of its content, and takes each line that is exactly a marker line
naming the `SKILL.md` path of a skill in the registry. For each distinct path, in the order its
first marker line stands, it appends to the summary that marker line, a blank line and the file's
text read afresh, frontmatter dropped, after one sentence saying the skills below were loaded before
the compaction and are restated. The restated marker line stands in the summary, a `user` message of
the conversation that follows, so the next compaction finds it again. The system message, the
assistant's messages and the tools' results are not read: the system prompt lists every skill's
path, and a tool result quoting a marker line, a file the model read, is no load. A skill whose file
cannot be read or stripped is named on stderr through `core.ui.write(..., error=True)` and left out alone; any other
failure of its own is named the same way and returns the summary unchanged, since an exception
there would fail the compaction.

**The dispatch tool.** `extensions.tools.tool` registers `dispatch`, its parameters `agent` and
`brief`, both required strings, `model`, a string, and `background`, a boolean defaulting to true;
its description states the form each takes. A call is judged before anything runs. The brief's first non-blank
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

Otherwise the tool generates the dispatch's id, a fresh a0lite chat id (`extensions.chat.identifier`), then records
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
object `{"devpro":{"agent":<agent>,"dispatch":<id>}}`, `<id>` the dispatch's id (*The child's id*),
holding `"provider"` and `"model"` beside `"devpro"`, split at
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
header line's target. Its stdout is discarded. A run that exits nonzero is named through
`core.ui.write(..., error=True)` with what was not recorded and the exit status, followed by its
first stderr line where it writes one; a run that exits 0 writes its stderr's lines there; a wrapper
that cannot be started is named the same way. Every line naming a record not written ends `; the
session is unaffected`. The
tool awaits the launch's run before it starts the child, so the record and the note stand before
the child runs, and awaits the end's run before it reports the end. A run that outlasts the bound is
killed and named the same way. A failed run leaves the dispatch running and never fails the tool
call.

**The session's records.** Every other record runs the installed wrapper as
`<plugin>/tools/devpro.sh profiler capture a0lite` through the same function, with one hook payload
in the claude capture's form on its stdin, `session_id` the session's id the bridge reports and
`cwd` the working directory
([the a0lite capture](../harness-profiler/the-a0lite-capture.md#the-a0lite-capture)):

- the session's start: `SessionStart`, its `model` `<provider>/<model id>` as `extensions.llm.current`
  names them, and no model where none is set, from a hook `@after("extensions.session.serve")`, once
  per process, where the session begins serving, before its first input or turn;
- each tool call: hooks `@before` and `@after("extensions.tools.invoke")`, the first stamping the
  start in `call._extras`, the second reading the tool, its arguments and its result or exception.
  The payload is `PostToolUse`, or `PostToolUseFailure` where the result's `ok` is false or the call
  raised or was cancelled, `tool_name` the tool's name, `tool_input` its arguments, `tool_response`
  the result's text, `error` the exception's text and `duration_ms` the span. The `dispatch` tool's
  call is none of these: its launch record is its row;
- each skill the command loads: `PostToolUse`, `tool_name` `Skill`, `tool_input` `{"skill": <name>}`;
- each compaction: `PreCompact`, from a hook `@before("extensions.compact.compact")`.

The session's start is awaited in a worker thread, so it stands first in the store. A `/reload`
re-executes a0lite, which re-imports the entry, so the session's store gains a second start, naming
the model then set. A tool call's,
a skill's and a compaction's run is started through `extensions.chat.start` in a worker thread and
not awaited, so no tool's result waits on its record, as claude's capture hooks run asynchronously;
`asyncio.run` waits out a worker thread already running before the process ends.

**What it does not do.** It records no turn's end, which no reader reads, and no model switched to
mid-session, unless a `/reload` follows the switch. It holds no copy of a definition's text; the bodies it reads are the rendered files
beside it and the skill files a0lite's registry names.

**The host as tested.** The entry is tested against the pinned real a0lite the `dev` group carries
(Recipes), never against a stand-in for `core.extensions`; the only stand-in its tests use is the
model provider a0lite calls over HTTP.
