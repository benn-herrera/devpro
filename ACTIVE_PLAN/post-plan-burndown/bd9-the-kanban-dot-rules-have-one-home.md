# BD9 The kanban dot rules have one home

Lifetime: persistent. Rating: mechanical — every edit is an entry applied verbatim. Applies
[columns-and-cards](../../ACTIVE_DESIGN/spec-delta/columns-and-cards.md) (2 pairs) and the SPEC delta's
[the-agents-column](../../ACTIVE_DESIGN/spec-delta/the-agents-column.md) entry's join pair.

Covers H4.

Scope: `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/columns-and-cards.md`,
`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`.

Facts it acts on: each pair's *As it stands* is the leaf's current text, which P4 and P6 landed.
`just dev-check-design-deltas-applied` reports these three pairs `pending` before this item.

Done-line: `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 40, landed: 40, pending: 0, drifted: 0,
conflicting: 0, problems: 0`.
