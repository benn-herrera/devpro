# [The board stores nothing](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-board-stores-nothing.md)

**As it stands:**

```
The board keeps no state beyond the page and writes no file, in the project or elsewhere, for
itself. A redraw keeps what the page holds; a reload loses it. A restarted server shows the files
as they then are, and nothing else.
```

**Becomes:**

```
The board keeps no state beyond the page and, in memory, each session's latest report of its
running work ([the agents column](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)),
and writes no file, in the project or elsewhere, for itself, the dashboard's own address excepted
([kanban](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md#kanban)). A redraw keeps what the page
holds; a reload loses it. A restarted server shows the files as they then are, and no running
dispatch until the sessions report again.
```

