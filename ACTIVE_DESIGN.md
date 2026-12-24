# Quoted passages match as written; an a0lite session is recorded whole and keeps its skills

A design's author, and the plan that applies the design, get a `check-design` that matches each
quoted passage as written against its target as written, so a pair matches the same text wherever
the design file stands, diced or not. An a0lite user gets the profiler record a claude or opencode
user gets: the session's start and model, its operational context, each tool call, each skill load,
each compaction and each dispatch, with every dispatched child a session of its own whose page sits
under its dispatch row. An a0lite session loads a skill by command, `/skill <name>` or
`$A0LITE skill <name>` from the model's shell, and every skill loaded that way stays in force
through every compaction.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [check-design](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md#check-design)

**As it stands:**

```markdown
**The delta claims.** The check reads each pair's target file and matches its passages against
the target's text with each run of whitespace on either side read as one space, and each relative
link target on either side read as the file it names: a passage's link resolved from the directory
of the design file the entry is in, and the target's own links from the target's directory. So a
pair applied with its links rebased to the target leaf matches. An empty link target, a bare
`#fragment`, a root-absolute path and a URL are read as written, a link's fragment is kept, and a
link inside code is text, every other
character exact. A passage also matches where it occurs as written in the target as written, as a
passage quoted from inside a fenced block of its target does.
```

**Becomes:**

```markdown
**The delta claims.** The check reads each pair's target file and matches its passages against
the target's text as written, with each run of whitespace on either side read as one space and
every other character exact. A link in a passage is text like any other, so a passage matches only
where it spells each link as the target does, wherever the design file stands and whether or not
the design is diced.
```

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md#shipped-files)

**As it stands:**

```markdown
Where
a0lite compacts a conversation in which the session
read the `development` skill's entry file, that file's text joins what takes the conversation's
place, so the skill stays in force after the compaction.
```

**Becomes:**

```markdown
The plugin entry also gives every a0lite session a `/skill <name>` command, `<name>` a skill's
name as a0lite's skill listing shows it, such as `devpro-development`: the command hands the model
the skill's entry file, its frontmatter dropped, behind the line `devpro-skill-loaded: <path>`,
`<path>` that file's path as the listing names it, and the system prompt's skill section tells the
model to load a skill by running `$A0LITE skill <name>` from its shell. A name no listed skill
carries, or more than one carries, is refused, naming it, and nothing is loaded. Where a0lite
compacts a conversation, every listed skill such a line names, on a line of its own in any message
but the system prompt, the model's replies and the tools' results, joins what takes the
conversation's place, once each and behind its line again,
so it stays in force after that compaction and every later one. A skill the model reads without
the command is not restated, and such a line pasted by hand restates the skill it names.
```

**As it stands:**

```markdown
Under a0lite the plugin entry
records each dispatch its `dispatch` tool starts — its launch and its end, one line each — to the
project's `.devpro-temp/.profiler-a0lite/<session-id>.jsonl`, the dispatching session's id, and
nothing else of the session; a record that cannot be written is named to the user and the dispatch
goes on, and the `profiler` skill says an a0lite session records its dispatches alone.
```

**Becomes:**

```markdown
Under a0lite the plugin entry
records the session to the project's `.devpro-temp/.profiler-a0lite/<session-id>.jsonl`, one line
per event: the session's start, before its first input or turn; each tool call the model makes but a `dispatch`
call, whose launch stands for it; each skill the `/skill` command loads; each compaction; and each dispatch its `dispatch` tool starts, its launch
and its end. A dispatched agent runs as a session of its own whose id is its dispatch's, so its
store is its own and its page stands under its dispatch row. A skill the model reads without the
command is recorded as the tool call that read it. A record that cannot be written is named to the
user and the session goes on.
```

**As it stands:**

```markdown
Every claude and opencode session's store carries its operational context,
taken when the session starts: the plan it worked under and a digest of the directives in force;
where the store holds several, the session's is the first it holds. An a0lite session's store, which
records its dispatches alone, carries none.
```

**Becomes:**

```markdown
Every session's store carries its operational context,
taken when the session starts: the plan it worked under and a digest of the directives in force;
where the store holds several, the session's is the first it holds.
```

**As it stands:**

```markdown
where claude states one, and a claude call names none; two models go unrecorded — a dispatched
claude agent's, since it has no start of its own, and one switched to mid-session.
```

**Becomes:**

```markdown
where claude states one, and a claude call names none; two models go unrecorded — a dispatched
claude agent's, since it has no start of its own, and one switched to mid-session. Under a0lite
the session's start names the model set as the session starts, a dispatched agent's included, since
it runs as a session of its own, and an a0lite call names none; a model switched to mid-session
goes unrecorded unless a `/reload` follows it, which records a second start.
```

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md#guide-and-readme)

**As it stands:**

```markdown
    refused; that the profiler records a session's dispatches alone; and that a session
    dispatches an agent with the plugin's `dispatch` tool, which starts it as a child a0lite
    process;
```

**Becomes:**

```markdown
    refused; that a session dispatches an agent with the plugin's `dispatch` tool, which starts
    it as a child a0lite process; and that a skill loaded with `/skill <name>`, or by the model
    running `$A0LITE skill <name>`, stays in force across compactions, where one the model reads
    without the command does not;
```

## ARCHITECTURE delta

### [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md#a0lite-entry)

**As it stands:**

```markdown
It keeps a0lite's rules for an extension file: it registers its hooks and its tool at
import and does nothing else there,
```

**Becomes:**

```markdown
It keeps a0lite's rules for an extension file: it registers its hooks, its tool and its command
at import and does nothing else there,
```

**As it stands:**

```markdown
a0lite builds the system prompt again on a compaction, so the
section outlives one.
```

**Becomes:**

```markdown
a0lite builds the system prompt again on a compaction, so the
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
```

**As it stands:**

```markdown
**The skill reload.** A hook `@after("extensions.compact.summary")` runs while the conversation
being compacted is still `extensions.agent.messages`. Where any message but the system message
(`role` `system`), read as its JSON text, names `skills/development/SKILL.md`, it appends that
file's text below the plugin folder, frontmatter dropped, to the summary, after one sentence saying
the `development` skill was in force before the compaction and is restated below. The system
message is not read: its skill listing names every skill's path, so it would match every
compaction. It catches every failure of its own — an unreadable file, a
message of an unexpected shape — names it on stderr through `core.ui.write(..., error=True)` and
returns the summary unchanged, since an exception there would fail the compaction.
```

**Becomes:**

```markdown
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
```

**As it stands:**

```markdown
Otherwise the tool generates the dispatch's id, a hex token unique to the dispatch, then records
```

**Becomes:**

```markdown
Otherwise the tool generates the dispatch's id, a fresh a0lite chat id (`extensions.chat.identifier`), then records
```

**As it stands:**

```markdown
object `{"devpro":{"agent":<agent>}}`, holding `"provider"` and `"model"` beside `"devpro"`, split at
```

**Becomes:**

```markdown
object `{"devpro":{"agent":<agent>,"dispatch":<id>}}`, `<id>` the dispatch's id (*The child's id*),
holding `"provider"` and `"model"` beside `"devpro"`, split at
```

**As it stands:**

```markdown
killed and named the same way. A failed run leaves the dispatch running and never fails the tool
call.
```

**Becomes:**

```markdown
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
```

**As it stands:**

```markdown
**What it does not do.** It registers no command and no hook on `tools.invoke`, and records nothing
of a session but its dispatches. It holds no copy of a definition's text; the bodies it reads are
the rendered files beside it.
```

**Becomes:**

```markdown
**What it does not do.** It records no turn's end, which no reader reads, and no model switched to
mid-session, unless a `/reload` follows the switch. It holds no copy of a definition's text; the bodies it reads are the rendered files
beside it and the skill files a0lite's registry names.
```

### [The a0lite capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md#the-a0lite-capture)

**As it stands:**

```markdown
It records a dispatch and nothing else
of an a0lite session.
```

**Becomes:**

```markdown
It records a dispatch; the entry records the rest of an a0lite session through the claude capture
(*The session's other records*, below).
```

**As it stands:**

```markdown
An a0lite dispatch id names no session, so no a0lite
session is another's child on the index: `read.dispatches` reads opencode records alone.
```

**Becomes:**

```markdown
An a0lite dispatch id is its child's session id
([a0lite entry](../install/a0lite-entry.md#a0lite-entry), *The child's id*), so
`read.dispatch_child` takes an a0lite launch record's `child_agent_id` as a child session, as it
takes an opencode acknowledgment's: `read.dispatches` places the child under its dispatcher on the
index, and the launch row links the child's page. The join of a child's end into its dispatch row
(`read.joined_session`) stays opencode's alone: an a0lite dispatch row ends at the `SubagentStop`
its dispatching session's store holds (`pages/session.py`'s `with_stop`), and nothing read from the
child's store moves it.
```

**As it stands:**

```markdown
a0lite's own `highlight` color (`core/ui.py`'s `COLORS`).
```

**Becomes:**

```markdown
a0lite's own `highlight` color (`core/ui.py`'s `COLORS`).

**The session's other records.** `devpro profiler capture a0lite` builds a payload's record as it
builds claude's (`capture.build_record`, `capture.build_event_record`) and appends it to the a0lite
store, the harness the record carries naming the store (`capture.session_file`). A `SessionStart`
record takes the operational-context stamp as claude's does
([the operational-context stamp](the-operational-context-stamp.md#the-operational-context-stamp)).
a0lite's command tool, `terminal`, is named and given as claude's `Bash` is, its `name` the
command's first line and its `args` the command, the two tools being `values.COMMAND_TOOLS`. A
payload carries no `tool_use_id`, `agent_id` or `agent_type`: every a0lite call stands in its
session's own context, a dispatched agent being a session of its own. A compaction's record carries
no `trigger`, since `/compact` and a0lite's own limit call one compaction function alike.
```

### [The skill](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md#the-skill)

**As it stands:**

```markdown
Under a0lite the wrapper stands and the plugin entry records a session's dispatches alone
```

**Becomes:**

```markdown
Under a0lite the wrapper stands and the plugin entry records the session itself from its start
```

### [The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md#the-operational-context-stamp)

**As it stands:**

```markdown
every file beneath each of the project's harness directories, `.claude/`,
`.opencode/` and `devpro/`, that carries
```

**Becomes:**

```markdown
every file beneath each of the project's harness directories, `.claude/`,
`.opencode/`, `.a0lite/` and `devpro/`, that carries
```

**As it stands:**

```markdown
Under claude the session-start record is a `SessionStart` record; under opencode,
```

**Becomes:**

```markdown
Under claude and a0lite the session-start record is a `SessionStart` record; under opencode,
```

## Code delta

### [check-design](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md#check-design)

**CODE:** In `devpro/doccheck/plancheck.py` a pair's passages and its target are matched in one
form, the text with each run of whitespace read as one space (`_normalized`), a passage matching
where its form occurs in the target's. Delete `_matchable`, the resolved half of `_Target` (the
cached target becomes its normalized text, or `None` where it cannot be read), the resolved branch
of `_occurs`, and the `rebase_links` import; `_pair_state`'s addition test compares the two
passages' normalized forms. Rewrite the module comment above `_WHITESPACE` and the docstrings that
name link resolution to say passages and targets match as written. In
`devpro/definitions/skills/development/skill.py`, *Design*, replace

```text
  under `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` applies it to its target verbatim except
  its relative links: those are written relative to the file the entry is in, and each move rebases
  them where the destination is in another directory. The project's link check, where it has one,
  confirms them.
```

with

```text
  under `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` applies it to its target verbatim, its
  links included. The project's link check, where it has one, confirms them.
```

In `devpro/definitions/skills/development/design.py`, the source of `references/design.md`, the
body bullet's last sentence, "Each passage, each replacement and each whole text is a fenced block,
a pair's passage marked `**As it stands:**` and its replacement `**Becomes:**`.", is followed by
"A passage spells each link as its target does, unlike the entry's heading."

**TEST:** All in `test_pairs_match_their_targets` (`tests/dicing/test_check_design.py`), an
integration test through the `check-design` verb (`run_verb`) on a design at `design/d.md` and its
target `docs/t.md`, nothing faked; no new setup.

- Changes the case `link-from-each-side` to `link-rebased-to-the-design`: the passage
  `See [x](../docs/x.md).`, spelled from the design's directory, against the target
  `See [x](x.md).`, is one `from not found` breach at the pair's `**As it stands:**` line, its found
  text `See [x](../docs/x.md).`. Shows: a passage carries the target's links as the target spells
  them (*The delta claims*). Oracle: the delta claims' text, the passage not occurring in the target
  as written. Fails on: an implementation that still resolves a passage's links from the design's
  directory.
- New case `link-as-the-target-spells-it`: the passage `See [x](x.md).` against the target
  `See [x](x.md).` passes, exit 0. Shows the same statement's other half. Oracle: the passage
  occurring in the target as written. Fails on: an implementation that resolves a passage's links
  from the design's directory while reading the target as written, which reads `x.md` as
  `design/x.md` against `x.md`.
- Deletes the case `quoted-from-a-fenced-block`: with one matching form, text in a target's fenced
  block is text like any other, and `link-as-the-target-spells-it` is the surviving case for a
  passage holding a link as its target writes it.
- Drops `docs/x.md` from the test's file set: nothing resolves a link any more, so it is dead setup.

No other existing test changes: `test_deltas_applied_classifies_each_pair` quotes no links, and its
cases pass under the one form.

### [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md#a0lite-entry)

**CODE:** In `devpro/harnesses/resources/a0lite/extensions/devpro.py`, against the leaf as the
ARCHITECTURE delta leaves it:

- Delete `restate_development_skill`, `DEVELOPMENT_SKILL` and `RESTATED`.
- Add the `skill` command and the `skills` section's sentence (*The skill command*), the restatement
  hook (*The skill restatement*) and the `extensions.chat.new` hook (*The child's id*). The command
  and the restatement find a skill through `extensions.skills.skills` alone and drop frontmatter
  through `_without_frontmatter`; the `extensions.chat.new` hook and `add_agent_section` read the
  `devpro` setting through one function.
- `dispatch`: the dispatch id is `chat.identifier()` in place of `secrets.token_hex(8)`, and the
  child's settings carry it as `devpro.dispatch`.
- Add the session's records (*The session's records*). `_capture` takes the profiler subcommand it
  runs, `dispatch` or `capture`, and an optional payload, which it writes to the wrapper's stdin as
  JSON, and its failure lines name what was not recorded rather
  than a dispatch alone; the dispatch's own runs keep their arguments and their awaiting.
- The module docstring states the command, the restatement, the child's id and the session's
  records in place of the development skill's restatement and the dispatches alone.

**TEST:** All in `tests/install/test_a0lite_entry.py`, integration tests of the installed entry
under the pinned real a0lite, the stub provider the one fake, on the module fixture `a0lite` and
the per-test `provider`; none adds a fixture. Every a0lite run in the module now also runs the
wrapper once at its first turn and once per tool call, each run under the capture's bound.

- Changes `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded` (its run, its
  `dashboard` and `status_plan` fixtures unchanged), adding: the `api/traces` feed holds an entry
  whose `id` is the card's `id`, its `dispatcher.session` the card's `session` and its `models`
  `["stub/m2"]`; the parent's entry has `agents` 1 and `models` `["stub/m"]`; and the parent's store
  holds one record of `tool` `terminal`, `name` `true` and `ok` true, and none whose `tool` is
  `dispatch`, beside the existing `launches == ends == [card["id"]]`; and the parent's store's first
  record is its `SessionStart`, carrying a non-null `directives`. Shows: *The child's id* and
  *The session's records* (a0lite entry); the reader paragraph and *The session's other records*
  (the a0lite capture); SPEC Shipped files, a dispatched agent's page under its dispatch row, the
  session's start naming its model, and every session's store carrying its operational context.
  Oracle: the card's own `id` and `session`; `stub/m2` the dispatch's `model` argument; `stub/m` the
  fixture's saved settings; one `terminal` call of command `true` in the script; the installed files
  the project holds. Fails on: a child launched without the dispatch id, so no feed entry carries the
  card's `id`; a `read.dispatch_child` that refuses a0lite records, so no `dispatcher`; a `dispatch`
  call recorded beside its launch record; a `terminal` record not named as `Bash`'s is; a start
  record naming no model or the parent's; a start record not awaited, which a tool call's record can
  precede; a start record that bypasses the stamp.
- Changes `test_a_dispatch_out_of_form_is_refused_naming_why`,
  `test_a_dispatch_with_an_unknown_target_is_refused_before_launch`,
  `test_a_dispatch_gate_failures_are_refused_before_launch` and
  `test_a_dispatch_with_a_nul_target_is_refused_before_launch`: each `_stores(a0lite.project) ==
  before`, which the parent's own start record now breaks, becomes: no record in the stores the run
  added is of `tool` `Agent` or `event` `SubagentStop`. Shows: a refused dispatch
  records no launch (SPEC Plan Status Form). Oracle: the refusal. Fails on: a launch recorded before
  the call is judged.
- Changes the `cannot-start` case of `test_a_dispatch_gate_failures_are_refused_before_launch`,
  adding: the parent's stderr names the session's start as not recorded, beside the existing
  `parent.returncode == 0` and refusal. Shows: a record that cannot be written is named to the user
  and the session goes on (SPEC Shipped files; *The capture*, a0lite entry). Oracle: the wrapper the
  test moved aside. Fails on: a capture failure swallowed unnamed, or one that fails the turn. The
  `slow` `timeout` case now costs about 20 s, inside `RUN_TIMEOUT`: the awaited start record waits
  out `CAPTURE_TIMEOUT_S`, 10 s, before the gate's own 10 s.
- Changes `test_an_unknown_agent_fails_the_child_naming_it`, adding a parametrize case: `devpro`
  `{"agent": "devpro-architect", "dispatch": "not/an-id"}`, an agent the plugin lists, named
  `not/an-id`. Its existing assertions hold: a nonzero exit, `not/an-id` in the output, and
  `provider.requests == []`. Shows: *The child's id*, a value not of a chat id's form raising, naming
  it, before the model is asked anything. Oracle: the value the case gives. Fails on: a hook that
  passes the value to a0lite unchecked, or ignores it, so the child runs under another id.
- Deletes `test_compaction_restates_the_development_skill_it_held`, whose cases' behaviors the test
  below carries: `cat` and `echo` (the path-matching restatement is gone; a raw read is shown not
  restated below), `cat-moved-aside` (an unreadable file is shown below).
- New `test_a_skill_loaded_by_command_stays_through_every_compaction`: one run under
  `context={"compact": 1}`, which compacts behind every step, as the deleted test ran. The script:
  one `terminal` call of `cat <guide SKILL.md>; $A0LITE skill devpro-nobody;
  $A0LITE skill devpro-development; $A0LITE skill devpro-development; false`, then `the first
  summary`, then a `terminal` call of `true`, then `the second summary`, then a `terminal` call of
  `mv <SKILL.md> <SKILL.md.aside>` on the development skill's installed file, then `the third
  summary`, then `the answer`, then `a later summary`; the file is renamed back in a `finally`, as
  the deleted case did. Asserts: exit 0; the first request's system message carries `$A0LITE skill`
  in its `<skills>` section; the first tool result, the `terminal` call's, which the first
  compaction's request carries, names `devpro-nobody` and does not hold the development skill's
  body; the request after each of the first two summaries holds that summary, then the marker line
  naming the development skill's installed `SKILL.md`, then that skill's body, which occurs once in
  that request, and does not hold the guide skill's body; stderr names that `SKILL.md` path, and
  the request after `the third summary` holds that summary and not the body; the store this run
  made holds one `SessionStart` of `model` `stub/m`, two `Skill` records, each named
  `devpro-development`, three `terminal` records, of `ok` false, true and true in that order, and
  four `PreCompact` records. Shows: *The skill command* and *The skill restatement* (a0lite entry),
  a skill whose file cannot be read named and left out with the compaction standing among them;
  SPEC Shipped files, a skill loaded by command staying in force after that compaction and every
  later one, once each, a name no listed skill carries refused, and a skill read without the command
  not restated; *The session's records*. Oracle: the installed skill files, read by the test; the
  script's own calls, its four summaries and the file it moves aside; the stub's model. Fails on: a
  restatement whose text carries no marker line, which the second compaction drops; one restated per
  marker line, which doubles the body; one matching any `SKILL.md` path a message names, which
  restates the guide; a command that writes the body to its shell as well, which puts it in the
  first tool result; a restatement that lets the read's exception out, which fails the third
  compaction and the run; a skill record for a refused name; a failed call recorded as `ok`.

The new test replaces the deleted test's three runs with one.

### [The a0lite capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md#the-a0lite-capture)

**CODE:** `devpro/profiler/values.py` gains `COMMAND_TOOLS`, `("Bash", "terminal")`, and
`capture.name_of` and `capture.args_of` read a command tool's `command` for any tool it names where
they read `Bash`'s now. `read.dispatch_child` admits an a0lite record of `tool` `Agent` beside an
opencode record, the `self_naming` refusal applying to both, and `read.dispatches`',
`read.dispatch_child`'s and `read.child_page`'s docstrings and `Dispatch.id`'s comment say so. `read._joined` joins a record to its child's end only
where its harness is `opencode`. `capture`'s module docstring states that the a0lite entry runs
`profiler capture a0lite` for its session's other records.

**TEST:**

- New `test_an_a0lite_dispatch_row_ends_at_its_end_record_beside_its_child_s_store` in
  `tests/profiler/test_profiler.py`, an integration test through `devpro profiler tree` (`run_verb`)
  on the `scratch_project` fixture, nothing faked: the parent's a0lite store holds a launch record
  from `capture.dispatch_launch_record` and an end record from `capture.dispatch_end_record`, their
  `at` set ten seconds apart, and the store named for the dispatch id holds one `terminal` record of
  `duration_ms` 1000 whose `at` is four seconds after the launch. The tree of the parent session
  shows the `Agent` line carrying `format_duration(10000)` and not `format_duration(14000)`. Shows: an a0lite dispatch
  row ends at its dispatching store's `SubagentStop`, and nothing read from the child's store moves
  it. Oracle: the two `at` values the test wrote, the renderer's own formatter giving the text form.
  Fails on: a `_joined` that joins a0lite rows, which sets the row's `duration_ms` from the child's
  last call and moves its start, so the row reads fourteen seconds.

The child's grouping and page, and the `terminal` record's naming, are shown by the a0lite entry's
changed `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded`.
`test_an_a0lite_launch_record_is_a_dispatch` is unchanged.

### [The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md#the-operational-context-stamp)

**CODE:** `.a0lite` joins `PROJECT_HARNESS_DIRS` in `devpro/profiler/directives.py` and
`HARNESS_DIRS` in `devpro/harnesses/resources/opencode/profiler.ts`, and the comment above
`PROJECT_HARNESS_DIRS` names it as a0lite's.

**TEST:** Both in `tests/profiler/test_profiler.py`, on `tmp_path` alone; neither adds a fixture.

- Changes `test_directive_files_cover_an_ordinary_agents_file` into a test parametrized over the
  file it writes, its body, the `directive_files` membership and the `read_stamp` digest change on
  rewriting the file's bytes, written once: case `ordinary-agents-file`, the root's `AGENTS.md`
  holding ordinary text, as the test stands; new case `a0lite-harness-directory`, a file below
  `.a0lite/plugins/` whose first line is `INSTALLED_BANNER` as `devpro.identity` holds it. A unit
  test of the walk the capture calls. Shows: the digest covers `.a0lite/`. Oracle: the file the
  case wrote. Fails on: a walk that leaves `.a0lite/` out.
- New `test_the_opencode_capture_walks_the_python_capture_s_directories`, a unit test: the string
  literals of the `HARNESS_DIRS` array in the shipped `profiler.ts`, read across whitespace,
  newlines and either quote style, are, as a set, `PROJECT_HARNESS_DIRS`. Shows: the two captures
  hash one byte string, which the leaf requires and which no shared constant can carry, the
  TypeScript being a harness resource copied verbatim. Oracle: `PROJECT_HARNESS_DIRS`, read from
  the module. Fails on: a change to one capture's directories and not the other's. Only a rename of
  `HARNESS_DIRS` breaks it without a logic error.

### [The skill](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md#the-skill)

**CODE:** In `devpro/definitions/skills/profiler.py`, replace "Under a0lite the plugin entry
records a session's dispatches alone, so a session that has dispatched nothing has no trace yet, and
nothing needs initializing: say so and stop." with "Under a0lite the plugin entry records the
session itself from its first turn, so a missing trace means its records could not be written,
which the entry named to the user at the time; nothing needs initializing: say so and stop."

**TEST:** none

### [Guide and README](PROJECT_DOCS/SPEC/guide-and-readme.md#guide-and-readme)

**CODE:** In `devpro/definitions/skills/guide.py`, the requirements bullet's "an a0lite install has
nothing to initialize, and records a session's dispatches alone, each one's launch and end." becomes
"an a0lite install has nothing to initialize.", and the `## a0lite` section, after the sentence
naming the `dispatch` tool, gains: "A skill loads with `/skill <name>`, `<name>` the skill's name as
a0lite's skill listing shows it, or by the model running `$A0LITE skill <name>` from its shell; a
skill loaded either way stays in force across compactions, and one the model reads without the
command does not."

**TEST:** none
