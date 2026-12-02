# B1 One home for each rule the profiler states twice

Lifetime: shipped. Rating: expert. Seat: `devpro:python-coder`. Covers R8, R10, R12, R13, R14, R16.

Scope:

- **R8, a pure parse.** `devpro/profiler/capture.py`'s `header_target` (:325-331) prints the "no
  header line, so no note" line. That print reaches the gate's refusal, because
  `devpro/profiler/gate.py` calls it (:16, :46).
  - The parse becomes a pure function of the brief's first line, returning the target or none, and
    the gate calls it.
  - The capture's own caller (:541) keeps the stderr line.
- **R10, one shared constant.** opencode's and mage's `_DISPATCH_FORM_RULE`
  (`devpro/harnesses/opencode.py:27`, `devpro/harnesses/mage.py:21`) become one constant in
  `devpro/harness.py`, beside `READ_BEFORE_EDIT_PARAGRAPH` (:128), which both modules import. The
  text moves byte for byte; B4 rewrites it.
  - `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`'s `dispatch_form_rule` clause
    says opencode and mage share it, as the leaf says of `READ_BEFORE_EDIT_PARAGRAPH`.
- **R12, one bracket pattern.** `gate.py`'s `DESCRIPTION_BRACKET` (`\[([^\]]*)\] `, :21) and
  `devpro/profiler/report.py`'s `_TARGET` (`\[([^\]]+)\]`, :26) become one pattern, defined in
  `capture.py` beside `DISPATCH_HEADER`, which both read.
  - Its grammar is the gate's, the stricter of the two: a bracket followed by a space.
  - The bridge passes the bracket's text through unjudged, as the agents-column leaf states.
- **R13, one home for the routes.** `/api/snapshot` (`devpro/kanban/server.py:427`, and
  `report.py`'s `SNAPSHOT_PATH`, :23) and `STOP_PATH` (`devpro/kanban/server.py:66`, sliced at
  `devpro/dashboard/server.py:119`) both live in `devpro/profiler/address.py`.
  - Each poster joins its path to the address with `urllib.parse.urljoin`.
  - The board panel's `_ACTIONS` and `_STOP` (:427-429) read the same names.
- **R14, one builder per hook command.** `devpro/harnesses/claude.py`'s `_PROFILER_COMMAND`,
  `_GATE_COMMAND` and `_REPORT_COMMAND` (:92-99) are built by `devpro/profiler/hooks.py`'s builders
  (:63-76), called with the plugin wrapper.
  - `tests/install/conftest.py:225-227` keeps its literal strings, since those pin the output.
- **R16, `WHOLE_DOCUMENTS` moves to `values.py`.** It moves from `devpro/profiler/read.py:123`,
  which no longer reads it, to `devpro/profiler/values.py`.
  - Its importers change with it: `capture.py:20`, `gate.py:17`, and
    `tests/profiler/test_dispatch_note.py:9`, whose docstring names the home.
  - `profiler.ts:691`'s comment names the new home.
  - `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md:24-25`
    names the new home.

Facts (reference searches at `5370a9c0`):

- `git grep -n 'header_target'`: `capture.py:325, 541` and `gate.py:6, 16, 46`.
- `git grep -n '_DISPATCH_FORM_RULE'`: `claude.py:46, 188`, `mage.py:21, 51`, `opencode.py:27, 110`.
- `git grep -n 'DESCRIPTION_BRACKET\|_TARGET\b'`: `gate.py:21, 62` and `report.py:26, 95`.
- `git grep -n 'api/snapshot\|STOP_PATH\|SNAPSHOT_PATH'`, code only: `kanban/server.py:66, 427, 429`,
  `dashboard/server.py:65, 119` and `report.py:23`. The tests post the literal path, which they
  keep as a pin.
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
- `just render`, then `just render-diff`: no `SKILL.md` span;
- `just lint` (unmeasured);
- `just check-links` (under 1s).

