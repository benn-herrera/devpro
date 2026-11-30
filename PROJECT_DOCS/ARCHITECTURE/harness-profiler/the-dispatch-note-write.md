# The dispatch note write

The Dispatch cell is written by the activity capture alone, on the composing session's declaration
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)); a verb failure
degrades to the unjoined dispatch — no note, no dot, the reason on stderr — never to a wrong note: a
note the capture cannot write is absent, never guessed.

The harnesses differ in one respect, timing: under claude the `Agent` call's launch `PostToolUse`
carries the brief and the child's `agentId` where the call named a background subagent — the note
written at the launch, the dot live for the run. A synchronous `Agent` call completes before its
`PostToolUse` fires: its note is written at the child's end, and the dispatch's dot is post-hoc, the
board's existing treatment of a synchronous claude dispatch. Whether the launch payload's
`agentId` is present is the capture's existing dependence, leaned on by the running set today; a
live dispatch that shows otherwise is the probe that dates it.
