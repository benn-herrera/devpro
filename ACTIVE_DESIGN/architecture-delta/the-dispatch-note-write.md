# [The dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

**As it stands:**

```
where
the line names `design` or `plan`, the record carries the target in its `plan_target` and nothing is
written to the table.
```

**Becomes:**

```
where
the line names `design`, `plan` or `no-doc-or-ticket`, nothing is written to the table.
```

**As it stands:**

```
while the gate applies, it is refused before the call runs,
and where it does not, its dispatch shows unjoined.
```

**Becomes:**

```
while the gate applies, it is refused before the call runs,
and where it does not, no note is written.
```

**As it stands:**

```
The gate. The gate's trigger is the one plan under way's existence, checked the way the tree's own
readers check it: `ACTIVE_PLAN.md` at the project root, else the `ACTIVE_PLAN/` tree's entry point
(`devpro/profiler/directives.py`'s `PLAN_FILES`, and the state-table reminder's file-or-directory
test). Where it does not exist, there is no header-line requirement: nothing to attribute to, and
no tax on a dispatch — and a dispatch made then, one that writes the plan's or the design's first
draft among them, is ungated.
```

**Becomes:**

```
The gate. Under opencode the gate's trigger is the one plan under way's existence, checked the way
the tree's own readers check it: `ACTIVE_PLAN.md` at the project root, else the `ACTIVE_PLAN/`
tree's entry point (`devpro/profiler/directives.py`'s `PLAN_FILES`, and the state-table reminder's
file-or-directory test). Where it does not exist, opencode has no header-line requirement, and a
dispatch made then, one that writes the plan's or the design's first draft among them, is ungated.
```

**As it stands:**

```
Under
claude the capture's synchronous `PreToolUse` entry on `Agent` is the one hook the capture holds in
band, the call waiting on it, and today it denies nothing: its subcommand exits 0 on every path,
the event's handling returns before any append and writes no `PreToolUse` record, and a refusal
message through the hook as it stands reaches the user's permission flow, never the dispatching
agent. What claude can enforce today is post-hoc visibility alone; the requirement — a dispatch
without the header line, or with a target outside the vocabulary, must not pass silently, and the
dispatcher must learn of the refusal in a form it can act on — is stated, and the mechanism that
delivers it on claude is the claude ticket's to decide. The gate judges the dispatching call's
brief and the resuming follow-up's message: a missing header line is refused, and a target that is
neither a row of the status table nor one of the literals `design`, `plan` and `no-doc-or-ticket`
is refused, the refusal naming what was missing, the accepted form and the valid targets — the
draft, error check and revise loop the dispatcher already works — and nothing else is read of the
brief. A `SendMessage` call whose `to` names a session whose store file exists is a resuming
follow-up — the store's existence being the acknowledgement the pre-call gate can read, as
`resumed`'s own test reads it after the call — and its message is judged; one whose `to` names no
session a store holds is no resume, and no gate applies to it.
```

**Becomes:**

```
The opencode gate judges every
`subagent` or `task` call's brief, a follow-up's included: a missing header line is refused, and a
target that is neither a row of the status table nor one of the literals `design`, `plan` and
`no-doc-or-ticket` is refused, the refusal naming what was missing, the accepted form and the valid
targets — the draft, error check and revise loop the dispatcher already works — and nothing else is
read of the brief.

Under claude the gate is a hook entry of its own, the synchronous `PreToolUse` entry on `Agent`
running `profiler gate claude` (`devpro/profiler/gate.py`;
[wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)), and its trigger is every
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
([wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)) and this is the gate's one
known limit. A `SendMessage` call is not judged.
```

**As it stands:**

```
The board takes a
dispatch's target from the latest of its records that names one, by the records' `at`. Where two
such records share an `at`, the one standing later in its store file is the later one, and between
two files, the one whose file name sorts later; the stores' read order is a directory listing's
and settles nothing. So a resume whose message opens with a header line moves the dispatch to the
target it names, and a resume whose message carries none leaves the earlier target standing.
Under opencode the follow-up's
acknowledgment already carries the target its message's header line names and writes its note
([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)),
so the latest-target read completes the rule there. Under claude the `SendMessage` record carries
it ([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).

Under either harness the note is written as the child starts, so the dispatch's dot is live for its
run. Under claude the record that writes it first is the child's `SubagentStart`, which carries the
child's id and the target the dispatching call's synchronous `PreToolUse` record holds
([the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)), whether the dispatching `Agent` call
waits on the child or returns at the launch; the call's own `PostToolUse` writes it again, the
verb's idempotence making that no second note. A first `SubagentStart` record that carries no target —
the child's metadata file or the `PreToolUse` record not found, the reason named on stderr — writes
no note, and the note falls to the `Agent` call's `PostToolUse`: at the launch for a call that
returns there, at the child's end for one that waits on it. A resumed start carries no target and
writes no note; the resume's note falls to the `SendMessage` call's `PostToolUse`, which comes back once the message is delivered, as the resumed run begins. The `PreToolUse` record writes no note:
it names no child. Under opencode the note is written at the launch
acknowledgment ([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)).
```

**Becomes:**

```
Under claude the note is written at the `Agent` call's `PostToolUse` whose `tool_response.status`
is `async_launched`, once per dispatch, the record appended first: the child's id is the
response's `agentId`, and the target the header line of the call's `tool_input.prompt`. A call
that did not launch in the background writes no note, and no other record writes one — neither a
`SubagentStart` nor a `SendMessage`, a claude dispatch keeping its launch target. Under opencode
the note is written at the launch acknowledgment, and at a follow-up's, into the row its message's
header line names
([the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)).
```

