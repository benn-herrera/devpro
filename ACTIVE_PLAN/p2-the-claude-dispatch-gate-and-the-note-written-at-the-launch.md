# P2 The claude dispatch gate, and the note written at the launch

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [Plan Status Form](../ACTIVE_DESIGN/spec-delta/plan-status-form.md), its four pairs;
- [shipped files](../ACTIVE_DESIGN/spec-delta/shipped-files.md), its first pair, the hook entries;
- [the dispatch note write](../ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md), five
  pairs;
- [wiring](../ACTIVE_DESIGN/architecture-delta/wiring.md), two pairs;
- [what `init` writes](../ACTIVE_DESIGN/architecture-delta/what-init-writes.md), one pair;
- [repo layout](../ACTIVE_DESIGN/architecture-delta/repo-layout.md), its first pair, the subcommands;
- the [dispatch-note-write code entry](../ACTIVE_DESIGN/code-delta/the-dispatch-note-write.md).

It applies 14 pairs: deltas-applied reads `landed: 21`.

Scope:

- **`devpro/profiler/gate.py`** (new): the gate, as the dispatch-note-write entry states it.
  - It reads the header line by `capture.py`'s `header_target` (:330), which matches
    `DISPATCH_HEADER` (:321), and the targets by
    `devpro.doccheck.planform`'s `active_document` (:848) and `read_plan` (:471). It writes no
    second parser of the status table.
  - Its refusal text mirrors `profiler.ts`'s `dispatchCheck` message (:764-778): "refused: …
    accepted form: …".
  - A failure of its own exits 2, naming the gate's failure.
- **`devpro/profiler/cli.py`**: the `gate` subcommand. It reads stdin under `PAYLOAD_LIMIT`, writes
  nothing to stdout, and returns 2 on a refusal or its own failure, 0 on a pass. It sits outside
  `capture`'s `except Exception: pass` (:75-78).
- **`devpro/harnesses/claude.py`**: the synchronous `PreToolUse` `Agent` entry (:128-133) runs
  `gate claude` with `timeout: 30`. The eight capture entries keep `timeout: 5`. The `PreToolUse`
  capture goes.
- **`devpro/profiler/hooks.py`**: `hook_entry` (:72-83) and `merge_hooks` (:112-127) write the
  same entries for `init`.
- **`devpro/profiler/values.py`**: `DISPATCH_START_EVENT` (:33) and its member in
  `CAPTURED_EVENTS` (:35) go.
- **`devpro/profiler/capture.py`**:
  - Deleted: `build_dispatch_start_record` (:440-453), `started_target` (:456-490),
    `subagent_metadata` (:161-165), the `PreToolUse` branch of `capture` (:618-619, :627-628),
    `_resumed_child` (:371-378), the `resumes` and `plan_target` record fields (:409, :411), and
    the `SubagentStart` record's `plan_target` (:526).
  - The note write (:634-639) runs only for an `Agent` `PostToolUse` whose
    `tool_response.status` is `LAUNCHED` (`values.py:34`). It reads `agentId` and the header line
    of `tool_input.prompt`.
- **Tests**:
  - in `tests/profiler/test_claude_dispatch_note.py`, these are deleted:
    `test_the_note_is_written_as_the_child_starts`,
    `test_a_resume_s_header_line_targets_its_record_and_writes_its_note` and
    `test_a_resumed_start_carries_no_target`;
  - in `tests/profiler/test_capture.py`, these are deleted:
    `test_a_send_message_records_the_child_it_resumes`,
    `test_an_agent_calls_pre_tool_use_records_its_target_and_opens_nothing`,
    `test_a_subagent_start_opens_the_child_with_its_calls_target`,
    `test_a_subagent_start_whose_lookup_misses_stands_without_a_target` and
    `test_a_pre_tool_use_record_writes_no_note_and_raises_nothing`;
  - `tests/profiler/test_init.py` and `tests/install/test_staging.py`, `tests/install/conftest.py`
    pin the entries, so they move with them;
  - `tests/profiler/test_gate.py` is new.
- **The leaves the pairs name.**

Facts:

- **The refusal reaches the dispatching model.** Exit 2 with stderr reaches the dispatching model
  as text, and no child starts: `.devpro-temp/probe/runs/S1.json`'s `result` quotes
  `PreToolUse:Agent hook error: [...]: PROBE-GATE-REFUSAL: ...`. S3 shows the model repairing the
  brief and redispatching.
- **The note's evidence is in the launch response.** An `Agent` `PostToolUse` launched in the
  background carries `"status": "async_launched"`, `"agentId"` and `"prompt"` in its
  `tool_response` (`.devpro-temp/probe/out/1796183350.619572-PostToolUse.json`).
- **Reference searches, run at `95aaf93c`:**
  - `git grep -l 'started_target'`, `'build_dispatch_start_record'`, `'subagent_metadata'`:
    `devpro/profiler/capture.py` alone.
  - `git grep -l 'DISPATCH_START_EVENT'`: `devpro/profiler/capture.py`,
    `devpro/profiler/hooks.py`, `devpro/profiler/values.py`.
  - `git grep -n 'CAPTURED_EVENTS'`: `capture.py:23, 614`, `hooks.py:31, 118`, `values.py:35`,
    `tests/profiler/test_init.py:10, 46, 122`.
  - `git grep -n '_PROFILER_COMMAND'`: `devpro/harnesses/claude.py:86, 131, 136`,
    `tests/install/conftest.py:225`, `tests/install/test_staging.py:37, 112, 118`.
  - `git grep -n '_resumed_child'`: `devpro/profiler/capture.py:371, 391` alone.

Tests pinning changed behavior: the deleted cases above, and the registration pins in
`test_init.py`, `test_staging.py` and `conftest.py`, updated. Tests added, each in
`tests/profiler/test_gate.py`, each failing before the gate exists:

- **Refusals**, each exiting 2 with its refusal on stderr. Defect: a malformed claude dispatch
  launches. One case each for:
  - no header line;
  - a target naming no row with a plan present;
  - a package target with no plan;
  - a package target where the status document cannot be read, refused as the design's passage
    states;
  - `run_in_background` absent or false;
  - a description with no bracket;
  - a bracket that differs from the header line, where the message names both.
- **The gate's own failure.** The gate's own read raises — `read_plan` patched to raise — and the
  call exits 2, its stderr naming the gate, not the brief. Defect: a failing gate lets the call
  through.
- **A pass.** A well-formed call exits 0 with empty stdout. Defect: a well-formed dispatch is
  refused.

One case in `tests/profiler/test_claude_dispatch_note.py`: an `Agent` `PostToolUse` that did not
launch in the background writes no note. Defect: a foreground call's return writes a second, late
note.

Done-line:

- `just test profiler` (about 9s);
- `just test devpro` (unmeasured);
- `just lint` (unmeasured);
- `just dev-check-design-deltas-applied` (`landed: 21`, under 1s);
- `just check-links` (under 1s).

