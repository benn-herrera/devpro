# [Guide and README](../../PROJECT_DOCS/SPEC/guide-and-readme.md)

**CODE:** The installation reference and the README stop naming the guardrail and its `perl`
requirement.

- `devpro/definitions/skills/guide.py`, `references/installing.md`:
  - *Requirements*: the bullet opening "`perl` on `PATH` with core `JSON::PP`, for the claude
    guardrail hook" goes, with its second line.
  - *a0lite*: the sentence "It registers no guardrail." goes.
  - *Global setup*: "under opencode it also copies the plugin entry and the guardrail resource
    beside it, so the entry runs the guardrail at user level as it does in a project, while under
    claude it copies no claude resource and registers no guardrail" becomes "under opencode it also
    copies the plugin entry, while under claude it copies no claude resource".
- `README.md`, *Requirements and Supported Platforms*: the bullet opening "`perl` on `PATH` with
  core `JSON::PP`, for the claude guardrail hook" goes, with its second line.
- `git grep -n -i -E 'guardrail|JSON::PP' -- devpro/definitions README.md` returns
  `devpro/definitions/skills/guide.py:74`, `:100`, `:130`, `:132` and `README.md:55`, and nothing
  after the change.
- Rendered result: the `guide` skill's `references/installing.md` changes in those three places
  under every harness, a0lite's included.

**TEST:** none
