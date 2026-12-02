# The dispatch note write

Each capture writes the Dispatch cell the same way, after it appends the record of a dispatching
call: where the brief's header line
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) names a package, it
adds the child's id to that package's row through `edit-plan-ticket`, once per record write — the
opencode capture running the verb, the claude capture calling the verb's own edit in-process; where
the line names `design`, `plan` or `no-doc-or-ticket`, nothing is written to the table. The verb judges the target: a target no row holds is its refusal. A failure —
a refusal or a failed run — leaves the record standing and the note unwritten, names the reason on
stderr, and raises nothing out of the hook; a note the capture cannot write is absent, never
guessed. A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a
header line is named on stderr as well; while the gate applies, it is refused before the call runs,
and where it does not, no note is written.

The gate. Under opencode the gate's trigger is the one plan under way's existence, checked the way
the tree's own readers check it: `ACTIVE_PLAN.md` at the project root, else the `ACTIVE_PLAN/`
tree's entry point (`devpro/profiler/directives.py`'s `PLAN_FILES`, and the state-table reminder's
file-or-directory test). Where it does not exist, opencode has no header-line requirement, and a
dispatch made then, one that writes the plan's or the design's first draft among them, is ungated. Where the plan under way exists, the capture validates the dispatch
act itself at the dispatching call. Under opencode the capture judges the call in its
`execute.before` hook: the hook receives the tool's name and the call's input, and its failure the
host reports as the call's own error — the call never runs and never reaches `execute.after`. The opencode gate judges every
`subagent` or `task` call's brief, a follow-up's included: a missing header line is refused, and a
target that is neither a row of the status table nor one of the literals `design`, `plan` and
`no-doc-or-ticket` is refused, the refusal naming what was missing, the accepted form and the valid
targets — the draft, error check and revise loop the dispatcher already works — and nothing else is
read of the brief.

Under claude the gate is a hook entry of its own, the synchronous `PreToolUse` entry on `Agent`
running `profiler gate claude` (`devpro/profiler/gate.py`;
[wiring](wiring.md#wiring)), and its trigger is every
`Agent` call, at every depth, whether or not the plan under way exists. It refuses a call whose
`tool_input.prompt` opens with no header line, or with one whose target is neither a row of the
status table — read through `doccheck.planform`'s reader of the active plan and its status
document, no rows where no plan exists, and a package target refused where the status document
cannot be read — nor `design`, `plan` or `no-doc-or-ticket`; whose `run_in_background` is not
`true`; or whose `description` does not open with `[<target>] `, the header line's target in
brackets and a space, a differing bracket refused naming both values. The header line is read by
the capture's own pattern. The two gates' refusals are one text through the accepted form: the
`refused: ` lead, the missing part, the sentence naming the target a dispatched agent's own dispatches
take, and the accepted form's header line and valid targets, after which claude's adds its background
and description clauses. A refusal is
the hook's exit 2 with its message on stderr, which claude hands the dispatching agent as text, and
no child starts. A call the gate passes exits 0 with nothing on stdout. Any failure of the gate's
own refuses the call as a refusal does, exit 2, its stderr naming the failure and that the gate,
not the brief, failed. The one exception is a gate that runs past its hook entry's timeout: claude
lets that call through unjudged, and nothing in the hook can refuse past its own timeout, so the
entry declares a timeout well above the gate's run time
([wiring](wiring.md#wiring)) and this is the gate's one
known limit. A `SendMessage` call is not judged. `no-doc-or-ticket` is one of the
header line's targets: the dispatch records, and no note is written, the Dispatch cell left empty
and no card's dot naming it. A dispatch the capture read as `no-doc-or-ticket` is the dispatcher's
declaration — that is the residual the gate cannot close, and what remains visible beside it is
stderr's: the malformed first line the capture names today.

Under claude the note is written at the `Agent` call's `PostToolUse` whose `tool_response.status`
is `async_launched`, once per dispatch, the record appended first: the child's id is the
response's `agentId`, and the target the header line of the call's `tool_input.prompt`. A call
that did not launch in the background writes no note, and no other record writes one — neither a
`SubagentStart` nor a `SendMessage`, a claude dispatch keeping its launch target. Under opencode
the note is written at the launch acknowledgment, and at a follow-up's, into the row its message's
header line names
([the opencode capture](the-opencode-capture.md#the-opencode-capture)).
