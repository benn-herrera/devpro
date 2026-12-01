# BD10 Every claude dispatch shows while it runs, and only then

Lifetime: shipped. Rating: expert — two read rules, one synchronous hook and the lookup it feeds,
three capture fields, one page mark and one page row, each held to a host contract. Applies:

- [the-agents-column](../../ACTIVE_DESIGN/spec-delta/the-agents-column.md) (SPEC): its *running
  dispatch* pair, the third;
- [shipped-files](../../ACTIVE_DESIGN/spec-delta/shipped-files.md) (1 pair);
- [the agents column](../../ACTIVE_DESIGN/architecture-delta/the-agents-column.md) (ARCHITECTURE):
  its last four pairs — the opening and resume, the claude closes, the no-close addition (the
  `Stop` list's account and the page's mark) and the open order;
- [the opencode capture](../../ACTIVE_DESIGN/architecture-delta/the-opencode-capture.md): its second
  pair, the page mark's sentence;
- [the dispatch note write](../../ACTIVE_DESIGN/architecture-delta/the-dispatch-note-write.md): its
  second pair, the timing paragraph (BD5 applies the first);
- [wiring](../../ACTIVE_DESIGN/architecture-delta/wiring.md) (1 pair);
- [what-init-writes](../../ACTIVE_DESIGN/architecture-delta/what-init-writes.md) (1 pair).

The requirement: the agents column shows exactly the dispatched agents doing work, under both
harnesses by one rule, and every surface that shows whether a dispatch runs reads that rule — the
session page marks running every dispatch the running set holds, a claude foreground dispatch and
an opencode dispatch included. The opencode capture meets the rule today, and
`devpro/harnesses/resources/opencode/profiler.ts` is not changed. Five defects break it, and the
entries above close all five:

- **A resumed dispatch is absent.** A claude dispatch continued with `SendMessage` reads as ended
  after its first `SubagentStop` while it works again.
- **A dead dispatch never leaves.** A claude run ended by an API error writes no `SubagentStop`, so
  it reads as running for good.
- **A foreground dispatch never shows while it runs.** Its only opening record, the `Agent` call's,
  is written at that call's `PostToolUse`, after the child has returned.
- **The session page shows a dead claude run as running.** `pages.py`'s `with_stop` holds a close
  rule of its own, so a dead run stays `running` there, and a resumed run past its first stop shows
  ended.
- **The session page never marks an opencode dispatch running**, though the board shows one
  running while no close reaches it.

Scope: `devpro/profiler/values.py`, `devpro/harnesses/claude.py`, `devpro/profiler/capture.py`,
`devpro/profiler/read.py`, `devpro/profiler/pages.py`, `devpro/profiler/hooks.py` (`hook_entry`,
`merge_hooks` and `init`'s docstring); `tests/profiler/test_stores.py`,
`tests/profiler/test_capture.py`, `tests/profiler/test_claude_dispatch_note.py`,
`tests/profiler/test_tree.py`, `tests/profiler/test_init.py`, `tests/install/conftest.py`,
`tests/install/test_staging.py`, `tests/install/test_dry_run.py`, `tests/test_guardrail.py`. Seven
contract leaves:

- `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`;
- `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/what-init-writes.md`.

Precondition, the foreground probes: satisfied. Three probe reports are entered under the facts
below. Each ran a one-call `claude -p` session three times with a foreground `general-purpose`
`Agent` call whose brief opened `devpro-dispatch: plan`, under a settings file registering a Python
hook of the probe's own that appended every payload it received to a log; each fact entry states
what that probe's hook registered and read. A condition held only where its outcome was the same
in all three runs. The first probe judged four conditions:

- (a) a `SubagentStart` payload shares the `session_id` of the `Agent` `PostToolUse` payload;
- (b) its `agent_id` equals that `Agent` payload's `tool_response.agentId` and the child's `Read`
  `PostToolUse` `agent_id`;
- (c) that `Agent` payload's `tool_response.status` is `completed`, a foreground call;
- (d) the child's transcript exists when the hook runs, its first `user` entry opening
  `devpro-dispatch: plan`.

(a) to (c) held and (d) failed. The second and third probes tested where else the brief stands at
the child's start. On their reports the owner directed the live route: a claude dispatch's note, a
foreground one's included, is written as its child starts, the target carried from a synchronous
`PreToolUse` record on `Agent` to the child's `SubagentStart` record through the child's metadata
file's `toolUseId`. The transcript read for the target is dropped.

Facts it acts on:

- **The first probe's report**, observed 2026-11-30 under claude 2.1.326, three runs. Its hook was
  registered `async` with matcher `*` on `SubagentStart`, `SubagentStop` and `PostToolUse`; at
  `SubagentStart` it read `agent-<agent_id>.jsonl` in the `subagents/` directory beside
  `transcript_path` for its first `user` entry, and listed that directory. Run 1's records, the
  path trimmed:
  - its `SubagentStart` payload:
    `{"session_id": "82fc1288-d10f-4e1c-b937-1018f8dbe58c", "transcript_path": "/Users/agent-user/.claude/projects/-Users-agent-user-projects-devpro/82fc1288-….jsonl", "cwd": "/Users/agent-user/projects/devpro", "prompt_id": "4b461df4-ed7e-42ec-b7fa-17177e619d33", "agent_id": "ace5e8c9c29d72b02", "agent_type": "general-purpose", "hook_event_name": "SubagentStart"}`;
  - the hook's transcript line:
    `{"session_id": "82fc1288-d10f-4e1c-b937-1018f8dbe58c", "agent_id": "ace5e8c9c29d72b02", "exists": false, "listing": ["agent-ace5e8c9c29d72b02.meta.json"], "first_user": null}`.
  - The `SubagentStart` payload's fields: `agent_id`, `agent_type`, `cwd`, `hook_event_name`,
    `prompt_id`, `session_id`, `transcript_path`.
  - (a) holds in all three: each run's payloads, in order, are `SubagentStart`, the child's `Read`
    `PostToolUse`, `SubagentStop`, the `Agent` `PostToolUse`, all under one `session_id`.
  - (b) holds in all three: the `SubagentStart` `agent_id`, the `Agent` result's `agentId` and the
    child's `Read` `agent_id` are one id per run (`ace5e8c9c29d72b02`, `a43e739659d912591`,
    `a1501862dfbad62e6`).
  - (c) holds in all three: `tool_response.status` is `completed`.
  - (d) fails in all three, the same way: `exists` false, `first_user` null, and the listing names
    only the child's metadata file, e.g. `['agent-ace5e8c9c29d72b02.meta.json']`. The child's
    transcript is not yet written when the hook runs; the path is right. That metadata file, read
    after the run, holds `agentType`, `description`, `toolUseId`, `requestShape` (`foreground`) and
    no brief.
- **A second probe**, observed 2026-11-30 under claude 2.1.326, three runs. Its hook was registered
  as the first probe's was, `async` with matcher `*` on `SubagentStart`, `SubagentStop` and
  `PostToolUse`; at `SubagentStart` it read the child's metadata file's `toolUseId`, then searched
  the parent's transcript (`transcript_path`) for a `tool_use` block with that id. Run 1's line:
  `{"session_id": "56a8165b-b964-4460-ba07-8e95f0587037", "agent_id": "ad80e839146d3d1b7", "meta_exists": true, "tool_use_id": "toolu_01At4Y9QX5D4YcmU7JzVkY9G", "parent_has_tool_use": false, "prompt_head": null}`.
  - In all three the child's metadata file exists when the hook runs, and carries `toolUseId`.
  - In all three the parent's transcript holds no `tool_use` block with that id when the hook runs,
    so the brief cannot be read from it there.
  - In all three the metadata file's `toolUseId` equals the `Agent` `PostToolUse` payload's
    `tool_use_id` (`toolu_01At4Y9QX5D4YcmU7JzVkY9G`, `toolu_011fqCVFmiQ7sG1g8BQ2YKAc`,
    `toolu_01Lh4ST9W17f8eBrACH5AGzx`).
- **A third probe**, observed 2026-11-30 under claude 2.1.326, three runs. Its hook was registered
  synchronously (no `async`) with matcher `Agent` on `PreToolUse`, `async` with matcher `*` on
  `SubagentStart` and `async` with matcher `Agent` on `PostToolUse`, and stamped each payload with
  its own receipt time (`_probe_at`); at `SubagentStart` it read the child's metadata file's
  `toolUseId` and looked up, in its own payload log, the `PreToolUse` payload carrying that
  `tool_use_id`. Run 1's records, the path trimmed:
  - its `PreToolUse` payload:
    `{"session_id": "669ac407-d8ec-4d5a-a8ce-b95f1e39a788", "transcript_path": "…/669ac407-….jsonl", "cwd": "/Users/agent-user/projects/devpro", "prompt_id": "def78689-cfef-4528-8a18-bdf4abc3fa97", "permission_mode": "default", "effort": {"level": "medium"}, "hook_event_name": "PreToolUse", "tool_name": "Agent", "tool_input": {"description": "bd10 probe", "prompt": "devpro-dispatch: plan\nRead README.md and reply with its first line.", "subagent_type": "general-purpose", "run_in_background": false}, "tool_use_id": "toolu_017dHYLrULtjpxB9ccVB2Dfp", "_probe_at": 1796083937.865781}`;
  - its join line:
    `{"session_id": "669ac407-d8ec-4d5a-a8ce-b95f1e39a788", "agent_id": "a4e9ee23bb135604a", "meta_exists": true, "tool_use_id": "toolu_017dHYLrULtjpxB9ccVB2Dfp", "pre_found": true, "pre_keys": ["_probe_at", "cwd", "effort", …, "tool_use_id", "transcript_path"], "prompt_head": "devpro-dispatch: plan"}`.
  - In all three the order is `PreToolUse`, then `SubagentStart` about 0.09 s later by `_probe_at`,
    then the `Agent` `PostToolUse`.
  - The `PreToolUse` payload's fields, the probe's `_probe_at` aside: `cwd`, `effort`,
    `hook_event_name`, `permission_mode`, `prompt_id`, `session_id`, `tool_input`, `tool_name`,
    `tool_use_id`, `transcript_path`.
  - In all three the lookup finds that payload, and its `tool_input.prompt` opens
    `devpro-dispatch: plan`. The child's id (`a4e9ee23bb135604a`, `a36d87354e6f646e8`,
    `a6607ae815ebe3f12`) joins the brief's header at the child's start.
- **What a synchronous `PreToolUse` hook costs the call** (`https://code.claude.com/docs/en/hooks`,
  read 2026-11-30). *Exit code output* reads "your hook exits 2. On events that can block, Claude
  Code stops the action" and "your hook exits with any other code, or fails in some other way … The
  action goes ahead"; its *Timeouts* part reads "On `PreToolUse`, a timed-out `command`, `http`, or
  `mcp_tool` hook doesn't block the tool call, except for hooks whose failure blocks the action",
  that exception being an `onFailure: "block"` the entry does not set; *Hook handler fields* reads
  "When an event fires, its matching hooks run in parallel", so the capture's entry and the
  guardrail's do not wait on each other. The capture's subcommand returns 0 on every path and
  silences its stdout (`devpro/profiler/cli.py:70-79`). So the call waits for at most one capture's
  run, cut off at `timeout: 5`, and is never blocked or failed by it.
- **The guardrail's `PreToolUse` entry is a separate matcher group.** `claude.py:131` writes
  `hooks["PreToolUse"] = [_hook_entry(matcher=_GUARDRAIL_MATCHER, …)]`, where `_GUARDRAIL_MATCHER`
  (`:98`) is `"Bash|Read|Write|Edit|NotebookEdit|Grep|Glob"`, and only where the install-time probe
  passed. The capture's entry is a second group in the same list, matcher `_AGENT_MATCHER`
  (`:102`, `"Agent"`), written on every install, the reminder-only registration included.
  `_profiler_entry` (`:110-115`) writes `"async": True`, so the capture's synchronous entry is
  built without it. Reference search `git grep -n '"PreToolUse"\|\["PreToolUse"\]' -- tests` (ran)
  returns the tests pinning the list:
  - `tests/install/test_staging.py:77,107` and `tests/install/test_dry_run.py:463`, each
    `assert [entry["matcher"] for entry in hooks["PreToolUse"]] == [_GUARDRAIL_MATCHER]`;
  - `tests/install/test_dry_run.py:443`, the failed-probe registration,
    `assert "PreToolUse" not in hooks`;
  - `tests/test_guardrail.py:225`, `[entry] = json.loads(…)["hooks"]["PreToolUse"]`, which unpacks
    exactly one entry, its docstring (`:222-223`) reading "The registration's only `PreToolUse`
    entry is the guardrail's";
  - `tests/install/conftest.py:311`, which picks the guardrail's entry by its matcher and holds.
- **What `init` writes per event.** `hooks.py:72-84` `hook_entry(harness)` returns one shape,
  `"matcher": "*"` and `"async": True`, and `merge_hooks` (`:113-127`) writes it for every
  `CAPTURED_EVENTS` member. No test reads what `init` writes into `.claude/settings.json`:
  `git grep -n 'settings.json' -- tests/profiler` (ran) returns only `test_init.py:41`, the
  refusal test's input.
- **The note write fires on any record carrying a package target.** `capture.py:521-523` reads
  `target = record.get("plan_target")`, then `if target and target not in WHOLE_DOCUMENTS:` calls
  `write_dispatch_note(…, agent_id=record["child_agent_id"])`. A `PreToolUse` record carrying a
  package target and no child would raise `KeyError` there, which `cli.py:77-78` swallows
  (`except Exception: pass`), so only a direct `capture()` call sees it. No test calls `capture()`
  directly today: `git grep -n 'capture import' -- tests` (ran) returns only
  `tests/profiler/test_stamp.py:12`, importing `mask, stored_stamp`. `project_dir` takes
  `CLAUDE_PROJECT_DIR` over the payload's `cwd` (`values.py:238`).
- **Who reads an event record.** `git grep -n 'get("event")' -- devpro` (ran) returns
  `devpro/profiler/pages.py:185,251,258,401,404` and `devpro/profiler/read.py:79,85,341,349,361`.
  Each matches a named event — `SubagentStop`, the compaction pair, `IDLE`, `CLOSES`, `RESUME` —
  or, at `pages.py:251-258`, keeps an event marker that only `:401-404`'s compaction pair renders.
  `_plan_targets` (`read.py:307-319`) and the dispatch opening (`:282-283`) skip a record without
  `child_agent_id`. A `PreToolUse` record carrying no `tool` and no `child_agent_id` is therefore
  read by none of them as a call, a dispatch, a close or a target.
- **A target-less record clears a target today.** `_plan_targets` (`read.py:318`) writes
  `targets[…] = plan_target(record.get("plan_target"))` for every record carrying
  `child_agent_id`, so the latest such record wins even where it carries none. BD5 (D2) later
  keeps the first non-null target, and BD10 lands first.

- **The records the resume and dead-run defects leave**, observed 2026-11-30 in this project's
  claude store for session `2af9e5d6-b53b-4141-b042-aedb694c1ec7`. Dispatch `a08049d02d207388a`,
  each line quoted from its opening, `…` marking the cut:
  - `{"v":5,"harness":"claude","at":"2026-11-30T06:58:14.336Z","session":"2af9e5d6-b53b-4141-b042-aedb694c1ec7","tool_use_id":"toolu_01UGCmRGfnHpnT3vy7Kvjva2","tool":"Agent","name":"devpro:architect","duration_ms":7,"ok":true,"child_agent_id":"a08049d02d207388a","child_agent_type":"devpro:architect","background":true,"plan_target":"PB1",…`
  - `{"v":5,"harness":"claude","at":"2026-11-30T07:16:23.735Z","session":"2af9e5d6-b53b-4141-b042-aedb694c1ec7","agent_id":"a08049d02d207388a","event":"SubagentStop","agent_type":"devpro:architect",…`
  - `{"v":5,"harness":"claude","at":"2026-11-30T07:24:33.302Z","session":"2af9e5d6-b53b-4141-b042-aedb694c1ec7","tool_use_id":"toolu_01PCpscnamrSwiy9JKBQNeKk","tool":"SendMessage","duration_ms":29,"ok":true,…,"args":"{\"to\":\"a08049d02d207388a\",\"summary\":\"PB1 revision from prompt-engineer review\",…`
  - `{"v":5,"harness":"claude","at":"2026-11-30T07:25:09.980Z","session":"2af9e5d6-b53b-4141-b042-aedb694c1ec7","agent_id":"a08049d02d207388a","agent_type":"devpro:architect","tool_use_id":"toolu_01UsUtHK3ZN7F2tkXsQ5iGaf","tool":"Bash",…`,
    the first of the resumed run's tool records;
  - the next `SubagentStop` with that `agent_id` is at `"at":"2026-11-30T10:32:48.290Z"`.

  Dispatch `a108d4b282730e66a`:
  - `{"v":5,"harness":"claude","at":"2026-11-30T18:57:34.631Z","session":"2af9e5d6-b53b-4141-b042-aedb694c1ec7","tool_use_id":"toolu_01UchSK3f8s9EgxaAsRffyQ8","tool":"Agent","name":"devpro:architect","duration_ms":7,"ok":true,"child_agent_id":"a108d4b282730e66a","child_agent_type":"devpro:architect","background":true,"plan_target":"BD0",…`
  - `{"v":5,"harness":"claude","at":"2026-11-30T18:57:42.515Z","session":"2af9e5d6-b53b-4141-b042-aedb694c1ec7","agent_id":"a108d4b282730e66a","agent_type":"devpro:architect","tool_use_id":"toolu_01NwBeUwf13RUbcADpFkXKMN","tool":"Read",…`,
    its last tool record;
  - no `SubagentStop` with that `agent_id` follows.

  Claude's transcript of that session, observed the same day, ties each `SubagentStop` to a host
  task notification with `<status>completed</status>`. The `a108d4b282730e66a` run's is a
  `queue-operation` entry at `2026-11-30T18:57:42.687Z` reading
  `<task-notification>\n<task-id>a108d4b282730e66a</task-id>\n<tool-use-id>toolu_01UchSK3f8s9EgxaAsRffyQ8</tool-use-id>\n…\n<status>failed</status>`,
  and that child's last transcript entry is an `assistant` entry at `2026-11-30T18:57:42.683Z`
  carrying `"error":"rate_limit"` and `"isApiErrorMessage":true`. A run of `a08049d02d207388a`
  failed the same way, its notification a `queue-operation` entry at `2026-11-30T07:27:12.497Z`
  reading `<task-notification>\n<task-id>a08049d02d207388a</task-id>\n<tool-use-id>toolu_01PCpscnamrSwiy9JKBQNeKk</tool-use-id>\n…\n<status>failed</status>`,
  with no stop. Build the test fixtures from these shapes.
- **Why a resume reads as ended.** `read.py:348-350` adds every `SubagentStop`'s `agent_id` to the
  ended set unconditionally, and its docstring says so: "Only the opencode path writes a resume
  record" (`:333`). `_reopened` (`:354-363`) matches a `resume` event's `session` to the child,
  which is opencode's key. A `SendMessage` call is already captured as a tool record, but
  `values.py:37` `PARENT_TOOLS = ("Skill", "Agent")` gives it no structured child, and its `to` is
  only inside the clipped, masked `args` text. The capture gains the `resumes` field the entry
  names, taken from `tool_input["to"]` at `PostToolUse` alone. Put no `child_agent_id` on the
  `SendMessage` record: `_plan_targets` (`read.py:307-319`) takes the latest record carrying one,
  and a resume carrying none would clear the dispatch's target.
- **The host's own resume signal.** The reference's *SubagentStart* section says the hook "Runs
  when Claude spawns a subagent with the Agent tool, when Claude resumes a subagent". So a
  `SubagentStart` for a child a close already ended reopens the dispatch, and the `SendMessage`
  record's `resumes` is a second signal for the same reopen; either one alone reopens it.
- **Why a dead run stays.** `Stop` is neither captured nor registered. `values.py:29` reads
  `SESSION_EVENTS = ("PreCompact", "PostCompact", "SessionStart", "SubagentStop")`, `capture.py:507`
  drops any event outside `CAPTURED_EVENTS`, and `claude.py:86-93` `_PROFILER_EVENTS` lists the same
  six events. Reference search `git grep -n '_PROFILER_EVENTS\|SESSION_EVENTS\|CAPTURED_EVENTS' --
  devpro tests` (ran) returns these:
  - `devpro/harnesses/claude.py:86,133`;
  - `devpro/profiler/capture.py:23,507`;
  - `devpro/profiler/hooks.py:32,119`, where `init` writes one entry per `CAPTURED_EVENTS` member;
  - `devpro/profiler/values.py:29,31`;
  - `tests/install/conftest.py:181`, a third copy of the six events;
  - `tests/install/test_staging.py:37,103,118`;
  - `tests/profiler/test_init.py:10,46`, read from the code.

  The count is also written in prose. `git grep -n -i '\bsix\b' -- devpro tests PROJECT_DOCS`
  (ran) returns, among unrelated sixes, `devpro/profiler/hooks.py:140` "the six entries in its
  `.claude/settings.json`", `tests/install/test_staging.py:97` "the profiler's six events", and
  the three contract leaves this package's `shipped-files`, `wiring` and `what-init-writes` pairs
  change.
- **The host contract the close reads** (Claude Code 2.1.326, `claude --version`). The hook
  reference (`https://code.claude.com/docs/en/hooks`, *Stop input*) states that `Stop` receives
  `background_tasks`, each entry "describes one in-flight task", with `id`, `type`
  (`subagent` for a subagent) and `status`, and that both arrays are "present when the task registry
  is reachable". The shipped build agrees. Run
  `strings -n 8 "$(readlink -f "$(command -v claude)")" | grep -o 'function wy(e){if(e.status[^}]*}'`;
  it returns
  `function wy(e){if(e.status!=="running"&&e.status!=="pending")return!1;return!QXs(e)}`, the
  filter the builder of `background_tasks` applies. `QXs` excludes a task whose `isBackgrounded` is
  `false`: `grep -o 'function QXs(e){[^}]*}'` over the same output returns
  `function QXs(e){return"isBackgrounded"in e&&e.isBackgrounded===!1}`. Its `local_agent` label is
  `subagent` (`grep -o 'J6o={[^}]*}'` over the same output). Its agent task's id is the agent id, as
  `grep -o 'task_id:N.agentId'` over the same output shows. The launch record's
  `child_agent_id` `a108d4b282730e66a` and that run's `<task-id>a108d4b282730e66a</task-id>`, both
  quoted above, agree. The reference does not settle whether a `StopFailure` fires inside a
  subagent, so nothing here reads `StopFailure`.
- **Why a foreground dispatch is invisible while it runs.** The only claude opening is the `Agent`
  record: `read.py:287` reads
  `elif record.get("harness") == "claude" and record.get("tool") == "Agent":`. That record is
  written at the call's `PostToolUse`. The reference's Agent tool section gives `tool_response.status`
  `"completed"` for foreground subagents, so the record lands after the child has returned. Its
  note is written there too, after the append (`capture.py:521-523`), from the `plan_target` that
  `build_record` reads off the `Agent` payload alone (`capture.py:380`, `header_target`
  `:315-321`).
- **The host event that opens it.** The reference's *SubagentStart* section says its input adds
  `agent_id`, "the unique identifier for the subagent", and `agent_type`. It names no prompt
  field. The shipped build builds the payload in the agent runner's common path. Over the same
  `strings` output:
  - `grep -o 'hook_event_name:"SubagentStart",agent_id:n,agent_type:r}'` returns that text;
  - `grep -o 'GDo(a,fe,e.agentType'` returns the call that passes the runner's agent id;
  - `grep -o 'fe=L?.agentId?L.agentId:Fy()'` returns that id's assignment;
  - `grep -o 'session:un,agentId:fe'` returns the child context built with the same id.

  The first probe's (b) shows that id is the one the `Agent` result and the child's records carry.
- **Where the brief is at the start.** Not in the child's transcript (the first probe's (d)), and
  not in the parent's (the second probe). It is in the `PreToolUse` payload's `tool_input.prompt`,
  whose record the child's metadata file's `toolUseId` finds (the third probe). That file is
  `agent-<id>.meta.json` in the `subagents/` directory `capture.subagent_transcript`
  (`capture.py:154-156`) puts the child's transcript in, beside the session's transcript; the first
  probe's listing shows it there at `SubagentStart`. `header_target` (`capture.py:315-321`) reads
  only `tool_name` and `tool_input.prompt`, both in the `PreToolUse` payload, so it reads that
  payload unchanged.
- **The page's own close rule.** `pages.py:195-218` `with_stop` marks a claude launch `running`
  where it carries `background` and has no stop: `:209` reads
  `return {**call, "running": True} if call.get("harness") == "claude" and call.get("background") else call`.
  A launch with a stop is never marked (`:211` onward), and an opencode dispatch never is
  (`:208`'s comment). `unique_calls` skips every record without a `tool` (`:236`), so an event
  record is never a call row. `pages.py` already imports from `read` (`:24`). Reference search
  `git grep -n 'with_stop\|unique_calls' -- devpro tests` (ran) returns `devpro/profiler/pages.py`
  `:195,221,243,332,416,624,688` and the docstrings at `devpro/profiler/read.py:93` and
  `tests/profiler/test_tree.py:102`.
- **Where the page's mark can come from.** Every page path passes its session through
  `read.joined_session(session, sessions)`, which already takes every store's sessions:
  `git grep -n 'joined_session(' -- devpro tests` (ran) returns `devpro/dashboard/server.py:186`,
  `devpro/profiler/pages.py:856,867,870`, the definition at `devpro/profiler/read.py:90`, and
  `tests/profiler/test_stores.py:260`, `tests/profiler/test_tree.py:212,240`. Records carrying
  `child_agent_id` are read at `git grep -n 'child_agent_id' -- devpro/profiler devpro/kanban
  devpro/dashboard` (ran): `capture.py:377,523`; `pages.py:242,336,396,419,479,586,603,605,625,626,725,729,730`;
  `read.py:100,255,282,315,522,572` and docstrings. A `SubagentStart` record carrying
  `child_agent_id` reaches each of these; each that iterates records rather than `unique_calls`'
  rows is checked to read it as the dispatch it opens and never as a second call.
- **The page tests pinning the mark:**
  - `test_tree.py:101`: a claude launch with no stop renders `running` — holds, not edited;
  - `test_tree.py:136`: a stopped claude launch is not `running` — holds, not edited;
  - `test_tree.py:78` `test_a_dispatch_whose_child_never_ended_is_not_running`: an opencode
    dispatch whose child store holds no idle renders not `running`, its tree duration `500 ms`. No
    close reaches it, so the running set holds it: its expectation moves to `running` true and the
    tree's duration column `running`, and its name and docstring with it;
  - `test_tree.py:175` `test_an_opencode_dispatch_is_never_running`: an unjoined opencode dispatch
    renders no running mark. It moves the same way: no close reaches it, so it renders `running`,
    and its name and docstring state the rule it now pins.
- **Reference search for the header match.** `git grep -n 'header_target\|DISPATCH_HEADER' -- devpro
  tests` (ran) returns:
  - `devpro/profiler/capture.py:312,315,320,380`;
  - the two TypeScript literals, `devpro/harnesses/resources/opencode/index.ts:129,138` and
    `devpro/harnesses/resources/opencode/profiler.ts:686,695`;
  - `tests/profiler/test_claude_dispatch_note.py:124-127` and `tests/profiler/test_dispatch_note.py:45-51`.
    Both read the `DISPATCH_HEADER = re.compile(r"…")` literal, which stays as it is.

  `header_target` and `DISPATCH_HEADER` are not changed: the `PreToolUse` record calls
  `header_target` on its payload as `build_record` (`:380`) does on the `Agent` one.
- No time measure closes anything. SPEC's agents-column leaf says whether a dispatch runs is "never a
  measurement of time", and the `Stop` list makes one unnecessary.

The edits, held to the entries:

- `values.py`: `"Stop"` and `"SubagentStart"` join `SESSION_EVENTS`. A constant of its own names
  `"PreToolUse"`, the synchronous capture's event, and joins `CAPTURED_EVENTS`; it is not in
  `TOOL_EVENTS`, so `capture()` never builds a tool record from it.
- `claude.py`: `"Stop"` and `"SubagentStart"` join `_PROFILER_EVENTS`. `_registration_hooks`
  appends to `hooks["PreToolUse"]`, after the guardrail's entry where it stands, one group:
  `"matcher": _AGENT_MATCHER` and one command hook running `_PROFILER_COMMAND` with
  `"timeout": _PROFILER_TIMEOUT` and no `async` key. Both registrations, the guardrail's and the
  reminder's, carry it. Three comments and docstrings go false with it and are rewritten to the
  new registration:
  - the `_AGENT_MATCHER` comment (`:99-101`), "Its call's return is the one parent-side moment":
    the call's start is now a second, where the capture's synchronous entry reads the brief;
  - the `_PROFILER_COMMAND` comment (`:82-83`), "The capture runs out of band and short": its
    `PreToolUse` entry runs in band, and the `Agent` call waits on it up to its timeout;
  - the `_registration_hooks` docstring (`:119-128`), which names the guardrail's entry, the
    reminder's at "the `Agent` call's return" and "the profiler's entry on each event it captures":
    it also names the profiler's synchronous `PreToolUse` entry on `Agent`, run at the call's start.
- `hooks.py`: `merge_hooks` writes, for the `PreToolUse` member of `CAPTURED_EVENTS`, an entry
  `"matcher": "Agent"` with no `async` key; every other member keeps `hook_entry`'s shape. `hooks.py:140`'s
  "the six entries" becomes "the nine entries".
- `capture.py`:
  - `capture()` takes a `PreToolUse` payload only where its `tool_name` is `Agent`, and appends a
    record of its own shape: the event record's `v`, `harness`, `at`, `session` and `event`, plus
    the payload's `tool_use_id` and `plan_target`, `header_target(payload)` where it names one. It
    carries no `tool`, no `agent_id` and no `child_agent_id`. Nothing else runs on that path, so its
    cost is the wrapper's start, `session_stamp`'s reads and manifest write, and one append.
  - `build_record` writes `resumes` on a `SendMessage` record at `PostToolUse` whose
    `tool_input["to"]` is a non-empty string.
  - `build_event_record` writes `background_agents` on a `Stop` record. It holds the `id` of each
    `background_tasks` entry whose `type` is `subagent`, `[]` where the array is empty, and no field
    where the payload carries no `background_tasks` list. No other event gets the field: a
    `SubagentStop` copy of the list is never read.
  - `build_event_record` writes, on a `SubagentStart` record:
    - `agent_type`;
    - `child_agent_id`, the payload's `agent_id`;
    - `plan_target`, copied from the `PreToolUse` record the lookup finds, where it carries one.

    The lookup: read `toolUseId` from the child's metadata file,
    `agent-<agent_id>.meta.json` in the directory `subagent_transcript(transcript_path, agent_id)`
    names, through a sibling helper beside it; then read the session's store, the file the record
    is appended to, for a record whose `event` is `PreToolUse` and whose `tool_use_id` is that id.
    Where the metadata file is missing or unreadable, carries no string `toolUseId`, or no such
    record stands, the `SubagentStart` record is written with no `plan_target`, and the capture
    writes one line to stderr naming the child's id and which of the three it met. The record still
    stands. The child's transcript is not read.
  - `capture()`'s note write follows a record carrying both a package target and a
    `child_agent_id`: the condition at `:522` gains the `child_agent_id` test. A `SubagentStart`
    record thus writes the note as the child starts, and a `PreToolUse` record writes none.
- `read.py`:
  - A `SubagentStart` record opens a claude dispatch as an `Agent` record does, and its `agent_type`
    names the dispatch. The collapse keeps the earliest opening, so the rank is the first start's.
  - A claude dispatch is reopened by a `SubagentStart` record for its child later than a close, and
    by a `resumes` record naming it, as a `resume` event reopens an opencode one; neither re-ranks
    it.
  - Every claude close is tested against those reopenings, as opencode's closes are: a
    `SubagentStop`, and a `Stop` record of the dispatching session that is later than the
    dispatch's opening record and carries a `background_agents` that omits the dispatch.
  - The running set's derivation is one function, which `running_dispatches` and `joined_session`
    both call. `joined_session` sets `running: True` on each record of the session carrying a
    `child_agent_id` whose dispatch that derivation, over the `sessions` it already takes, holds,
    under either harness.
  - `_plan_targets` passes over a `SubagentStart` record that carries no `plan_target`, so a start
    whose lookup missed — a resume's included — leaves the target the dispatch's other records name.
    Every other record is read as today; BD5's first-non-null rule later subsumes this one.
  - The docstrings of `running_dispatches`, `_ended`, `_reopened`, `_plan_targets` and
    `joined_session` state the claude half and the mark.
- `pages.py`:
  - `with_stop` sets no `running` mark and clears none: the mark is the one `joined_session` put on
    the record. The stop merge of `at`, duration and result is unchanged where a stop exists. A run
    closed with no stop keeps the launch record as the capture wrote it.
  - `unique_calls` takes a `SubagentStart` record whose `child_agent_id` no tool record of the
    records names as that dispatch's call row: tool `Agent`, its `agent_type` as the child's type,
    its `child_agent_id` as the child, and the mark `joined_session` put on it. Once the `Agent`
    record stands, the `SubagentStart` record is no row.
  - The docstrings of `with_stop` and `unique_calls` state this.

Tests:

- `test_stores.py`, the resume defect. A claude store holds an `Agent` launch of `a1`, its
  `SubagentStop`, then a `SubagentStart` record with `child_agent_id` `a1` and a `SendMessage`
  record with `resumes: "a1"`. `running_dispatches` names `a1`. A later `SubagentStop` for `a1`
  ends it, and a `Stop` omitting it followed by a second resume reopens it. Two further cases reopen
  from each signal alone: the `SubagentStart` with no `SendMessage` record, and the `SendMessage`
  record with no `SubagentStart`. The reopened dispatch keeps the launch's rank. The test fails
  today on the unconditional stop (`read.py:350`).
- `test_stores.py`, the dead-run defect. A claude `Agent` launch of `a1` with no stop is followed by
  that session's `Stop` with `background_agents: []`, and `running_dispatches` is empty. The test
  fails today, since no close reaches `a1`. The same test holds three cases that close nothing,
  each written in the ARCHITECTURE entry:
  - a `Stop` naming `a1`;
  - a `Stop` with no `background_agents`;
  - a `Stop` before the launch.
- `test_stores.py`, the foreground defect. A claude store holds a `SubagentStart` record with
  `child_agent_id` `a1`, `agent_type` and `plan_target: "plan"`, then a child tool record with
  `agent_id` `a1`, and no `Agent` record. `running_dispatches` names `a1` with that target and type.
  When a foreground `Agent` record for `a1` (no `background`) and its `SubagentStop` follow, `a1`
  is ended. Before that stop, it is one dispatch whose `at` is the `SubagentStart` record's. The
  test fails today on `read.py:287`, which opens a claude dispatch only on an `Agent` record.
- `test_capture.py`, the `Stop` payload. Its `background_tasks` holds a `subagent` entry `a1` and a
  `shell` entry `b1`, and it writes a `Stop` record with `background_agents == ["a1"]`. A `Stop`
  payload without `background_tasks` writes a record with no such field. The test fails today: no
  record is written (`capture.py:507`).
- `test_capture.py`, the `SendMessage` payload. Its `tool_input` is `{"to": "a1", …}`, and at
  `PostToolUse` it writes `resumes == "a1"`, while at `PostToolUseFailure` it writes no `resumes`.
  The test fails today on the missing field.
- `test_capture.py`, the `PreToolUse` payload, in the third probe's recorded shape: `cwd`,
  `effort`, `hook_event_name`, `permission_mode`, `prompt_id`, `session_id`, `tool_input` (its
  `prompt` opening `devpro-dispatch: plan`, `subagent_type`, `description`), `tool_name: "Agent"`,
  `tool_use_id: "toolu_1"`, `transcript_path`. It writes a record with `event == "PreToolUse"`,
  `tool_use_id == "toolu_1"` and `plan_target == "plan"`, and no `tool`, `agent_id` or
  `child_agent_id`. The same payload with `tool_name: "Bash"` writes no record. The test fails
  today: no record is written (`capture.py:507`).
- `test_capture.py`, the `SubagentStart` payload, in the first probe's recorded shape: `agent_id:
  "a1"`, `agent_type`, `cwd`, `hook_event_name`, `prompt_id`, `session_id`, `transcript_path`.
  In the directory `subagent_transcript(transcript_path, "a1")` names, `agent-a1.meta.json` holds
  the fields the first probe's report names,
  `agentType`, `description`, `toolUseId: "toolu_1"` and `requestShape: "foreground"`, and the
  session's store already holds the `PreToolUse` record above. It writes a record with
  `child_agent_id == "a1"`, its `agent_type` and `plan_target == "plan"`. Three cases write the
  record with no `plan_target` and one stderr line naming `a1` and the cause: no metadata file, a
  metadata file with no `toolUseId`, and a `toolUseId` no `PreToolUse` record carries. The test
  fails today: no record is written (`capture.py:507`).
- `test_capture.py`, the note guard. With `CLAUDE_PROJECT_DIR` unset (`monkeypatch.delenv`) and the
  payload's `cwd` a `git init`ed directory under `tmp_path`, `capture("claude", …)`, imported from
  `devpro.profiler.capture` and called directly, on a `PreToolUse` payload whose brief opens
  `devpro-dispatch: BD3` returns the store file, which holds the record with `plan_target == "BD3"`;
  nothing raises. The defect: without the `child_agent_id` test at `:522`, the call raises
  `KeyError: 'child_agent_id'`, which the wrapper's `cli.py:77-78` hides from any case run through
  it.
- `test_claude_dispatch_note.py`, the note at the start. A `PreToolUse` payload whose brief names a
  package of the test project's status table, then a `SubagentStart` payload for `a1` whose
  metadata file's `toolUseId` is that call's, leaves that row's Dispatch cell carrying `a1`, with no
  `Agent` payload captured. The test fails today: nothing is captured.
- `test_stores.py`, the target a missed lookup leaves. A claude store holds an `Agent` launch of
  `a1` carrying `plan_target: "BD3"`, its `SubagentStop`, then a `SubagentStart` record for `a1`
  with no `plan_target`. `running_dispatches` names `a1` with target `BD3`. The test fails today on
  last-record-wins (`read.py:318`).
- `test_init.py`, the synchronous entry `init` writes. After `profiler init claude` (the setup of
  `test_init_renames_the_repositorys_old_pattern_stores`, `:100`), `.claude/settings.json`'s
  `hooks["PreToolUse"]` holds one entry, `matcher "Agent"`, whose command hook has no `async` key,
  and each other event's entry is `matcher "*"` with `async` true. The test fails today: no
  `PreToolUse` entry is written (`hooks.py:119` loops over today's six events).
- `test_tree.py`, the page reads the running set. Each case renders the dispatching session's page:
  - a claude background launch of `a1` followed by that session's `Stop` with
    `background_agents: []` renders a call row whose `running` is not set — failing today on
    `pages.py:209`, which marks every unstopped background launch;
  - a launch, its `SubagentStop`, then a `SendMessage` with `resumes: "a1"` renders `running`
    true — failing today on `:211` onward, which never marks a stopped launch;
  - a `SubagentStart` record for `a1` and no `Agent` record renders one call row for `a1`, marked
    `running` — failing today on `:236`, which makes no row of an event record.
- `test_tree.py:78` and `:175`, the opencode mark, updated in scope as the page-test fact above
  states. Each fails today on `with_stop`'s claude-only mark (`:208-209`).
- Pinning tests, updated in scope. `tests/install/conftest.py:181` `_PROFILER_EVENTS` gains
  `"Stop"` and `"SubagentStart"`. The registration test (`test_staging.py:95`) then fails until
  `claude.py` registers both. Its docstring's "six events" (`:97`) becomes "nine", and it gains the
  `PreToolUse` capture entry: one group `matcher "Agent"` whose hook is
  `{"type": "command", "command": _PROFILER_COMMAND, "timeout": 5}`, no `async` key — failing
  today, since no such group stands. The `PreToolUse` pins the reference search above names move
  with it:
  - `test_staging.py:77,107` and `test_dry_run.py:463` expect `[_GUARDRAIL_MATCHER, "Agent"]`;
  - `test_dry_run.py:443`, the failed-probe registration, expects `["Agent"]`: the guardrail's
    entry absent, the capture's standing;
  - `test_guardrail.py:225` unpacks the one entry whose matcher is not `"Agent"`, and its docstring (`:222-223`) states that the registration's
    `PreToolUse` list holds the guardrail's entry and the profiler's `Agent` one.

Done-line:

- `just test devpro` passes (exit 0), and `just lint` exits 0.
- `just test docs` reports `broken: 0` and no orphan.
- `just dev-check-design-deltas-applied` reports `pairs: 50, landed: 25, pending: 25, drifted: 0,
  conflicting: 0, problems: 0`.

Reinstall and live check, the session's after acceptance, before the commit. The store file read below is
`.devpro-temp/.profiler-claude/<session id>.jsonl`, the post-reinstall session's own; the board
payload is read with `curl -s "http://127.0.0.1:<port>/board/api/board"` against a dashboard the
session serves with `just dev-dashboard`, run in the background, `<port>` the one its printed URL
names. A dispatch is on the board where the payload's `agents` holds an entry whose `id` is the
dispatch's.

1. Run `just agents`. The owner then starts the post-reinstall session, by restarting the claude
   session or running `/reload-plugins` in it; the steps below run in that session.
2. Launch one background dispatch, then end the turn while it runs. The store file's last line
   holding `"event":"Stop"` carries `"background_agents"`, naming each background dispatch then
   running, that dispatch's id among them, and no other id. After the dispatch's `SubagentStop`,
   the next turn end's `Stop` line omits it.
3. Continue a finished background dispatch with `SendMessage`. While it runs, the payload's
   `agents` holds its id; after its next `SubagentStop`, it does not.
4. Dispatch one foreground agent whose brief opens `devpro-dispatch: BD10`, so its note lands on
   BD10's own row, and which runs the `curl` above and replies with the payload's `agents` entries
   and BD10's card's `dispatch_colors` (`board.packages`, the entry whose `id` is `BD10`). Its reply
   shows its own id among `agents` and a non-empty `dispatch_colors`, read while it ran; BD10's
   row's Dispatch cell in `ACTIVE_PLAN_STATUS.md` carries that id. The store file holds a line
   with `"event":"PreToolUse"` and `"plan_target":"BD10"`, then a line with
   `"event":"SubagentStart"`, that id as `child_agent_id` and `"plan_target":"BD10"`.

The commit body names both observed records, the three probes' reports, and the interval between
the step 4 `PreToolUse` and `SubagentStart` lines' `at` values, named as the interval between the
two records and not as the `Agent` call's wait: each record's `at` is stamped in `build_record` or
`build_event_record` (`capture.py:368,414`), which runs after `session_stamp` (`capture.py:515-516`),
so the interval leaves out the `PreToolUse` capture's wrapper start and stamp work and takes in
the host's own time to the child's start. `.claude/` is untracked, so the reinstall changes no committed file.

The residue this item leaves:

- A claude dispatch writes no `Stop` naming its absence when its dispatching session ends, or is
  killed, with the run in flight. It stays running.
- The host's list names backgrounded tasks alone. So a dispatch that a subagent makes in the
  foreground, if it is still at work at the parent's `Stop`, is closed there early.
- A subagent the host starts for something other than an `Agent` call opens a dispatch the same way
  wherever the host fires `SubagentStart` for it: a forked `Skill`, or an agent-team teammate.
  devpro ships no forked skill: `git grep -n 'context: fork' -- devpro` (ran) returns nothing,
  exit 1.
- Every `Agent` call waits on one capture run before it starts, up to the entry's `timeout: 5`.
- No probe ran a resume. Whether a resumed child's metadata file still names the launching `Agent`
  call's `toolUseId` is unobserved; where it does not, the resume's `SubagentStart` record carries
  no target, names the miss on stderr, and `_plan_targets` keeps the target the launch named.
- A `PreToolUse` record whose call the permission flow refuses stands with no `SubagentStart` to
  read it; no reader reads it.
