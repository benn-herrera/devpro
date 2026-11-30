# [columns-and-cards](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/columns-and-cards.md#columns-and-cards)

**As it stands:**

```text
A card carries a dot in each running dispatch's color whose
dispatch's identifier the package's row's `Dispatch` cell carries, for only the identifiers whose
dispatch runs (the agents column); an identifier whose dispatch runs no longer colors no dot.
```

**Becomes:**

```text
A card carries a dot for each running dispatch joined to its
package (the agents column).
```

**As it stands:**

```text
Cards in a plan column follow the status table's row order.

**Column header dots.** The Design column's header and the Drafted column's header carry a dot for
each running dispatch whose dispatched brief's header line names the whole active design or the
whole active plan, a dispatch attending the column's document rather than one package
([the agents column](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)). The dots sit right-justified in the header cell, one
per attending dispatch, each in its dispatch's color. A dispatch that attends a whole document
colors no card's dot, and a card's dot never names a dispatch attending the whole document: a
card's dot names a dispatch working under that one package, a header dot names a dispatch attending
the column's whole document.
```

**Becomes:**

```text
Cards in a plan column follow the status table's row order. The Design and Drafted columns' headers
carry dots of their own
([the agents column](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)).
```

