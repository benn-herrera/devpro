# [the-agents-column](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)

**As it stands:**

```text
A running dispatch's color is a function of the dispatch alone: its rank in the order the capture
opened the dispatches of the stores, closed ones included, counted against a fixed palette. The
color is the same at every read and stable while the dispatch runs, distinct among the concurrently
running dispatches up to the palette's size, and shared where more than the palette's size run at
once.
```

**Becomes:**

```text
A running dispatch's color is a function of the dispatch alone: one color, the same in every
visualization of the dispatch — the board's dots and the profiler's pages alike. It is read from a
fixed palette of sixteen hues, alternating in value. The main session's contexts wear the accent,
which is no palette hue, and no dispatch takes it. The color is the same at every read and stable
while the dispatch runs, distinct among the concurrently running dispatches up to the palette's
size, and shared where more than the palette's size run at once.
```

**As it stands:**

```text
A dispatched brief opens with a header line naming its target — a package of the plan's status
table, or the whole active design or whole active plan
([Plan Status Form](../../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)). A dispatch is **joined** where a row of the plan's status
table carries its identifier in the row's `Dispatch` cell, written there once the capture holds the
dispatch's record, and that package's card carries a dot in the dispatch's color while
the dispatch runs. A package several running dispatches work under carries a dot for each. A dispatch no row
names shows unjoined, and colors no dot; an identifier whose dispatch runs no longer colors no dot.
A dispatch whose brief's line names `design` or `plan` joins no row: the Design or Drafted column's
header carries its dot while it runs.
```

**Becomes:**

```text
A dispatched brief's header line names its target: a package of the plan's status table, `design`
for the whole active design, or `plan` for the whole active plan
([Plan Status Form](../../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)). A dispatch is **joined** where a row of the plan's status
table carries its identifier in the row's `Dispatch` cell, written there once the capture holds the
dispatch's record; while it runs, that package's card carries a dot in its color, one dot for each
running dispatch joined to the package. A dispatch whose target is `design` joins no row, and while
it runs the Design column's header carries its dot; one whose target is `plan`, the Drafted
column's header. Header dots sit right-justified in the header cell, one per such dispatch, each in
its dispatch's color, and no card carries the dot of a dispatch whose target is a whole document. A
dispatch neither joined nor targeting a whole document shows unjoined and colors no dot; an
identifier whose dispatch runs no longer colors no dot.
```

