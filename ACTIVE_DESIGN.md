# Dispatch association and board activity dots

Sessions dispatch agents, and the board shows where each running dispatch's work lands: the plan's
status table lives in its own status document that only the verb writes after creation, a
dispatched brief declares its target in a header line the activity capture reads, the capture
writes the dispatch's identifier into the named row through the `edit-plan-ticket` verb, and the
board dots the package cards and the Design and Drafted column headers a dispatch's work touches —
every dot in the one color the dispatch wears on every surface it shows. For the operators reading
the board, and for the sessions whose bookkeeping over the status table it makes mechanical.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [plan-status-form](PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)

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

### [check-plan](PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md#check-plan)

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

### [kanban/index](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md#kanban)

**As it stands:**

```text
The board reads the files as they are, `ROADMAP.md` in the layout
[check-roadmap](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-roadmap.md#check-roadmap) checks, a plan in the form
[check-plan](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md#check-plan) checks and the active design in the form
[check-design](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md#check-design) checks, and shows a document that holds breaches of its form
all the same.
```

**Becomes:**

```text
The board reads the files as they are, `ROADMAP.md` in the layout
[check-roadmap](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-roadmap.md#check-roadmap) checks, a plan in the form
[check-plan](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md#check-plan) checks and its status document beside it, and the active design in the form
[check-design](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md#check-design) checks, and shows a document that holds breaches of its form
all the same.
```

**As it stands:**

```text
by an edit to the plan, which the board then shows
```

**Becomes:**

```text
by an edit to the plan's status document, which the board then shows
```

### [columns-and-cards](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/columns-and-cards.md#columns-and-cards)

**As it stands:**

```text
A card carries a dot in each running dispatch's color whose
dispatch's identifier the package's row's `Dispatch` cell carries, for only the identifiers whose
dispatch runs (the agents column); an identifier whose dispatch runs no longer colors no dot.
```

**Becomes:**

```text
A card carries a dot for each running dispatch joined to its
package (the agents column).
```

**As it stands:**

```text
Cards in a plan column follow the status table's row order.

**Column header dots.** The Design column's header and the Drafted column's header carry a dot for
each running dispatch whose dispatched brief's header line names the whole active design or the
whole active plan, a dispatch attending the column's document rather than one package
([the agents column](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)). The dots sit right-justified in the header cell, one
per attending dispatch, each in its dispatch's color. A dispatch that attends a whole document
colors no card's dot, and a card's dot never names a dispatch attending the whole document: a
card's dot names a dispatch working under that one package, a header dot names a dispatch attending
the column's whole document.
```

**Becomes:**

```text
Cards in a plan column follow the status table's row order. The Design and Drafted columns' headers
carry dots of their own
([the agents column](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)).
```

### [the-agents-column](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)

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

### [the plan columns are read-only](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-plan-columns-are-read-only.md#the-plan-columns-are-read-only)

**As it stands:**

```text
A work package's state
changes only by an edit to the plan file, which the board shows
([live following](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following)).
```

**Becomes:**

```text
A work package's state
changes only by an edit to the plan's status document, which the board shows
([live following](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following)).
```

### PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md

```text
# edit-plan-ticket

`devpro edit-plan-ticket <package> [--set-state=<word>] [--rating=<word>] [--lifetime=<text>]
[--note=<text>] [--add-agent-id=<id>] [--add-row] [--delete-row]` edits the active plan's status
table: one row's cells, or a row added or deleted. The **project root** is the nearest ancestor of
the current directory, the directory itself included, that holds an entry named `.git`, found by
looking at the file system; git is not run. The status table is read where a reader of plans reads
it ([Plan Status Form](../plan-status-form.md#plan-status-form)): the status document
`ACTIVE_PLAN_STATUS.md` under the root, where it exists, else the active plan itself, in whichever
of its files holds the table. A cell is found by its column's header, matched without regard to
case, wherever that column stands, and a row's cells are the ones a reader of plans reads in it.

- At least one option is required; several combine in one call, applied in one read-modify-write
  of the file holding the status table, under an exclusive lock on a lockfile named by that file's
  path with `.lock` appended, created for the write and removed as the verb exits, so overlapping
  invocations serialize, however many overlap.
- `--set-state=<word>`: `<word>` is one of `drafted`, `dispatchable`, `in-progress`, `landed`,
  matched without regard to case, `in-progress` meaning the form's `in progress`. The State cell
  becomes the form's word.
- `--rating=<word>`: `<word>` is `mechanical` or `expert`, matched without regard to case. The
  Rating cell becomes the word.
- `--lifetime=<text>`: the cell under a `Lifetime` header becomes the text.
- `--note=<text>`: the Notes cell becomes the text; an empty text empties it.
- `--add-agent-id=<id>`: where the row's `Dispatch` cell already carries `<id>`, the cell is
  unchanged; where it does not, the id is appended, the cell's ids separated by single spaces. An
  identifier no record of the activity capture's stores records is refused. A row's Dispatch cell
  is written by the verb and by no session's hand.
- `--add-row`: a row for `<package>` is added after the table's last row, its Package cell
  `<package>`. It takes `--set-state` and `--rating`, and any other option above, for the new row's
  cells; a cell no option names is left empty.
- `--delete-row`: the row of `<package>` is deleted. It takes no other option.
- No other row, cell or file is touched.

| Condition | Stream | Message | Exit |
|---|---|---|---|
| the edit applied | stdout | `plan-ticket edited: <package> <what changed>` | 0 |
| the active plan has no status table | stderr | `no status table: <file>` | 1 |
| `<package>` names no row, and `--add-row` is not given | stderr | `no such package: <package>` | 1 |
| with `--add-row`, `<package>` already names a row | stderr | `package exists: <package>` | 1 |
| with `--add-row`, `<package>` holds a space | stderr | `package ID holds a space: <package>` | 1 |
| `<word>` is none of the four state words | stderr | `not a state: <word>` | 1 |
| `<word>` is neither rating word | stderr | `not a rating: <word>` | 1 |
| `<id>` names no dispatch the stores record | stderr | `no such dispatch: <id>` | 1 |
| an option writes a column the status table has none of | stderr | `the status table has no <Column> column: the row holds no such cell` | 1 |
| no option given, an unknown option, `--add-row` without both `--set-state` and `--rating`, or `--delete-row` with another option | stderr | the usage error | 2 |
| no project root | stderr | `no project root: run devpro edit-plan-ticket inside a project` | 2 |
| the status table's file cannot be read | stderr | `cannot read: <file>` | 2 |
| the status table's file cannot be written | stderr | `cannot write: <file>` | 2 |
```

### PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md

The leaf is removed.

### [dicing-and-checks/index](PROJECT_DOCS/SPEC/dicing-and-checks/index.md#dicing-and-checks)

**As it stands:**

```text
- [dice](dice.md)
```

**Becomes:**

```text
- [dice](dice.md)
- [edit-plan-ticket](edit-plan-ticket.md)
```

### [SPEC](PROJECT_DOCS/SPEC/entry-point.md#spec--devpro)

**As it stands:**

```text
  - [dice](dicing-and-checks/dice.md)
```

**Becomes:**

```text
  - [dice](dicing-and-checks/dice.md)
  - [edit-plan-ticket](dicing-and-checks/edit-plan-ticket.md)
```

## ARCHITECTURE delta

### [the opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)

**As it stands:**

```text
## The dispatch note write

At the same `execute.after` that writes a `subagent` or `task` call's record — the launch
acknowledgment, and each resume's reopening beside it — the capture reads the call's `input` for
the header line [Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)
defines — the brief's first line holding a non-whitespace character. Where the line names a
package, the capture
invokes `devpro edit-plan-ticket <package> --add-agent-id=<child's id>` once per record write,
after the record is appended; the verb's own idempotence makes the resume's second invocation no
second note. The invocation is a subprocess of the hook, and its failure — a refusal or a failed
run — leaves the record standing and the note unwritten, names the reason on stderr, and raises
nothing out of the hook, the capture's failure rule. Where the line names `design` or `plan`, the
record carries the target in a `plan_target` field and no verb runs: the board reads the target
from the record at derivation. A brief whose first non-blank line is no such header line records no
`plan_target` and writes no note — the dispatch shows unjoined, the form a brief without the line
degrades to. The write path's whole account, claude's surface included, is [the dispatch note
write](the-dispatch-note-write.md#the-dispatch-note-write).
```

**Becomes:**

```text
## The note write under opencode

In the same `execute.after` that appends a `subagent` or `task` call's record — the launch
acknowledgment, or a resume's reopening — the capture writes the dispatch note right after the
append, from the reading of the call that append made: the target the brief's header line names
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) and the
child's id — the result's `sessionID`, or the `(sessionID: ses_…)` a background result's prose
carries. Where the target is a package, the capture runs
`devpro edit-plan-ticket <package> --add-agent-id=<child's id>` through the wrapper the install
writes in the plugin's own directory, `tools/devpro.sh`, as an awaited child process, so the host's
thread is not held while it runs; the verb's own idempotence makes a resume's second invocation no
second note. Its failure — a refusal or a failed run — leaves the record standing and the note
unwritten, names the reason on stderr, and raises nothing out of the hook, the capture's failure
rule. Where the target is `design` or `plan`, the record carries it in a `plan_target` field and no
verb runs: the board reads the target from the record at derivation. A brief whose first non-blank
line is no header line records no `plan_target` and writes no note, and the dispatch shows
unjoined. The write path's whole account, claude's included, is [the dispatch note
write](the-dispatch-note-write.md#the-dispatch-note-write).
```

### [the dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write)

**As it stands:**

```text
The Dispatch cell is written by the activity capture alone, on the composing session's declaration
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)); a verb failure
degrades to the unjoined dispatch — no note, no dot, the reason on stderr — never to a wrong note: a
note the capture cannot write is absent, never guessed.

The harnesses differ in one respect, timing: under claude the `Agent` call's launch `PostToolUse`
carries the brief and the child's `agentId` where the call named a background subagent — the note
written at the launch, the dot live for the run. A synchronous `Agent` call completes before its
`PostToolUse` fires: its note is written at the child's end, and the dispatch's dot is post-hoc, the
board's existing treatment of a synchronous claude dispatch. Whether the launch payload's
`agentId` is present is the capture's existing dependence, leaned on by the running set today; a
live dispatch that shows otherwise is the probe that dates it.
```

**Becomes:**

```text
Each capture writes the Dispatch cell the same way, after it appends the record of a dispatching
call: where the brief's header line
([Plan Status Form](../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) names a package, it
adds the child's id to that package's row through `edit-plan-ticket`, once per record write — the
opencode capture running the verb, the claude capture calling the verb's own edit in-process; where
the line names `design` or `plan`, the record carries the target in its `plan_target` and nothing is
written to the table. The verb judges the target: a target no row holds is its refusal. A failure —
a refusal or a failed run — leaves the record standing and the note unwritten, names the reason on
stderr, and raises nothing out of the hook; a note the capture cannot write is absent, never
guessed. A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a
header line is named on stderr as well, and its dispatch shows unjoined. The board takes a
dispatch's target from the first of its records that names one, so a resume whose brief carries no
header line leaves the launch's target standing.

The harnesses differ in when the note is written. Under claude, the launch `PostToolUse` of an
`Agent` call naming a background subagent carries the brief and the child's `agentId`, so the note
is written at the launch and the dispatch's dot is live for its run; a synchronous `Agent` call
completes before its `PostToolUse` fires, so its note is written at the child's end and its dot is
post-hoc. Under opencode the note is written at the launch acknowledgment
([the opencode capture](the-opencode-capture.md#the-opencode-capture)).
```

### [the started-store guard](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)

**As it stands:**

```text
The started-store guard holds in the resolver as in
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie,
for only children whose stores hold records are resolvable
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**Becomes:**

```text
The started-store guard holds in the resolver as in
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie
while it may still be starting, a store's first record being seconds to minutes behind the launch.
The guard's protection ends there, not at the store: a child acknowledged whose store holds no
record once the dispatch record's `at` — the launch moment the call's return stamps — stands more
than five minutes behind the tick's `now()`, is the
resolver's zombie like any other — the spawn that never ran writes no record for any close to ride
on, and without the discovery its card stands on the board forever. The resolver's candidates are
the scan's stores and, beside them, the dispatch records the stores hold, each `Agent` call
record's `child_agent_id` naming a child: a
child the dispatch records name and no store file holds enters the pass through the records, and
its discovery is the resolver's usual `post-hoc` record, written into the store that child's id
names, creating it
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

### [the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)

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

### [the page template and its presentation](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md#the-page-template-and-its-presentation)

**As it stands:**

```text
`--accent`, its labels in the layer's `--on-accent`, and every other hue the palette's `--c0`…`--c15`,
sixteen hues alternating in value so adjacent hues hold apart, the fully unsaturated of the earlier
eight gone from the options the definitions' colors choose among. A context a dispatching call
opens wears that dispatch's color — the palette hue the dispatch's rank derivation names
([the agents column](the-agents-column.md#the-agents-column)) — not the page's
sequence, so one color on every surface the dispatch shows; the page's remaining contexts
keep the sequence hues from 1 up, skipping the root's. No palette hue reads as the accent in the
mode shown.
```

**Becomes:**

```text
`--accent`, its labels in the layer's `--on-accent`, and every other hue the palette's `--c0`…`--c15`,
sixteen hues alternating in value. Consecutive dispatches take consecutive hues, so each hue sits a
wide hue step from the one before it, the first from the last included, and no two hues of a mode
are near alike; each hue's labels hold 4.5:1 text contrast against it in each mode. A context a
dispatching call opens wears that dispatch's color — the palette hue the dispatch's rank derivation
names ([the agents column](the-agents-column.md#the-agents-column)) — not the page's sequence, so
one color on every surface the dispatch shows; the page's remaining contexts keep the sequence hues
from 1 up, skipping the root's and, while any hue remains, every hue a dispatch context on the page
wears. No palette hue reads as the accent in the mode shown.
```

### [harness-profiler/index](PROJECT_DOCS/ARCHITECTURE/harness-profiler/index.md#harness-profiler)

**As it stands:**

```text
- [The opencode capture](the-opencode-capture.md)
```

**Becomes:**

```text
- [The opencode capture](the-opencode-capture.md)
- [The dispatch note write](the-dispatch-note-write.md)
```

### [subsystem-map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md#subsystem-map)

**As it stands:**

```text
- **Development skill** — `development` (`definitions/skills/development.py`): one `SKILL.md` and nine
  supporting files (`references/new-project.md`, `project-documents.md`, `project-setup.md`,
  `adopting.md`, `release.md`, `design.md`, `intermittent-drives.md`, `periodic-review.md`,
  `post-plan-review.md`), carried as `SkillFile`s, delivered under every
```

**Becomes:**

```text
- **Development skill** — `development` (`definitions/skills/development.py`): one `SKILL.md` and the
  supporting files under `references/` that its *Route* table names, carried as `SkillFile`s,
  delivered under every
```

**As it stands:**

```text
in `SKILL.md` and its nine supporting files interpolates;
```

**Becomes:**

```text
in `SKILL.md` and every supporting file interpolates;
```

## Code delta

### [The development skill's *Plan status* section](devpro/definitions/skills/development.py)

The block below is taken verbatim from the skill source; its span is re-derived at take-up by `git grep -n "the identifier of the dispatched agent run" -- devpro/definitions/skills/development.py`.

**As it stands:**

```text
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row's `Dispatch` cell once the capture
  holds the dispatch's record. A dispatched brief opens with a header line,
  `devpro-dispatch: <target>` as the first line of the brief holding a non-whitespace character,
  where `<target>` is a package ID of the plan's status table, or `design` or `plan` for a dispatch
  attending the whole {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}. The cell is the
  capture's to write, and ids accumulate there, one per dispatch, and are not removed.
- **status document** — the file `ACTIVE_PLAN_STATUS.md` at the repository root, holding the
  {ACTIVE_PLAN_TERM}'s status table under a `## Status` heading. Where the status document is absent, the
  first table under a `## Status` heading in the plan itself is the status table.
```

**Becomes:**

```text
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row's `Dispatch` cell once the capture
  holds the dispatch's record. A brief dispatched under a package, or attending the whole
  {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}, opens with a header line,
  `devpro-dispatch: <target>` as the first line of the brief holding a non-whitespace character,
  where `<target>` is that package's ID, or `design` or `plan`; any other brief carries none. The
  cell is the capture's to write — no session writes it, through the verb or otherwise — and ids
  accumulate there, one per dispatch, and are not removed.
```
