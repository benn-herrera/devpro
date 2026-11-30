# The agents column

The board panel's payload carries `agents`, the running dispatches the agents column shows
(SPEC.md, Dicing and Checks, Kanban, the agents column), derived from the activity capture's
stores, `.devpro-temp/.profiler-claude/` and `.devpro-temp/.profiler-opencode/`, the directories
[the stores' rename](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-stores-and-their-rename.md#the-stores-and-their-rename) fixed. The derivation reads records only; it runs no subprocess and watches no clock.
Each entry carries the dispatch's `plan_target` where the dispatched brief's header line named
one; the board derives the column header dots from the entries' targets.

A **dispatch** is identified by the id the capture records for the dispatched child: the child
session's id under opencode, the child agent's id — `child_agent_id` — under claude. Under opencode
the dispatch record — the
acknowledgment `execute.after` observed ([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)) — opens it. Under claude the `Agent` tool-call record whose `child_agent_id` names the
child opens it. Under opencode a resume record — a follow-up's opening of the child's next run,
written to the store the child's id names — reopens the dispatch it names, and the run it opens ends
as the first run did. Its closes: the child's idle record with an empty `background` — the latest
one the child's store holds, converging to the true end as episodes close — or that idle standing as
the store's last record, the child that idled with work listed and never woke
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
the capture's `ended` record for the child
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture));
under claude the `SubagentStop` event record, its `agent_id` the child's id
the opening call named — the key the session page's stop join reads: each stop ends the dispatch it
names, and two dispatches of one session close at their own stops. Where the records close nothing under opencode —
a store written under no reconciliation, or one no further record reaches — the dispatch ends at
the discovery event the zombie resolver writes; the resolver writes the opencode stores alone, the
claude stores' closes the claude records' own
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)):
the close-set reads the synthetic type as a close member and the running set shrinks, so the
scan's candidates omit a discovered child thereafter — without the close the resolver would
re-discover the same zombie every cycle. The joins read no event data from it: duration, stamp and model read
the child's idles alone — the discovery event is a close, never an idle, never a termination time,
its `at` an outer bound on the end and not the end itself. Where two closes stand — the capture's `ended` record and a discovery event — both stand as closes,
and each is tested against resumes alone: a close ends where no resume of the same dispatch follows
it, and the closes accumulate — a discovery followed by a newer `ended` still ends from the
discovery, the elementwise rule — with the bracket the discovery's record names `post-hoc`. One resolver cycle is the
interval between two of the resolver's ticks, and the board's poll, re-deriving the running set
every poll, sees a discovery's write within one. The board re-derives the running set on
every poll the panel runs and caches no derivation
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)),
so a discovered ghost's card is gone within one resolver cycle of the host-side resolution. A
dispatch with no close is running.

The panel derives the running set over the records the stores hold and orders it by the opening
record's `at` — the dispatch's first opening, a resume under opencode reopening the dispatch without
re-ranking it. The acknowledgments the collapse joins rank at the opening — the earliest where both
`at`s read as moments, the first-read one otherwise — and a joined acknowledgment opens no rank of
its own, so the dispatch's place in the running set holds however many acknowledgments the capture
adds. Each dispatch's color is read from a fixed palette of sixteen hues, alternating in value, by its
open-order rank over every dispatch the stores' records open, closed ones included, modulo the
palette's size: the same color at every read and stable while the dispatch runs, distinct among the
concurrently running dispatches up to the palette's size and shared beyond it. The derivation is the
dispatch color's one home — the board's dots and the pages' dispatch hues read it alike, the
dispatch's color one hue on every surface it shows. A dispatch card's fields are the records': the agent's
name, the child's model where the records name one — the child's own calls' under opencode, and none
where no record names it, a claude child's records living in no store — the dispatching session, and
the dispatch's identifier, which the card links to `/page/<id>` where that identifier is a session id
— under claude the card links the dispatching session's page, the store holding the child's records.

The board's mode is the status table's: planning while no row of the active plan's status table is
`in progress` or `landed`, execution otherwise — the status table read from the plan's status
document where one exists, the plan itself where not; a project with no active plan is in planning
mode. The watched set gains the stores — the two store
directories watched as directories, not their records one by one, so the poll's cost does not grow
with the sessions' count — and the panel's poll thread, the one loop the board panel already runs
([the board panel](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#the-board-panel)), sees a new record within its poll interval, and the long poll wakes the
open pages. A store that cannot be read is named on stderr as [live following](../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following) names an
unreadable watched file, and the board keeps its last good state until it reads again.
