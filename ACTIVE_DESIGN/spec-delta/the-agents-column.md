# [The agents column](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md)

**As it stands:**

```
A **running dispatch** is one the activity capture has recorded the start of and not the completion
of. Its start is the child's own, recorded as the child begins, whether the dispatcher waits on the
child or works on beside it. Under either harness, a follow-up that resumes a dispatched child
records the child's next run's start — the resume record — and the dispatch is reopened, not a
second dispatch. A run that ends with no completion of its own recorded — killed, or ended on an
error — is complete at the first later record in which the harness reports it no longer running:
the dispatching session's account of its outstanding work, or the host's account of the sessions it
holds. Every surface that shows whether a dispatch runs — the agents column and the profiler's
session page alike — reads this one definition, so a session's page shows running exactly those of
its dispatches the agents column shows, under either harness and whether the dispatcher waits on
the child or not. Whether a dispatch runs is
the capture's events' answer, read from the same records the
profiler view reads ([Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md#shipped-files)), never a measurement of time and never a poll of any
harness: the board starts no observation of its own. A change in the stores surfaces on the open
page as [live following](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following) follows any watched file.

A dispatch card shows the agent's name without the plugin's namespace
([Rendering](../../PROJECT_DOCS/SPEC/rendering.md#rendering)), the child's model where the capture's records name it, the
session that dispatched it, and a link to the dispatched work's page: one page per harness — the
child session's page under opencode, whose records name the child's session id, and the dispatching
session's page under claude, whose store holds the child's records. A running dispatch's color is a
function of the dispatch alone: one color, the same in every visualization of the dispatch — the
board's dots and the profiler's pages alike. It is read from a fixed palette of sixteen hues,
alternating in value. The main session's contexts wear the accent, which is no palette hue, and no
dispatch takes it. The color is the same at every read and stable while the dispatch runs, distinct
among the concurrently running dispatches up to the palette's size, and shared where more than the
palette's size run at once.

A dispatch's target is the one its latest header line names: the dispatched brief's, or that of
a follow-up that resumes the dispatch with a message opening with a header line. A follow-up
whose message opens with none leaves the earlier target standing, under either harness.
A header line names a target: a package of the plan's status table, `design`
for the whole active design, or `plan` for the whole active plan
([Plan Status Form](../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)). A dispatch is **joined** to the row
of the package its target names, where that row's `Dispatch` cell carries its identifier,
written there once the capture holds the dispatch's record; while it runs, that package's card carries a dot in its color, one dot for each
running dispatch joined to the package. A dispatch whose target is `design` joins no row, and while
it runs the Design column's header carries its dot; one whose target is `plan`, the Drafted
column's header. A header dot is in its dispatch's color, and no card carries the dot of a dispatch
whose target is a whole document. A dispatch neither joined nor targeting a whole document shows unjoined and colors no dot; an
identifier whose dispatch runs no longer colors no dot.
```

**Becomes:**

```
A **running dispatch** is one that its harness's own account of a session's running work lists, as
the session last reported that account to the dashboard. Whether a dispatch runs is that report's
answer and nothing else's. A report replaces whatever the dashboard held for its session, unless
what it holds was read later than the report was; a report naming a
project other than the one the dashboard serves is refused; a session whose process has ended
contributes nothing; and a report that does not reach the dashboard is lost, the column showing the
last report that did. Under claude a session reports as each of its turns ends, a dispatched agent's
turn included, so the column is as fresh as the session's last turn end: a dispatch shows once a
turn ends after its launch; a dispatch that stopped or was cancelled leaves at the next turn end; an
agent between its turns, waiting on background work of its own, is not in its session's account and
does not show; and after the dashboard starts, the column fills as each session's next turn ends.
The column shows only the dispatches of harnesses whose sessions report: an opencode session
reports nothing, and no opencode dispatch shows on the board. A report
surfaces on the open page as [live following](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following)
states.

A dispatch card shows the agent's name without the plugin's namespace
([Rendering](../../PROJECT_DOCS/SPEC/rendering.md#rendering)), its model where its harness's account
names one, the session that reported it, and a link to that session's page. A running dispatch
wears one color on every dot and card of the board, read from a fixed palette of sixteen hues,
alternating in value. The accent is no palette hue, and no dispatch takes it. The color is stable
while the dispatch runs and the dashboard serves, distinct among the concurrently running
dispatches up to the palette's size, and shared where more than the palette's size run at once; a
restarted dashboard may color a dispatch anew.

A dispatch's target is the one its launch declared. A header line names a target: a package of
the plan's status table, `design` for the whole active design, `plan` for the whole active plan, or
`no-doc-or-ticket` ([Plan Status Form](../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)).
Under claude the target is the bracketed one the dispatch's description opens with, which the
dispatch gate holds equal to its brief's header line; it stands for the dispatch's life, a
follow-up that resumes the dispatch leaving it as launched, and work needing another target is a new
dispatch. While a dispatch runs, the card of the package its target names carries a dot in its
color, one dot for each running dispatch whose target is that package; the row's `Dispatch` cell is
the record of the dispatches that worked the package, and no dot is read from it. A dispatch whose
target is `design` colors the Design column's header with its dot; one whose target is `plan`, the
Drafted column's header. A header dot is in its dispatch's color, and no card carries the dot of a
dispatch whose target is a whole document. A dispatch whose target is `no-doc-or-ticket`, names no
package of the status table, or is not declared colors no dot.
```

**As it stands:**

```
package of the status table, or is not declared colors no dot.
```

**Becomes:**

```
package of the status table, or is not declared colors no dot.

A known limit: the accounts of two of a session's turn ends close together may be read in the
reverse of their order, and then the column shows the earlier account until the session's next turn
end.
```

