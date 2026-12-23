# [a0lite entry](../../PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md)

**CODE:** `devpro/harnesses/resources/a0lite/extensions/devpro.py` gains the dispatch tool, the
end of a dispatch, the bridge's reports and the capture's runs as the leaf states them. The
existing `add_agent_section` lookup — the `<plugin>-<name>` prefix check and the one-file search
below `agents/` — becomes one function, returning the file or None, which both the hook (raising
as now where it finds none) and the tool (refusing) call. The relative imports are
`from ..tools.devpro.profiler import address, values`, type-checked in the plugin layout the lint
pass builds ([Recipes](recipes.md)). Every message the entry writes
through `core.ui.write`, the bridge's and the capture's relays included, opens `devpro: `, as the
compaction hook's does now. The tool's description, the model-facing text a0lite sends with its
schema and the one statement of the tool's arguments and result, is:

> Start a devpro agent as a child a0lite process. `agent`: the agent's reference, the `name` in its
> agent file, such as `devpro-architect`. `brief`: the whole brief, its first non-blank line the
> header line `devpro-dispatch: <target>`. `model` (optional): `<provider>/<model id>`; without it
> the child runs on the model a0lite's saved settings name. `background`: true to go on without
> waiting; the child's answer then arrives as a message when it ends. The result opens with the
> terminal session the child runs in; a child still running is waited on, read or ended through
> the terminal tool with that session. A brief, agent or model out of form is refused, naming what
> is wrong.

`DISPATCH_HEADER`, `HEADER_WORD` and `header_line_target` move from `devpro/profiler/capture.py` to
`devpro/profiler/values.py`, which imports only the standard library and so can be imported by
relative path; `capture.py`, `gate.py` and any other reader import them from there. Their behavior
stays as it is.

**TEST:** In `tests/install/test_a0lite_entry.py`, against the pinned real a0lite and a project the
devpro install wrote, as the module's fixture already gives.

The fixture changes: the stub provider and its model `m` become the saved settings of the
fixture's `A0LITE_HOME`, so a dispatched child, whose launch names no provider entry, reaches the
stub. The `Provider` stub answers a request whose first user message is the parent's prompt from
`script`, and any other from `child_script`. A scripted reply may be held on a `threading.Event`
the test sets, which the handler waits on, bounded by `RUN_TIMEOUT`, before answering. Both are
the stub's public HTTP interface, and they let a test hold a parent and its child at chosen points.
A function-scoped fixture rewrites `ACTIVE_PLAN.md` for each of tests 1 to 4 from `STATUS_PLAN`, the
constant the a0lite capture's unit test also writes ([The a0lite capture](the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md)):
a `## Status` table in the shape `tests/dicing/test_edit_plan_ticket.py`'s `PLAN` takes, rows `P1`
and `P2`, `Dispatch` cells empty. A module-scoped `dashboard` fixture serves the real dashboard from
the scratch project by the installed wrapper (`<plugin>/tools/devpro.sh dashboard`), yields its URL
read from the address file, and terminates it at the module's end; tests 1, 2 and 4 take it, so the
dashboard, like the installed project and the stub, is set up once for every test in the module
that uses it. A parent runs as `a0lite message --wait <prompt>` under
`Popen(start_new_session=True)`, concurrent with the test; each test runs its own. Teardown, in
every test that starts one: set every held Event, wait for the parent within `RUN_TIMEOUT`, and
kill its process group (`os.killpg`), which takes the child's bash and the child a0lite with it.
Every brief a test sends has no surrounding whitespace and does not open with a quote, since
a0lite's `message` strips and unquotes its text (`extensions/steer.py`'s `message`,
`core/commands.py`'s `literal`), so the child's message equals the brief as sent. A test reads the
store its session wrote: test 1 the file the card's session names, tests 2 and 3 the files added
under `.profiler-a0lite/` during the run.

`pyproject.toml` registers the pytest marker `slow`, and `just test` deselects it
([Recipes](recipes.md)). Test 4 carries it, and runs only through `just test-slow`.

1. New, integration: `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded`. It
   shows SPEC Shipped files (the tool starts the agent as a child in a terminal session of its own,
   its answer is the tool's result, nothing in the brief runs as shell, the chosen model reaches
   the child), SPEC the agents column (a dispatch shows from its launch and leaves when its child
   ends; the card's name, model, target and session page), SPEC Plan Status Form (a dispatch the
   session waited on writes no note), and ARCHITECTURE the a0lite capture (launch and end records).

   Setup: the `dashboard` fixture. The parent has no `devpro` setting. Its script is `("terminal", {"command": "true"})`, which opens session 0;
   then a `dispatch` call with agent `devpro-architect`, model `stub/m2`, background unset, and a
   brief opening `devpro-dispatch: P1` whose body holds `$(touch pwned)`, a backtick pair and a
   single quote; then a held `"parent done"`. The child's script is one held `"the child's answer"`.

   Steps: while the child is held, poll `GET /board/api/board` until `agents` holds one card;
   release the child; while the parent is held, poll until `agents` is empty; release the parent.

   Oracles, the SPEC statements above and the request bodies the stub recorded: while the child is
   held, the one card's name is `architect`, its model `stub/m2`, its target `P1`, and
   `GET /page/<its session>` answers 200; while the parent is held, `agents` is empty; the child's
   request carries the `<devpro-agent>` section holding the architect body, its last user message
   equals the brief, and its `model` is `m2`; the parent's first request holds no `<devpro-agent>`,
   and its `tools` holds exactly one name besides `terminal`, and that name appears backticked in
   the rendered `skills/development/SKILL.md` between `## Dispatch` and the next `## ` heading; the tool
   message answering the `dispatch` call carries `the child's answer` and a terminal session number
   other than 0; the parent exits 0 with `parent done`, and no `pwned` file stands; the store holds
   a launch and an end record naming one dispatch id, and `GET /api/traces` lists the session with
   harness `a0lite`; `P1`'s `Dispatch` cell is empty.

   It fails on: a launch in session 0 or with an unquoted brief; a `model` dropped, or passed whole
   rather than split; no launch report; no end report — the parent's pid stays alive while it is
   held, so the dead-pid sweep cannot empty the column; records in the claude store, or an a0lite
   store the dashboard does not read; a note for a foreground dispatch; a tool named otherwise than
   the rendered rule names it.

2. New, integration, one case, target `P2`:
   `test_a_background_dispatch_notes_its_package_and_records_its_end_later`. It shows SPEC Plan
   Status Form (a dispatch started in the background writes its note at its launch), SPEC Shipped
   files (a background dispatch's answer arrives as a message when it ends) and ARCHITECTURE a0lite
   entry (the end of a dispatch that ends after the call is recorded by the task). A target the
   table lacks and a whole document are the a0lite capture's unit test
   ([The a0lite capture](the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md),
   item 6), since the capture's run, not the entry, decides the note; the tool's not judging the
   target is test 3's second call.

   Setup: the `dashboard` fixture, as test 1 takes it. The parent's script is a `dispatch` call with
   background set and a brief opening `devpro-dispatch: P2`; a held `"parent done"`; then `"seen"`,
   answering the turn a0lite continues when the finished background session's message joins it
   (`extensions/agent.py`'s `respond`, `extensions/background.py`'s `join`). The child's script is
   one held `"the child's answer"`.

   Steps: wait until the stub has the parent's second request, so the tool call has returned;
   release the child; poll the store until an end record stands, the parent still held; release
   the parent. Oracles: the end record appears while the parent is alive; the parent's third
   request carries a background session's finished message holding `the child's answer`; `P2`'s
   `Dispatch` cell holds the dispatch id the launch record names; the parent's stderr has no
   `devpro: ` line.

   It fails on: no note, or a note keyed on anything but the tool's `background`; an end detected
   only inside the tool call.

3. New, integration, one parent making two calls: `test_a_dispatch_out_of_form_is_refused_naming_why`.
   It shows SPEC Shipped files and Plan Status Form (the refusal names each thing wrong, and no
   child starts; a target is not judged against the status table).

   Setup: the parent's script is a first `dispatch` call whose brief's first line is
   `no header here`; then a second, with the agent `devpro-nobody`, the model `m`, which has no `/`,
   and a brief opening `devpro-dispatch: P9`, a target the table lacks; then `"after the refusal"`.
   Oracles, each tool message against its own call: the first call's names the offending line; the
   second call's names both `devpro-nobody` and `m` and does not name `P9`. Across the run:
   `child_script` was never asked, and no store file was added under `.profiler-a0lite/`. It fails
   on a tool that launches before judging, one that stops at the first failure within a call (the
   second call holds two), one that refuses without saying what, and one that judges the target
   against the table, as `gate.py`'s `dispatch_refusal` does: a refusal names every failure, so
   such a tool names `P9`.

4. New, integration, marked `slow`: `test_a_foreground_dispatch_that_outlasts_its_call_still_ends`.
   It shows ARCHITECTURE a0lite entry (a dispatch still running when the terminal call hands back
   is ended by the task) and SPEC Shipped files (the result names the terminal session the child
   runs in). No route reaches that state faster: a child prints nothing until it answers, so the
   call hands back only after a0lite's real 30-second no-output limit (`extensions/terminal.py`'s
   `TIMES["run"]`), which the test neither patches nor lowers, and the tool's arguments are
   settled without a wait of their own. So it runs on request, through `just test-slow`, and never
   in `just test` or a gate.

   Setup: as test 1's, the `dashboard` fixture included, background unset, target `P1`; the child is held
   past the hand-back. Steps: wait for the parent's second request, whose tool message says the
   command still runs and names its session; release the child; poll the board until `agents` is
   empty and the store until an end record stands, the parent held; release the parent. It fails
   on an end task started only where `background` is set, which leaves the card on the board while
   the parent lives.

Run time, estimated: tests 1 to 3 start five a0lite processes — a parent per test, and a child for
each of tests 1 and 2 — at about two seconds each, and one dashboard. They add about 10 seconds to
`just test`, which takes about 16 seconds today, for about 26 seconds in all. `just test-slow` runs test 4
alone: the module's setup, one dashboard, a parent, a child and the 30-second limit, about 40
seconds.

Changed: `test_a_dispatched_child_runs_with_its_agent_section` is deleted. Test 1 carries its claims:
the agent section reaches the dispatched child, the brief is the child's message, the model is the
one chosen, and a session with no `devpro` setting gets no agent text, which is the parent's first
request. Its launch through a hand-built `bash` command line is the path this design retires.
`test_an_unknown_agent_fails_the_child_naming_it` and
`test_compaction_restates_the_development_skill_it_held` stand unchanged.

