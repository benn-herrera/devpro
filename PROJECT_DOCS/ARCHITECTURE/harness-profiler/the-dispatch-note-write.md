# The dispatch note write

The Dispatch cell is written by the activity capture alone, on the composing session's declaration
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)); a verb failure
degrades to the unjoined dispatch — no note, no dot, the reason on stderr — never to a wrong note: a
note the capture cannot write is absent, never guessed.

Under either harness the note is written as the child starts, so the dispatch's dot is live for its
run. Under claude the record that writes it first is the child's `SubagentStart`, which carries the
child's id and the target the dispatching call's synchronous `PreToolUse` record holds
([the agents column](the-agents-column.md#the-agents-column)), whether the dispatching `Agent` call
waits on the child or returns at the launch; the call's own `PostToolUse` writes it again, the
verb's idempotence making that no second note. A `SubagentStart` record that carries no target —
the child's metadata file or the `PreToolUse` record not found, the reason named on stderr — writes
no note, and the note falls to the `Agent` call's `PostToolUse`: at the launch for a call that
returns there, at the child's end for one that waits on it. The `PreToolUse` record writes no note:
it names no child. Under opencode the note is written at the launch
acknowledgment ([the opencode capture](the-opencode-capture.md#the-opencode-capture)).
