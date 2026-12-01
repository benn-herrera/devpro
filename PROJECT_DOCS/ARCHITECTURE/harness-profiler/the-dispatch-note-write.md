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
header line is named on stderr as well, and its dispatch shows unjoined. The board takes a
dispatch's target from the latest of its records that names one, by the records' `at`. Where two
such records share an `at`, the one standing later in its store file is the later one, and between
two files, the one whose file name sorts later; the stores' read order is a directory listing's
and settles nothing. So a resume whose message opens with a header line moves the dispatch to the
target it names, and a resume whose message carries none leaves the earlier target standing.
Under opencode the follow-up's
acknowledgment already carries its brief's target and writes its note
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)),
so the latest-target read completes the rule there. Under claude the `SendMessage` record carries
it ([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).

Under either harness the note is written as the child starts, so the dispatch's dot is live for its
run. That holds for a claude resume as well: the resume's note is written at the `SendMessage`
call's `PostToolUse`, which comes back once the message is delivered, as the resumed run begins. Under claude the record that writes it first is the child's `SubagentStart`, which carries the
child's id and the target the dispatching call's synchronous `PreToolUse` record holds
([the agents column](the-agents-column.md#the-agents-column)), whether the dispatching `Agent` call
waits on the child or returns at the launch; the call's own `PostToolUse` writes it again, the
verb's idempotence making that no second note. A first `SubagentStart` record that carries no target —
the child's metadata file or the `PreToolUse` record not found, the reason named on stderr — writes
no note, and the note falls to the `Agent` call's `PostToolUse`: at the launch for a call that
returns there, at the child's end for one that waits on it. A resumed start carries no target and
writes no note; the resume's note falls to the `SendMessage` call's `PostToolUse`. The `PreToolUse` record writes no note:
it names no child. Under opencode the note is written at the launch
acknowledgment ([the opencode capture](the-opencode-capture.md#the-opencode-capture)).
