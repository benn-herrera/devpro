# [The project's files](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-project-s-files.md)

Refactor, in `devpro/kanban/board.py`. The leaf's reading of the active design, its monolith or its
tree, stays true.

`_read` decides four times whether there is an active design: `design_files(design) if design else
[]`, `if not files`, `if files`, and `design is not None and …` for `diced`. `design_files` never
returns an empty list, so all four are one decision, and `_read` makes it once. Whether `_read` splits
into a roadmap half and a design half, joined by `unlinked`, is the executing agent's call. `_Read`'s
fields and values are unchanged, the `ACTIVE_DESIGN` key in `sha256` with the value `None` where there
is no active design among them.

