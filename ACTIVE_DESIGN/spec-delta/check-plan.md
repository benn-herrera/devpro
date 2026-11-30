# [check-plan](../../PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md#check-plan)

**As it stands:**

```text
- **status table**: the table under a `## Status` heading (a level-2 heading whose text is
  `Status`; the section runs to the next heading of level 1 or 2) whose header cells include
  `Package` and `State`, matched without regard to case. The table is read from the status
  document, `ACTIVE_PLAN_STATUS.md` under the project root; where no status document exists, it is
  the first table under a `## Status` heading in the plan, in a diced plan in any of its files. The
  table is found by those two headers alone. The form also has `Rating` and `Dispatch` headers,
  matched without regard to case; other columns are free.
```

**Becomes:**

```text
- **status table**: the table under a `## Status` heading (a level-2 heading whose text is
  `Status`; the section runs to the next heading of level 1 or 2) whose header cells include
  `Package` and `State`, matched without regard to case. The table is read from the plan's status
  document (**The plan checked**); where the plan has none, it is the first table under a
  `## Status` heading in the plan, in a diced plan in any of its files. The table is found by those
  two headers alone. The form also has `Rating`, `Dispatch` and `Notes` headers, matched without
  regard to case; other columns are free.
```

**As it stands:**

```text
are the two files' absolute paths. The status document is `ACTIVE_PLAN_STATUS.md` under the root:
where it exists, the status table is read from it and the plan is read for its headings and its
release line; where it does not, the plan is read whole, its own status table included. The active
design is never read.
```

**Becomes:**

```text
are the two files' absolute paths. A plan's status document is the one the
[plan status form](../plan-status-form.md#plan-status-form) names beside it (**status document**):
`<name>_STATUS.md` beside a monolith `<name>.md` or a diced plan's directory `<name>/` — for the
active plan in either form, `ACTIVE_PLAN_STATUS.md` under the root, whether the plan is named or
found. Where it exists, the
status table is read from it and the plan is read for its headings and its release line; where it
does not, the plan is read whole, its own status table included. The active design is never read.
```

**As it stands:**

```text
| a file of the plan cannot be read | stderr | `cannot read: <file>` | 2 |
```

**Becomes:**

```text
| a file of the plan cannot be read | stderr | `cannot read: <file>` | 2 |
| the status document cannot be read | stderr | `cannot read: <file>` | 2 |
```

**As it stands:**

```text
  `in progress` (dispatched, not yet landed) or `landed` (accepted and committed) states that word,
  lowercase and without markup, as a whole word; any text after it is a note.
```

**Becomes:**

```text
  `in progress` (dispatched, not yet landed) or `landed` (accepted and committed) states that word,
  lowercase and without markup, as a whole word; text after it is a breach, the row's note being its
  `Notes` cell.
```

**As it stands:**

```text
  `mechanical` (every edit enumerated, no design choice and no debugging) or `expert` (anything
  else) states that word, lowercase and without markup, as a whole word; any text after it is a
  note.
```

**Becomes:**

```text
  `mechanical` (every edit enumerated, no design choice and no debugging) or `expert` (anything
  else) states that word, lowercase and without markup, as a whole word; text after it is a breach.
```

**As it stands:**

```text
| a State cell opens with none of the four state words | the row | the cell |
```

**Becomes:**

```text
| a State cell opens with none of the four state words | the row | the cell |
| a State cell holds text after its state word | the row | the cell |
```

**As it stands:**

```text
| a work package's Rating cell opens with neither rating word, an empty cell included | the row | the cell |
```

**Becomes:**

```text
| a work package's Rating cell opens with neither rating word, an empty cell included | the row | the cell |
| a work package's Rating cell holds text after its rating word | the row | the cell |
```

**As it stands:**

```text
| State cell | `State cell opens with no state word` |
```

**Becomes:**

```text
| State cell | `State cell opens with no state word` |
| State cell text | `State cell holds more than its state word` |
```

**As it stands:**

```text
| Rating cell | `Rating cell opens with no rating word` |
```

**Becomes:**

```text
| Rating cell | `Rating cell opens with no rating word` |
| Rating cell text | `Rating cell holds more than its rating word` |
```

