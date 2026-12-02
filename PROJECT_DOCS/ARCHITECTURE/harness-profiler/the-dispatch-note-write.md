# The dispatch note write

Each capture writes the Dispatch cell the same way, after it appends the record of a dispatching
call: where the brief's header line
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) names a package, it
adds the child's id to that package's row through `edit-plan-ticket`, once per record write — the
opencode capture running the verb, the claude capture calling the verb's own edit in-process; where
the line names `design` or `plan`, the record carries the target in its `plan_target` and nothing is
written to the table. The verb judges the target: a target no row holds is its refusal. A failure —
a refusal or a failed run — leaves the record standing and the note unwritten, names the reason on
stderr, and raises nothing out of the hook; a note the capture cannot write is absent, never
guessed. A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a
header line is named on stderr as well; while the gate applies, it is refused before the call runs,
and where it does not, its dispatch shows unjoined.

The gate. The gate's trigger is the one plan under way's existence, checked the way the tree's own
readers check it: `ACTIVE_PLAN.md` at the project root, else the `ACTIVE_PLAN/` tree's entry point
(`devpro/profiler/directives.py`'s `PLAN_FILES`, and the state-table reminder's file-or-directory
test). Where it does not exist, there is no header-line requirement: nothing to attribute to, and
no tax on a dispatch — and a dispatch made then, one that writes the plan's or the design's first
draft among them, is ungated. Where the plan under way exists, the capture validates the dispatch
act itself at the dispatching call. Under opencode the capture judges the call in its
`execute.before` hook: the hook receives the tool's name and the call's input, and its failure the
host reports as the call's own error — the call never runs and never reaches `execute.after`. Under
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
session a store holds is no resume, and no gate applies to it. `no-doc-or-ticket` is one of the
header line's targets: the dispatch records, and no note is written, the Dispatch cell left empty
and no card's dot naming it. A dispatch the capture read as `no-doc-or-ticket` is the dispatcher's
declaration — that is the residual the gate cannot close, and what remains visible beside it is
stderr's: the malformed first line the capture names today.

The board takes a
dispatch's target from the latest of its records that names one, by the records' `at`. Where two
such records share an `at`, the one standing later in its store file is the later one, and between
two files, the one whose file name sorts later; the stores' read order is a directory listing's
and settles nothing. So a resume whose message opens with a header line moves the dispatch to the
target it names, and a resume whose message carries none leaves the earlier target standing.
Under opencode the follow-up's
acknowledgment already carries the target its message's header line names and writes its note
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)),
so the latest-target read completes the rule there. Under claude the `SendMessage` record carries
it ([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).

Under either harness the note is written as the child starts, so the dispatch's dot is live for its
run. Under claude the record that writes it first is the child's `SubagentStart`, which carries the
child's id and the target the dispatching call's synchronous `PreToolUse` record holds
([the agents column](the-agents-column.md#the-agents-column)), whether the dispatching `Agent` call
waits on the child or returns at the launch; the call's own `PostToolUse` writes it again, the
verb's idempotence making that no second note. A first `SubagentStart` record that carries no target —
the child's metadata file or the `PreToolUse` record not found, the reason named on stderr — writes
no note, and the note falls to the `Agent` call's `PostToolUse`: at the launch for a call that
returns there, at the child's end for one that waits on it. A resumed start carries no target and
writes no note; the resume's note falls to the `SendMessage` call's `PostToolUse`, which comes back once the message is delivered, as the resumed run begins. The `PreToolUse` record writes no note:
it names no child. Under opencode the note is written at the launch
acknowledgment ([the opencode capture](the-opencode-capture.md#the-opencode-capture)).
