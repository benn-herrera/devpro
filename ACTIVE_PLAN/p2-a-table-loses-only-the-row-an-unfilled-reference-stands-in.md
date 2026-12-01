# P2 A table loses only the row an unfilled reference stands in

Lifetime: shipped. Rating: expert.

Applies [Rendering](../ACTIVE_DESIGN.md#rendering) (both pairs) and
[Placeholders](../ACTIVE_DESIGN.md#placeholders) (both pairs). After this package lands, the
deltas-applied run reports `landed: 8`.

Scope:

- `devpro/render.py`: `filled_text`'s paragraph join at :197-203, and its docstring at :165-174.
- `PROJECT_DOCS/SPEC/rendering.md` and `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`.
- `tests/test_plugins.py`.

Facts:

- `devpro/render.py:197-203` splits the body on `"\n\n"` and keeps a paragraph only where
  `drops_whole.isdisjoint(PLACEHOLDER.findall(source))`. So one dropping placeholder in any line of
  a table drops the table.
- `drops_whole` (:187-188) holds the tuning holes, the empty `OptionalHarnessText` holes and the
  unfilled optional references. The row drop applies to all three (Placeholders, second pair).
- The rendered set's only table holding an optional reference: the development skill's Terms
  table row `` `{clauses.optional_ref(name="docdicer")}` verbs `` (`grep -n 'optional_ref' devpro/definitions/skills/development.py`
  returns it at :78). `docdicer` ships with every install, so no current render changes.

Tests pinning it: `tests/test_plugins.py:94`
`test_an_optional_reference_fills_where_its_referent_ships_and_drops_its_paragraph_where_not`
(paragraph form, unchanged).

Test added: next to that test, a body holding a table with an unfilled optional reference in one
body row. It asserts the table's other rows and its header stand, and the row is gone. A second
body places the reference in the header row and asserts the table drops whole. The defect it fails
on: the drop scan treats the table as one paragraph and drops it whole.

Done-line: `just test render` (about 3s); `just test devpro` (about 120s); `just lint` (2.3s);
`just dev-check-design-deltas-applied` (`landed: 8`, under 1s); `just check-links` (under 1s).

