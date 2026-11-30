# Edit-plan-ticket

`devpro edit-plan-ticket <package> [--set-state=<word>] [--note=<text>] [--add-agent-id=<id>]`
edits one row of the active plan's status table. The **project root** is the nearest ancestor of
the current directory, the directory itself included, that holds an entry named `.git`, found by
looking at the file system; git is not run. The status table is read where a reader of plans reads
it ([Plan Status Form](../plan-status-form.md#plan-status-form)): the status document
`ACTIVE_PLAN_STATUS.md` under the root, where it exists, else the active plan itself.

- At least one of the three options is required; several combine in one call, applied in one
  read-modify-write of the status table's file, under an exclusive lock on a lockfile named by that
  file's path with `.lock` appended, created for the write and removed as the verb exits, so
  overlapping invocations serialize.
- `--set-state=<word>`: `<word>` is one of `drafted`, `dispatchable`, `in-progress`, `landed`,
  matched without regard to case, `in-progress` meaning the form's `in progress`. The State cell's
  state word is replaced and the rest of the cell is kept.
- `--note=<text>`: the text replaces the State cell's note, everything after the state word; with
  `--set-state`, both apply to the one cell.
- `--add-agent-id=<id>`: where the row's `Dispatch` cell already carries `<id>`, the cell is
  unchanged; where it does not, the id is appended, the cell's ids separated by single spaces. An
  identifier no record of the activity capture's stores records is refused. A row's Dispatch cell
  is written by the verb and by no session's hand.
- No other row, cell or file is touched.

| Condition | Stream | Message | Exit |
|---|---|---|---|
| the edit applied | stdout | `plan-ticket edited: <package> <what changed>` | 0 |
| `<package>` names no row | stderr | `no such package: <package>` | 1 |
| `<word>` is none of the four state words | stderr | `not a state: <word>` | 1 |
| `<id>` names no dispatch the stores record | stderr | `no such dispatch: <id>` | 1 |
| no option given, or an unknown option | stderr | the usage error | 2 |
| no project root | stderr | `no project root: run devpro edit-plan-ticket inside a project` | 2 |
| the status table's file cannot be read | stderr | `cannot read: <file>` | 2 |
