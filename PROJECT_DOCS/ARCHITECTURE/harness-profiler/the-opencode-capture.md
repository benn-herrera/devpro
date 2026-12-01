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
Beside the hooks' payloads the capture reads the two facts the stamp records — the plan's title and
the directives state ([The operational-context stamp](the-operational-context-stamp.md)) — and the
digest's manifest is written under `.devpro-temp/.profiler-directives/`, which is not a store and
no reader of the stores reads as one.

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
`subagent` or `task` call resuming it — is recorded at its return as the same dispatch's reopen,
not a second dispatch: where the child's id already names records in the stores, the capture
writes a resume record — the opening record of the child's next run, an event and no tool, its
`session` the child's id, as the idle record is — into the store that id names, and no second
dispatch record stands beside the first. The child's own signals then stand beside it, recorded
by the capture's declared session hooks, the child's `model.request` and `experimental.idle`, the
dispatch record never rewritten, and the
render joins them to the dispatch at read, keyed by the session id both name — a join across two
stores, the dispatch record's and the child's, the pattern of the claude records' stop join and the
reason its degrade exists: the session page marks a dispatching call running exactly where the
agents column's running set holds its dispatch, a call that never stopped included.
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
record is an idle has ended, the background it listed never woke — the idle that stands last ends the
child whatever it listed, and no record follows to wake it; a resume record is the one record that
does. The
idle record is an event and no tool, its `session` the child's id, appended to the store that id
names — the child's own `.devpro-temp/.profiler-opencode/<session-id>.jsonl`, which the render
reads beside the dispatch's. A child whose end signal never comes — killed — is not left without a close while the capture can
still ask the host. At the idle event — the host's `experimental.idle` payload, whose `background`
array lists the background work the session holds outstanding — the idle's own array is the
reconciliation's source, no live map consulted: the array is the parent's account of its outstanding
children, each item of it naming a session — a `subagent` item the child session it runs, the others
the session that owns it — and the close set is the idle's own session's acknowledged children, the
acknowledgment set the session's store carries, that the array does not name; a running grandchild,
a child of a child, is outside this close's reach. Every such child, no close-set member yet ending
it and its store holding records, is ended at that idle — an event whose name is `ended` and no
tool, its `session` the child's id and its `harness` the store's, as the idle record's are, its `at`
the idle's own moment — the render's duration join reads the child's idles alone; an empty array is
the case where every acknowledged child is ended, and an idle carrying no `background` array at all
closes nothing and stamps `null` — the array's absence is not the array's emptiness — and the
stamped count where an array stands is the array's own length, the parent's report of its
outstanding work. A child the capture never writes again, whose store holds
records and no close-set member — no `ended` record yet closing it — does not run on the board
forever: the zombie resolver — the plugin's second writing mechanism beside the idle reconciliation
— discovers it. Driven from the plugin's `setup` — a first pass at startup, before the timer's
registration — then on its cadence: a timer in the plugin; the timer keeps the cadence as the host keeps timers — a tick that fires late runs its
pass whole, and the cadence is the bound on how long a ghost survives on the board — the resolver
reads the host's held list, `ctx.session.list`, the sessions the host still holds, in-process on the
plugin's own Context, and takes its candidates from a scan of the opencode stores it owns — the
children acknowledged without a close, the started-store guard read from records, the scan scoped to
its own store root. Each store is read once per stat digest — its modification time and size — and
read again only once that digest moves; an unchanged store is re-decided from its cached read. The
pass stamps only the stores it discovered, a store the list holds staying unstamped and re-decided
the next tick, and a tick with no candidate to decide reads no held list. The scan is stateless across restarts: a zombie stays discoverable until
the day a close reaches it, so resolution heals after the fact. The candidates the held list does
not hold are the zombie set, and where it is non-empty the resolver writes a discovery event into
each zombie child's store: a record whose `event` is `discovered`, an event and no tool, its
`session` the child's id and its `harness` the store's, its `at` the comparison's own moment — an
exclusive outer bound on the true termination time, which is not and cannot be known; it records a
discovery, not a termination, and is never conflated with real events. The record names the bracket
class it bounds, its `discovery`: `post-hoc` — the held list omitting the child is the post-hoc
condition itself — and the field's two classes map onto the two mechanisms, the idle reconciliation's
`ended` close bounding the `in-session` bracket, the resolver's `discovered` the `post-hoc` one; a
list that cannot be read discovers nothing. The true termination lies in the bracket the child's
last record's `at` opens and the discovery's `at` closes — as wide as the zombie's unrecorded quiet
for a `post-hoc` one the records reach late, a cadence's width for one the reconciliation writes
while the host is live; honest at every width, the discovery event marked and the joins never
reading it as termination data. The started-store guard holds in the resolver as in
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie
while it may still be starting, a store's first record being seconds to minutes behind the launch.
The guard's protection ends there, not at the store: a child acknowledged whose store holds no
record once the dispatch record's `at` — the launch moment the call's return stamps — stands more
than five minutes behind the tick's `now()`, is the
resolver's zombie like any other — the spawn that never ran writes no record for any close to ride
on, and without the discovery its card stands on the board forever. The resolver's candidates are
the scan's stores and, beside them, the dispatch records the stores hold, each `Agent` call
record's `child_agent_id` naming a child: a
child the dispatch records name and no store file holds enters the pass through the records, and
its discovery is the resolver's usual `post-hoc` record, written into the store that child's id
names, creating it
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).

## The stores stay flat

The stores stay flat — the child's id reaches no capture as a parent key, the hierarchy
being what the parent's records state — and a dispatch that fails before creating a child, or whose
result reports no child session, records none. A capture written before it read the result's
top-level `sessionID` carries
the child's id only in its stored result text, and the pages group none of those dispatches.

## What is not recorded, and what a failure does

The model's own `todowrite` notes are not recorded: they are not activity, so the store holds one
record per tool call that did something. A capture that fails raises nothing out of the hook.

## The line's limits and the torn line

One line holds one record, and the limits that keep it so are `devpro/profiler/values.py`'s:
`NAME_LIMIT`, `ARGS_LIMIT` and `RESULT_LIMIT` clip a field's text as the Python capture clips it, and
`LINE_LIMIT` bounds the written line in bytes, `name` and `session` clipped at the root before
`result` and `args` gives way. A line a killed process left torn would fuse the next record onto it,
so an append finds the last newline in the file's tail and truncates to it, renaming the whole store
aside where the file holds no newline at all. The Python capture has no such repair: it appends as it
stands, and its reader skips the torn line.

## Tokens and the model

An opencode record carries no token counts, so the tree's token columns are blank for
its sessions; claude's counts and each claude call's `model` come from its own transcripts under
`~/.claude/projects/`, which is claude's data, not a source the install configures — the model is
that of the assistant message holding the call's tool use, the entry the capture reads the call's
context tokens from, and is recorded at capture alone. A non-dispatch record's `model` names the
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
