# [Plan Status Form](../../PROJECT_DOCS/SPEC/plan-status-form.md)

Refactor, in `devpro/doccheck/planform.py`, `devpro/doccheck/plancheck.py` (item 5) and
`devpro/doccheck/ticketedit.py` (items 2 and 3). The forms the leaf states, and every reader's reading
of them, stay as they are.

1. **`read_layout` classifies each line once.** Today it decides twice per line whether the line is a
   structural heading (level 3 or less) or text: the `runs_on` test asks `h is None or h.level > 3`,
   and the `if`/`elif` chain asks it again arm by arm, its `found is not None` guards repeating
   `h is not None`, and two arms testing `h.level == 3` that differ only on `in_category`. The line is
   classified once, then takes one arm for a heading of level 1 or 2, one for a heading of level 3,
   and one for a text line, which covers no heading and a heading of level 4 or more. Whether the
   reading state (`in_category`, `ticket`, `awaiting`), which runs across lines and files, stays in the
   loop or passes through helpers is the executing agent's call. The current chain's order encodes
   these, and they hold:
   - A heading of level 4 or more is text: it can be a category's `first_text`, and it sets a carried
     ticket's `runs_on`.
   - `TICKET_OUTSIDE` leaves `ticket` and `awaiting` as they are.
   - `OLD_FORM_ITEM` is tested only while no ticket is open and only outside fenced code, and a line
     it reports does not become `first_text`.
   - `first_text` is the first non-blank line, outside fenced code, that no earlier arm took.
2. **`status_table` reads its own headings.** Its signature becomes `status_table(files)`, and it calls
   `file_headings` itself. Its callers — `read_plan`, `ticketedit.apply_edit` and
   `ticketedit._table_file` — each drop their headings argument, and `ticketedit` drops its
   `file_headings` import where nothing else there uses it. Every caller passes today the
   `file_headings` of exactly the files it hands over — `read_plan`'s own `headings`, passed where
   there is no status document, are the plan files' — and `status_table` keeps of them only those
   of each file it reads, so its result is unchanged. `read_plan` keeps its `headings` for
   `_packages`.
3. **`StatusTable.rows` are padded to the header's width once, in `status_table`.** `_packages`'s
   `cells += [""] * …`, which mutates the table's own rows, and `ticketedit._edited_lines`'s `padded`
   copy and its `package_col < len(cells)` guard go. A row longer than the header stays as it is.
   `ticketedit._row_line` works from the row line's own cell spans and is unaffected. The field comment
   on `StatusTable.rows` says the rows are padded.
4. **One helper checks the State cell and the Rating cell.** `_packages` runs one check twice: the
   `_opening_word` call, a `*_WORD` breach where the cell opens with no word, and a `*_TEXT` breach
   where text follows the word, whose accepted text is one template differing only in `State` or
   `Rating`. One helper, given the word pattern, the two breach kinds, the column's name and the
   no-word accepted text, returns the word and reports both breaches. Every accepted text stays byte
   for byte as it is.
5. **One document-order sort key, in `planform`.** `plancheck._document_order(files)` and the inline
   `order` dict and sort key in `design_from_files` are one key, file order then line. It moves into
   `planform`, and `design_from_files` and `plancheck._design_report` use it. `read_plan`'s key stays:
   the status document's breaches keep the order they were found in.
6. **`read_plan` tests `h1 is not None` once,** not once for `title` and again for `h1_at`.
7. **`design_from_files` reads an entry heading's links once.** The `MULTI_LINK` test's
   `link_targets(part.heading)` result is handed to `_entry_target`, which stops reading and counting
   them again.

`_packages`'s one check per status-table field stays: it validates a fixed form. `parked_work` stays,
its finding (COMP-2ea1fa7eb258, `.archify/burndown/rejected/`) rejected. Every breach's kind, path,
line, `found` and `accepted` text, and the order breaches come in, for `check-plan`, `check-design` and
`check-roadmap`; every `Part` field `read_layout` and `design_from_files` produce, `runs_on` and
`first_text` among them; every name `devpro/kanban/board.py`, `devpro/kanban/server.py`,
`devpro/profiler/gate.py` and `devpro/profiler/capture.py` import from `planform` and `ticketedit`;
and every character of a row `edit-plan-ticket` writes but its edited cells: all unchanged.

