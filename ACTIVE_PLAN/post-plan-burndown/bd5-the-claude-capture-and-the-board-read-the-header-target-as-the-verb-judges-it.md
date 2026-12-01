# BD5 The claude capture and the board read the header target as the verb judges it

Lifetime: shipped. Rating: expert. Applies [the dispatch note
write](ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md): its first pair, whose *Becomes*
replaces the leaf's first paragraph below its title. BD10 has already applied the second pair, the
timing paragraph. The first pair's text also clears H3's coined "composing session", and BD10's
pair cleared its dated framing.

Covers D1, D2, D3's claude half, D's note on `plan_target`'s docstring (Python N9), and H3.

Scope: `devpro/profiler/read.py`, `devpro/profiler/capture.py`, `tests/profiler/test_claude_dispatch_note.py`,
`tests/profiler/test_dispatch_note.py`, `tests/dashboard/test_server.py` (D2's case),
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`.

Facts it acts on:

- D1. `read.py:152`: `_PACKAGE_ID = re.compile(r"[A-Za-z][A-Za-z0-9._-]*")`, applied at `:147`.
  planform's package ID is any text without spaces. `capture.py:321` returns `plan_target(…)`, so
  the claude capture drops `1` or `#3` silently. Drop `_PACKAGE_ID`: a non-empty target without
  spaces passes, and the verb's `no such package` refusal judges it, with its stderr line
  (`capture.py:323-335`).
- D2. `read.py:306-318` `_plan_targets` overwrites per record, so the last record wins: "where
  acknowledgments of one child disagree, the latest one read stands". Keep the first non-null
  target per child, and correct the docstring.
- D3, claude half. `capture.py:312-321` `header_target` returns None for a first line opening
  `devpro-dispatch` that fails `DISPATCH_HEADER`. Name that line on stderr, in `header_target`,
  which reads both the `Agent` payload and the `PreToolUse` payload BD10 captures, the
  `SubagentStart` record's target copied from the latter.
- Python N9. `read.py:142-143`: "the same word is the verb's subcommand, so it is spelled out here"
  states nothing checkable. Delete the sentence.

Tests:

- D1: a header naming `1` reaches the verb and its refusal is on stderr. It fails on the dropped
  target.
- D2: a `design`-targeted launch followed by a target-less opencode resume keeps `design`. It fails
  on last-record-wins; a claude `SubagentStart` with no target would not, BD10 already passing over
  it.
- D3: a malformed header line is named on stderr. It fails on today's silent None.

Done-line: `just test devpro` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 50, landed: 46, pending: 4, drifted: 0, conflicting: 0, problems: 0`, with both
dispatch-note-write pairs among those `landed`.

