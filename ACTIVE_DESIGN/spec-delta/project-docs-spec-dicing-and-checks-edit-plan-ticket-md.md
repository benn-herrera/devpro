# PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md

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

