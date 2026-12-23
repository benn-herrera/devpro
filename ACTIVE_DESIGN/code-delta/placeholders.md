# [Placeholders](../../PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**CODE:** The agents file's rule that files are created and changed only with the edit and write
tools is removed, with the harness-specific paragraph that carried it.

- `devpro/harness.py`: `EDIT_TOOLS_RULE` and its docstring go, and so does `Harness.edit_tools_rule`.
- `devpro/vocabulary.py`: `OptionalHarnessText.EDIT_TOOLS_RULE` goes.
- `devpro/clauses.py`: `EDIT_TOOLS_RULE = "@!hrn-edit-tools-rule!@"` goes.
- `devpro/definitions/harness_agents_file.py`: the *Coding* list item `- {clauses.EDIT_TOOLS_RULE}`
  goes.
- `devpro/harnesses/claude.py`, `opencode.py` and `mage.py`: the `EDIT_TOOLS_RULE` import and
  `edit_tools_rule=EDIT_TOOLS_RULE` go. `devpro/harnesses/a0lite.py`: `edit_tools_rule=""` goes.
- Reference search: `git grep -n -E 'edit_tools_rule|EDIT_TOOLS_RULE|edit-tools-rule' -- devpro tests devtools`
  returns seventeen lines:
  - `devpro/clauses.py:43`
  - `devpro/definitions/harness_agents_file.py:129`
  - `devpro/harness.py:134`, `devpro/harness.py:248`
  - `devpro/harnesses/a0lite.py:93`
  - `devpro/harnesses/claude.py:11`, `devpro/harnesses/claude.py:188`
  - `devpro/harnesses/mage.py:8`, `devpro/harnesses/mage.py:54`
  - `devpro/harnesses/opencode.py:12`, `devpro/harnesses/opencode.py:114`
  - `devpro/vocabulary.py:108`
  - `tests/render/test_render.py:21`, `:112`, `:115`, `:116`, `:117`

  After the change it returns nothing.
- Rendered result: under claude, opencode and mage the agents file's *Coding* list loses the item
  opening "**Create or change files only with the edit and write tools**" and its two nested
  exemptions; the items before and after it are unchanged. a0lite's agents file does not change:
  its fill was already empty.

**TEST:**

- Deleted: `test_the_edit_tools_rule_renders_only_where_the_harness_has_edit_tools` in
  `tests/render/test_render.py`, with `EDIT_TOOLS_RULE` in that file's `devpro.harness` import. The
  rule it shows is gone.
- No new test. A placeholder left in the agents file once its member is gone is refused at the
  fill, which every shared render runs; a constant, member or field left behind is what the
  reference search above finds.

