# The agents column shows the harness's own running set

The dashboard's agents column shows, live, the dispatches each session's harness last reported
running, read by deterministic tooling alone, so the operator watching the board sees what is at
work now. Under claude every dispatch is refused at its launch unless it runs in the background
and declares its target in both its brief and its description, so every dispatch is in the
harness's report and carries its target there. The activity capture's records are post-hoc data
only: the profiler's pages read them as history and mark nothing running, and the status table's
`Dispatch` cell records which dispatches worked a package.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

Contents:

- [SPEC delta](spec-delta/index.md)
  - [The agents column](spec-delta/the-agents-column.md)
  - [Live following](spec-delta/live-following.md)
  - [The board stores nothing](spec-delta/the-board-stores-nothing.md)
  - [kanban](spec-delta/kanban.md)
  - [Columns and cards](spec-delta/columns-and-cards.md)
  - [Plan Status Form](spec-delta/plan-status-form.md)
  - [Shipped files](spec-delta/shipped-files.md)
- [ARCHITECTURE delta](architecture-delta/index.md)
  - [The agents column](architecture-delta/the-agents-column.md)
  - [The dispatch note write](architecture-delta/the-dispatch-note-write.md)
  - [The dispatch gate](architecture-delta/the-dispatch-gate.md)
  - [The opencode capture](architecture-delta/the-opencode-capture.md)
  - [Serving](architecture-delta/serving.md)
  - [Wiring](architecture-delta/wiring.md)
  - [What `init` writes](architecture-delta/what-init-writes.md)
  - [The page template and its presentation](architecture-delta/the-page-template-and-its-presentation.md)
  - [Repo Layout](architecture-delta/repo-layout.md)
  - [Harnesses and families](architecture-delta/harnesses-and-families.md)
  - [Placeholders](architecture-delta/placeholders.md)
- [Code delta](code-delta/index.md)
  - [The agents column](code-delta/the-agents-column.md)
  - [The dispatch note write](code-delta/the-dispatch-note-write.md)
  - [The opencode capture](code-delta/the-opencode-capture.md)
  - [Plan Status Form](code-delta/plan-status-form.md)
