# [Placeholders](../../PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**As it stands:**

```
operator's own instructions file), and for the nine harness-specific
paragraphs,
```

**Becomes:**

```
operator's own instructions file), and for the ten harness-specific
paragraphs,
```

**As it stands:**

```
*Plan status* dispatch-note bullet), which a
harness supplies as text or as the empty string,
```

**Becomes:**

```
*Plan status* dispatch-note bullet) and `edit_tools_rule` (that files are created and changed only
with the edit and write tools, a whole bullet of the agents file's *Coding* list with its nested
exemptions), which a
harness supplies as text or as the empty string,
```

**As it stands:**

```
A table is the
one unit finer than a paragraph, for every placeholder that drops its paragraph whole: a paragraph every line of
which opens with `|` is a table, and where such a placeholder stands in a body row — a line below
the delimiter row — that row alone is dropped and the table stands; one in the header or the
delimiter row drops the table whole.
```

**Becomes:**

```
A table and a list are the
two units finer than a paragraph, for every placeholder that drops its paragraph whole: a paragraph every line of
which opens with `|` is a table, and where such a placeholder stands in a body row — a line below
the delimiter row — that row alone is dropped and the table stands; one in the header or the
delimiter row drops the table whole. A paragraph whose first line opens with `- ` is a list, and
its items are its lines that open with `- `, each with the lines after it up to the next; where such
a placeholder stands in an item, that item alone is dropped, its continuation and nested lines
with it, and the list stands, the paragraph going whole only where every item drops.
```

