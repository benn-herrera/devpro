# Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md` — its findings, and its *Owner decisions*,
which govern where a finding's suggested fix differs. Each finding ID below (A1, B2, …) is the
review's. The items move through the states individually, and the plan lands once the last item's
row is `landed`; PB1 stays `landed` throughout.

Run order, serial: BD1, BD0, BD10, BD2, BD3, BD4, BD5, BD6, BD7, BD8, BD9. Every item shares the
build tree, so none runs concurrently with another. BD0 runs before BD2 because BD2's done-line onward
reads the diced design through `check-design`. BD10 runs next after BD0, once its foreground probe
has reported. Where the probe holds BD10 for the owner's decision, BD2–BD9 wait with it: the serial
order does not pass over a held item. Its work depends on no other item, and once it lands the
agents column shows every later item's dispatches as they run. After it lands, these line numbers
move:

- `read.py`, whose edits start at `joined_session`: BD5's for `_plan_targets`, BD7's for
  `dispatch_hues` and `dispatch_notes`, and BD8's for `running_dispatches` and `dispatcher_of`;
- `capture.py`, where BD10 splits `header_target`'s header match into a function both opening
  records read: BD5's for `header_target`;
- `pages.py`, whose edits start at `with_stop`: BD7's from `contexts_of` on, and BD8's.

The symbols those items name, and their reference searches, still find the code. BD2 builds on BD1's table access and BD3 describes BD2's
verb; BD5 builds on BD1's edit and BD4's opencode half; BD6 follows BD4 in `profiler.ts`; BD8
follows BD7 in `tests/dashboard/`.

Each item closes in one commit carrying its work and its status row.

Contract changes these items make are entries in the design,
[ACTIVE_DESIGN/entry-point.md](../../ACTIVE_DESIGN/entry-point.md). Every
*Becomes* block and every fenced whole text is applied to its target byte for byte: its links are
already written relative to the target file. Only links outside fences would be rebased, and the
entries these items apply carry none. Until BD0 lands, the applied-delta baseline is read from the
monolith: `just dev-devpro check-design --deltas-applied ACTIVE_DESIGN.md` stands at `pairs: 40,
landed: 15, pending: 25` before BD1 (the no-argument `just dev-check-design-deltas-applied` exits
2 while both forms exist, `both forms of the active design exist`). Each item that applies an entry
names in its done-line the count it leaves.

Every brief carries: no dispatched agent edits `ACTIVE_PLAN.md`, `ACTIVE_PLAN_STATUS.md`,
`ACTIVE_DESIGN/`, `ACTIVE_DESIGN.md`, `ACTIVE_PLAN_REVIEW.md` or `ROADMAP.md`.

One review finding takes no change: D's first note, on the capture's module-scope `ticketedit`
import, is settled by the structural import rule (`test_every_import_is_at_module_level`).

Contents:

- [PB1 Post-plan burndown drafting](pb1-post-plan-burndown-drafting.md)
- [BD1 The edit-plan-ticket verb reads and writes the table as the plan-form reader does](bd1-the-edit-plan-ticket-verb-reads-and-writes-the-table-as-the-plan-form-reader-does.md)
- [BD0 check-design reads a diced design as it reads the monolith](bd0-check-design-reads-a-diced-design-as-it-reads-the-monolith.md)
- [BD10 Every claude dispatch shows while it runs, and only then](bd10-every-claude-dispatch-shows-while-it-runs-and-only-then.md)
- [BD2 The status table's Notes column, row add and delete, and each plan's own status document](bd2-the-status-table-s-notes-column-row-add-and-delete-and-each-plan-s-own-status-document.md)
- [BD3 The development skill directs status-table writes through the verb](bd3-the-development-skill-directs-status-table-writes-through-the-verb.md)
- [BD4 The opencode note write moves into the capture](bd4-the-opencode-note-write-moves-into-the-capture.md)
- [BD5 The claude capture and the board read the header target as the verb judges it](bd5-the-claude-capture-and-the-board-read-the-header-target-as-the-verb-judges-it.md)
- [BD6 The opencode resolver reads only the stores that changed](bd6-the-opencode-resolver-reads-only-the-stores-that-changed.md)
- [BD7 One dispatch color, told apart on every surface](bd7-one-dispatch-color-told-apart-on-every-surface.md)
- [BD8 Board and page tidy-up](bd8-board-and-page-tidy-up.md)
- [BD9 The kanban dot rules have one home](bd9-the-kanban-dot-rules-have-one-home.md)
