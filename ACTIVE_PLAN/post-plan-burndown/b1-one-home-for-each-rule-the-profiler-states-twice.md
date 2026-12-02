# B1 One home for each rule the profiler states twice

Lifetime: shipped. Rating: expert. Seat: `devpro:python-coder`. Covers R8, R12, R13, R14, R16.

R10 is not in this item: the owner's R2 decision keeps mage's value as it stands, and B4 rewrites
opencode's, so the two texts stop being one text.

Scope:

- **R8, a pure parse.** `devpro/profiler/capture.py`'s `header_target` (:325-331) prints the "no
  header line, so no note" line. That print reaches the gate's refusal, because
  `devpro/profiler/gate.py` calls it (:16, :46).
  - A new `header_line_target(line: str) -> str | None` in `capture.py` holds the parse: the target
    `DISPATCH_HEADER` matches in the brief's first line, else `None`. It prints nothing.
  - `header_target` stays the capture's call. It reads the line, calls `header_line_target`, and
    keeps the stderr line, for its one caller (:541).
  - `gate.py` imports and calls `header_line_target`, and its module docstring (:6) names it.
- **R12, one bracket pattern.** `gate.py`'s `DESCRIPTION_BRACKET` (`\[([^\]]*)\] `, :21) and
  `devpro/profiler/report.py`'s `_TARGET` (`\[([^\]]+)\]`, :26) become one pattern in `capture.py`
  beside `DISPATCH_HEADER`: `DESCRIPTION_TARGET = re.compile(r"\[([^\]\s]+)\] ")`. Both modules
  import it.
  - The grammar is the design's form, `[<target>] `: a bracketed target followed by a space (the
    plan-status-form leaf: "its description opens with that target in brackets and a space").
  - The target is a non-empty token with no whitespace, as `DISPATCH_HEADER`'s `(\S+)` (:321)
    bounds a header line's target, since the bracket must equal that target.
  - Neither old pattern was a subset of the other: the gate's took an empty bracket, the bridge's
    took no trailing space.
  - The bridge still passes the matched text through unjudged. A description the pattern does not
    match reports no target; the gate refuses such a description anyway.
- **R13, one home for the routes.** `devpro/profiler/address.py` holds
  `SNAPSHOT_PATH = "/api/snapshot"` and `STOP_PATH = "/api/stop"`, each with its leading slash, as
  the board panel matches `url.path` against them (`devpro/kanban/server.py:438, 455`).
  - `report.py`'s `SNAPSHOT_PATH` (:23, no slash) goes.
  - `devpro/kanban/server.py`'s `STOP_PATH` (:66) goes.
  - The board panel's `_ACTIONS` (:424-428) and `_STOP` (:429) import both names.
  - Each poster builds its URL as `urllib.parse.urljoin(url, SNAPSHOT_PATH)` or
    `urljoin(url, STOP_PATH)`: `report.py` (:23's use), and `devpro/dashboard/server.py:119`, which
    slices `STOP_PATH[1:]` today.
- **R14, one builder per hook command.** `devpro/profiler/hooks.py`'s `_hook_command`,
  `_report_command` and `_gate_command` (:63-76) become public, as `capture_command`,
  `report_command` and `gate_command`.
  - `devpro/harnesses/claude.py`'s `_PROFILER_COMMAND`, `_GATE_COMMAND` and `_REPORT_COMMAND`
    (:92-99) call them with the argument `f'"${{CLAUDE_PLUGIN_ROOT}}/{WRAPPER}"'`, the quoted string
    those constants spell today.
  - `hooks.py`'s own callers rename with them.
  - `tests/install/conftest.py:225-227` keeps its literal strings, since those pin the output.
- **R16, `WHOLE_DOCUMENTS` moves to `values.py`.** It moves from `devpro/profiler/read.py:123`,
  which no longer reads it, to `devpro/profiler/values.py`.
  - Its importers change with it: `capture.py:20`, `gate.py:17` and
    `tests/profiler/test_dispatch_note.py:9`.
  - The test is renamed
    `test_the_whole_document_targets_are_one_text_profiler_ts_and_values_carry`, and its docstring
    (:17) names `values.py`.
  - `profiler.ts:691`'s comment names `values.py`.
  - `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`
    names `devpro/profiler/values.py` (:23-24) and the renamed test (:27).

Facts (reference searches at `5370a9c0`):

- `git grep -n 'header_target'`: `capture.py:325, 541` and `gate.py:6, 16, 46`.
- `git grep -n 'DESCRIPTION_BRACKET\|_TARGET\b'`: `gate.py:21, 62` and `report.py:26, 95`.
- `git grep -n 'api/snapshot\|STOP_PATH\|SNAPSHOT_PATH'`, code only: `kanban/server.py:66, 427,
  429`, `dashboard/server.py:65, 119` and `report.py:23`. The tests post the literal path, which they
  keep as a pin.
- `git grep -n '_hook_command\|_report_command\|_gate_command' -- devpro` answers `hooks.py`.
  `git grep -n '_PROFILER_COMMAND\|_GATE_COMMAND\|_REPORT_COMMAND' -- tests` answers
  `tests/install/conftest.py:225-227` and `tests/install/test_staging.py:29, 38, 42, 114-125`, which
  imports them from the conftest and keeps them as literals.
- `git grep -n 'WHOLE_DOCUMENTS'`: `read.py:123`, `capture.py:20, 542`, `gate.py:17, 55, 69`,
  `profiler.ts:691-692, 751, 759, 783`, `tests/profiler/test_dispatch_note.py:9, 17, 22, 25-28`,
  and the CONVENTIONS leaf above.

Tests pinning changed behavior:

- `tests/profiler/test_gate.py`, whose refusals must carry no capture line;
- `tests/profiler/test_report.py`;
- `tests/dashboard/test_board_snapshot.py`;
- `tests/install/test_staging.py`;
- `tests/profiler/test_dispatch_note.py`.

Test added: in `test_gate.py`, a refused brief whose first line opens with `devpro-dispatch` and does
not parse leaves stderr holding the refusal alone. Defect: the capture's "no note" line reaches the
dispatching agent beside the refusal (R8).

Done-line:

- `just test profiler` (about 9s) and `just test kanban` (about 8s);
- `just test devpro` (unmeasured);
- `just lint` (unmeasured);
- `just check-links` (under 1s).
