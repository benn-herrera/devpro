# [plan-status-form](../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)

**As it stands:**

```text
Where they are, all at the repository root: the roadmap's tickets at `ROADMAP.md`, the plan under
way at `ACTIVE_PLAN.md` or, where the plan passed the plan size limit before approval and was diced,
the tree `ACTIVE_PLAN/`, its post-plan review's findings at `ACTIVE_PLAN_REVIEW.md`, the design
under way at `ACTIVE_DESIGN.md`, and plans and designs set aside in `ROADMAP_DESIGNS/`.
```

**Becomes:**

```text
Where they are, all at the repository root: the roadmap's tickets at `ROADMAP.md`, the plan under
way at `ACTIVE_PLAN.md` or, where the plan passed the plan size limit before approval and was diced,
the tree `ACTIVE_PLAN/`, the plan's status table at `ACTIVE_PLAN_STATUS.md`, its post-plan review's
findings at `ACTIVE_PLAN_REVIEW.md`, the design under way at `ACTIVE_DESIGN.md`, and plans and
designs set aside in `ROADMAP_DESIGNS/`.
```

**As it stands:**

```text
(`ACTIVE_DESIGN.md` becomes `<topic>_DESIGN.md`, a diced `ACTIVE_DESIGN/` becomes
`<topic>_DESIGN/`); the plan drops its `Release:` line.
```

**Becomes:**

```text
(`ACTIVE_DESIGN.md` becomes `<topic>_DESIGN.md`, `ACTIVE_PLAN_STATUS.md` becomes
`<topic>_PLAN_STATUS.md`, a diced `ACTIVE_DESIGN/` becomes `<topic>_DESIGN/`); the plan drops its
`Release:` line.
```

**As it stands:**

```text
- The status table sits in the status document under a `## Status` heading, and its headers include
  `Package`, `State`, `Rating` and `Dispatch`. Other columns are free.
```

**Becomes:**

```text
- The status table sits in the status document under a `## Status` heading, and its headers include
  `Package`, `State`, `Rating`, `Dispatch` and `Notes`. Other columns are free.
```

**As it stands:**

```text
- A dispatch note is written when the dispatch returns, into the row of the package the dispatch
  works under, and is never inferred from brief or message text.
```

**Becomes:**

```text
- A dispatch note is written once the capture holds the dispatch's record, by the activity
  capture, into the row of the package the dispatched brief's header line names, and nothing is read
  from the brief beyond that line's declaration. The Dispatch cell is the capture's to write, and no
  session edits it by hand.
```

**As it stands:**

```text
- Takes the first table under a `## Status` heading whose headers include `Package` and `State` as
  the status table.
```

**Becomes:**

```text
- Takes the status document's table under a `## Status` heading whose headers include `Package` and
  `State` as the status table; where no status document exists, the first such table in the plan
  itself.
```

**As it stands:**

```text
- Reads the identifiers a row's State cell's note carries as the dispatch notes naming the
  dispatches the package is under.
```

**Becomes:**

```text
- Reads the identifiers a row's Dispatch cell carries as the dispatch notes naming the dispatches
  the package is under.
```

**As it stands:**

```text
- **status table** — the one table under a plan's `## Status` heading whose headers include
  `Package` and `State`, one row per work package.
```

**Becomes:**

```text
- **status document** — the file beside a plan that holds its status table, named by the plan's
  name with `_STATUS` appended: `ACTIVE_PLAN_STATUS.md` for the plan under way, monolith or tree,
  and `<topic>_PLAN_STATUS.md` for a plan set aside as `<topic>_PLAN.md` or `<topic>_PLAN/`.
- **status table** — the one table under the `## Status` heading of a plan's status document whose
  headers include `Package` and `State`, one row per work package.
```

**As it stands:**

```text
- A state cell opens with one of four words: `drafted`, not yet ready to hand to an agent as it
  stands; `dispatchable`, ready to hand to an agent as it stands; `in progress`, dispatched and not
  yet landed; `landed`, accepted and committed. Anything after the word is a note.
```

**Becomes:**

```text
- A state cell holds one of four words and nothing else: `drafted`, not yet ready to hand to an
  agent as it stands; `dispatchable`, ready to hand to an agent as it stands; `in progress`,
  dispatched and not yet landed; `landed`, accepted and committed.
```

**As it stands:**

```text
- A rating cell opens with one of two words: `mechanical`, every edit enumerated, no design choice
  and no debugging; `expert`, anything else. Anything after the word is a note.
```

**Becomes:**

```text
- A rating cell holds one of two words and nothing else: `mechanical`, every edit enumerated, no
  design choice and no debugging; `expert`, anything else.
- A notes cell holds the row's note: any text, or none.
```

**As it stands:**

```text
- A dispatch note is written once the capture holds the dispatch's record, by the activity
```

**Becomes:**

```text
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**: `devpro-dispatch: <target>` as the brief's first line holding
  a non-whitespace character, `<target>` the package's ID, `design` or `plan`. Any other brief
  carries no header line.
- A dispatch note is written once the capture holds the dispatch's record, by the activity
```

**As it stands:**

```text
- Reads a row with no state word, or opening with any other word, as an error.
```

**Becomes:**

```text
- Reads a row with no state word, or opening with any other word, as an error, and a State or
  Rating cell holding text after its word as an error.
```

