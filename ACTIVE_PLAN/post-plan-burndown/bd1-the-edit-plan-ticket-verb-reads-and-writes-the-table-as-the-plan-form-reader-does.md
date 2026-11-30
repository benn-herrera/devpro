# BD1 The edit-plan-ticket verb reads and writes the table as the plan-form reader does

Lifetime: shipped. Rating: expert — the lock's retry, the public planform surface and the cell-span
rewrite are designed here. No design entry: the fix keeps SPEC's edit-plan-ticket leaf as it
stands; BD2 changes that leaf.

Covers A1, A2, A3, A5; the A notes (architect N3, N4; Python W11, N4, N5, N6, N7); the A tests to
cut; and D's note on architect N5's other half (the note write re-reading every store).

Scope: `devpro/doccheck/ticketedit.py`, `devpro/doccheck/planform.py`, `devpro/doccheck/cli.py`,
`devpro/profiler/read.py` (`_NOTE_TOKENS` and its one use only), `tests/dicing/test_ticketedit.py`,
`tests/dicing/test_planform.py`. `devpro/profiler/capture.py` is not edited: its call
`apply_edit(root, package, Edit(agent_id=agent_id))` (`capture.py:329`) already passes by keyword,
and with the check moved into `run` it simply no longer re-reads the stores. `apply_edit`'s
signature stays `(root, package, edit)`.

Facts it acts on:

- A1, the lock. `ticketedit.py:183-199` `_locked` opens `path + ".lock"`, `flock`s it, and
  `os.remove`s it on exit. A run blocked on the old inode then holds a lock no new run sees. The fix
  keeps SPEC's "removed as the verb exits, so overlapping invocations serialize": after `flock`,
  compare `os.fstat(fd).st_ino` with `os.stat(lock).st_ino`; where they differ or the path is gone,
  close and retry. On exit, remove the lockfile only while it is still this run's inode.
- A2, columns and row shape. `ticketedit.py:160`:
  `if found is None or not found or found[0] != package:` refuses any table whose Package column is
  not first. `ticketedit.py:273-283` `_row_line` re-splits with its own `_PIPE` (`:48`) and writes
  `parts[1 + k]`, assuming a leading `|`; `planform._cells` (`planform.py:281-287`) strips a leading
  `|` only where present. So on a row with no leading pipe, `--set-state` overwrites the Rating
  cell. The fix:
  - locate each cell by its span on the row line, through planform's own splitter;
  - index the cells by the header's columns through one header-to-column function in planform,
    which `planform._packages` (`:462-465`, the `header.index(...)` lines) and the verb share;
  - delete `_PIPE` and `_column`.
- A3, a diced plan with no status document. `ticketedit.py:145-160` locks and re-reads `held`, the
  plan's `entry-point.md`; a table in a leaf fails `table.path != held` (`:157`) and is refused as
  `no such package`. The fix: lock and rewrite `row.path` (`WorkPackage.path`, `planform.py:122`,
  "the file holding the package's status row").
- Architect N3: `apply_edit` reads the plan outside the lock (`:150`), then re-reads inside it
  (`:155`), matching rows by line number (`:159`). Read once, inside the lock.
- A5: `ticketedit.py:24-36` imports planform's private `_STATE`, `_opening_word` and
  `_status_table`. Give planform a public surface for what the verb needs: the status table's file,
  its rows, each row's cell spans, and the state-cell split. Reference search
  `git grep -n '_status_table\|_opening_word\|[^A-Z_]_STATE\b\|_cells(' -- devpro tests` (ran)
  returns `planform.py:281,304,306,319,417,445,487,499` and `ticketedit.py:25,28,29,156,255`.
- Architect N4: the Dispatch-cell id splitter, `ticketedit.py:267` (`cell.split()`), differs from
  the board's `read.py:375` `_NOTE_TOKENS = re.compile(r"[\s,;]+")`, used at `read.py:371`. One
  splitter, in planform beside the Dispatch column it reads, used by both.
- Python W11: `Edit` (`ticketedit.py:54-61`) takes three fields of one type positionally; make it
  `kw_only`. Reference search `git grep -n 'Edit(' -- devpro tests` (ran) returns
  `ticketedit.py:121` and `capture.py:329` (`Edit(agent_id=agent_id)`, already by keyword).
- Architect N5, its other half. `apply_edit` calls `_refuse_unknown_dispatch` (`:143-144`), which
  reads every store through `read_sessions`, although `capture.py`'s caller has just appended the
  record that check looks for. Move the check from `apply_edit` into the verb's `run`, so the CLI
  path still refuses an unknown id as SPEC states, and the capture's in-process call does not
  re-read the stores. `git grep -n 'apply_edit(' -- devpro tests` (ran) returns
  `ticketedit.py:106,135` and `capture.py:329`. A test that expects `apply_edit` itself to refuse an
  unknown id moves to the verb's `run`.
- Python N5: `EDIT_PLAN_TICKET = "edit-plan-ticket"` is in both `cli.py:20` and `ticketedit.py:38`.
  The stream reconfigure in `ticketedit.py:96-97` duplicates the setup `cli.py`'s `run` already does
  for the other verbs. Keep one of each, in `cli.py`.
- Python N6: `_edit` (`:117-121`) and `_word` (`:124-132`) each have one caller; inline them.
  Python N7: the quoted annotation `"list[dict[str, object]]"` at `:210` needs no quotes.
- Python N4: `planform.py:445`
  `table = _status_table(status or files, [h for f in status for h in file_headings(f)] or headings)`.
  Where the status document holds no headings, the `or headings` fallback passes the plan's
  headings, which `_status_table` filters to `h.path == f.path` (`:324`), so it can never find a
  table. Drop the fallback.

Tests:

- A1: with the fix, a third run waits. Run one, holding the lock, exits. A second run, which was
  blocked on it, now holds the lock. A third run that starts at that point must not obtain the lock
  until the second exits. Drive the three runs with threads and events around `_locked`. The test
  fails on today's lock, where the third run creates a new inode and locks it at once. This replaces
  the review's N ≥ 4 concurrent-runs case, which detects the race only when the timing happens to
  hit it.
- A2: a status table whose Package column is not first is edited (it fails on the `found[0]`
  refusal today). A row with no leading `|`, edited with `--set-state`, leaves its Rating cell as
  it stands (it fails today on the overwritten Rating cell).
- A3: a diced plan with no status document, its status table in a leaf, takes an
  `--add-agent-id` into the leaf (it fails today on `no such package`).
- Cut, naming the survivor:
  - `test_the_set_state_spelling_writes_the_form_word` (`test_ticketedit.py:83`) re-proves the
    spelling P2a's case pins;
  - `test_the_parsed_verb_takes_its_package_and_options` (`:210`) asserts argparse's own mapping.

Done-line: `just test devpro` passes (exit 0).

