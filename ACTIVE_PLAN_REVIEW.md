# Post-plan review — centralized logging (L1–L5)

Reviewers: `devpro:python-coder`, `devpro:architect`, `devpro:shell-dsl-coder`,
`devpro:prompt-engineer`, each given the project documents and `ACTIVE_DESIGN.md`, not the plan.
Changes reviewed: `git diff 77f90813 3e7e3d52`. `just test`, `just lint`, `just dev-check-links`
and `just dev-check-design-deltas-applied` all pass at that head. Findings below are grouped by root
cause and de-duplicated; each names the reviewers that raised it.

## R1 — The profiler's non-hook subcommands print to stderr (critical)

`devpro/profiler/cli.py` `run` calls `log.console_to_stderr()` before it dispatches on the
subcommand, so `tree`, `init` and the usage text print their `info` lines to stderr. SPEC Output
levels (`PROJECT_DOCS/SPEC/package-and-command.md`) sends `info` to stdout except for the three hook
subcommands, and the Logging leaf's Console bullet says the call precedes `capture`, `gate` or
`report`. Probe: `devpro profiler` prints 0 lines on stdout and 6 on stderr. `tree`'s color check
reads `sys.stdout.isatty()` for text that now goes to stderr. No test covers it.
Fix: call `console_to_stderr()` in the three hook branches only; add a test that `devpro profiler`
prints its usage on stdout. (architect C1, python 1)

## R2 — The lint's stream-write search never matches on macOS (critical)

The `lint` recipe's last step, `git grep -n -E '\b(sys\.)?std(out|err)\.write\(' …`, relies on
`\b`, which macOS `git grep -E` (POSIX regex) does not support: it returns 1 over
`devpro/__init__.py:71`, which holds `sys.stderr.write(`. The step always passes, and the CONVENTIONS
leaf `a-lint-recipe-is-read-only.md` saying it "fails the lint on any match" is false on this host.
The same step also:
- skips untracked files (`git grep` without `--untracked`), which T201 sees;
- opens git's pager on a terminal (`git --no-pager` needed);
- reports git's own failure (exit 128) as a stream write found;
- spells its pathspec `'devpro/**.py'`, recursive only under git's default pathspec matching
  (`':(glob)devpro/**/*.py'` is exact);
- searches only `.write(` (`writelines`, `.buffer.write`, `os.write` pass; none occurs today).
Fix: pattern `(^|[^[:alnum:]_])std(out|err)\.write\(`, `--untracked`, `--no-pager`, a glob pathspec,
and exit-status handling that passes 1, fails 0 with the stream-write message and fails any other
status as git's own failure; the step's length moves it to a script under
`long-recipe-bodies-are-scripts.md`. The leaf's wording follows the recipe (R3). (shell 1–6)

## R3 — The lint leaf's wording (low)

`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md`:
- "a rule added to either or dropped is that line's change" names two variables but one line; a
  reader may add a code to `FLAKE8_IGNORE` that belongs in `FLAKE8_PER_FILE_IGNORES`;
- "The checker caches its analysis under the scratch directory" now reads as `flake8`; it is mypy;
- the search's description should say what it searches for, textually, once R2's pattern lands.
The justfile comment above `lint` says mypy caches in `.mypy_cache/` at the root; `pyproject.toml`
sets `.devpro-temp/.mypy_cache`. (prompt-engineer F1–F3 and off-seat note)

## R4 — A closed stdout floods stderr with tracebacks (critical)

`devpro/log.py` `_ConsoleHandler.emit` passes a failed write, `BrokenPipeError` included, to
`handleError`, which prints a `--- Logging error ---` traceback for every later record. Probe:
`devpro dice <3000-section doc> | head -1` left 3002 such blocks on stderr. The SPEC output levels
place no traceback on a non-`fatal` line, and the Logging leaf's File bullet already gives the
standard answer for a failed write: stop writing there, never the `handleError` traceback.
Fix: a stream whose write fails is written no more for the run, with nothing printed about it.
(python 2)

## R5 — The dashboard's caught request failure carries a traceback (warning)

`devpro/dashboard/server.py` `handle_error` logs a caught request failure at `ERROR` with
`exc_info`, so the console prints a traceback and the file record carries `traceback`. SPEC: a
failure devpro catches and reports is an `error`, the `traceback` member is on a `fatal` record
alone, and only `fatal` is followed by its traceback; the line is in socketserver's wording, not the
`<failure>` form. The kanban leaf (`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md`) says
stderr carries only the diagnostics it names, and names neither this line nor the dashboard's
`cannot write` and `cannot remove` lines for `.devpro-temp/.dashboard.url`, which predate this plan.
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md` still says "anything else gets the default
traceback". `serve` passes the dashboard URL to the logger as its format string.
Fix: log `request failed: <failure>` at `ERROR` without the traceback; name it and the two URL-file
lines in the kanban leaf; correct `serving.md` and the Logging leaf's Servers bullet; log the URL
through `%s`. (architect W1, W3, N4)

## R6 — Held records are lost on a failed preflight; `held()`'s second use is unstated (warning)

`devpro/preflight.py` `preflight` re-logs the held records at `DEBUG` only after a successful run;
a refusal or a crash re-raises first, against the Logging leaf's Held records bullet. Re-logged
records lose their original `source`. `devpro/dicing/dicedoc.py` `_restored` uses `held()` to
discard records, a use the Logging leaf does not state. `renders-and-copies.md:182` keeps a stale
"stderr line" wording. `held()` swaps the logger's handlers and is not thread-safe; neither user
runs beside threads.
Fix: bind the held list before the `try` and re-log in `finally`; keep each record's `source` when
re-logging; state the discard use, and that `held()` is for single-threaded use, in the leaf;
correct `renders-and-copies.md:182`. (architect W2, N1, N2, N5, N6; python 3)

## R7 — Tests (warning)

- `reconcile`'s maximum matching is untested: first-fit passes all eight `test_reconcile` rows.
  Records `[a, b]` with expectations `[{a, b}, {a}]` separate them. (python 4)
- `tests/dicing/test_check_design.py::test_diced_design_breaches_follow_document_order`'s second run
  expects every stderr line at `error` after only an `any()` check, absorbing any extra error line;
  it should expect its one `cannot read … gone.md` line. (python 6)
- Two `tests/test_log.py` unit tests call `log.configure()` again after the autouse fixture has.
  (python 8, note)

## R8 — Smaller code notes

- `_FileHandler.emit` catches only `OSError`: a log call whose arguments do not match its format
  fails only when `DEVPRO_LOG` is set, against "prints the same set or unset". No such call exists
  today. (python 5)
- `report` and the gate's own-failure line show a failure as its repr (`RuntimeError('boom')`),
  where `capture` and `fatal` use the `<failure>` form. (architect N3)
- In `devpro/profiler/capture.py` the new `_logger` line sits between `TOOLS_USED`'s comment and
  the constant. (python 7)

## Seen, outside this plan's changes

- `README.md:273` credits flake8 with a link to `flake8-import-order`.
- `REDIRECT_PREFIX = "@"` is defined in both `devpro/install/agents_file.py` and
  `devpro/profiler/directives.py`.
- The lint leaf's list of what `lint` runs omits `lint-runner-typescript`.
