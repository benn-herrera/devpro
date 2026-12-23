# [Guide and README](../../PROJECT_DOCS/SPEC/guide-and-readme.md)

**CODE:** `devpro/definitions/skills/guide.py` changes in two places:
- In the requirements bullet on the `profiler` skill's recording, "Under any other harness nothing
  records a session;" is preceded by the sentence "A project a0lite install records a session's
  dispatches alone, each one's launch and end."
- The *a0lite* section's "A session dispatches an agent as a child a0lite process, as the
  `development` skill's *Dispatch* gives it." becomes "A session dispatches an agent with the
  plugin's `dispatch` tool, which starts it as a child a0lite process, as the `development`
  skill's *Dispatch* gives it." — the skill reference spelled through `clauses.ref` as now.

**TEST:** none. This is a definition text change that no existing test pins; the reference render
is retaken after acceptance.
