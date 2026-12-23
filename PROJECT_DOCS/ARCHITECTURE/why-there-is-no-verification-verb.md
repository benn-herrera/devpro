# Why There Is No Verification Verb

There is no `check` verb. A render is the only thing that knows what a definition produces, so a verb that
re-rendered a tree and compared would be asking the producer whether it agrees with itself: a
rendering defect reaches both sides and the report reads clean. What such a verb could genuinely
detect — staleness of a build product — a free re-render fixes.

The comparison is `just render-diff`, which reads rendered output only. It replaces each banner
block with one constant line and collapses whitespace inside a paragraph outside fenced code;
headings, thematic breaks, list items, table rows, fenced blocks and frontmatter stay exact
(`devtools/render_diff.py` states the rules). `just render <slug>` renders into `rendered/<slug>/`
and refuses a slug starting with `reference`. A slot holds one slot project
(`rendered/<slug>/devpro/`), an install of the devpro set with the kbase component on wherever
the harness carries it — every harness whose MCP tool prefix is not empty, a0lite's being the one
that is empty — with itself as project root, so beside the definitions it holds, with the component on,
the kb-tools package and the harness's MCP entry, and the runner include lines — the devpro line
always, the kb line with the component on (none in the mage slot, a harness-directory plugin), and
it
holds, where the harness ships them, its own harness resources — the whole install product, which is
what makes a `render-diff` a comparison of installs. A nested plugin's install also
writes the project's `AGENTS.md` at its slot project's root, and the `CLAUDE.md` redirect beside it
under claude (Agents File).
A slot holds the claude hook script only where `perl` passes the probe on that machine, so a
`render-diff` against a reference slot taken elsewhere can show it. The reference slots — one per harness, `reference-<harness>`, and `reference-gemma`, the gemma-4
family, which fills the anchors — are the baseline, written only by `just retake-reference`, so a `render-diff` after a
change reports that change and nothing the baseline already held. The plugin manifest (claude and
mage), every slot's agents-file begin marker, every opencode slot's `registry.json` and every a0lite
slot's `plugin.json` carry `__version__`.

The shipped TypeScript resources are type-checked against the host's published declarations, the
version `package.json` pins. There is no verdict code: `cli.main` maps every `InputError` and
`OSError` to exit 2.

