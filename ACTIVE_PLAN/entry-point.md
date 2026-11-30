# Agent tracking refactor — plan

It cites its design, diced at the repository root, through
[ACTIVE_DESIGN/entry-point.md](../ACTIVE_DESIGN/entry-point.md). Its 11 SPEC delta, 9 ARCHITECTURE
delta and 1 Code delta entries are each cited by a link to its leaf in each package's *Applies*
line below, never carried; each package that implements an entry
applies it to its target verbatim except its relative links, which are rebased to the destination
file, and `just dev-check-design-deltas-applied` verifies the application.

The plan moves the plan status table into a status document the activity capture writes the dispatch
notes of, adds the `edit-plan-ticket` verb the capture writes those notes through, and makes one
dispatch color the same on every surface it shows. The `## Status` table moves into the new
`ACTIVE_PLAN_STATUS.md` only after P1's reader change has landed: P1's reader accepts the table in
either place, but the readers today read the plan alone, and a table moved ahead of them leaves them
finding none.

Out of scope, everywhere below: the in-flight plan and active design are another session's — no
package edits `ACTIVE_PLAN.md`, `ACTIVE_DESIGN/` or `ROADMAP.md`, and migrating the in-flight plan to
the status-document form is nobody's package here; that form change applies at next plan creation,
and the in-flight plan migrates at its merge or dies embedded at its landing.

Run order was linear, P1 through P9, and ran with the owner-directed insertions (P2a, P5a, Z1,
P9b) and P9 ahead of P7 — P7's live probe and P8's claude write path run from the **claude
session**, which takes the plan up from this document and the status document. P6b runs before
P7: the installed claude hook names no wrapper the install writes, so no claude session's store
gains a record until P6b lands and the install is re-run. PR1 and PB1 are held until P7 and P8 land. No concurrency is intended, and every package shares
the build tree. The checkpoint gate is the one CONVENTIONS binds
([the gates](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)); the
landing rule there governs the final gate run.

Contents:

- [Status](status.md)
- [Design](design/index.md)
  - [P1 Status document in the plan-form readers](design/p1-status-document-in-the-plan-form-readers.md)
  - [P2 The edit-plan-ticket verb](design/p2-the-edit-plan-ticket-verb.md)
  - [P3 The dispatch note write, opencode capture](design/p3-the-dispatch-note-write-opencode-capture.md)
  - [P4 The board joins the Dispatch cell](design/p4-the-board-joins-the-dispatch-cell.md)
  - [P5 Sixteen hues, one color home](design/p5-sixteen-hues-one-color-home.md)
  - [P6 Column header dots and the plan_target payload](design/p6-column-header-dots-and-the-plan-target-payload.md)
  - [P7 Live-dispatch probe and the claude launch fixture](design/p7-live-dispatch-probe-and-the-claude-launch-fixture.md)
  - [P8 The claude capture's dispatch-note write](design/p8-the-claude-capture-s-dispatch-note-write.md)
  - [P9 Definitions and skill text](design/p9-definitions-and-skill-text.md)
  - [P2a The verb writes the form's state word](design/p2a-the-verb-writes-the-form-s-state-word.md)
  - [Z1 The resolver discovers the spawn that never ran](design/z1-the-resolver-discovers-the-spawn-that-never-ran.md)
  - [P5a The page-template hue pin follows the palette pair](design/p5a-the-page-template-hue-pin-follows-the-palette-pair.md)
  - [P9b The skill body carries directives; mechanism and rare procedures move to leaves](design/p9b-the-skill-body-carries-directives-mechanism-and-rare-procedures-move-to-leaves.md)
  - [P6b The claude profiler hook runs the wrapper the install writes](design/p6b-the-claude-profiler-hook-runs-the-wrapper-the-install-writes.md)
  - [PR1 Post-plan review](design/pr1-post-plan-review.md)
- [Post-plan burndown](post-plan-burndown/index.md)
  - [PB1 Post-plan burndown drafting](post-plan-burndown/pb1-post-plan-burndown-drafting.md)
  - [BD1 The edit-plan-ticket verb reads and writes the table as the plan-form reader does](post-plan-burndown/bd1-the-edit-plan-ticket-verb-reads-and-writes-the-table-as-the-plan-form-reader-does.md)
  - [BD0 check-design reads a diced design as it reads the monolith](post-plan-burndown/bd0-check-design-reads-a-diced-design-as-it-reads-the-monolith.md)
  - [BD10 Every claude dispatch shows while it runs, and only then](post-plan-burndown/bd10-every-claude-dispatch-shows-while-it-runs-and-only-then.md)
  - [BD2 The status table's Notes column, row add and delete, and each plan's own status document](post-plan-burndown/bd2-the-status-table-s-notes-column-row-add-and-delete-and-each-plan-s-own-status-document.md)
  - [BD3 The development skill directs status-table writes through the verb](post-plan-burndown/bd3-the-development-skill-directs-status-table-writes-through-the-verb.md)
  - [BD4 The opencode note write moves into the capture](post-plan-burndown/bd4-the-opencode-note-write-moves-into-the-capture.md)
  - [BD5 The claude capture and the board read the header target as the verb judges it](post-plan-burndown/bd5-the-claude-capture-and-the-board-read-the-header-target-as-the-verb-judges-it.md)
  - [BD6 The opencode resolver reads only the stores that changed](post-plan-burndown/bd6-the-opencode-resolver-reads-only-the-stores-that-changed.md)
  - [BD7 One dispatch color, told apart on every surface](post-plan-burndown/bd7-one-dispatch-color-told-apart-on-every-surface.md)
  - [BD8 Board and page tidy-up](post-plan-burndown/bd8-board-and-page-tidy-up.md)
  - [BD9 The kanban dot rules have one home](post-plan-burndown/bd9-the-kanban-dot-rules-have-one-home.md)
