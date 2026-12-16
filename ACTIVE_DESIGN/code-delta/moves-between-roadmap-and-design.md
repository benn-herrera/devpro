# [Moves between Roadmap and Design](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md)

Refactor, in `devpro/kanban/board.py`. The leaf's moves, the Contents lines they add and remove, and
every `MoveRefused` text stay as they are.

The search for the line of a head file's Contents list that links a path — a `next(...)` over the
range `_listing` returns, testing `_links` — is written three times: twice in `_ticket_removed`, as
`next((k for k in range(*_listing(head_lines)) if _links(head_lines[k], leaf)), None)` for the head of
the leaf's directory and `next((k for k in range(first, end) if _links(entry_lines[k], from_top)),
None)` for the entry point's full listing, and once in `_listed`, as
`next((k for k in range(first, end) if directory and _links(lines[k], index)), None)` for the line that
links the directory's `index.md`. One helper, returning the line's index or None, serves all three.
`_listed` keeps its own `_listing` call for its other uses, and keeps the `directory` guard at the
call. What each move writes, and the order it writes in, are unchanged.

