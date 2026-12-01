# P4 One public home for ticketedit's error, the placed level and the hook events

Lifetime: shipped. Rating: mechanical.

Implements [The dispatch note write](../ACTIVE_DESIGN.md#the-dispatch-note-write-1) (the Code entry),
[Reassembly](../ACTIVE_DESIGN.md#reassembly) and [Wiring](../ACTIVE_DESIGN.md#wiring). It applies no
pairs.

Scope:

- `devpro/doccheck/ticketedit.py`: `_Refused`, `_Unreadable`, `apply_edit`, `run`.
- `devpro/profiler/capture.py`: `write_dispatch_note` at :344-353, and its import at :17.
- `devpro/dicing/dicedoc.py`: `_placed_level` at :368, and its caller at :338.
- `devpro/doccheck/planform.py:19,298`.
- `tests/dicing/test_reassemble.py:3,89`.
- `devpro/profiler/values.py:28-34`.
- `devpro/harnesses/claude.py:35-37,87-96,144`.
- `tests/install/conftest.py:181-190`.
- `tests/install/test_staging.py:37,105,122`.

Facts:

- Reference search: `git grep -n "_Refused\|_Unreadable" -- devpro tests` returns
  `devpro/doccheck/ticketedit.py` (definitions at :83, :91, and the raises and catches inside it)
  and `devpro/profiler/capture.py:17,347,349`. There are none in tests.
- `ticketedit` adds one public error, `class EditError(Exception)`. Its message is the reason the
  capture prints today: the refusal's message, or `cannot read: <path>` (`capture.py:348,350`).
  `_Refused` and `_Unreadable` subclass it and pass that text to `super().__init__`, so
  `apply_edit` raises an `EditError`. `run` (:143-150) still catches the two subclasses for its
  exit statuses 1 and 2 and keeps its output as it is. `_Unwritable` stays outside `EditError`, and
  the capture's `except Exception` still names it, as today.
- The capture's handler becomes `except EditError as error: reason = str(error)`.
- Reference search: `git grep -n "_placed_level"` returns `devpro/dicing/dicedoc.py:324,338,368`,
  `devpro/doccheck/planform.py:19,298` and `tests/dicing/test_reassemble.py:3,89`. Rename it to
  `placed_level` at every site.
- Reference search: `git grep -n "_PROFILER_EVENTS\|CAPTURED_EVENTS\|TOOL_EVENTS\|SESSION_EVENTS" -- devpro tests`
  returns `devpro/harnesses/claude.py:87,144`, `devpro/profiler/capture.py:23,36,601,602`,
  `devpro/profiler/hooks.py:32,119`, `devpro/profiler/values.py:28,29,34`,
  `tests/install/conftest.py:181`, `tests/install/test_staging.py:37,105,122` and
  `tests/profiler/test_init.py:10,46,140`.
- The list lives in `devpro/profiler/values.py` as
  `ASYNC_EVENTS = (*TOOL_EVENTS, *SESSION_EVENTS)`, after :29. `CAPTURED_EVENTS` (:34) becomes
  `(*ASYNC_EVENTS, DISPATCH_START_EVENT)`. `harnesses/claude.py`'s `_PROFILER_EVENTS` (:87-96) is
  deleted and its loop (:144) reads `ASYNC_EVENTS`, as does `tests/install/conftest.py:181`, whose
  own tuple is deleted. `capture.py:601`'s `TOOL_EVENTS` test stays.
- Why `values.py`. The capture path cannot import `harnesses/claude.py`: it pulls in
  `devpro.harness` and the install's modules, and
  `test_importing_the_profiler_hook_wiring_never_reaches_the_renderer`
  (`tests/render/test_structural_rules.py:271`) guards that path. `values.py` imports the standard
  library only (`sed -n 7,13p devpro/profiler/values.py`), and the install already imports it
  (`devpro/install/install.py:61`).
- The comment at `devpro/harnesses/claude.py:35-37` reads "the profiler's modules stay off the
  install's import path". That is already untrue of `values.py` and `stores.py`
  (`install.py:59-61`). What it guards is `hooks.py`. Reword it to "the profiler's hook wiring,
  `devpro/profiler/hooks.py`, stays off the install's import path", which stays true after this
  package.

Tests pinning it: `tests/install/test_staging.py:105,122` (the registration's events);
`tests/profiler/test_init.py:46,140`; `tests/dicing/test_reassemble.py:89`;
`tests/profiler/test_dispatch_note.py` and `tests/profiler/test_claude_dispatch_note.py` (the
stderr reason text, unchanged). No behavior changes, and no test is added.

Done-line: `just test devpro` (about 120s); `just lint` (2.3s).

