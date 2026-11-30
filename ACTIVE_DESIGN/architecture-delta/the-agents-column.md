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

