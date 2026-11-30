# Dispatch association and board activity dots

Sessions dispatch agents, and the board shows where each running dispatch's work lands: the plan's
status table lives in its own status document that only the verb writes after creation, a
dispatched brief declares its target in a header line the activity capture reads, the capture
writes the dispatch's identifier into the named row through the `edit-plan-ticket` verb, and the
board dots the package cards and the Design and Drafted column headers a dispatch's work touches —
every dot in the one color the dispatch wears on every surface it shows. For the operators reading
the board, and for the sessions whose bookkeeping over the status table it makes mechanical.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

Contents:

- [SPEC delta](spec-delta/index.md)
  - [plan-status-form](spec-delta/plan-status-form.md)
  - [check-plan](spec-delta/check-plan.md)
  - [kanban/index](spec-delta/kanban-index.md)
  - [columns-and-cards](spec-delta/columns-and-cards.md)
  - [the-agents-column](spec-delta/the-agents-column.md)
  - [the plan columns are read-only](spec-delta/the-plan-columns-are-read-only.md)
  - [PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md](spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md)
  - [PROJECT_DOCS/SPEC/deployed-surfaces/edit-plan-ticket.md](spec-delta/project-docs-spec-deployed-surfaces-edit-plan-ticket-md.md)
  - [dicing-and-checks/index](spec-delta/dicing-and-checks-index.md)
  - [SPEC](spec-delta/spec.md)
  - [shipped-files](spec-delta/shipped-files.md)
- [ARCHITECTURE delta](architecture-delta/index.md)
  - [the opencode capture](architecture-delta/the-opencode-capture.md)
  - [the dispatch note write](architecture-delta/the-dispatch-note-write.md)
  - [the started-store guard](architecture-delta/the-started-store-guard.md)
  - [the agents column](architecture-delta/the-agents-column.md)
  - [the page template and its presentation](architecture-delta/the-page-template-and-its-presentation.md)
  - [harness-profiler/index](architecture-delta/harness-profiler-index.md)
  - [subsystem-map](architecture-delta/subsystem-map.md)
  - [wiring](architecture-delta/wiring.md)
  - [what-init-writes](architecture-delta/what-init-writes.md)
- [Code delta](code-delta/index.md)
  - [The development skill's *Plan status* section](code-delta/the-development-skill-s-plan-status-section.md)
