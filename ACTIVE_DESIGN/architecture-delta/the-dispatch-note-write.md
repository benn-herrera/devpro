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

