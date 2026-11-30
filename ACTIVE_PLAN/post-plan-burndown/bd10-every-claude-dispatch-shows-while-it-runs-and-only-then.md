# BD10 Every claude dispatch shows while it runs, and only then

Lifetime: shipped. Rating: expert — two read rules, three capture fields, one page mark and one
page row, each held to a host contract. Applies:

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
`devpro/profiler/read.py`, `devpro/profiler/pages.py`, `devpro/profiler/hooks.py` (`init`'s
docstring); `tests/profiler/test_stores.py`, `tests/profiler/test_capture.py`,
`tests/profiler/test_claude_dispatch_note.py`, `tests/profiler/test_tree.py`,
`tests/install/conftest.py`, `tests/install/test_staging.py`. Seven contract leaves:

- `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md`;
- `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`;
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/what-init-writes.md`.

Precondition, the foreground probe. The session runs this before dispatch. BD10 stays `drafted` until the probe's report is entered
under the facts below as an observation. The probe is needed because the hook reference does not
settle two things the foreground fix rests on:

- whether `SubagentStart`'s `agent_id` is the id the `Agent` result and the child's own records carry.
  The reference's `SubagentStart` example reads `"agent_id": "agent-abc123"`, while its
  `SubagentStop` example reads `"def456"`.
- whether the child's transcript holds the brief when the hook runs.

Everything the probe writes stays in scratch, and nothing in the repository changes.

1. Write `.devpro-temp/bd10-probe/hook.py`:

   ```python
   import json, os, sys
   from pathlib import Path

   payload = json.load(sys.stdin)
   out = Path(os.environ["CLAUDE_PROJECT_DIR"], ".devpro-temp", "bd10-probe")
   with (out / "payloads.jsonl").open("a") as handle:
       handle.write(json.dumps(payload) + "\n")
   if payload.get("hook_event_name") == "SubagentStart":
       folder = Path(payload["transcript_path"].removesuffix(".jsonl"), "subagents")
       child = folder / f"agent-{payload['agent_id']}.jsonl"
       lines = child.read_text(errors="replace").splitlines() if child.exists() else []
       user = next((json.loads(line) for line in lines if '"type":"user"' in line), None)
       listing = sorted(path.name for path in folder.iterdir()) if folder.is_dir() else None
       with (out / "transcripts.jsonl").open("a") as handle:
           handle.write(json.dumps({"session_id": payload["session_id"], "agent_id": payload["agent_id"],
                                    "exists": child.exists(), "listing": listing,
                                    "first_user": user}) + "\n")
   ```

2. Write `.devpro-temp/bd10-probe/settings.json`. It registers `hook.py` on `SubagentStart`,
   `SubagentStop` and `PostToolUse`. Each entry has `matcher "*"`, `async: true` and `timeout: 5`,
   the options the installed profiler hooks carry. Each runs
   `python3 -I "$CLAUDE_PROJECT_DIR/.devpro-temp/bd10-probe/hook.py"`.
3. Write `.devpro-temp/bd10-probe/prompt.txt` holding exactly this text:

   ```text
   Make exactly one Agent tool call, then reply with its result and nothing else. Call it with
   subagent_type "general-purpose", run_in_background false, description "bd10 probe", and a
   prompt of exactly these two lines and nothing more:
   devpro-dispatch: plan
   Read README.md and reply with its first line.
   ```

   The `plan` target is a whole document, so the installed capture writes nothing to the status
   table.
4. From the repository root, run
   `claude -p --settings .devpro-temp/bd10-probe/settings.json "$(command cat .devpro-temp/bd10-probe/prompt.txt)"`
   three times. Each run is its own session, so each line the files hold is told to its run by its
   `session_id`. If `claude -p` cannot run from the session's shell, the session gives the user that
   command line to run three times.
5. Read `payloads.jsonl` and `transcripts.jsonl`, and judge (a) to (d) for each run.

The foreground fix's premise holds where all four of these hold, in each of the three runs:

- (a) a `SubagentStart` payload whose `session_id` is the `session_id` of the `Agent` `PostToolUse`
  payload in `payloads.jsonl`;
- (b) its `agent_id` equals that `Agent` payload's `tool_response.agentId`, and equals the
  `agent_id` of the child's `Read` `PostToolUse`;
- (c) that `Agent` payload's `tool_response.status` is `completed`, so the call ran in the
  foreground;
- (d) the `transcripts.jsonl` line for that id has `exists` true, and its `first_user` entry's
  `message.content` opens with `devpro-dispatch: plan`.

The hooks run asynchronously and may race the child's first write, so a condition holds only where
its outcome is the same in all three runs; an outcome that differs between runs is a failure of
that condition.

Either way the observation goes, the report records the `SubagentStart` payload's field names, the
outcome of (a) to (d) in each run, and, for (d), the `listing`; the test fixtures below take that
payload's shape. The route, per condition:

- (a), (b) or (c) fails: BD10 stays `drafted`, and the report goes to the owner, naming each failed
  condition with the payload lines that show it. The owner's decision is entered in the design as
  an entry, then BD10, BD5 and BD2–BD9's applied-pair counts are revised to it. No part of BD10 is
  dropped, and nothing of it runs, short of that decision.
- (d) alone fails: no hold. It is the path the edits below already state, a `SubagentStart` record
  with no `plan_target`: the foreground dispatch shows running and unjoined from its start, and its
  note is written at the `Agent` call's `PostToolUse`, as today. The `listing` tells the two causes
  apart: a listing without the child's file means it was not yet written; a listing naming the
  child under another name means the path `capture.subagent_transcript` builds is wrong, and the
  session corrects the path the capture edit below names before dispatch.

Facts it acts on:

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

  The probe settles whether that id is the one the `Agent` result and the child's records carry.
- **Where the brief is at the start.** The child's transcript is the file
  `capture.subagent_transcript` (`capture.py:154-156`) names: `subagents/agent-<id>.jsonl` beside
  the session's transcript. Its first entry is the brief: observed 2026-11-30, the transcript of
  child `a08049d02d207388a` opens
  `{"parentUuid":null,"isSidechain":true,"promptId":"b91d1b02-4c6d-4315-94bd-5d10e8deaadb","agentId":"a08049d02d207388a","type":"user","message":{"role":"user","content":"devpro-dispatch: PB1\n\nSeat: Pl…`.
  Whether the entry is there when the hook runs is the probe's (d).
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
- No time measure closes anything. SPEC's agents-column leaf says whether a dispatch runs is "never a
  measurement of time", and the `Stop` list makes one unnecessary.

The edits, held to the entries:

- `values.py`: `"Stop"` and `"SubagentStart"` join `SESSION_EVENTS`. `claude.py`: both join
  `_PROFILER_EVENTS`. `hooks.py:140`'s "the six entries" becomes "the eight entries".
- `capture.py`:
  - `build_record` writes `resumes` on a `SendMessage` record at `PostToolUse` whose
    `tool_input["to"]` is a non-empty string.
  - `build_event_record` writes `background_agents` on a `Stop` record. It holds the `id` of each
    `background_tasks` entry whose `type` is `subagent`, `[]` where the array is empty, and no field
    where the payload carries no `background_tasks` list. No other event gets the field: a
    `SubagentStop` copy of the list is never read.
  - `build_event_record` writes, on a `SubagentStart` record:
    - `agent_type`;
    - `child_agent_id`, the payload's `agent_id`;
    - `plan_target`, read from the first `user` entry of the child's transcript at
      `subagent_transcript(transcript_path, agent_id)`.

    The header match `header_target` applies is split out, so that the `Agent` payload's prompt and
    the transcript's brief are read by one function. A transcript that is missing or unreadable
    writes no `plan_target`, and the record still stands.
  - `capture()`'s note write is unchanged. It follows any record carrying a package target and a
    `child_agent_id`, so a `SubagentStart` record writes the note as the child starts.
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
  - The docstrings of `running_dispatches`, `_ended`, `_reopened` and `joined_session` state the
    claude half and the mark.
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
- `test_capture.py`, the `SubagentStart` payload, in the probe's recorded shape. Its child
  transcript's first `user` entry opens `devpro-dispatch: plan`, and it writes a record with
  `child_agent_id == "a1"`, its `agent_type` and `plan_target == "plan"`. With no child transcript,
  the record has no `plan_target`. The test fails today: no record is written (`capture.py:507`).
- `test_claude_dispatch_note.py`, the note at the start. A `SubagentStart` payload whose child
  transcript names a package of the test project's status table leaves that row's Dispatch cell
  carrying `a1`, with no `Agent` payload captured. The test fails today: nothing is captured.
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
  `claude.py` registers both. Its docstring's "six events" (`:97`) becomes "eight".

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
   row's Dispatch cell in `ACTIVE_PLAN_STATUS.md` carries that id.

The commit body names both observed records and the probe's report. `.claude/` is untracked, so
the reinstall changes no committed file.

The residue this item leaves:

- A claude dispatch writes no `Stop` naming its absence when its dispatching session ends, or is
  killed, with the run in flight. It stays running.
- The host's list names backgrounded tasks alone. So a dispatch that a subagent makes in the
  foreground, if it is still at work at the parent's `Stop`, is closed there early.
- A subagent the host starts for something other than an `Agent` call opens a dispatch the same way
  wherever the host fires `SubagentStart` for it: a forked `Skill`, or an agent-team teammate.
  devpro ships no forked skill: `git grep -n 'context: fork' -- devpro` (ran) returns nothing,
  exit 1.
