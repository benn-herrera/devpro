# Shipped files

A **shipped package** is plain code, never rendered and so never carrying a generated banner,
installed at its **package destination**, a fixed directory under the install directory. Its
installed copy is stamped where Installed tree says: the installed banner, not the generated
banner. A package ships with the definition it belongs to, and only where that definition ships
(Plugins). Every project install delivers the **development scripts package**,
`skills/development/scripts/`, inside the `development` skill's own directory (below), and every
install delivers the **devpro tools package**, `tools/`
(below), under every harness alike. An install with the kbase component also delivers
the kb-tools package (below). A user-level install delivers only what SPEC.md, Deployed Surfaces, Install destination lists.

The development scripts package holds one file, `cold-read.sh`, a `bash` script, executable,
carrying the installed banner below its shebang. A **cold read** is one agent reading one brief
with no tools and none of the project's instruction files in context. The script is run as
`scripts/cold-read.sh <agent> <brief-file> [<output-file>]` from the skill's directory:
- The reply is written to the output file, by default beside the brief, named
  `<brief name without .md>-<agent, ":" as "-">.md`, and the script prints that path. Exit status 2
  is a usage error; 1 is a refusal or a failed harness run, which leaves no output file.
- The reader runs with no tools and loads none of the project's instruction files, while the
  operator's global agents file, under claude `~/.claude/CLAUDE.md`, still loads. It works in a
  fresh directory that is empty under claude and, under opencode, holds only the named agent's
  file with every tool denied, composed from that agent's record in the plugin's registry and its
  body file; the session is not added to the operator's history.
- That directory is a mode 0700 child of the directory the environment variable
  `DEVPRO_COLD_READ_DIR` names, and is removed when the script exits, on failure and on
  interruption included. The script refuses, naming the cause and creating nothing, where the
  variable is not set, does not name an existing directory, names a directory inside the project
  root, or names one with an instruction file (`CLAUDE.md`, `AGENTS.md` or another the harnesses
  load) at or above it, other than in the operator's own `~/.claude/`; it names that file.
- An agent the installed set does not hold fails the run with no output; under claude the script
  says the agent did not load and passes on the available agents claude named.
- Where the environment variable `DEVPRO_COLD_READ_MODEL` is set and not empty, the reader runs on
  that model (under claude a model name or alias, under opencode `provider/model`); otherwise on the
  model the harness gives the agent — under the unpinned defaults, the model the session runs.
  A model the harness rejects fails the run with no output.
- Under opencode a brief whose first character is `-` is refused.
- It refuses where the calling session is the other harness's, naming both and saying to run the
  calling harness's own copy of the skill, and where it sits under no harness directory named
  `.claude` or `.opencode`, so under every other harness and in this repository's source tree. It runs under claude
  and opencode only.

The kb-tools package is a shipped package installed at its own stated destination:
`skills/kbase/kb-tools/`, inside the `kbase` skill's own directory, holding only the runner
snippets, and not an importable package either, read by the consuming project through the runner
include line. The snippets run `kbase` from `PATH`. Every target the snippets define is named
`kb-<name>`. No package is a definition: a package under a
skill's directory is neither its skill entry file nor one of its supporting files, the development
scripts package included.

The devpro tools package is a shipped package installed at its own stated destination: `tools/`,
directly under the install directory, inside no skill's directory. It holds:

- `tools/devpro/`, in the install directory, a copy of the devpro package that ran the install —
  the wheel content it staged from (Install destination) — byte-verbatim;
- `tools/devpro.sh`, the wrapper, carrying the installed banner below its shebang, which runs that
  copy as `python3 -m devpro` does, its arguments passed through: under the base interpreter that
  ran the install — that Python's own executable, never a virtual environment's — where that path
  exists; otherwise under the first `python3` on `PATH`. The wrapper checks no version itself: the
  entry point it starts refuses where the interpreter is below the floor — exit 1, saying devpro
  needs Python 3.11 or later and naming the interpreter it ran under — and it refuses before any
  other module of the copy is imported. It looks for no other interpreter;
- `tools/runner-snippets/`, the runner snippets, not an importable package, read by the consuming
  project through the same runner include line.

Every installed file that runs devpro, and every command a definition gives a session to run
devpro, runs it through the wrapper, never the `devpro` command from `PATH` — except
`devpro install`, `devpro uninstall` and `devpro --version`, which install, update by installing
again, remove an installation and the copy it holds, and report the version that would install, and
so name the `devpro` command on `PATH`. The `devpro` command on
`PATH` never hands off to an installation's copy, and only an
install replaces the copy. An install run from an installation's own copy, into the installation
holding that copy, installs: it passes over two things only — the devpro package under
`tools/devpro/` and the wrapper `tools/devpro.sh` that runs it — writing nothing at either and
reporting nothing about the pass-over, and installs everything else under the wholesale replacement
Write safety states. Neither passed-over path is written or read back: the interpreter the wrapper records is the one
the installation's own wrapper already carries, untouched by a re-entry run, and the installed
version stays the one the operator chose. The
snippets define the recipes `devpro-help`, `devpro-check-plan`,
`devpro-check-design`, `devpro-check-design-deltas-applied` and `devpro-check-roadmap`:
`devpro-help` showing the commands and their doc strings, then the command's help. The four gates take no
argument, each checking the active file under the project root — the active plan, the active design,
the active design's applied deltas and `ROADMAP.md` — that argumentlessness being what makes them
runner-able. No `devpro-kanban` and no dicing recipes: the board is the dashboard's panel, and the
dicing shortcuts need the arguments their direct calls give them, documented in the `docdicer` skill
and Dicing and Checks. Both runners carry the set —
`devpro.just` for a justfile, `devpro.mk` for a Makefile — and `devpro-help` shows the commands and
their doc strings in either: under just from the recipes' own `[doc]` strings, under make by
parsing the snippet's own target-list comments, the approach the retired set's make snippet used and
the feature worked.

A **harness resource** is a file a harness ships, such as opencode's or a0lite's plugin entry or
the plan-state reminder script, copied as it stands and never rendered. A harness also writes harness-rendered files into the
install directory — the plugin manifest `.claude-plugin/plugin.json`, one value shared by claude and
mage, version included, `.mcp.json` under claude and mage where `kbase` ships, rendered whole
with the `kbase` server alone, `registry.json` under opencode, `plugin.json` under a0lite — a0lite's
own manifest: its `name` `devpro/<plugin>`, a title, a description and the version —, and under
claude the hook registration `hooks/hooks.json` (below) — which are rendered, not copied, carry no banner, and are
replaced whole. `registry.json` is opencode's **registry**: the plugin's name and version and one record
per agent, command and skill — id, body file, description, and for an agent its mode, model, color
and permissions — and the `kbase` MCP server where `kbase` ships. An install copies the harness
resources into the install directory — at user level, only those Install destination names — so a
resource lands at the path it holds below the install directory: opencode's at
`<install-dir>/index.ts`, the plugin entry, `<install-dir>/profiler.ts` and
`<install-dir>/bridge.ts`; claude's at `<install-dir>/hooks/state-table-reminder.sh`; a0lite's at `<install-dir>/extensions/devpro.py`, its
plugin entry (mage ships none): in the install directory, outside
its three deployed surfaces. Each keeps its bytes and its mode: the install stamps nothing on them.
A harness resource ships with its banner as its source writes it, and an install adds nothing: every
such file carries an installed banner (`!INSTALLED! … devpro`) in its first ten lines as shipped. A harness shipping none copies nothing, which
is not an error.

a0lite loads the plugin folder once the user trusts the project folder, at a0lite's start or
`/reload`: it lists the plugin's skills and imports the plugin entry, which needs nothing beyond
a0lite and the installed tree. The plugin's agents are not a0lite skills and are not listed. The
plugin entry gives every a0lite session that loads it a `dispatch` tool, the one way a session
dispatches an agent. The tool takes the agent's reference, `<plugin>-<name>`; the brief; a model,
`<provider>/<model id>`, where the user named the child's model; and whether the dispatch runs in the background. It
refuses, telling the model why, a brief whose first line holding a non-whitespace character is not
a header line or names a target that is neither a row of the status table nor one of `design`,
`plan` and `no-doc-or-ticket` (Plan Status Form), an agent the plugin holds no single agent file for,
and a model not of that form, and then no child starts. Otherwise it starts the agent as a child a0lite process
in a terminal session of its own, nothing in the brief running as shell. The tool's result is the
child's answer; a dispatch in the background is answered by a message when it ends, as any command
a0lite's terminal runs in the background is; and the result names the terminal session, through
which the session waits on a child still running, reads it or ends it. In
that child the plugin entry adds the named agent's body — its rendered file with
the frontmatter dropped (SPEC.md, Bodies usable without frontmatter) — to the system prompt. A name
the plugin holds no agent for fails the child before its model is asked anything, naming the agent,
so a mistyped name never runs as a plain session; a session started without the `devpro` setting
gets no agent text. A dispatch takes no follow-up message: further work is a new dispatch. The plugin entry also gives every a0lite session a `/skill <name>` command, `<name>` a skill's
name as a0lite's skill listing shows it, such as `devpro-development`: the command hands the model
the skill's entry file, its frontmatter dropped, behind the line `devpro-skill-loaded: <path>`,
`<path>` that file's path as the listing names it, and the system prompt's skill section tells the
model to load a skill by running `$A0LITE skill <name>` from its shell. A name no listed skill
carries, or more than one carries, is refused, naming it, and nothing is loaded. Where a0lite
compacts a conversation, every listed skill such a line names, on a line of its own in any message
but the system prompt, the model's replies and the tools' results, joins what takes the
conversation's place, once each and behind its line again,
so it stays in force after that compaction and every later one. A skill the model reads without
the command is not restated, and such a line pasted by hand restates the skill it names. a0lite's tools are its terminal and the
plugin's `dispatch` tool, both given every agent it runs, so under a0lite an agent's tool list is
not enforced: an agent the other harnesses restrict to reading can write there.

A claude project install also ships the **activity profiler**: its code is devpro's own, and the
hook files refer back to devpro wherever they ran the profiler's script, with the capture hook's
contract — a capture exits 0 with nothing on the hook's stdout, the failure named on stderr —
unchanged. The page template `view.html` the render reads is the devpro wheel's
package data (`devpro/profiler/view.html`, read by the rendering module), not an install resource;
and the `profiler` skill, which renders a session's recorded activity — its skill, agent and tool calls
with timings — as text, as a self-contained HTML page, or served over HTTP: the
dashboard, devpro's one loopback server for the web interface, renders the record files in memory
as one panel of its site. The board is the landing surface: opening the dashboard's URL shows the
kanban board — the project's actual current state — and the traces are the second view, reached
from the nav. A simple top nav persists across every view: the served project's name — the served
project root directory's name — opens the nav, bold, in the foreground color, on every page the
dashboard
serves, the board's own page included; then the view names `kanban` and `profiler`, selection
switching the view; the `devpro` brand stands at the nav's far edge, past the server block, behind
a hairline separator — intuitive, recognizable surfaces, no invented paradigms, the dynamic
behavior spent only where it counts. The profiler pages' titles
read `<project>: devpro profiler <page-name>` — `<page-name>` `sessions` on the index, `session`
on a session's page — `<project>` the name the nav opens with. The nav and the views carry
the phosphor pairing, the brand's callback to amber and green screen terminals inverted from the
nav's scanlines deliberate — and the accent is the phosphor, no second brand
color. The dark mode carries the phosphor green: brand `#3cf077`, the active view `#31c260`, 80%
of the brand's brightness, the inactive view `#a6a6ad`. The light mode carries the warm phosphor:
brand `#e8a020`, the active view `#d09020`, the inactive view `#63636b`. The surfaces are the
board's own variable system — `board.css`'s `:root` and its `prefers-color-scheme` block — the
site's surfaces not inherited; the site's accent values and its two-motif accent map are. The
nav's grammar: the project name is monospace, heavier and about 15% larger than the nav items, in
the foreground color; the `devpro` wordmark sits at the nav items' size, in the motif's brand color
at full brightness, the far edge's signature; both view names sit in the same smaller size, no
underline, no visited-link styling; the active view is the brand color at 80% brightness and
heavier weight, the inactive view a lifted gray that reads available, never deactivated. The
site's own light-mode mapping (green) and its dim value are superseded: the
dashboard's light brand is the bright amber, dimmed only for the active view's smaller text.
`board.css`'s `:root` carries the nav grammar's values — the phosphor brand, the accent at 80% of
it, and the view's lifted gray — and no value of the superseded map: `--accent-dim`, the dim the
active view's text once used, is gone rather than left standing unused.
Retro colors, modern deco: the phosphor accents and the scanline treatment are the whole retro
voice — the layout, spacing and componentry are ordinary modern web, no TUI replication — and the
scanline treatment may appear in the deco, the nav or the frame band, never on a card surface,
its placement the pass's executor call. The server's elements persist across every view, the nav's
server block right-justified at its flex edge: a live/idle state indicator and, when live, a stop
control; starting is the CLI's alone, no served page starting its own server. In the profiler view the how-to-read legend sits at the top of a session page's frame band — the
index carries none — the same band carrying a return-to-list
control, its label `Return to list`, revisable at execution as a one-string change — the pass's
second executor call; drill-down is ordinary page navigation, the trace list to the session page
with
`/page/<session-id>` deep links intact and no inner-frame mechanic. One presentation layer serves
the whole presented interface: a single CSS source the board's assets and the profiler's pages
alike consume, the palette living there, the profiler page's re-style to the kanban presentation
made through that shared layer, never as a second reskin. The legend's text has one home and two
carriers, one source both read: the rendering side holds it once — the standalone render injects
it into the page it renders, the template carrying no second copy — and the dashboard's frame band
reads the same source, so the served session page's legend comes from the frame and the served
index carries none. The pages and the records
stay local: reachable only from the
machine that runs the server. Every presentation of a recorded moment — the pages, the index and the
text tree — reads in the reader's local time, and none shows UTC, a
hover title included. UTC stays in what the records store and in markup no reader is shown, such
as a `<time>` element's `datetime`. Eleven hook entries are written into `hooks/hooks.json` on every claude project install. Eight,
one per event (`PostToolUse`, `PostToolUseFailure`, `PreCompact`, `PostCompact`, `SessionStart`,
`Stop`, `SubagentStart`, `SubagentStop`), each run the install directory's
`tools/devpro.sh profiler capture claude`, append one line to the project's
`.devpro-temp/.profiler-claude/<session-id>.jsonl`, and a capture that fails exits 0 with nothing on
the hook's stdout, the failure named on stderr as the `error` line
`capture: <failure>: nothing recorded`
([Package and Command](../../../PROJECT_DOCS/SPEC/package-and-command.md)). One, on `PreToolUse` for the `Agent` tool alone,
runs the dispatch gate ([Plan Status Form](../plan-status-form.md#plan-status-form)),
which refuses through the hook a dispatch out of form and any call its own failure leaves
unjudged, and lets every other call through. Two, on
`Stop` and `SubagentStop`, report the session's running work to the project's dashboard
([the agents column](../dicing-and-checks/kanban/the-agents-column.md#the-agents-column))
and exit 0 on every path, with nothing on the hook's stdout. A claude session on the web loads no plugin's hooks
and records nothing there; the skill names the tool's `init` for committing the hook where a session
needs one. A user-level install renders the profiler skill like any other definition; the activity
capture is a project install's alone (Install destination): no profiler hook and no `init` under
claude, and no capture under opencode. A project opencode install ships the capture `profiler.ts` beside the
plugin entry and no profiler launcher, and
registers no hook entries; each recorded call appends one line to the project's
`.devpro-temp/.profiler-opencode/<session-id>.jsonl`, a capture that fails raises nothing out of the
hook, and an install under any other harness ships none of them. Under a0lite the plugin entry
records the session to the project's `.devpro-temp/.profiler-a0lite/<session-id>.jsonl`, one line
per event: the session's start, before its first input or turn; each tool call the model makes but a `dispatch`
call, whose launch stands for it; each skill the `/skill` command loads; each compaction; and each dispatch its `dispatch` tool starts, its launch
and its end. A dispatched agent runs as a session of its own whose id is its dispatch's, so its
store is its own and its page stands under its dispatch row. A skill the model reads without the
command is recorded as the tool call that read it. A record that cannot be written is named to the
user and the session goes on. A page
attributes a child session to the session that
dispatched it: the capture extracts the child's session id into the parent call's record, the render
groups a dispatch's child one level deep under the session that dispatched it — deeper chains read
on the session's page, whose tree draws every dispatch as a context and, beneath a dispatch's
context, the child's own dispatched agents, marking the fan-out whose own trace records no
dispatch of the post-plan review's seat (`devpro-prompt-engineer`) at or before its first — links
each Agent row to the
child's page and heads a child page with its dispatcher, and the stores stay flat — the child never
knows its parent at write time, the hierarchy being metadata the parent side builds, and claude
holding no child session records at all. Every session's store carries its operational context,
taken when the session starts: the plan it worked under and a digest of the directives in force;
where the store holds several, the session's is the first it holds. The index
names both for every session, `null` where the session's first stamped record holds none, and no association is
inferred for a session the records stamp nothing onto. The color a dispatched page's own context wears is stated
by the accent's rule, below. The pages are a post-hoc view of the records: no page marks a dispatch
running, and a dispatch whose records hold no end of its run ends, on its page, at its last
recorded tool call.
A session's records name its models where its harness states them. Under opencode each call names
the model that made it. Under claude the session's start names the model the session started on,
where claude states one, and a claude call names none; two models go unrecorded — a dispatched
claude agent's, since it has no start of its own, and one switched to mid-session. Under a0lite
the session's start names the model set as the session starts, a dispatched agent's included, since
it runs as a session of its own, and an a0lite call names none; a model switched to mid-session
goes unrecorded unless a `/reload` follows it, which records a second start. The index names
the models a session's records name, and a session's page names them for the session, for each
context and for each call, showing none where no record names one.
The index's rows alternate their tone — a zebra the eye reads across the
columns — and each row's harness carries its own mark, a dot in the harness's brand colors:
opencode's periwinkle, claude's coral, and a0lite's lavender, the highlight color of a0lite's own
screen. The index is a table the reader narrows and orders: a
dispatched child's row shows beneath the session that dispatched it or stays out of the list, the
harnesses are shown one at a time or together, and the reader sorts the rows by a session's agent
count, record count, last moment or span, any order reversed, a session's page and the way back to
the list keeping the list as the reader left it. A moment and a span read, wherever the view
presents them, in the reader's local time; the span is one duration notation, reading as a duration
whether it is under a second, a few seconds, a minute or hours. A dispatch row's agent names read
without the plugin's namespace ([Rendering](../../../PROJECT_DOCS/SPEC/rendering.md#rendering)). A
fan-out that records no dispatch of the post-plan review's seat up to its first dispatch is marked
as unreviewed, on the dispatcher's row and beside the dispatch that opened it on the session page.
A feed the view cannot assemble is named in the index's own notice, never as a session. On the page of a session nothing dispatched, the session's
own context wears the motif's accent, its labels dark enough to read on it; on a dispatched
session's page it wears the color the context its dispatching call opened wears on the
dispatcher's page; and no other context wears a hue that reads as the accent in the mode shown.

A claude project install also carries the plan-state reminder in that registration: one
`PostToolUse` entry matched on `Agent`, running `<install-dir>/hooks/state-table-reminder.sh`, which
reads the same gate at the project root and injects one sentence of plan-state context. That
sentence's text lives in the script,
`devpro/harnesses/resources/claude/hooks/state-table-reminder.sh`. That entry
is written on every claude project install, so its script runs on every project claude
install. A user-level claude install writes no registration, so the reminder never registers there.

Opencode loads the plugin directory and registers its agents, skills, commands and, where
`kbase` ships, the `kbase` MCP server under the registry's ids, and injects a plan-state reminder
into the parent session at agent dispatch and agent completion, gated by `ACTIVE_PLAN.md` — file
or, where the plan was diced, the `ACTIVE_PLAN/` tree — existing at the project root. A session
whose context the host compacts has the `devpro-development` skill activated again with the
session's next exchange, the skill attached to that exchange's prompt through the host's own
attachment path, where the session's context held the skill before it: the compaction drops the
skill's text from what the session reads, and the plugin is what restores it. A change to
the install directory is picked up without restarting opencode, except a change to `profiler.ts` or `bridge.ts`, which the plugin entry imports when it loads —
`bridge.ts` through `profiler.ts` — so a change to either takes effect at the next opencode start. The plugin entry is written for opencode and is the
same file for both plugins; ARCHITECTURE.md, Install, Opencode entry holds how it works. It
requires an opencode that returns the `subagent` call at dispatch and declares the
`SessionHooks` events it registers on — the `prompt` and `compaction` hooks for the reload and
`experimental.idle` for the reminder — the capture's floor or later.
