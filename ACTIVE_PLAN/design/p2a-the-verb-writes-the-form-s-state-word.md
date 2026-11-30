# P2a The verb writes the form's state word

Lifetime: shipped. No design entry to apply — the fix implements the edit-plan-ticket contract
the design already states, which P2's implementation writes through verbatim. The written
spelling's authority is the SPEC's: `in-progress` meaning the form's `in progress` (SPEC's
edit-plan-ticket leaf),
and the state word the form defines is `in progress`
([Plan Status Form](../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)) — the design's line
states the input spelling's meaning; the SPEC's terms pin what the cell carries.

Scope: `devpro/doccheck/ticketedit.py` (the state word's mapping to its written form),
`tests/dicing/test_ticketedit.py` — the case that fails without it, and the two cases the fix
makes fail, updated in scope: `test_the_state_word_matches_without_regard_to_case` asserts the
hyphenated `in-progress` today, and the note case before it asserts `in-progress dispatched`.

Facts it acts on:

- `ACTIVE_DESIGN/spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md`, its
  `--set-state` bullet: "`--set-state=<word>`: `<word>` is one of `drafted`, `dispatchable`,
  `in-progress`, `landed`, matched without regard to case, `in-progress` meaning the form's
  `in progress`." The written cell carries the form's word, never the input spelling.
- Today's behavior, observed live in this session:
  `just dev-devpro edit-plan-ticket P9 --set-state=in-progress` wrote a cell reading
  `in-progress`, and `just dev-check-plan` refused it — "State cell opens with no state word:
  found ` in-progress `". The mapping's home is `devpro/doccheck/ticketedit.py:41`
  (`SET_STATE_WORDS = (*STATE_WORDS, "in-progress")`) feeding `_state`'s written word.
- Referencing files, from `git grep -ln SET_STATE_WORDS -- devpro tests`:
  `devpro/doccheck/ticketedit.py` only.

Tests: the added case fails on a verb that writes `in-progress` into the cell for a
`--set-state=in-progress` invocation — the cell reads `in progress`, the form's word; the
hyphenated spelling exists so the CLI value holds no space, not as a written form.

Done-line: `just test devpro` passes (exit 0); `just dev-check-plan` reports no problem.

