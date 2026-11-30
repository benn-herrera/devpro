# P2 The edit-plan-ticket verb

Lifetime: shipped. Applies
the design's edit-plan-ticket entry (whole new leaf, no pairs; its text is now [the moved
leaf's](ACTIVE_DESIGN/spec-delta/project-docs-spec-dicing-and-checks-edit-plan-ticket-md.md), which BD2 applies),
and lists the leaf in `PROJECT_DOCS/SPEC/deployed-surfaces/index.md`. BD2 moves the leaf to
`dicing-and-checks/` with the entry's revised text, and removes that index line.

Scope: `devpro/doccheck/ticketedit.py` (new), registration in
`devpro/cli.py`, new tests, and the two document changes above.

Facts it acts on:

- No incumbent exists: `git grep -n edit-plan-ticket` returns nothing (ran in this session). Today
  the only writer of a status row is a session's hand edit; the verb is that writer's replacement,
  and the design's entry is its whole contract — options, lockfile, messages, exit codes.
- Verb registration pattern: `devpro/cli.py:146` `add_dashboard_verbs(verbs)` shows a subcommand
  module's `add_verbs` joining the parser; the verb joins the same way.
- Dispatch-identifier validation reads the activity capture's stores; the store readers live in
  `devpro/profiler/read.py` (`git grep -n "def dispatch_notes\|def running_dispatches" --
  devpro/profiler/read.py` names them). Respect the one-way module split CONVENTIONS states
  ([a module split runs one way](../../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-module-split-runs-one-way.md#a-module-split-runs-one-way))
  when choosing where the validation reads from.

Tests: each refusal row of the entry's condition table (`no such package`, `not a state`,
`no such dispatch`, the usage error, `no project root`, `cannot read`) gets the case that fails
without it; idempotence gets the second `--add-agent-id` of the same id leaving the cell unchanged.
Each test names the defect it fails on.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports unlanded exactly the later packages' pairs.

