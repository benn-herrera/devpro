# B7 The stated snapshot behavior gets its tests, and a flaky test is fixed

Lifetime: persistent. Rating: mechanical. Seat: `devpro:python-coder`. Covers R19, R22.

Scope:

- **R19, untested stated behavior.**
  - `tests/dashboard/test_board_snapshot.py`: `_report_of`'s 400 refusals
    (`devpro/kanban/server.py:109-133`), one parametrized case over a missing `project`, a non-dict
    `source`, a non-positive `source.pid`, a `taken_at` with no offset, and a non-object `agents`
    entry. Each answers `400` naming the field.
  - `tests/profiler/test_report.py`: a payload with no `background_tasks` posts nothing, and an
    address file naming a non-loopback URL posts nothing and names the refusal on stderr.
- **R22, a flaky test.** `tests/dashboard/test_board_panel.py`'s
  `test_a_client_gone_mid_request_leaves_stderr_empty` (:740) joins only the threads it started.

Facts: `git grep -n 'def test_' tests/profiler/test_report.py` answers the three cases P1 added
(:88, :105, :121) and none of R19's.

Tests added: the cases above. Defects:

- a malformed snapshot reaches the hold;
- a payload with no running list posts an empty set over the held one;
- a planted address receives the session's descriptions;
- for R22, a run that fails one time in two with `RuntimeError: cannot join thread before it is
  started`.

Done-line: `just test kanban` (about 8s); `just test profiler` (about 9s).

