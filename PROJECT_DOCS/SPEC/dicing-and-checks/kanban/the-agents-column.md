# The agents column

The board's last column is the **agents column**, in both modes. It shows the project's running
dispatches: one card per dispatch of an agent that is working now.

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
profiler view reads ([Shipped files](../../../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md#shipped-files)), never a measurement of time and never a poll of any
harness: the board starts no observation of its own. A change in the stores surfaces on the open
page as [live following](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following) follows any watched file.

A dispatch card shows the agent's name without the plugin's namespace
([Rendering](../../../../PROJECT_DOCS/SPEC/rendering.md#rendering)), the child's model where the capture's records name it, the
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
([Plan Status Form](../../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)). A dispatch is **joined** to the row
of the package its target names, where that row's `Dispatch` cell carries its identifier,
written there once the capture holds the dispatch's record; while it runs, that package's card carries a dot in its color, one dot for each
running dispatch joined to the package. A dispatch whose target is `design` joins no row, and while
it runs the Design column's header carries its dot; one whose target is `plan`, the Drafted
column's header. A header dot is in its dispatch's color, and no card carries the dot of a dispatch
whose target is a whole document. A dispatch neither joined nor targeting a whole document shows unjoined and colors no dot; an
identifier whose dispatch runs no longer colors no dot.
