# BD4 The opencode note write moves into the capture

Lifetime: shipped. Rating: expert. Applies [the opencode
capture](ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md): its first pair, BD10 having
applied the second. Under that pair, the leaf's section
heading becomes `## The note write under opencode`, which also settles H3's duplicate heading.

Covers B1–B6, the B notes, D3's opencode half, D's note on the two one-text header tests, and H2.

Scope: `devpro/harnesses/resources/opencode/index.ts`, `devpro/harnesses/resources/opencode/profiler.ts`,
`tests/test_opencode_entry.py`, `tests/profiler/profiler_contract_runner.ts`,
`tests/profiler/test_dispatch_note.py`, `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md`.

Facts it acts on:

- A comment BD10 made false. `devpro/harnesses/resources/opencode/profiler.ts:343` reads "The
  record's fields are `devpro/profiler/capture.py`'s `build_record` / `build_event_record` in their
  schema order, every one present". BD10 (`a446d35e`) added a `resumes` field to claude's
  `build_record`, written on a successful `SendMessage` only, which the opencode record does not
  carry: opencode's resume is its own `resume` record. Correct the comment to state the fields the
  opencode record carries, or the exception, in the same edit that moves the note write.
- B1 and B2. `index.ts:159-166` `writeNote` reads the child id from `result.sessionID` alone, and
  `index.ts:286` returns unless `call.tool === "subagent"`. `profiler.ts:401` records
  `child_agent_id: subagent ? (childSessionOf(result) ?? null) : null`, where `childSessionOf`
  (`profiler.ts:266`) also reads the prose form, and `plan_target` (`:421`) for both `subagent` and
  `task`. Move the write into `profiler.ts`'s `execute.after` (`:1056` onward), right after the
  call record's append and after the resume append (`:1068-1083`), fed the same child id and target
  that append used. Delete from `index.ts`: `writeNote`, `headerTarget`, `DISPATCH_HEADER`, `Call`,
  `isRecord`, the wrapper constants (`:50-56`), the `spawn` cast (`:141-151`), and the `homedir`
  import; `NOTE_TIMEOUT_MS` (`:59`) moves with the write. The `execute.after` registration stays in
  `index.ts` for the reminder: its guard at `:286`,
  `if (call.tool !== "subagent" || call.status !== "completed") return`, stays as it is, and so
  does `injectReminder(call.sessionID)` at `:295`. Only the `writeNote` call between them goes.
- B3. The run becomes `node:child_process` `execFile`, promisified and awaited, with
  `NOTE_TIMEOUT_MS` as its timeout. `package.json`'s devDependencies hold `"@types/node":
  "^26.6.6"` (read this session), so it type-checks with no new dependency.
- B4. The wrapper is `join(here, "tools", "devpro.sh")`, where `here` is `profiler.ts`'s own
  directory (`profiler.ts:40`; `registry.json` is read beside it at `:41`). Every install writes
  the wrapper under its own root: `devpro/install/install.py:581`, `wrapper = root / WRAPPER`,
  except a re-entry run (`:578-584`, "A re-entry run writes neither the copy … nor the wrapper").
  Before deleting the user-level fallback, confirm that the opencode install's root is the
  directory that `profiler.ts` is copied into, and report what you found. If it is not, stop the B4
  change: keep the project-then-user wrapper lookup, moved as it stands into `profiler.ts`, and
  report the premise as failed. The rest of the item proceeds.
- B6. `index.ts:124-125` and `profiler.ts:683-684` link `PROJECT_DOCS/SPEC/plan-status-form.md`,
  which no consumer project has. State the header line's form in place.
- D3, opencode half. A brief whose first non-blank line opens with `devpro-dispatch` but fails
  `DISPATCH_HEADER` (`profiler.ts:686`) is named on stderr through the capture's `log`.
- B2's whole-document words. `profiler.ts`'s `design`/`plan` comparison is pinned to
  `devpro/profiler/read.py:121`, `WHOLE_DOCUMENTS = ("design", "plan")`, by a test in
  `tests/profiler/test_dispatch_note.py`.
- The notes. TypeScript 9 (`Call`'s dead fields, `if (!call.completed)`) goes with `Call`.
  TypeScript 10, `:126-127`'s wrong test name, goes with that comment. TypeScript 12: the review cites
  `tests/test_opencode_entry.py:476`. That line falls inside
  `test_a_second_compaction_attaches_again_while_the_marker_is_spent_by_one_prompt` (`def` at
  `:450`, docstring from `:451`; `grep -n 'def test' tests/test_opencode_entry.py` places no other
  `def` between `:450` and `:476`). Correct that docstring to the case the test drives. Where every
  claim in it does match the test, leave it and report so.
- The one-text tests. `tests/profiler/test_dispatch_note.py:39`
  (`test_the_header_line_is_one_text_the_two_resources_carry`) holds `index.ts` and `profiler.ts`
  to one pattern. With `index.ts`'s copy gone, it is deleted. Its survivor is
  `tests/profiler/test_claude_dispatch_note.py:116`
  (`test_the_header_line_is_one_text_capture_and_profiler_ts_carry`); `git grep -n 'def
  test_the_header_line_is_one_text' -- tests` (ran) returns those two lines only.

Tests:

- B2: a prose-only result (`(sessionID: ses_x)` in the text, no `sessionID` field) whose brief names
  a package writes `ses_x` into the row. It fails today, where `writeNote` reads only the field.
- B1: a `task` call whose brief names a package writes its note. It fails on the `subagent`-only
  guard.
- B5: a dispatch naming an absent package logs the refusal's reason, leaves the record standing and
  leaves the status document unchanged. It fails on a write path that swallows the refusal.
- D3: a malformed `devpro-dispatch` first line is named on stderr. It fails on today's silent
  unjoined result.

Done-line: `just lint` exits 0 (its `_lint-typescript` checks the shipped `.ts` files); `just
lint-runner-typescript` exits 0; `just test devpro` passes (exit 0); `just test docs` reports
`broken: 0` and no orphan; `just dev-check-design-deltas-applied`
reports `pairs: 50, landed: 45, pending: 5, drifted: 0, conflicting: 0, problems: 0`.

