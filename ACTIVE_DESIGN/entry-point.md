# a0lite harness support

devpro installs its plugin into a project for a0lite (Agent Zero Lite), a fourth supported harness
beside claude, opencode and mage. An a0lite user gets the rendered skills, the agents, the agents
file, the devpro tools package with its board and docdicer verbs, and a way to dispatch any agent
as a child a0lite process that runs with that agent's definition as its system prompt. a0lite
installs are project installs only, and a0lite carries no guardrail, no activity profiler, no cold
read, no kbase component and no model setting of devpro's.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

Contents:

- [SPEC delta](spec-delta/index.md)
  - [Surfaces and layout](spec-delta/surfaces-and-layout.md)
  - [Install destination](spec-delta/install-destination.md)
  - [Plugins](spec-delta/plugins.md)
  - [Installed tree](spec-delta/installed-tree.md)
  - [Shipped files](spec-delta/shipped-files.md)
  - [Uninstall](spec-delta/uninstall.md)
  - [Agents File](spec-delta/agents-file.md)
  - [Write Safety](spec-delta/write-safety.md)
  - [Rendering](spec-delta/rendering.md)
  - [Bodies usable without frontmatter](spec-delta/bodies-usable-without-frontmatter.md)
  - [Plan Status Form](spec-delta/plan-status-form.md)
  - [Guide and README](spec-delta/guide-and-readme.md)
- [ARCHITECTURE delta](architecture-delta/index.md)
  - [Harnesses and families](architecture-delta/harnesses-and-families.md)
  - [Placeholders](architecture-delta/placeholders.md)
  - [Kinds](architecture-delta/kinds.md)
  - [Install entry](architecture-delta/install-entry.md)
  - [Renders and copies](architecture-delta/renders-and-copies.md)
  - [Guardrail hook](architecture-delta/guardrail-hook.md)
  - [Uninstall](architecture-delta/uninstall.md)
  - [Installing this repository](architecture-delta/installing-this-repository.md)
  - [Plugins](architecture-delta/plugins.md)
  - [Install](architecture-delta/install.md)
  - [PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md](architecture-delta/project-docs-architecture-install-a0lite-entry-md.md)
  - [Agents File](architecture-delta/agents-file.md)
  - [Recipes](architecture-delta/recipes.md)
  - [The skill](architecture-delta/the-skill.md)
  - [Subsystem Map](architecture-delta/subsystem-map.md)
  - [Banner](architecture-delta/banner.md)
  - [Repo Layout](architecture-delta/repo-layout.md)
  - [Why There Is No Verification Verb](architecture-delta/why-there-is-no-verification-verb.md)
- [Code delta](code-delta/index.md)
  - [Harnesses and families](code-delta/harnesses-and-families.md)
  - [Placeholders](code-delta/placeholders.md)
  - [Kinds](code-delta/kinds.md)
  - [Install entry](code-delta/install-entry.md)
  - [Renders and copies](code-delta/renders-and-copies.md)
  - [Uninstall](code-delta/uninstall.md)
  - [PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md](code-delta/project-docs-architecture-install-a0lite-entry-md.md)
  - [The skill](code-delta/the-skill.md)
  - [Guide and README](code-delta/guide-and-readme.md)
  - [Why There Is No Verification Verb](code-delta/why-there-is-no-verification-verb.md)
