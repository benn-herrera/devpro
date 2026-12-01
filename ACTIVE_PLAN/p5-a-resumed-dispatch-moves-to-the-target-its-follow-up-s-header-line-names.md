# P5 A resumed dispatch moves to the target its follow-up's header line names

Lifetime: shipped. Rating: expert.

Applies these pairs:

- [The agents column](../ACTIVE_DESIGN.md#the-agents-column) (SPEC): the second pair, the
  latest-header rule.
- [Plan Status Form](../ACTIVE_DESIGN.md#plan-status-form): both pairs.
- [The agents column](../ACTIVE_DESIGN.md#the-agents-column-1) (ARCHITECTURE): the second, third and
  fourth pairs.
- [The dispatch note write](../ACTIVE_DESIGN.md#the-dispatch-note-write) (ARCHITECTURE): all three
  pairs: the latest-target rule with its tie rule, the resume's note at `SendMessage`'s
  `PostToolUse`, and the first-start wording.

After this package lands, the deltas-applied run reports `landed: 21`.

Scope:

- `devpro/profiler/capture.py`:
  - `header_target` (:327-337): it reads an `Agent` call's `tool_input.prompt`, and must also read
    a `SendMessage` call's `tool_input.message`.
  - `build_record` (:407): `"plan_target": header_target(payload) if child_id else None` becomes a
    target also where `_resumed_child(payload)` names a child.
  - `started_target` (:452-478): no target on a resumed start.
  - `capture` (:622-626): the note write also fires for a record whose `resumes` names the child.
- `devpro/profiler/read.py`: `_plan_targets` (:337-350).
- `devpro/definitions/skills/development.py:268-275`, the *Plan status* dispatch-note bullet. The
  development skill states the forms SPEC's Plan Status Form gives (ARCHITECTURE, Subsystem Map,
  Development skill), so the header-line sentence gains the follow-up as the SPEC pair states it.
  Lines 270-273 read, as they stand:

  ```
  holds the dispatch's record. A brief dispatched under a package, or attending the whole
  {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}, opens with a header line,
  `devpro-dispatch: <target>` as the first line of the brief holding a non-whitespace character,
  where `<target>` is that package's ID, or `design` or `plan`; any other brief carries none. The
  ```

  They become:

  ```
  holds the dispatch's record. A brief dispatched under a package, or attending the whole
  {ACTIVE_DESIGN_TERM} or the whole {ACTIVE_PLAN_TERM}, opens with a header line, and so does a
  follow-up message that resumes a dispatch to work under a work package, the whole design or the
  whole plan: `devpro-dispatch: <target>` as the first line of the brief or follow-up message
  holding a non-whitespace character, where `<target>` is that package's ID, or `design` or `plan`;
  any other brief carries none. The
  ```
- The tests below.
- The four leaves the pairs name: `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`,
  `PROJECT_DOCS/SPEC/plan-status-form.md`,
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`.

Facts:

- **Cause 1, the capture.** `header_target` returns None unless `tool_name` is `Agent`
  (`capture.py:329-330`), and `build_record` sets `plan_target` only `if child_id` (:407). A
  `SendMessage` record carries `resumes` (:405, `_resumed_child`, :368-375, at `PostToolUse` only)
  and never `child_agent_id`, so a resume records no target.
- **The `SendMessage` input.** Its tool input carries `to`, `summary` and `message`.
  `grep -h -o '"tool":"SendMessage"[^}]*' .devpro-temp/.profiler-claude/*.jsonl | head -2` shows the
  args `{"to":"a13954dbcbd233eb8","summary":"…","message":"P8 follow-up: …"}`. The header line is
  `message`'s first non-blank line, read by `DISPATCH_HEADER` (:321) as the brief's is.
- **The resumed start.** `started_target` reads `toolUseId` from the child's metadata file, which
  still names the launching `Agent` call on a resume, and copies that call's `PreToolUse` target.
  Under latest-wins, that copy would restore the old target after the resume. A `SubagentStart`
  whose child already has a `SubagentStart` record in `store` (the session file, `capture.py:514`)
  carries no target and names nothing on stderr.
- **Cause 2, the reader.** `_plan_targets` keeps the first target per key (`targets.setdefault`,
  `read.py:349`) and keys on `child_agent_id` alone (`read.py:346`). It becomes the latest target
  by record `at`, under the tie rule the dispatch note write's pair states:
  - at an equal `at`, the record later in its store file;
  - between files, the file whose name sorts later.

  The read order cannot settle a tie: `read_sessions` lists each store with `store.iterdir()`,
  unsorted (`read.py:569-570`). Under claude it also keys a record whose `resumes` names the child. Records carrying no target are still passed over, so a header-less follow-up
  leaves the earlier target standing.
- **The note write.** `capture.py:622-626` writes the note only where `record.get("child_agent_id")`.
  A record whose `resumes` names the child writes it for that child. `edit-plan-ticket`'s
  idempotence makes a repeat no second note.
- **opencode is completed by the reader change alone.** `profiler.ts:435` records
  `plan_target: subagent ? planTarget(input) : null` on every subagent call, a follow-up included.
  The follow-up's acknowledgment carries `child_agent_id` and writes its note
  (`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md:162-163`, "the launch
  acknowledgment, or a resume's reopening"). `_plan_targets`' first-wins is the only opencode
  cause. No opencode resource changes.
- Reference search:
  `git grep -n "header_target\|_plan_targets\|started_target\|_resumed_child" -- devpro tests`
  returns:
  - `devpro/profiler/capture.py:327,368,405,407,447,452,488,514`;
  - `devpro/profiler/read.py:206,337`.

  No test calls these by name; the tests drive `capture` and the payload.

Tests pinning it:

- `tests/dashboard/test_server.py:505` `test_a_resume_with_no_header_line_leaves_the_launch_s_target`.
  The behavior stands. Its docstring names "a dispatch's target taken from the latest of its
  records" as the defect, which is now the rule, so the docstring is reworded to the defect it
  still guards: a header-less follow-up clearing the target.
- `tests/dashboard/test_server.py:469`, the payload's targets.
- `tests/profiler/test_claude_dispatch_note.py:38-181`.
- `tests/profiler/test_capture.py:1199,1226,1259,1280`.

S3 later moves the two `test_server.py` tests to `test_board_payload.py`.

Tests added:

- In `tests/profiler/test_claude_dispatch_note.py`: a `SendMessage` `PostToolUse` payload whose
  `message` opens with `devpro-dispatch: P7`, resuming `a1`. It asserts the record's
  `plan_target` is `P7` and the note is in P7's row. The defect: a resume's record carries no
  target and writes no note.
- In `tests/profiler/test_claude_dispatch_note.py`: a store already holding `a1`'s
  `SubagentStart`, then a second `SubagentStart` for `a1` whose metadata names the launching call.
  It asserts the second record carries no `plan_target`. The defect: a resumed start re-copies
  the launch's target.
- In `tests/dashboard/test_server.py`, beside :505: a claude store with an `Agent` launch of `a1`
  under `design`, then a later `SendMessage` record resuming `a1` under `plan`. It asserts the
  payload's target for `a1` is `plan`. The defect: the board keeps the first target.
- The same test parametrized over opencode: a launch acknowledgment under `design`, then a later
  follow-up acknowledgment for the same child under `plan`.
- In `tests/dashboard/test_server.py`: two records for one child, `design` then `plan`, with an
  equal `at` in one store file. It asserts the target is `plan`, the later line. The defect: a tie
  settled by the store's directory listing order.

Done-line: `just test profiler` (about 16s); `just test kanban` (about 58s); `just test render`
(about 3s, the skill text); `just render` then `just render-diff` (0.7s and 0.3s; the only new
difference is the *Plan status* bullet); `just lint` (2.3s);
`just dev-check-design-deltas-applied` (`landed: 21`, under 1s); `just check-links` (under 1s).

