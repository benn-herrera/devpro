# The opencode capture

## The capture and the hook surface

Under opencode the plugin itself records: `profiler.ts` beside the entry
carries the capture, recreated in the plugin's TypeScript against the plugin's hook surface —
`execute.before` and `execute.after` paired on the call's id time every tool call that runs no child
(the `tool`, `sessionID`, `status`, `input` and `result`/`error` the after-hook reports), and the idle
hook appends a lifecycle record the tree does not draw — writing them to its own
`.devpro-temp/.profiler-opencode/<session-id>.jsonl` store, `harness` `"opencode"`, which
`devpro profiler tree` and the dashboard's profiler view render beside the claude sessions', each
record read from its own `.profiler-*` store. A call that dispatches a child — a `subagent` or
`task` call, which from the capture's floor returns at once — is recorded by the pair at its return, the launch
acknowledgment, and carried to its child's end by the child's own signals (Dispatched children).
On a session's first record, and on no later one, the capture reads beside the hooks' payloads the
two facts the stamp records — the plan's title and the directives state
([The operational-context stamp](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md#the-operational-context-stamp))
— and writes the digest's manifest under `.devpro-temp/.profiler-directives/`, which is not a store
and no reader of the stores reads as one. The capture registers no session-start hook — its hooks
are `execute.before`, `execute.after`, `model.request` and `experimental.idle` — so it knows a
record is the session's first by a stat of the store before the append: the record appended to a
store that does not exist or holds no byte is the session's first. The stat reads no content, and
the append reads nothing of the store. A record carries every key of its shape, `null` where
the hook supplies no value, with one exception: a record appended to a store the stat finds holding
bytes drops the `plan` and `directives` keys, neither of them written even as `null`.

## Dispatched children

A `subagent` or `task` call also records the child
session it dispatched: the child's id is the result's top-level `sessionID` — read under the host's
own string guard — or, where the result reports none, the id a background result's prose carries as
`(sessionID: ses_…)`, held to the `ses_`-prefixed token's shape so prose never yields a false one; both
homes are observed live, the 20:52 acknowledgment carrying the field and the 01:53 one carrying the
prose alone. The id
fills the record's `child_agent_id` — where the index groups the child one level under its dispatcher,
the tree on the session's page drawing the dispatch as a context — and the dispatch links to
that child's page. The dispatch record is written at the call's return, the launch acknowledgment:
its `at` is the dispatch moment, and its `duration_ms` the window the acknowledgment's `execute.after`
observed — the cost of firing the dispatch. A follow-up to a dispatched child — the parent's next
`subagent` or `task` call resuming it — is recorded at its return as the call it is, its
acknowledgment naming the child. The child's own signals stand beside the dispatch record,
recorded by the capture's declared session hooks, the child's `model.request` and
`experimental.idle`, the dispatch record never rewritten, and the render joins them to the dispatch
at read, keyed by the session id both name — a join across two stores, the dispatch record's and
the child's, as the claude session page joins a child's `SubagentStop` to its dispatching call by
the child's `agent_id`.
The signals are the two the declared hook
surface delivers for every session, the child's included:

| the child's signal | where it lands | it fills in the dispatch record at the join |
| --- | --- | --- |
| the child's `model.request`, `primary` only — the host's `SessionRequestKind` is `primary`, `compaction`, `title` or `generate`, and only `primary` stamps — the payload names the `agent` and the `model` the child's run carries | the capture's per-session maps, stamped onto the child's idle record | `child_agent_type` — replacing the input-derived guess the acknowledgment recorded — and `model`, replacing the parent-side model the acknowledgment recorded |
| the child's `experimental.idle` whose `background` array is empty — the agent loop finished and nothing is queued | the idle event record, `at` its moment | `duration_ms`: the render replaces the firing cost with the span from the dispatch's `at` to the idle's |

A child may idle more than once — a wake that follows its own background work, or its parent's
follow-up, opens a new episode whose end is a later idle — so the join reads the latest
empty-background idle in the child's store, which converges to the true end as episodes close. An
idle seen with background work listed ends nothing, so a child that opened background work of its own
ends at the idle after that work reported; the span the join reads therefore includes the wait for it,
and is not the child's working time alone. One exception, the killed child's: a session whose last
record is an idle has ended, the background it listed never woke — the idle that stands last ends
the child whatever it listed. The idle record is an event and no tool, its `session` the child's
id, appended to the store that id names — the child's own
`.devpro-temp/.profiler-opencode/<session-id>.jsonl`, which the render reads beside the
dispatch's. It stamps the length of the idle's `background` array, the host's report of the
session's outstanding work, and `null` where the idle carries no array. The capture writes into a
session's store only the records of that session's own events and calls, and infers no close: a
child that never idles has no recorded end, and its page ends it at its last recorded tool call
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
A store may hold `ended`, `discovered` and `resume` records; no reader reads them.

## The stores stay flat

The stores stay flat — the child's id reaches no capture as a parent key, the hierarchy
being what the parent's records state — and a dispatch that fails before creating a child, or whose
result reports no child session, records none. A capture written before it read the result's
top-level `sessionID` carries
the child's id only in its stored result text, and the pages group none of those dispatches.

## What is not recorded, and what a failure does

The model's own `todowrite` notes are not recorded: they are not activity, so the store holds one
record per tool call that did something. A capture that fails raises nothing out of the hook.

## The line's limits

One line holds one record, and the limits that keep it so are `devpro/profiler/values.py`'s:
`NAME_LIMIT`, `ARGS_LIMIT` and `RESULT_LIMIT` clip a field's text as the Python capture clips it, and
`LINE_LIMIT` bounds the written line in bytes, `name` and `session` clipped at the root before
`result` and `args` gives way. The capture appends each line as one write and mends nothing it finds
in the store, as the Python capture does
([Wiring](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)): a line a killed process left
torn, and a record appended onto it, are lines the reader skips.

## The model

No record carries a token count, opencode's or claude's, and no capture or reader opens claude's
transcripts ([Wiring](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)). A claude
session's model is the `model` its `SessionStart` payload names, kept on that event record where
Claude Code sends one — the one claude hook payload that carries a model — so a claude call record
names no model. Two limits are accepted: a dispatched claude agent, which gets no `SessionStart` of
its own, has no model recorded, and a model switched to mid-session is not recorded, a switch
firing no `SessionStart`. A non-dispatch opencode record's `model` names the
model call that issued the tool call, as `providerID/modelID`, the last one the session's `model.request`
hook reported when the record is written, and is recorded at capture alone: `null` where none has run
— a host whose plugin surface offers no such hook records none. A dispatch record's `model` is the
child's own instead, stamped from the child's last `model.request` and filled at the join from the
child's idle record, where the child ran one.

## The empty branch

An opencode record's `branch` is empty on its own account: the capture runs in the host's process,
and the hooks report no branch, so `tree --branch` selects no opencode session.

## The note write under opencode

In the same `execute.after` that appends a `subagent` or `task` call's record — the launch
acknowledgment, or a follow-up's — the capture writes the dispatch note right after the
append, from the reading of the call that append made: the target the brief's header line names
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) and the
child's id — the result's `sessionID`, or the `(sessionID: ses_…)` a background result's prose
carries. Where the target is a package, the capture runs
`devpro edit-plan-ticket <package> --add-agent-id=<child's id>` through the wrapper the install
writes in the plugin's own directory, `tools/devpro.sh`, as an awaited child process, so the host's
thread is not held while it runs; the verb's own idempotence makes a follow-up's second invocation no
second note. Its failure — a refusal or a failed run — leaves the record standing and the note
unwritten, names the reason on stderr, and raises nothing out of the hook, the capture's failure
rule. Where the target is `design`, `plan` or `no-doc-or-ticket`, no verb runs. A brief whose first
non-blank line is no header line writes no note. The write path's whole account, claude's included, is [the dispatch note
write](the-dispatch-note-write.md#the-dispatch-note-write).
