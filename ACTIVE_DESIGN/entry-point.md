# Archify burndown: each decision made once

Maintainers and agents changing devpro's install, its preflight, the dicing verbs, the document
checks, the board and the profiler's session render get code in which each decision, derivation and
guard is made in one place, with no unreachable branch and no import cycle. Every command's output,
every file it writes and every message it prints stays as it is, with one exception: a profiler page
no longer links an opencode call that names its own session to the page that call sits on.
ARCHITECTURE.md's repository layout states the import rule and names the `doccheck/` file the code
already has, and the install entry names the one per-harness step both install routes share. Where
the package and its checkout sit, the installed wrapper's path and the marks by which devpro
recognizes the text it wrote, the agents-file block's markers among them, are defined in one module
that imports nothing from the package, and the modules and packages directly under `devpro/` import
one another one way.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary
text is not to be consistency checked. The design is authoritative.

Contents:

- [ARCHITECTURE delta](architecture-delta/index.md)
  - [Repo Layout](architecture-delta/repo-layout.md)
  - [Install entry](architecture-delta/install-entry.md)
  - [Wiring](architecture-delta/wiring.md)
  - [Packaging](architecture-delta/packaging.md)
  - [Banner](architecture-delta/banner.md)
  - [Agents File](architecture-delta/agents-file.md)
  - [Subsystem Map](architecture-delta/subsystem-map.md)
- [Code delta](code-delta/index.md)
  - [Install entry](code-delta/install-entry.md)
  - [Renders and copies](code-delta/renders-and-copies.md)
  - [Packaging](code-delta/packaging.md)
  - [Plan Status Form](code-delta/plan-status-form.md)
  - [check-links](code-delta/check-links.md)
  - [check-tree](code-delta/check-tree.md)
  - [File names and layout](code-delta/file-names-and-layout.md)
  - [File content](code-delta/file-content.md)
  - [Reassembly](code-delta/reassembly.md)
  - [Moves between Roadmap and Design](code-delta/moves-between-roadmap-and-design.md)
  - [The project's files](code-delta/the-project-s-files.md)
  - [Shipped files](code-delta/shipped-files.md)
  - [Serving](code-delta/serving.md)
  - [The code belongs to devpro](code-delta/the-code-belongs-to-devpro.md)
