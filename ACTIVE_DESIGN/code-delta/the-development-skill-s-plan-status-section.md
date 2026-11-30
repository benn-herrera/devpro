# [The development skill's *Plan status* section](../../devpro/definitions/skills/development.py)

The block below is taken verbatim from the skill source; its span is re-derived at take-up by `git grep -n "the identifier of the dispatched agent run" -- devpro/definitions/skills/development.py`.

**As it stands:**

```text
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row's `Dispatch` cell once the capture
  holds the dispatch's record. A dispatched brief opens with a header line,
  `devpro-dispatch: <target>` as the first line of the brief holding a non-whitespace character,
  where `<target>` is a package ID of the plan's status table, or `design` or `plan` for a dispatch
  attending the whole {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}. The cell is the
  capture's to write, and ids accumulate there, one per dispatch, and are not removed.
- **status document** — the file `ACTIVE_PLAN_STATUS.md` at the repository root, holding the
  {ACTIVE_PLAN_TERM}'s status table under a `## Status` heading. Where the status document is absent, the
  first table under a `## Status` heading in the plan itself is the status table.
```

**Becomes:**

```text
- **dispatch note** — the identifier of the dispatched agent run a package is under, as the
  activity capture records it, written into the package's row's `Dispatch` cell once the capture
  holds the dispatch's record. A brief dispatched under a package, or attending the whole
  {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}, opens with a header line,
  `devpro-dispatch: <target>` as the first line of the brief holding a non-whitespace character,
  where `<target>` is that package's ID, or `design` or `plan`; any other brief carries none. The
  cell is the capture's to write — no session writes it, through the verb or otherwise — and ids
  accumulate there, one per dispatch, and are not removed.
```
