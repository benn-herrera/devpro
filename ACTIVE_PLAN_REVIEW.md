# Post-plan review — code navigation

Reviewers: `devpro:python-coder`, `devpro:architect`, `devpro:prompt-engineer`, over
`git diff 1f1d0d00..24a5d8f5 -- . ':!ACTIVE_PLAN*'`. No critical findings; no project document is
stale beyond F1's sentence. `just lint` and `just test` pass.

## F1 — A restricted tool list can render empty (warning; python-coder and architect)

Relaxing the harness tools-table check (`devpro/harness.py`, `Harness.__post_init__`) to permit
`()` removed the only guarantee that a restricted agent's rendered tool list is non-empty;
`devpro/definition.py` checks only the authored tuple. A definition with `tools=(Tool.LSP,)`
renders, under mage and opencode, to `()` in `render.agent_fields` (`devpro/render.py:87`):

- mage: `agent_frontmatter` (`devpro/harness.py:323-324`) tests `fields.tools is not None`, so it
  writes `tools: ` with an empty value, which a frontmatter reader takes as the field absent — every
  tool.
- opencode: the permission map denies every governed key — no tools.

The agent ships with the opposite of its restriction, silently, and
`PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`'s "which a rendered tools list then
omits" is false for that case. No shipped definition reaches it today.

Fix: `render.agent_fields` refuses an authored list whose rendered spelling tuple is empty, with an
`InputError` naming the agent and the harness; one test pins it — the defect it fails on: a
definition with `tools=(Tool.LSP,)` rendered under mage yields `tools: ` today. The ARCHITECTURE
sentence gains that the render refuses a restricted list left empty.

## F2 — `Harness.tools`'s comment split its annotation (note; python-coder and architect)

The lengthened trailing comment on `Harness.tools` (`devpro/harness.py:184-186`) made the
formatter break `Mapping[Tool, tuple[str, ...]]` over three lines, the comment detached from its
field. Fix: shorten the comment so the field fits on one line.

## Not carried

- **Per-harness variation of the navigation paragraph** (prompt-engineer, low): under opencode and
  mage, which map `Tool.LSP` to nothing, the paragraph sends the reader to its harness's
  documentation. The owner settled one harness-neutral text for every harness.
- **A test covering the `()` omission** (architect, N1): folded into F1's one test.
