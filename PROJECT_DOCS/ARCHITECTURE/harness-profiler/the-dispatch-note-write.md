# The dispatch note write

Each capture writes the Dispatch cell the same way, after it appends the record of a dispatching
call: where the brief's header line
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) names a package, it
adds the child's id to that package's row through `edit-plan-ticket`, once per record write — the
opencode capture running the verb, the claude and a0lite captures calling the verb's own edit in-process; where
the line names `design`, `plan` or `no-doc-or-ticket`, nothing is written to the table. The note
write reads no store, under any capture: the capture writing it has just appended a record
naming the child, so nothing checks that the stores record the child. The verb judges the target:
a target no row holds is its refusal. A failure —
a refusal or a failed run — leaves the record standing and the note unwritten, names the reason on
stderr, and raises nothing out of the hook; a note the capture cannot write is absent, never
guessed. A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a
header line is named on stderr as well; while the gate applies, it is refused before the call runs,
and where it does not, no note is written. When the gate applies and what it refuses is
[the dispatch gate](the-dispatch-gate.md#the-dispatch-gate).

Under claude the note is written at the `Agent` call's `PostToolUse` whose `tool_response.status`
is `async_launched`, once per dispatch, the record appended first: the child's id is the
response's `agentId`, and the target the header line of the call's `tool_input.prompt`. A call
that did not launch in the background writes no note, and no other record writes one — neither a
`SubagentStart` nor a `SendMessage`, a claude dispatch keeping its launch target. Under opencode
the note is written at the launch acknowledgment, and at a follow-up's, into the row its message's
header line names
([the opencode capture](the-opencode-capture.md#the-opencode-capture)).

Under a0lite the note is written by `profiler dispatch a0lite start` run with `--background`, after
the launch record ([the a0lite capture](the-a0lite-capture.md#the-a0lite-capture)): the dispatch the
`dispatch` tool started with `background` set, the child's id the dispatch id, the target the one
the tool read from the header line. A dispatch the session waited on writes none, even where it runs
on past the tool call. A note the run cannot write is named on its stderr, which the plugin entry
relays to the user.
