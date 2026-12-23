# [Placeholders](../../PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**CODE:** `render.filled_text`'s `kept` treats a paragraph whose first line opens with `- ` as a
list: it splits the list into items at the lines that open with `- `, each item holding the lines
after it up to the next, drops each item whose source holds a placeholder in the drop-whole set
(an empty `OptionalHarnessText`, an empty `tun` value, an optional reference that does not ship),
fills the rest, and drops the paragraph only where no item stays. Tables keep their row rule, and a
paragraph that is neither keeps the whole-paragraph rule. Its docstring and
`OptionalHarnessText`'s state the list unit beside the table unit. Every bullet placeholder that
fills empty today is filled under every shipping harness, so every existing harness renders as
before.

**TEST:**

- Changes `test_a_placeholder_drops_its_row_or_table_or_is_refused` in
  `tests/render/test_render.py` (rename to `…_drops_its_row_item_or_table_or_is_refused`), adding three
  cases beside its table cases, all with `optional_reference('kbase')` under a claude render
  without the kbase component:
  - `list-item-drops-the-item`: a list of three items, then a paragraph; the middle item has a
    plain first line, a continuation line, and a nested `  - ` line holding the reference; expected:
    the first and third items and the paragraph, unchanged.
  - `every-item-drops-the-list`: a list whose every item holds the reference, then a paragraph;
    expected: the paragraph alone.
  - `lead-in-paragraph-drops-whole`: a paragraph whose first line is plain text, followed by
    `- ` lines, the reference in the second of them, then a paragraph; expected: the last paragraph
    alone.
  Behavior: ARCHITECTURE.md, Rendering, Placeholders — an item holding an empty-filling placeholder
  on any of its lines is dropped alone, the paragraph going only where every item drops, and a
  paragraph whose first line is no list item keeps the whole-paragraph rule. Tier: unit, tricky
  logic over the fill's paragraph structure. Oracle: the expected text written in the case from
  the rule, not from the function's output. Setup: the test's own probe definition, unchanged. It
  fails on the present whole-paragraph drop (the first case), on an item test that reads only an
  item's first line, on a drop that leaves an item's continuation or nested line behind, on one
  that leaves an empty list standing, and on a list rule applied to a paragraph that only holds
  list lines below a lead-in.

