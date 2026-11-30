# P9 Definitions and skill text

Lifetime: shipped. Applies the Code delta's [the development skill's *Plan status*
section](ACTIVE_DESIGN/code-delta/the-development-skill-s-plan-status-section.md) entry — the
model-facing text is brought to the form the applied entries state.

Scope: `devpro/definitions/skills/development.py`,
`devpro/definitions/skills/guide.py` where it describes the board's agents column or the status
table.

Facts it acts on:

- `git grep -n "## Plan status" -- devpro/definitions/skills/development.py` returns
  `devpro/definitions/skills/development.py:245` — the section whose form the
  status document replaces: the table lives in `ACTIVE_PLAN_STATUS.md`, its headers gain
  `Dispatch`, and the dispatch note is written by the activity capture when it records the
  dispatch's opening, from the brief's header line, into that cell — no session edits it by hand.
- `git grep -n "writes its dispatch note into the row" -- devpro/definitions/skills/development.py`
  returns `devpro/definitions/skills/development.py:356` — the Dispatch section's return rule,
  "writes its dispatch note into the row: the capture's record of the dispatch is the identifier's
  source — never inferred", which loses its note-writing half to the capture and keeps the State
  cell's writing with the dispatching session.
- `git grep -n "Setting work aside moves every" -- devpro/definitions/skills/development.py`
  returns `devpro/definitions/skills/development.py:206` — the set-aside rule, which gains
  `ACTIVE_PLAN_STATUS.md` becoming `<topic>_PLAN_STATUS.md`.
- The brief-reminder text the Dispatch section carries gains the header line's requirement and the
  Dispatch cell's exclusivity alongside the Status table's.
- The lowercase search `git grep -ln "status table" -- devpro/definitions` returns only
  `devpro/definitions/skills/development.py`; `devpro/definitions/skills/guide.py` enters scope
  through the case variant — `git grep -ln "status table\|Status table" -- devpro/definitions`
  returns both (ran) — and its hit is `guide.py:485`: "**`ACTIVE_PLAN.md`:** its Status table.",
  whose location claim the status document replaces. guide.py is edited only where its description
  contradicts the landed form.

Done-line: `just test render` passes (exit 0);
`just dev-check-design-deltas-applied` reports `pairs: 25, landed: 25, pending: 0, drifted: 0,
conflicting: 0, problems: 0` — Z1 landed the started-store guard's pair after this line was first
written. The design gained that entry on the owner's decision while the plan runs.

The trim the owner approved alongside the re-land (F2, F4, F5, F3; F1 superseded — the step-down
default is a tuning hole, and a test forbids a hole sharing a paragraph with a list or table) and
the restructure P9b are landed: the rendered body is 424 lines, the cap test passes, and the named
breakage is resolved.

