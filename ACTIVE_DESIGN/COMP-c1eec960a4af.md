# board: one finder for a Contents line linking a path, and one "is there an active design" decision in `_read`

Merged findings: COMP-c1eec960a4af (`_ticket_removed`), COMP-e2ce6dbfb65d (`_read`). Each `.json`
twin stays in `.archify/burndown/`.

The analyzer flagged both for their complexity scores. Lowering a score is not the goal here. The
work is the repeated logic named below, in `devpro/kanban/board.py`.

## The changes

1. **One helper finds the line of a head file's Contents list that links a path.** The same
   search, `next((k for k in range(first, end) if _links(lines[k], path)), None)` over
   `_listing(lines)`, is written three times:
   - `_ticket_removed`, for the head of the leaf's directory;
   - `_ticket_removed` again, for the entry point's full listing;
   - `_listed`, for the line that links the directory's `index.md`. There it is guarded by
     `directory and`.

   Give it one name, such as `_listing_line(lines, path) -> int | None`, and call it at all three
   sites. `_listed` keeps its own `_listing` call for its other uses, and it keeps the
   `directory` guard at the call.
2. **`_read` decides once whether there is an active design.** That decision is now made four
   times:
   - `design_files(design) if design else []`;
   - `if not files`;
   - `if files`;
   - `design is not None and …` for `diced`.

   `design_files` never returns an empty list, so all four are the same decision. Make it once.
   Splitting `_read` into a roadmap half and a design half, joined by `unlinked`, is the coder's
   call. If `_read` stays one function, give it a docstring: it is the only function in the file
   without one, and `_Read`'s docstring describes the result, not the read.

## Scope

Modify `devpro/kanban/board.py`.

## Keep unchanged

- `_Read`'s fields and values. Where there is no active design, that includes the
  `ACTIVE_DESIGN` key in `sha256`, whose value is `None`.
- What each move writes, the order it writes in, and the text of each `MoveRefused`.

## Done when

- One helper finds a Contents list line linking a path, and `_ticket_removed` and `_listed`
  call it.
- `_read` tests for an active design once.
- `just test` and `just lint` pass.

## Verification

No test exercises `kanban/`: the suite was reset in commit `cfacc9d1`. `just test` therefore
shows only that nothing else broke. The moves write files, and they run only through the board
server's `/api` routes. So the report states how the three call sites were checked for unchanged
behavior. Reading is acceptable where nothing else is available, and the report says which
method was used.
