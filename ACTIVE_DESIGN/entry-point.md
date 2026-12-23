# a0lite dispatch tool: the one dispatch path, reported to the agents column and recorded

Under a0lite, a session dispatches an agent with a `dispatch` tool. devpro's a0lite plugin entry
registers the tool, and it replaces the terminal command the `development` skill used to teach. The
tool refuses a brief that has no header line, an agent the plugin does not hold, and a model given
in the wrong form; it says why. Otherwise it starts the child a0lite process through a0lite's own
terminal tool. The dashboard's agents column then shows each running a0lite dispatch, and the
activity capture records each dispatch's launch and end. The plan table's `Dispatch` cell gets its
note, as under the other harnesses. The profiler's index and pages read the new a0lite store.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

Contents:

- [SPEC delta](spec-delta/index.md)
  - [Shipped files](spec-delta/shipped-files.md)
  - [Plan Status Form](spec-delta/plan-status-form.md)
  - [The agents column](spec-delta/the-agents-column.md)
  - [Rendering](spec-delta/rendering.md)
  - [Guide and README](spec-delta/guide-and-readme.md)
- [ARCHITECTURE delta](architecture-delta/index.md)
  - [a0lite entry](architecture-delta/a0lite-entry.md)
  - [The agents column](architecture-delta/the-agents-column.md)
  - [The dispatch gate](architecture-delta/the-dispatch-gate.md)
  - [The dispatch note write](architecture-delta/the-dispatch-note-write.md)
  - [The stores and their rename](architecture-delta/the-stores-and-their-rename.md)
  - [The skill](architecture-delta/the-skill.md)
  - [The a0lite capture (PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md)](architecture-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md)
  - [Harness profiler](architecture-delta/harness-profiler.md)
  - [ARCHITECTURE](architecture-delta/architecture.md)
  - [Harnesses and families](architecture-delta/harnesses-and-families.md)
  - [Recipes](architecture-delta/recipes.md)
  - [Serving](architecture-delta/serving.md)
- [Code delta](code-delta/index.md)
  - [a0lite entry](code-delta/a0lite-entry.md)
  - [The a0lite capture (PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-a0lite-capture.md)](code-delta/the-a0lite-capture-project-docs-architecture-harness-profiler-the-a0lite-capture-md.md)
  - [The agents column](code-delta/the-agents-column.md)
  - [Harnesses and families](code-delta/harnesses-and-families.md)
  - [The skill](code-delta/the-skill.md)
  - [Guide and README](code-delta/guide-and-readme.md)
  - [Recipes](code-delta/recipes.md)
