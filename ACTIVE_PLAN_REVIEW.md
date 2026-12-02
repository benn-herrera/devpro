# Post-plan review — the agents column shows the harness's own running set

The plan's changes, `git diff 95aaf93c..HEAD`, reviewed by the Python, TypeScript, architect and
model-facing-text seats against the accepted design and the project documents. No reviewer found a
Critical issue: what shipped matches the design. Findings are de-duplicated and grouped by root
cause; each names its location and the change that answers it.

## Decisions for the owner

- **R1. A late bridge run can restore an ended agent.** `devpro/profiler/report.py` stamps
  `taken_at` when the bridge runs, and both report hook entries are async
  (`devpro/harnesses/claude.py`). Two turn ends close together — agent B's `SubagentStop` listing
  A, then A's listing neither — can reach the server out of order, and the older list wins
  (`devpro/kanban/server.py`, the `taken_at` comparison). The stale card stands until the session's
  next turn end. Courses: take `taken_at` first in `cli.run`'s `report` branch (narrows the window);
  make the report entries synchronous (orders each agent's own reports, at up to `POST_TIMEOUT_S`
  per turn end); or name it a known limit in the agents-column leaf.
- **R2. Mage carries the follow-up header rule with no reader.** SPEC states the rule under opencode
  only, and a mage install ships no capture; mage's `_DISPATCH_FORM_RULE` tells follow-ups to carry
  the line. Courses: SPEC names mage beside opencode, or mage's value becomes empty.
- **R3. No rule names the target a nested dispatch takes.** The claude gate judges every `Agent`
  call at every depth; the refusal gives the form and the valid targets but not which to choose —
  the parent's package ID (a `Dispatch` note and a dot) or `no-doc-or-ticket`.
- **R4. `profiler init claude` commits the dispatch gate into a repository.** `hooks.merge_hooks`
  registers the gate beside the capture, so every collaborator's `Agent` calls there are judged; the
  profiler skill (`devpro/definitions/skills/profiler.py`) says only that `init` registers the hook.
  Courses: the skill says so, or `init` stops registering the gate.

## Model-facing text that contradicts the gate

- **R5. opencode and mage text tells a brief under no package to carry no header line**, while the
  opencode gate refuses any such brief while a plan is under way
  (`PROJECT_DOCS/SPEC/plan-status-form.md`, the *Under opencode* gate bullet). The same contradiction
  stands inside SPEC's first header-line bullet. Change: such a brief or follow-up opens with
  `devpro-dispatch: no-doc-or-ticket`, in the harness text and in SPEC's bullet.
- **R6. `skill.py`'s *Dispatch* pointer** ("only where that definition gives it one") excludes the
  claude bullet that puts a header line on every brief. Change: "only where *Plan status* gives it
  one".
- **R7. The gate-failure refusal gives the agent no act** (`devpro/profiler/cli.py`, the `gate`
  branch). Change: say a reissued call is refused the same way until the gate is fixed, and to report
  the failure rather than retry.
- **R8. The gate's refusal carries the capture's "no header line, so no note" stderr line**, because
  `gate.dispatch_refusal` calls `capture.header_target`, which prints it. Change: a pure parse the
  gate calls; the capture keeps its message in its own caller.
- **R9.** "Under claude" opens claude-only text (`claude.py`'s `_DISPATCH_FORM_RULE`); drop it.

## A rule written in two places

- **R10. opencode's and mage's `_DISPATCH_FORM_RULE` are byte-identical** (CONVENTIONS, *Shared text
  is one constant*). Change: one constant in `devpro/harness.py` beside `READ_BEFORE_EDIT_PARAGRAPH`;
  ARCHITECTURE's harnesses-and-families leaf says the two share it.
- **R11. The gate's refusal text is in `gate.py` and `profiler.ts` with no test holding them one
  text** (CONVENTIONS, *A sentence two resources carry is one text*). Change: a test that drives both
  gates over one missing-header brief and compares the shared sentences, named in that leaf. Whether
  claude's accepted form "is" opencode's, when it adds the background and description clauses, is
  settled in the same change (`the-dispatch-note-write.md`).
- **R12. The description-bracket pattern is defined twice with different grammars**: `gate.py`'s
  `DESCRIPTION_BRACKET` and `report.py`'s `_TARGET`. Change: one pattern both read.
- **R13. Route paths have two homes**: `/api/snapshot` in `devpro/kanban/server.py` and `report.py`;
  `STOP_PATH` sliced in `devpro/dashboard/server.py`. Change: both in `devpro/profiler/address.py`,
  joined with `urljoin`.
- **R14. Hook command strings are spelled in `hooks.py`, `claude.py` and `tests/install/conftest.py`.**
  Change: `claude.py` builds its commands from `hooks.py`'s builders.
- **R15. `opencode`'s header-line parse is written twice** (`planTarget`, `dispatchCheck` in
  `profiler.ts`), and `recordFinished` reads the first line twice. Change: one parse taking the line.
- **R16. `WHOLE_DOCUMENTS` sits in `read.py`, which no longer reads it.** Change: move it to
  `devpro/profiler/values.py`, with `tests/profiler/test_dispatch_note.py` and the CONVENTIONS leaf
  that names its home.

## Behavior and tests

- **R17. A claude child with no calls ends at its own `SubagentStart`** on the session page:
  `pages/session.py`'s `lasts` takes any record with an `agent_id`, where `read._last_calls` takes
  tool calls only. Change: filter on `tool`, with a case that fails before.
- **R18. The card's page link takes the session id unencoded** (`server.py` `_card`; the replaced
  code quoted it), and carries the id twice as `session` and `page`. Change: drop `page`; `board.js`
  links `encodeURIComponent(session)`; the agents-column leaf names the keys.
- **R19. Untested stated behavior**: the snapshot's 400 shape refusals (`_report_of`); a payload
  with no `background_tasks` posts nothing; a non-loopback address is refused (`report.py`).
- **R20. Every accepted snapshot moves the version and wakes every page**, changed or not
  (`KanbanServer.snapshot`). Change: move it only where the held agents differ.
- **R21. `with_stop` takes adjacent `Json | None` parameters by position** with an unused default.
  Change: keyword-only, no default.
- **R22. A flaky test**: `tests/dashboard/test_board_panel.py`
  `test_a_client_gone_mid_request_leaves_stderr_empty` joins a thread not yet started
  (`RuntimeError: cannot join thread before it is started`), one failure in two runs. Change: join
  only started threads.

## Obviated code and stale text

- **R23. The `close-set` fixtures and `closeSetRun` have no reader** — only a byte compare
  duplicating `capture/`. Delete them, with their half of `tests/profiler/regenerate-capture-fixtures.ts`.
  The five `ses_plans` dispatches now differ only in `args`; delete them, the note cases in
  `tests/test_opencode_entry.py` surviving.
- **R24. Stale comments and docstrings**: `profiler.ts` (the `resumes` clause, the debug sink's
  server-address writer, `IDLE`'s close-set reader, `resolver-debug.jsonl`'s name);
  `capture-scenario.ts`'s `ses_plans` comment; `opencode-capture.test.ts`'s gate-case comments naming
  `plan_target`; `devpro/profiler/read.py:63` on `discovered` records; `report.py`'s `report`
  docstring; `_alive`'s redundant `PermissionError` branch; `_report_of`'s `None` sentinel.
- **R25. Documents**: `README.md:178` still says the system picks a free port;
  `devpro/profiler/__init__.py`'s module map omits `gate`; Repo Layout's `profiler/` line omits
  `address.py`; `the-dispatch-note-write.md` now carries the claude gate as a second concern and
  uses "the gate" before defining it; `rendering/harnesses-and-families.md` paraphrases the
  harness constants.

## Noted, no change proposed

- The takeover stops the old dashboard before the new one reads its board, so an unreadable board
  leaves none running; the design's order permits it.
- A recycled pid keeps a dead session's snapshot until the dashboard restarts.
- A brief missing both the header line and the description bracket is refused twice in turn.
