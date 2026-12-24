# The dispatch gate

The dispatch gate is the check that judges a dispatching call before the call runs: it reads the
brief's header line
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) and refuses
the call, so no child starts, where the form it requires is not met. Each harness's gate is its
own, and they differ in when they apply and in what they require beyond the header line. What a
dispatch the gate passes writes is
[the dispatch note write](the-dispatch-note-write.md#the-dispatch-note-write).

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
cannot be read — nor `design`, `plan` or `no-doc-or-ticket`; or whose `description` does not open with `[<target>] `, the header line's target in
brackets and a space, a differing bracket refused naming both values. The header line is read by
the capture's own pattern. The two gates' refusals are one text through the accepted form: the
`refused: ` lead, the missing part, the sentence naming the target a dispatched agent's own dispatches
take, and the accepted form's header line and valid targets, after which claude's adds its description
clause. A refusal is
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

Under a0lite the gate is the plugin entry's `dispatch` tool's own check
([a0lite entry](../install/a0lite-entry.md#a0lite-entry)), on every call at every depth, whether or
not the plan under way exists. It refuses a brief whose first non-blank line is no header line,
read by `values.header_line_target`, the pattern the claude gate reads, naming the line it found and
the accepted form; it also refuses an agent the plugin holds no single file for and a model not of
the `<provider>/<model id>` form. Where the line yields a target, the tool runs the installed
wrapper as `profiler gate a0lite --target <target>` before it generates the dispatch id, records or
reports the launch, or starts a child. That target-only gate reads the active plan's status table
through the claude gate's own package-target logic: a row's package ID or one of `design`, `plan`
and `no-doc-or-ticket` passes, and any other target is refused, naming the target, the accepted form
and the valid targets. It judges no description. A target refusal is joined to the call's other
failures. A gate that cannot start, runs past the bound or fails refuses the call the same way,
naming the gate's failure. A refusal is the tool's failed result, which a0lite hands the model as
text; no child starts, no launch is recorded and no running set is reported.
The tool is the only dispatch path the a0lite rendering teaches; a child a0lite process started
from the terminal by hand passes no gate.
