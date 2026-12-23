# The agents column

The board's last column is the **agents column**, in both modes. It shows the project's running
dispatches: one card per dispatch of an agent that is working now.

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
Under opencode a session reports as each of its turns ends — the idle its host marks — a dispatched
agent's idle included, the account being the background work the host still listed: a dispatch
shows once the idle after its launch carries it; a dispatch that stopped or was cancelled leaves at
the next idle that does not; a parent whose account still lists a child that died keeps the child
until its own next idle; an idle that carries no background listing reports nothing and the column shows
the last report that did; and after the dashboard starts, the column fills as each session's next
idle is reported. Under a0lite a session reports as each dispatch it starts launches and as each
one's child process ends, the account being the dispatches it started whose child still runs: a
dispatch shows from its launch and leaves when its child ends, however it ended; and after the
dashboard starts, the column fills as each session's next launch or end is reported. The column
shows only the dispatches of harnesses whose sessions report. A report
surfaces on the open page as [live following](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following)
states.

A dispatch card shows the agent's name without the plugin's namespace
([Rendering](../../../../PROJECT_DOCS/SPEC/rendering.md#rendering)), its model where its harness's account
names one, the session that reported it, and a link to that session's page. A running dispatch
wears one color on every dot and card of the board, read from a fixed palette of sixteen hues,
alternating in value. The accent is no palette hue, and no dispatch takes it. The color is stable
while the dispatch runs and the dashboard serves, distinct among the concurrently running
dispatches up to the palette's size, and shared where more than the palette's size run at once; a
restarted dashboard may color a dispatch anew.

A dispatch's target is the one its launch declared. A header line names a target: a package of
the plan's status table, `design` for the whole active design, `plan` for the whole active plan, or
`no-doc-or-ticket` ([Plan Status Form](../../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)).
Under claude the target is the bracketed one the dispatch's description opens with, which the
dispatch gate holds equal to its brief's header line; under opencode and a0lite it is the one the
dispatched brief's header line names. The target stands for the
dispatch's life, a follow-up that resumes the dispatch leaving it as launched, and work needing
another target is a new dispatch. While a dispatch runs, the card of the package its target names carries a dot in its
color, one dot for each running dispatch whose target is that package; the row's `Dispatch` cell is
the record of the dispatches that worked the package, and no dot is read from it. A dispatch whose
target is `design` colors the Design column's header with its dot; one whose target is `plan`, the
Drafted column's header. A header dot is in its dispatch's color, and no card carries the dot of a
dispatch whose target is a whole document. A dispatch whose target is `no-doc-or-ticket`, names no
package of the status table, or is not declared colors no dot.

A known limit: the accounts of two of a session's turn ends close together may be read in the
reverse of their order, and then the column shows the earlier account until the session's next turn
end.
