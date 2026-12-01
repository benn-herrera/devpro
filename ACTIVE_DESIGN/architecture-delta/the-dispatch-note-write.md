# [the dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write)

**As it stands:**

```text
The Dispatch cell is written by the activity capture alone, on the composing session's declaration
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)); a verb failure
degrades to the unjoined dispatch — no note, no dot, the reason on stderr — never to a wrong note: a
note the capture cannot write is absent, never guessed.
```

**Becomes:**

```text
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
dispatch's target from the first of its records that names one, so a resume whose brief carries no
header line leaves the launch's target standing.
```

**As it stands:**

```text
The harnesses differ in one respect, timing: under claude the `Agent` call's launch `PostToolUse`
carries the brief and the child's `agentId` where the call named a background subagent — the note
written at the launch, the dot live for the run. A synchronous `Agent` call completes before its
`PostToolUse` fires: its note is written at the child's end, and the dispatch's dot is post-hoc, the
board's existing treatment of a synchronous claude dispatch. Whether the launch payload's
`agentId` is present is the capture's existing dependence, leaned on by the running set today; a
live dispatch that shows otherwise is the probe that dates it.
```

**Becomes:**

```text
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
```

