# [the opencode capture](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)

**As it stands:**

```text
## The dispatch note write

At the same `execute.after` that writes a `subagent` or `task` call's record — the launch
acknowledgment, and each resume's reopening beside it — the capture reads the call's `input` for
the header line [Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)
defines — the brief's first line holding a non-whitespace character. Where the line names a
package, the capture
invokes `devpro edit-plan-ticket <package> --add-agent-id=<child's id>` once per record write,
after the record is appended; the verb's own idempotence makes the resume's second invocation no
second note. The invocation is a subprocess of the hook, and its failure — a refusal or a failed
run — leaves the record standing and the note unwritten, names the reason on stderr, and raises
nothing out of the hook, the capture's failure rule. Where the line names `design` or `plan`, the
record carries the target in a `plan_target` field and no verb runs: the board reads the target
from the record at derivation. A brief whose first non-blank line is no such header line records no
`plan_target` and writes no note — the dispatch shows unjoined, the form a brief without the line
degrades to. The write path's whole account, claude's surface included, is [the dispatch note
write](the-dispatch-note-write.md#the-dispatch-note-write).
```

**Becomes:**

```text
## The note write under opencode

In the same `execute.after` that appends a `subagent` or `task` call's record — the launch
acknowledgment, or a resume's reopening — the capture writes the dispatch note right after the
append, from the reading of the call that append made: the target the brief's header line names
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) and the
child's id — the result's `sessionID`, or the `(sessionID: ses_…)` a background result's prose
carries. Where the target is a package, the capture runs
`devpro edit-plan-ticket <package> --add-agent-id=<child's id>` through the wrapper the install
writes in the plugin's own directory, `tools/devpro.sh`, as an awaited child process, so the host's
thread is not held while it runs; the verb's own idempotence makes a resume's second invocation no
second note. Its failure — a refusal or a failed run — leaves the record standing and the note
unwritten, names the reason on stderr, and raises nothing out of the hook, the capture's failure
rule. Where the target is `design` or `plan`, the record carries it in a `plan_target` field and no
verb runs: the board reads the target from the record at derivation. A brief whose first non-blank
line is no header line records no `plan_target` and writes no note, and the dispatch shows
unjoined. The write path's whole account, claude's included, is [the dispatch note
write](the-dispatch-note-write.md#the-dispatch-note-write).
```

**As it stands:**

```text
reason its degrade exists: `with_stop` marks a background call that never stopped as still running.
```

**Becomes:**

```text
reason its degrade exists: the session page marks a dispatching call running exactly where the
agents column's running set holds its dispatch, a call that never stopped included.
```

