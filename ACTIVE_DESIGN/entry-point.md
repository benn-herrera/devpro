# The guardrail hook is removed

devpro ships no guardrail hook. A claude project install no longer ships `guardrail.pl`, runs no
install-time probe, registers no guardrail entry and needs no `perl`; an opencode install, at
project or user level, no longer ships `guardrail.ts`. The agents file no longer carries the rule
that files are created and changed only with the edit and write tools. A claude project install
still registers its other hooks — the activity profiler's, the dispatch gate and the plan-state
reminder — in `hooks/hooks.json`, and the `kbase` skill states as its own rule that nothing but
kbase's tooling reads or writes the `.index/` directory kbase keeps in a knowledge base. Operators
installing devpro and the agents working in an installed project see the change; under a0lite the
only rendered definition that changes is the `guide` skill's installation reference. An installed
opencode `bridge.ts` states its origin in the installed banner every harness resource carries.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

The plan also carries two CONVENTIONS.md changes, which are not deltas of this design. The leaf
*Guardrails change together*
(`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/guardrails-change-together.md`) is
deleted, with its Contents lines in that category's `index.md` and in
`PROJECT_DOCS/CONVENTIONS/entry-point.md`. *A sentence two resources carry is one text* drops the
clause on the two guardrail scripts, so that sentence reads: "The plan-state reminder sentence
claude's `state-table-reminder.sh` and opencode's `index.ts` carry is one text this way."

Contents:

- [SPEC delta](spec-delta/index.md)
  - [Surfaces and layout](spec-delta/surfaces-and-layout.md)
  - [Plugins](spec-delta/plugins.md)
  - [Install destination](spec-delta/install-destination.md)
  - [Installed tree](spec-delta/installed-tree.md)
  - [Shipped files](spec-delta/shipped-files.md)
  - [Write Safety](spec-delta/write-safety.md)
  - [Guide and README](spec-delta/guide-and-readme.md)
- [ARCHITECTURE delta](architecture-delta/index.md)
  - [ARCHITECTURE](architecture-delta/architecture.md)
  - [Repo Layout](architecture-delta/repo-layout.md)
  - [Install](architecture-delta/install.md)
  - [Install entry](architecture-delta/install-entry.md)
  - [Renders and copies](architecture-delta/renders-and-copies.md)
  - [Guardrail hook](architecture-delta/guardrail-hook.md)
  - [Guardrail registration](architecture-delta/guardrail-registration.md)
  - [PROJECT_DOCS/ARCHITECTURE/install/hook-registration.md](architecture-delta/project-docs-architecture-install-hook-registration-md.md)
  - [Hook registration](architecture-delta/hook-registration.md)
  - [Opencode entry](architecture-delta/opencode-entry.md)
  - [a0lite entry](architecture-delta/a0lite-entry.md)
  - [Wiring](architecture-delta/wiring.md)
  - [The skill](architecture-delta/the-skill.md)
  - [Harnesses and families](architecture-delta/harnesses-and-families.md)
  - [Placeholders](architecture-delta/placeholders.md)
  - [Banner](architecture-delta/banner.md)
  - [Why There Is No Verification Verb](architecture-delta/why-there-is-no-verification-verb.md)
  - [Recipes](architecture-delta/recipes.md)
- [Code delta](code-delta/index.md)
  - [PROJECT_DOCS/ARCHITECTURE/install/hook-registration.md](code-delta/project-docs-architecture-install-hook-registration-md.md)
  - [Opencode entry](code-delta/opencode-entry.md)
  - [Placeholders](code-delta/placeholders.md)
  - [Plugins](code-delta/plugins.md)
  - [Guide and README](code-delta/guide-and-readme.md)
  - [Installed tree](code-delta/installed-tree.md)
  - [Shipped files](code-delta/shipped-files.md)
  - [Renders and copies](code-delta/renders-and-copies.md)
