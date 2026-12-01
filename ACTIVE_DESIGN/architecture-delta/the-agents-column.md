# [the agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)

**As it stands:**

```text
The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), derived from the activity capture's
stores, `.devpro-temp/.profiler-claude/` and `.devpro-temp/.profiler-opencode/`, the directories
[the stores' rename](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md#the-stores-and-their-rename) fixed. The derivation reads records only; it runs no subprocess and watches no clock.
```

**Becomes:**

```text
The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), derived from the activity capture's
stores, `.devpro-temp/.profiler-claude/` and `.devpro-temp/.profiler-opencode/`, the directories
[the stores' rename](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md#the-stores-and-their-rename) fixed. The derivation reads records only; it runs no subprocess and watches no clock.
Each entry carries the dispatch's `plan_target` where the dispatched brief's header line named
one; the board derives the column header dots from the entries' targets.
```

**As it stands:**

```text
Each dispatch's color is read from a fixed palette by its open-order rank over every
dispatch the stores' records open, closed ones included, modulo the palette's size: the same color at
every read and stable while the dispatch runs, distinct among the concurrently running dispatches up
to the palette's size and shared beyond it.
```

**Becomes:**

```text
Each dispatch's color is read from a fixed palette of sixteen hues, alternating in value, by its
open-order rank over every dispatch the stores' records open, closed ones included, modulo the
palette's size: the same color at every read and stable while the dispatch runs, distinct among the
concurrently running dispatches up to the palette's size and shared beyond it. The derivation is
the dispatch color's one home — the board's dots and the pages' dispatch hues read it alike, the
dispatch's color one hue on every surface it shows.
```

**As it stands:**

```text
The board's mode is the status table's: planning while no row of the active plan's status table is
`in progress` or `landed`, execution otherwise — the plan the board already reads, read once more;
a project with no active plan is in planning mode.
```

**Becomes:**

```text
The board's mode is the status table's: planning while no row of the active plan's status table is
`in progress` or `landed`, execution otherwise — the status table read from the plan's status
document where one exists, the plan itself where not; a project with no active plan is in planning
mode.
```

**As it stands:**

```text
Under claude the `Agent` tool-call record whose `child_agent_id` names the
child opens it. Under opencode a resume record — a follow-up's opening of the child's next run,
written to the store the child's id names — reopens the dispatch it names, and the run it opens ends
as the first run did.
```

**Becomes:**

```text
Under claude the child's `SubagentStart` event record opens it, and so does the `Agent` tool-call
record whose `child_agent_id` names the child; the collapse joins the two as one dispatch, ranked
at the earlier. The
`SubagentStart` record is the host's report that the child began, written before the dispatching
call returns, so a dispatch whose dispatcher waits on it opens as it starts, as one launched in the
background does. The capture copies the payload's `agent_id`, the child's id, into the record's
`child_agent_id`. When the child starts, the brief is in neither its own transcript nor the
parent's, so the target comes from the dispatching call: a synchronous `PreToolUse` capture on the
`Agent` tool writes a `PreToolUse` event record holding the call's `tool_use_id` and, where the
brief's header line names one, its `plan_target` — a record that opens nothing, carrying no `tool`
and no `child_agent_id`. At `SubagentStart` the capture reads `toolUseId` from the child's metadata
file, `<session>/subagents/agent-<id>.meta.json`, finds the `PreToolUse` record of the session's
store whose `tool_use_id` it is, and copies that record's `plan_target` onto the `SubagentStart`
record. Where the metadata file, its `toolUseId` or the matching record is missing, the
`SubagentStart` record carries no target, the capture names on stderr which it met, and the record
leaves the target the dispatch's other records name standing. The dispatch note follows the
`SubagentStart` record as it follows the `Agent` record, the verb's idempotence making the second
write no second note. A resume reopens the dispatch it names, and the run it opens ends
as the first run did: under opencode the resume record — a follow-up's opening of the child's next run, written to
the store the child's id names; under claude either of two records, each reopening on its own: a
`SubagentStart` record for a child a close already ended — the host's report that the resumed child
began again — and the `SendMessage` tool-call record whose `resumes` field names the child — the
call's `to`, which the capture copies into the field at the call's `PostToolUse`, a failed call
resuming nothing.
```

**As it stands:**

```text
under claude the `SubagentStop` event record, its `agent_id` the child's id
the opening call named — the key the session page's stop join reads: each stop ends the dispatch it
names, and two dispatches of one session close at their own stops.
```

**Becomes:**

```text
under claude the `SubagentStop` event record, its `agent_id` the child's id
the opening call named — the key the session page's stop join reads: each stop ends the dispatch it
names, and two dispatches of one session close at their own stops; and under claude the dispatching
session's `Stop` event record whose `background_agents` omits a child that session opened before
it — the run that ended with no `SubagentStop` of its own, as a run an API error ends does.
```

**As it stands:**

```text
A dispatch with no close is running.
```

**Becomes:**

```text
A dispatch with no close is running. Every close under either harness ends the dispatch only where
no resume of it follows the close. The capture copies a `Stop` record's `background_agents` from
the payload's `background_tasks`, which the hook reference states lists the session's in-flight
tasks: the `id` of each entry whose `type` is `subagent`, the agent id the launch returned. A
`Stop` payload carrying no `background_tasks` records no `background_agents` and closes nothing.
The reconciliation reads the parent's `Stop` alone, never a `SubagentStop`'s copy of the list: at
its own `Stop` the parent is between turns, launching nothing the list could not yet name. The
list names backgrounded tasks alone, so a child dispatched in the foreground from inside a
subagent, still at work at the parent's `Stop`, is closed there. The session page holds no close
rule of its own: `joined_session`, the read boundary that already reads every store, marks
running each dispatching record whose dispatch the running set holds, by the same derivation the
running set reads, so the page marks running exactly the dispatches the agents column shows,
under either harness. A claude dispatch whose child has started and whose `Agent` call has not yet
returned shows on the page as a call row read from its `SubagentStart` record, until the call's
own record stands. A run closed with no `SubagentStop` keeps the launch record's duration as the
capture wrote it.
```

**As it stands:**

```text
the dispatch's first opening, a resume under opencode reopening the dispatch without
re-ranking it.
```

**Becomes:**

```text
the dispatch's first opening, a resume under either harness reopening the dispatch without
re-ranking it.
```

