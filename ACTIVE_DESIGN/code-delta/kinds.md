# [Kinds](../../PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md)

**CODE:** `render._field_lines` writes a skill's `name` as its reference — the bound harness's
`reference_prefix` and the name — where `Harness.skill_name_is_reference` holds, and the bare name
otherwise. a0lite's agent emitter (Harnesses and families entry) writes `name` and `description`
alone. `devpro/definitions/skills/docdicer.py`: the skill's `description` becomes, for every
harness, "Use to dice a markdown document, such as a plan or design too large to read whole, into
a tree of small linked files, or undice a tree back; to restructure a diced tree or check its links
and structure; to check a plan, design or roadmap (`check-plan`, `check-design`, `check-roadmap`);
or to show the project's board (`dashboard`). NOT for editing a document's text, a diced tree's
leaves included." — 399 characters, inside the 500-character cap the skill row sets.

**TEST:**

- Changes `test_dispatch_fields_sit_in_frontmatter_or_registry`: the a0lite slot joins its
  frontmatter loop with its own expectations — each shipped agent's fields are exactly `name` and
  `description`, `name` the agent's name; each skill's fields are exactly `name` and
  `description`, `name` equal to `f"{NAME}-{skill.name}"`. Behavior: SPEC.md, Deployed Surfaces,
  Installed tree and Surfaces and layout. Tier: integration, on the shared renders. Oracle: the
  shipped definitions' names and the plugin's `NAME`. It fails on a0lite frontmatter that carries a
  model or tools line, and on a skill `name` left bare.
- Changes `test_a_rendered_body_stands_without_its_carrier`: its frontmatter loop runs over
  `("claude", "mage", "a0lite")`. Behavior: SPEC.md, Bodies usable without frontmatter. It fails on
  an a0lite agent file whose banner is outside its frontmatter or whose body is empty.
- New `test_no_skill_description_passes_the_cap` in `tests/render/test_render.py`: for every slot in
  `SLOTS`, each rendered skill's description — its entry file's frontmatter `description` read with
  `_fields`, and under opencode its `registry.json` record's — is at most 500 characters, the cap a
  module constant of the test. Behavior: ARCHITECTURE.md, Rendering, Kinds — a skill's
  `description` is at most 500 characters as rendered under every harness. Tier: integration, on
  the shared renders. Oracle: the rule. Setup: none beyond the fixture. It fails on today's
  `docdicer` description, which passes the cap, and on any later description, or placeholder fill, that
  passes the cap under any harness, a0lite's listing otherwise cutting it short unseen.
