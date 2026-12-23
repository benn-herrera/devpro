# [a0lite entry](../../PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md)

**As it stands:**

```
is trusted. It keeps a0lite's rules for an extension file: it registers its two hooks at import and
does nothing else there, writes to the user through `core.ui.write` alone, and imports nothing but
a0lite (`core`, `extensions`) and the standard library — no devpro module — and it runs no devpro
verb.
```

**Becomes:**

```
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
wrapper, `<plugin>/tools/devpro.sh`, in a subprocess (*The capture*, below).
```

**As it stands:**

```
**What it does not do.** It registers no tool, no command and no hook on `tools.invoke`: a session
dispatches through its terminal as the `development` skill's *Dispatch* section gives the command
line, and no capture runs under a0lite. It holds no copy of a definition's text;
the bodies it reads are the rendered files beside it.
```

**Becomes:**

```
**The dispatch tool.** `extensions.tools.tool` registers `dispatch`, its parameters `agent` and
`brief`, both required strings, `model`, a string, and `background`, a boolean; its description
states the form each takes. A call is judged before anything runs. The brief's first non-blank
line must be a header line, read by `values.first_line` and `values.header_line_target`, the
pattern the captures and the claude gate read. The agent must name one file below `agents/`,
found by the agent section's own lookup, one function the hook and the tool both call. The model, where given, must hold
a `/` with text on either side. A call that fails any of these returns `Result(<refusal>, ok=False)`,
naming each failure and the accepted form, and starts, records and reports nothing.

Otherwise the tool takes the lowest terminal session number above every number
`extensions.terminal.shells` holds, so the child runs in a fresh bash of its own, in the session's
working directory, never in a session the model's own commands use. It generates the dispatch's
id, a hex token unique to the dispatch, then records the launch (*The capture*) and reports the
running set (*The bridge*). Then it calls `extensions.terminal.terminal(command=..., session=<number>,
background=<background>)`, the terminal tool's own function, so the shell, the background flag, the
status line's count, `/terminals` and an interrupt's Ctrl+C apply to the child as to any command
the model runs, and a dispatch in the background gets the completion message
`extensions.background` gives. A foreground dispatch that outlasts the call gets none: the terminal
call sets a shell's background flag from its own `background` alone. The command is
`$A0LITE --session= --config=<settings> message --wait <brief>`, where `<settings>` is the JSON
object `{"devpro":{"agent":<agent>}}`, holding `"provider"` and `"model"` beside `"devpro"`, split at
the model's first `/`, where a model is given; the settings and the brief are each shell-quoted
(`shlex.quote`), so no scratch file is written and nothing in the brief runs as shell. The tool
returns the terminal call's result, its text opening with the terminal session's number, so a
dispatch still running is waited on, read or ended through the terminal tool by that number. A
step's title (`@after("extensions.tools.title")`) is the agent and the header line, never the
brief.

**The end of a dispatch.** A dispatch ends when its terminal session's command does: `Shell.busy`
false after `Shell.absorb()`, or `Shell.exited()` not None, the states `extensions.background.ended`
reads. Where that holds as the terminal call returns, the tool records the end and reports before it
returns. That is the case for a foreground dispatch that finished inside the call. In every other
case — a dispatch in the background, one still running when the call hands back, one an interrupt
cut off — a task started through `extensions.chat.start` checks the shell every half second, as
`extensions.background.wake` does, and records the end and reports once it holds. The task reads
the shell's state alone and takes none of its output, which the terminal tool and the background
message hand the model. A dispatch's end is recorded and reported once.

**The bridge.** After each launch and each end the entry reports the session's running set
([the agents column](../harness-profiler/the-agents-column.md#the-agents-column), *The a0lite
bridge*), each report a task started through `extensions.chat.start`, which the tool does not await.

**The capture.** The launch and the end are recorded by running the installed wrapper,
`<plugin>/tools/devpro.sh profiler dispatch a0lite start|end ...`
([the a0lite capture](../harness-profiler/the-a0lite-capture.md#the-a0lite-capture)), through
`asyncio.create_subprocess_exec`: its `--session` the session's id the bridge reports, so the store
and the card's session page are one, its `--agent` the call's `agent`, and its `--target` the
header line's target. Its stdout is discarded, and its stderr, where it writes any, goes
to `core.ui.write(..., error=True)`; a wrapper that cannot be started is named the same way. The
tool awaits the launch's run before it starts the child, so the record and the note stand before
the child runs, and awaits the end's run before it reports the end. A failed run leaves the dispatch
running and never fails the tool call.

**What it does not do.** It registers no command and no hook on `tools.invoke`, and records nothing
of a session but its dispatches. It holds no copy of a definition's text; the bodies it reads are
the rendered files beside it.
```

