# ACTIVE_PLAN_REVIEW — the a0lite dispatch tool

The post-plan review of `git log e8640849..e59fe65b` (P1 bdad3dd1, P2 bdf699e2, L1 67b19f71,
P3 46760cd1, P4 aed3dc6a, P5 a491218e, D1 437494a5, C1 e59fe65b). Reviewers: `devpro:python-coder`,
`devpro:architect`, `devpro:prompt-engineer`, `devpro:shell-dsl-coder`, each given the project
documents and the design, not the plan. Findings are de-duplicated and grouped by root cause; each
names the seats that raised it. a0lite line numbers are the pinned 0.19.0 package's.

Counts after de-duplication: Critical 2, Warning 13, Note 9.

## 1. The dispatch tool's session and end handling

### 1.1 Critical — two dispatches in one turn take one terminal session (python-coder, architect)

`devpro/harnesses/resources/a0lite/extensions/devpro.py` computes
`number = max((0, *terminal.shells)) + 1` before `await _capture("start", ...)`, and
`terminal.terminal(..., session=number)` creates the shell only after that await. a0lite runs every
tool call of one model reply at once (`extensions/agent.py:225`, "all at the same time"), so a
second `dispatch` in the same reply computes the same number. Its command is refused while the
first child runs (`extensions/terminal.py:266-267`), or runs after it; either way its launch record,
its card and, for a background call, its package's note are already written, and its end is
recorded when the first child ends.

Breaks SPEC Shipped files ("a terminal session of its own"), SPEC the agents column (a card shows
from launch to its child's end) and ARCHITECTURE `install/a0lite-entry.md` (a fresh bash of its own).
No test sends two calls in one reply.

Fix: compute the number immediately before `await terminal.terminal(...)` with no await between;
add a test whose one assistant message carries two background `dispatch` calls, each result naming
its own session and both children asked.

### 1.2 Critical — exit or `/reload` loses every pending dispatch's end (architect; python-coder W-2)

The end of a background dispatch, or of one that outlasts its call, is recorded only by the `_end`
task started through `chat.start`. `chat.end()` cancels every such task (`extensions/chat.py:126-131`,
`:428-434`) on exit and before `/reload`; `/reload` is `os.execve` and keeps the pid
(`extensions/commands.py:84-87`). The store keeps a launch with no end, and after `/reload` the
dashboard keeps the dead child's card, since it drops a session's state only on a later `taken_at`
or a dead pid (`devpro/kanban/server.py:305`, `:351`). A cancellation during the launch capture
lands before the `try`, so no end task starts at all (python-coder N-2).

Breaks SPEC Shipped files ("its launch and its end, one line each"), SPEC the agents column ("leaves
when its child ends, however it ended") and ARCHITECTURE `install/a0lite-entry.md` ("recorded and
reported once").

Fix: an `@after("extensions.chat.end")` hook, the place a0lite's `extensions/AGENTS.md:127` names
for releasing what outlives a turn, that records each pending end synchronously with a bounded
wrapper run and posts an empty running set once; the `try` moved up to cover the launch capture;
`install/a0lite-entry.md`'s *The end of a dispatch* names the hook.

### 1.3 Warning — a shell killed during a foreground dispatch raises `KeyError` (python-coder W-1, architect N-2)

`_ended(terminal.shells[number])` after the terminal call raises where `/terminals kill <n>` popped
the shell (`extensions/terminal.py:333`): no end is recorded and the card is reported again for the
rest of the process. Fix: `terminal.shells.get(number)`, `None` taken as ended, as `_end` does.

### 1.4 Warning — the capture subprocess has no time bound (python-coder W-3)

`_capture` awaits `process.communicate()` with no bound, and a background launch's note write waits
on `fcntl.flock(..., LOCK_EX)` with none (`devpro/doccheck/ticketedit.py:250`), so a held lock hangs
the dispatch call before its child starts. Breaks the never-block contract the capture verb keeps.
Fix: bound the run, killing the process and naming the timeout through `ui.write`.

## 2. The dispatch tool's description

### 2.1 Warning — `model` gives a form but no source (prompt-engineer F2)

The description gives `<provider>/<model id>` but not where a valid value comes from, and nothing an
a0lite session loads supplies one: SPEC `rendering.md` gives a0lite no category map, while the
development skill says to state the dispatch's model. A model invents an id that passes the form
check and fails in the child. Fix: the description says a model is passed only where the user named
one, and otherwise left out, so the child runs on a0lite's saved settings.

### 2.2 Note — `background` is not marked optional, though `model` is (prompt-engineer F7)

## 3. The guide and profiler skill text

### 3.1 Warning — the profiler skill's no-trace branch has no a0lite case (prompt-engineer F5)

`devpro/definitions/skills/profiler.py`'s `No traces in …` paragraph branches for claude and
opencode; its only action is `bash PROFILER init claude`, which refuses under a0lite. An a0lite
session that has dispatched nothing lands there. Fix: an a0lite branch — no trace until the
session's first dispatch.

### 3.2 Note — the guide's requirements bullet states no a0lite requirement (prompt-engineer F11)

`devpro/definitions/skills/guide.py`'s bullet is about what recording needs; its a0lite sentence says
what is recorded. Fix: state the requirement (a project a0lite install; nothing to initialize).

## 4. Project documents left stale or malformed

### 4.1 Warning — ARCHITECTURE contents entry nested a level too deep (prompt-engineer F1)

`PROJECT_DOCS/ARCHITECTURE/entry-point.md`: *The opencode capture* is indented under *What does not
exist*. Every session loads this file. Fix: reindent.

### 4.2 Warning — SPEC Shipped files: operational context and harness marks (architect W-3)

`PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` says every session's store carries its
operational context, which an a0lite store, recording dispatches alone, does not; and it names the
claude and opencode marks but not a0lite's `#b4befe`. Fix: scope the first to claude and opencode
with a0lite carrying none; add a0lite's lavender, its highlight color.

### 4.3 Warning — Repo Layout omits `dispatch`, the entry's two imports and `test-slow` (architect W-2, prompt-engineer F4, shell-dsl-coder W-4)

`PROJECT_DOCS/ARCHITECTURE/repo-layout.md` lists the profiler verbs without `dispatch`, says nothing
of the a0lite entry importing `profiler/address.py` and `profiler/values.py` (so those, and the
package's and `profiler`'s `__init__.py`, import nothing of the package), and calls `just test` one
full run with no word of the `slow` deselection or `just test-slow`.

### 4.4 Warning — Subsystem Map says `tree` walks two stores (prompt-engineer F3)

`PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`. Fix: every store.

### 4.5 Note — the dispatch-color rule defines a launch record for claude and opencode only (prompt-engineer F8)

`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md`.
`read.dispatch_hues` takes a0lite launch records (P2's `test_an_a0lite_launch_record_is_a_dispatch`),
so the leaf is stale, not the code.

### 4.6 Note — stray indentation in D1's SPEC edits (prompt-engineer F9, architect N-3)

`SPEC/plan-status-form.md` two lines, `SPEC/rendering.md` one, `SPEC/guide-and-readme.md` one: list
continuation lines indented deeper than their neighbors.

### 4.7 Note — the slow-tests rule names the wrong harness (prompt-engineer F10)

`PROJECT_DOCS/CONVENTIONS/planning-and-execution/slow-tests-run-on-request.md`: "the host harness it
runs under" — the test runs under pytest; the harness is what it drives.

### 4.8 Note — code text left stale (architect N-1, N-4; session acceptance)

- `devpro/profiler/values.py` and `address.py`: their docstrings do not say the a0lite entry imports
  them by relative path, so they import only the standard library. An absolute `devpro.*` import in
  either makes a0lite drop every hook the entry registers, and the lint pass would not catch it.
- `devpro/profiler/__init__.py`'s docstring omits the dispatch records `capture` builds and the
  subcommand `cli` parses.
- `devpro/profiler/read.py`: the comment on `Dispatch.id` names the opencode and claude ids only.

## 5. The recipes

### 5.1 Warning — `test-slow` collects `tests/` alone (shell-dsl-coder W-1)

`addopts` deselects `slow` from every run, `devtools/tests/` included, so a slow test there would
never run. Fix: both roots, as `test.sh` gives pytest.

### 5.2 Warning — the test environment is spelled twice (shell-dsl-coder W-2)

`justfile`'s `test-slow` and `devtools/scripts/test.sh` each write the scratch `TMPDIR` and the
`PYTHONPATH`. Fix: one justfile variable both receive.

### 5.3 Warning — the lint pass's reasons stayed in the recipe comment (shell-dsl-coder W-3)

The reasons for the mypy flags remained in `lint`'s comment while the flags moved into
`devtools/scripts/_lint-a0lite-entry.sh`, and the layout explanation is in both. Breaks CONVENTIONS
*Long recipe bodies are scripts*. Fix: the reasons live in the script header alone.

### 5.4 Note — a caller's `-m` replaces `not slow` (shell-dsl-coder N-1)

`just test -m <expr>` brings slow tests back. Fix: one sentence in `test`'s comment.

## 6. The capture verb and the tests

### 6.1 Warning — the never-block wrapper is copied three times (architect W-1)

`devpro/profiler/cli.py`'s `run`: `capture`, `report` and `dispatch` each redirect, catch, log and
return 0 by hand, and a comment claims the one contract. Fix: one helper each branch calls.

### 6.2 Warning — the refusal test depends on test order (python-coder W-4)

`tests/install/test_a0lite_entry.py`'s `test_a_dispatch_out_of_form_is_refused_naming_why` does not
take `status_plan`, so its "P9 is not named" oracle holds only where an earlier test left
`ACTIVE_PLAN.md`. Fix: take the fixture.

### 6.3 Warning — a unit test pins argparse's wording (python-coder W-5)

`tests/profiler/test_profiler.py`'s required-options case matches argparse's exact message twice. Fix:
match by substring, as `expect_one` does.

### 6.4 Note — an unchecked harness name builds a store path (python-coder N-1)

`capture.session_file` builds `.profiler-<harness>` from argv unchecked. Fix: refuse a harness not in
`values.TRACE_HARNESSES`.

### 6.5 Note — small code tidiness (python-coder N-3, N-4)

`target is None or failures` in the tool's refusal is redundant beyond narrowing the type; a test
hard-codes `"v": 6` instead of `SCHEMA_VERSION`.

## Not carried to the burndown

- python-coder N-5, one parent shared by tests 1 and 2: the separate parents over one shared
  dashboard are the shape the owner set for these tests.
- prompt-engineer F6, every harness rendering the other harnesses' profiler sentences: the pattern
  predates this change.
- prompt-engineer's tool gaps — no check compares an entry point's contents depth with the tree, and
  the delta check ignores leading whitespace — are proposals for the roadmap, not defects of this
  change.
- prompt-engineer's behavioral probe of the description on a local mid-size model: unverified, and the
  owner's to call for.
