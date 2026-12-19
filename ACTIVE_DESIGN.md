# Centralized logging

Every line the `devpro` command prints becomes a leveled record of one logging layer, so a run leaves
a record of everything that happened, in order. The audience is the operator diagnosing a run and the
test suite. The streams carry the same text they carry today: `info` goes to stdout, `warning` and
above to stderr, and `debug` is never printed. Where `DEVPRO_LOG` names a file, the run also appends
every record to that file as JSON lines. Tests point that file into their scratch directory, so a
later plan's runtime boundary checks surface in the tests that exercise them.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)

**As it stands:**

```markdown
Three maintainer verbs — `dev-render`, `render-agents-file` and `harness` — exist only where the
environment variable `DEVPRO_DEV` is `1`. Elsewhere they are absent from `--help` and refused as an
invalid choice, as any verb the command does not have is; no README, guide or installed definition
names them.
```

**Becomes:**

```markdown
Three maintainer verbs — `dev-render`, `render-agents-file` and `harness` — exist only where the
environment variable `DEVPRO_DEV` is `1`. Elsewhere they are absent from `--help` and refused as an
invalid choice, as any verb the command does not have is; no README, guide or installed definition
names them.

**Output levels.** Every line the command prints, apart from those this paragraph ends by naming,
has a level: `debug`, `info`, `warning`, `error` or `fatal`. A `warning` is a finding about what the
verb examined, which the run proceeds past, such as a breach line or a broken link. An `error` says
the verb could not do what it was asked, such as a refusal, a usage error the verb reports itself,
or a file it cannot read or write. A verb that catches a failure of its own and reports it, as the
profiler's hook subcommands do, reports it as an `error`. A `fatal` reports a failure of devpro
itself that escapes the verb: the run prints the line `fatal: <failure>`, then the failure's
traceback, and exits 1. Here and wherever a line names a failure as `<failure>`, it is the error's
type name, `: ` and its text, as in `RuntimeError: boom`. An `info` line is anything else the
command prints: a result, a summary or progress. A `debug` line is one the command records in the log
and never prints, such as a server's request line. `info` lines go to stdout, and `warning`, `error`
and `fatal` lines go to stderr. A run that serves a harness hook — `devpro profiler capture`,
`devpro profiler gate` and `devpro profiler report` — prints every line to stderr, because the hook's
host reads its stdout. The command's help and `--version` text, the usage message it prints when its
arguments cannot be parsed, and the refusal of a Python below 3.11 have no level.

**The log.** Where the environment variable `DEVPRO_LOG` names a file, each run also appends every
line it has a level for to that file, `debug` lines included. The file is created if absent, and
holds one JSON object per line, in the order the lines were produced, with these members:

- `time`: when the line was produced, in UTC, as ISO 8601 with milliseconds and a `Z` suffix;
- `level`: one of `debug`, `info`, `warning`, `error` and `fatal`;
- `pid`: the process id of the run;
- `source`: the part of devpro that produced the line;
- `message`: the line as printed, without its final newline. A `fatal` record's message is its
  `fatal: <failure>` line alone;
- `traceback`: on a `fatal` record alone, the traceback the run printed after that line.

What the command prints is the same with `DEVPRO_LOG` set or unset. Concurrent runs that share the
file, as hooks do, each append whole lines. A file that cannot be opened or written is reported
once on stderr, as the `warning` `cannot write the log: <file>: <reason>`. The run continues without
the log, and its output and exit status are otherwise unchanged.
```

### [Shared behaviors](PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md)

**As it stands:**

```markdown
**Streams.** Results and summaries go to stdout; diagnostics, warnings and failure details go to
stderr, except where a verb's section says otherwise.
```

**Becomes:**

```markdown
**Streams.** Each line goes to the stream its level gives it, as the output levels of
[Package and Command](../../../PROJECT_DOCS/SPEC/package-and-command.md) state.
```

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```markdown
`.devpro-temp/.profiler-claude/<session-id>.jsonl`, and a capture that fails exits 0 with nothing on
the hook's stdout, the failure named on stderr.
```

**Becomes:**

```markdown
`.devpro-temp/.profiler-claude/<session-id>.jsonl`, and a capture that fails exits 0 with nothing on
the hook's stdout, the failure named on stderr as the `error` line
`capture: <failure>: nothing recorded`
([Package and Command](../../../PROJECT_DOCS/SPEC/package-and-command.md)).
```

### [dice](PROJECT_DOCS/SPEC/dicing-and-checks/dice.md)

**As it stands:**

```markdown
Stderr receives, per document, a `=== volume head <path>` line for its head and a `=== section <path>`
line for each section file, then the `refs linked` line
([section references](../../../PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md#section-references)) and any warnings of [the diced tree](../../../PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/index.md#the-diced-tree).
```

**Becomes:**

```markdown
Stdout receives, per document, a `=== volume head <path>` line for its head and a `=== section <path>`
line for each section file, then the `refs linked` line
([section references](../../../PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md#section-references)).
Stderr receives any warnings of [the diced tree](../../../PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/index.md#the-diced-tree).
```

### [Section references](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md)

**As it stands:**

```markdown
After the section pass, stderr carries one summary line:
```

**Becomes:**

```markdown
After the section pass, stdout carries one summary line:
```

### [kanban](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md)

**As it stands:**

```markdown
is not fixed by this section: the printed URL is the address. The server writes nothing per
request: stdout carries the URL line only, and stderr carries only the diagnostics named in this
section ([live following](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following)).
```

**Becomes:**

```markdown
is not fixed by this section: the printed URL is the address. The server writes nothing per
request: stdout carries the URL line only, and stderr carries only the diagnostics named in this
section ([live following](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md#live-following)).
A failure the server catches is one `error` line with no traceback, and does not end the server
early: `cannot write: <file>` where the URL cannot be written to `.devpro-temp/.dashboard.url`;
`cannot remove: <file>` where that file, still naming the server's URL, cannot be removed as the
server ends; and `request failed: <failure>` where answering a request fails, other than by the
client going away mid-request
([Package and Command](../../../../PROJECT_DOCS/SPEC/package-and-command.md)).
```

## ARCHITECTURE delta

### [ARCHITECTURE entry point](PROJECT_DOCS/ARCHITECTURE/entry-point.md)

**As it stands:**

```markdown
- [Packaging](packaging.md)
- [Homebrew Delivery](homebrew-delivery.md)
```

**Becomes:**

```markdown
- [Packaging](packaging.md)
- [Logging](logging.md)
- [Homebrew Delivery](homebrew-delivery.md)
```

### Logging

```markdown
# Logging

How the output levels and the log of SPEC.md, Package and Command are produced.

- **One layer.** Every line under `devpro/` that has a level goes through the standard library's
  `logging`. A module takes `logging.getLogger(__name__)` and calls it at the line's level; the
  logger's name is the record's `source`. No module calls `print`, writes to `sys.stdout` or
  `sys.stderr`, or takes an output stream as a parameter in order to print to it. Two writers stand
  outside the layer: argparse, for its own help, usage and `--version` text, and
  `devpro/__init__.py`'s refusal of an unsupported Python, which runs before any other module of
  the package can load. `devtools/` is the repository's maintainer tooling, not the package, and
  keeps its own logging. A record is one printed line. A text of several lines is logged one call
  per line: `profiler tree`'s output, the usage text and reassembly's first-difference report are
  examples.
- **Configuration.** `devpro/log.py` holds it, and nothing else configures a handler.
  `devpro.cli.main` calls `log.configure()` once per run, before it parses the arguments. That call
  sets the `devpro` logger to `DEBUG` and stops it from propagating to the root logger. It also
  closes and removes every handler an earlier call installed, since tests run `main` many times in
  one process.
- **Console.** One handler formats a record as its bare message. It writes `INFO` to stdout and
  `WARNING` and above to stderr, writes nothing for `DEBUG`, and flushes after each record. It
  looks up `sys.stdout` and `sys.stderr` at each record, never at configuration, so pytest's capture
  and any `contextlib` redirect receive the lines. `log.console_to_stderr()` sends `INFO` to stderr
  as well, until the next `configure()`, which restores the default routing. The profiler verb's
  dispatch calls it before running `capture`, `gate` or `report`.
- **Held records.** `log.held()` is a context in which the `devpro` logger's records reach neither
  the console nor the file: they are kept, each with its level, and the context yields them. The
  preflight runs the install into its scratch copy inside it, in place of its stream redirects. It
  then logs each held record at `DEBUG`, with its message as it stands, so the log keeps the scratch
  run's sequence and the console never shows it. It also logs each held `WARNING`-and-above record
  again at that record's own level, with each scratch base replaced by the real one, on the
  outcomes that print the reports today.
- **File.** Where `DEVPRO_LOG` is set, a second handler opens that file in append mode and writes
  each record as one JSON object and its newline, in one write. `CRITICAL` is written as `fatal`,
  and every other level as its lowercase name. A file that cannot be opened is reported once at
  `WARNING`, through the console handler alone, and no file handler is installed. A write that fails
  after the file opens is reported the same way, once, and the handler then drops every later
  record. The standard `Handler.handleError` traceback is never printed. The file is opened at
  configuration, never once per record.
- **Fatal.** `devpro.cli.main` catches an exception that escapes a verb, other than `SystemExit`
  and `KeyboardInterrupt`. It logs `fatal: <failure>` at `CRITICAL` with the exception attached,
  and exits 1. The console handler prints the traceback after the message, and the file handler
  writes it to the `traceback` member.
  `InputError` and `OSError` keep their own handling: an `error` record of `error: <message>`, and
  exit 2.
- **Servers.** The dashboard's and the board's HTTP request lines, which `log_message` receives, are
  logged at `DEBUG`: they reach a log file and never a stream.
- **Tests.** `tests/conftest.py` gives every test, through the `logged` fixture with `autouse`, a
  `DEVPRO_LOG` file of its own, in a directory `tmp_path_factory` makes for it apart from its
  `tmp_path`, and calls `log.configure()` at setup. A test's checks of what its `tmp_path` holds
  never see the log, and a test that calls devpro code directly, without `main`, logs to its own
  file. A test states each `warning`, `error` or `fatal` record its run should produce with
  `logged.expect(level, message)`. The message is exact, or a set of exact messages, any one of
  which satisfies the expectation. At teardown the fixture reads the file
  and reconciles it with the expectations through `reconcile` in `tests/logcheck.py`. Each
  expectation consumes one record of its level and message, in any order. The test fails if a
  `warning`, `error` or `fatal` record is left unconsumed, or if an expectation is left unmet.
  `debug` and `info` records are never reconciled. An absent file holds no records. The fixture
  exposes the file's path as `logged.path` and its parsed records as `logged.records()`.
```

### [Renders and copies](PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**As it stands:**

```markdown
  from their `real_directory` parameter. Its stdout, the write log, is discarded. What the install
  leaves alone or skips goes to stderr, which the run captures and prints again, each scratch base
  replaced by the real one, on the up-to-date and dry-run outcomes.
```

**Becomes:**

```markdown
  from their `real_directory` parameter. It runs inside `log.py`'s `held()`
  ([Logging](../../../PROJECT_DOCS/ARCHITECTURE/logging.md)), so none of its records reaches the
  console. Each held record is logged again at `DEBUG` as it stands. What the install leaves alone
  or skips, a held `WARNING`-and-above record, is also logged again at its own level, each scratch
  base replaced by the real one, on the up-to-date and dry-run outcomes.
```

### [Serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md)

**As it stands:**

```markdown
with the panel's answers. A client gone mid-request — a page reloaded during a long poll — is not an
error; anything else gets the default traceback. The panel serves the project's kanban board at
```

**Becomes:**

```markdown
with the panel's answers. A client gone mid-request — a page reloaded during a long poll — is not an
error. The server's `handle_error` logs any other failure at `ERROR` as `request failed: <failure>`,
with no traceback, in place of the traceback socketserver's own `handle_error` writes to stderr.
The panel serves the project's kanban board at
```

## Code delta

### [Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)

**CODE:** New module `devpro/log.py`, holding `configure()` and `console_to_stderr()` as the Logging
leaf states, with the console handler and the JSON-lines file handler. `devpro.cli.main` calls
`log.configure()` before it parses the arguments. It catches an escaping exception and logs it at
`CRITICAL` with its traceback, then exits 1. Its `InputError` and `OSError` branch logs
`error: <message>` at `ERROR`. The `devpro/cli.py` module docstring loses its paragraph saying the
report is `print`. The `run_verb` fixture moves unchanged from `tests/dicing/conftest.py` to a new
`tests/conftest.py`, which also holds the `logged` fixture, as the Logging leaf's Tests bullet
states. That fixture sets `DEVPRO_LOG`, for every test, to `devpro.log` in a directory
`tmp_path_factory.mktemp` makes for the test.
`reconcile(records, expectations)` in the new `tests/logcheck.py` returns the unconsumed
`warning`-and-above records and the unmet expectations.

Every new test below states the `warning`, `error` and `fatal` records its run produces through
`logged.expect`.

**TEST:**

- New, unit (tricky logic), `tests/test_logcheck.py::test_reconcile`, one parametrized table.
  - **Shows:** the reconciliation the Logging leaf's Tests bullet states.
  - **Rows:**
    - an unexpected `warning` is returned as unconsumed;
    - an expectation with no record is returned as unmet;
    - a record with the expected message at another level does not satisfy it;
    - an expectation holding two messages is satisfied by either one;
    - two equal records need two equal expectations, since one record never satisfies two;
    - `info` and `debug` records are never returned;
    - matching ignores record order.
  - **Oracle:** that bullet's rules, worked by hand for each row.
  - **Fails on:** a reconciler that matches by substring, ignores the level, lets one record
    satisfy two expectations, or leaves unmet expectations unreported.

- New, integration, `tests/test_log.py::test_log_tees_every_printed_line`.
  - **Shows:** the log is a tee. A run's printed output is the same with `DEVPRO_LOG` set or unset,
    and the file holds one record per printed line, in printed order, carrying the level the SPEC
    output levels assign.
  - **Setup:** `devpro check-links` runs through `run_verb` over a real `tmp_path` tree with an
    empty `.git` and one file holding one broken link and one good link. It runs once with
    `DEVPRO_LOG` removed through `monkeypatch.delenv`, then twice with it restored to
    `logged.path`. The two set runs state their breach records through
    `logged.expect("warning", <breach line>)`, once per run.
  - **Oracle:** the unset run's stdout and stderr, and SPEC check-links' stated forms, a breach line
    on stderr and the summary on stdout. The breach is a `warning` and the summary an `info`, as the
    SPEC output levels define them. The member forms come from the SPEC log paragraph.
  - **Asserts:**
    - All three runs print identical streams.
    - `logged.records()` holds four records in order: breach, summary, breach, summary, with
      levels `warning`, `info`, `warning`, `info`.
    - Each record is one JSON object holding `time`, `level`, `pid`, `source` and `message`, and
      no `traceback`.
    - `time` matches `\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z`.
    - `pid` equals `os.getpid()`.
  - **Fails on:** a file handler that alters or suppresses console output, a file opened so that it
    truncates rather than appends, a missing or reordered record, a summary logged at `warning`,
    a local or comma-separated `time`, or a record that is not one JSON object.
- New, integration, `tests/test_log.py::test_unwritable_log_is_reported_once`.
  - **Shows:** a log file that cannot be opened is reported once, and the run is otherwise
    unchanged.
  - **Setup:** `DEVPRO_LOG` names a path under a `tmp_path` file, so its parent is not a directory.
    `devpro check-links` runs over a tree with one broken link, which produces two records: the
    breach and the summary. The test states no `logged.expect`: no record reaches a file, and the
    fixture's own file holds none.
  - **Oracle:** SPEC's `cannot write the log: <file>: <reason>`, and SPEC check-links' breach line,
    summary and exit status 1.
  - **Asserts:** exit 1, the summary on stdout, the breach line on stderr, and exactly one stderr
    line that opens with `cannot write the log: <file>: ` followed by a non-empty reason.
    `<reason>` is the operating system's text, so only its presence is asserted.
  - **Fails on:** the message repeated per record, as a file reopened per record would repeat it, the
    breach line lost, or the exit status changed.
- New, unit (the `devpro/log.py` interface), `tests/test_log.py::test_console_routes_by_level`.
  - **Shows:** `DEBUG` reaches the file and no stream. `INFO` goes to stdout and `WARNING` to stderr,
    and after `console_to_stderr()`, `INFO` goes to stderr. `CRITICAL` is written as `fatal`.
  - **Setup:** `log.configure()` under the `logged` fixture's `DEVPRO_LOG`, then one record per
    level through `logging.getLogger("devpro.test")`, read through `capsys`. The test states its
    `warning`, `error` and `fatal` records through `logged.expect`. Next, an `info` and a `warning`
    line are logged inside `contextlib.redirect_stdout` and `contextlib.redirect_stderr` buffers.
    Last, `log.console_to_stderr()` is called and one `info` line logged, read through `capsys`.
  - **Oracle:** the SPEC output levels paragraph, and the Logging leaf's lookup of the streams at
    each record.
  - **Asserts:** the levels' routing as Shows states. The redirected lines land in the buffers and
    not in `capsys`. The file's `CRITICAL` record has level `fatal`.
  - **Fails on:** `debug` printed, `info` on stdout in hook mode, a `critical` level word, or a
    handler bound to the streams at configuration, which a redirect would miss.
- New, unit (the `devpro/log.py` interface), `tests/test_log.py::test_held_records_reach_no_handler`.
  - **Shows:** inside `log.held()`, records reach neither the console nor the file, and the context
    yields them with their levels in order.
  - **Setup:** `log.configure()` under the `logged` fixture's `DEVPRO_LOG`. Inside `log.held()`, an
    `info` and a `warning` line are logged through `logging.getLogger("devpro.test")`. After the
    context ends, one `info` line is logged. No `logged.expect`: the held `warning` reaches no file.
  - **Oracle:** the Logging leaf's Held records bullet.
  - **Asserts:** the yielded records are the `info` then the `warning`, with those levels and
    messages. `capsys` holds only the line logged after the context. `logged.records()` holds only
    that line.
  - **Fails on:** held records leaking to a stream or to the file, levels lost, or the handlers left
    detached after the context.
- New, integration, `tests/test_log.py::test_escaping_exception_is_fatal`.
  - **Shows:** an exception escaping a verb is printed with its traceback and exits 1, and the log's
    last record is `fatal` with a `traceback` member.
  - **Setup:** `monkeypatch` replaces `devpro.dicing.linkcheck.check_markdown_links`, which
    `devpro/dicing/cli.py` imports when it dispatches `check-links`, with a function that accepts
    any arguments and raises `RuntimeError("boom")`. That is a fake at the
    collaborator's public interface. `run_verb(["check-links", "."])` runs. The test states
    `logged.expect("fatal", "fatal: RuntimeError: boom")`.
  - **Oracle:** SPEC's `fatal: <failure>` line and its `<failure>` form.
  - **Asserts:** exit 1. stderr's first line is `fatal: RuntimeError: boom` and its last line is
    `RuntimeError: boom`. The `fatal` record's `traceback` holds `RuntimeError: boom`.
  - **Fails on:** the exception escaping `main`, which pytest reports as `RuntimeError` rather than
    `SystemExit`, exit 2, a level word `critical`, or the traceback folded into `message`.
- The existing dicing and check tests take `run_verb` from its new home unchanged.
- Not tested here:
  - a write that fails after the file opens, since no portable way to make an open file's write
    fail exists on macOS;
  - concurrent runs appending whole lines, since a deterministic test of it is costly.
  Both rest on the Logging leaf's statement of one write per record. The preflight's re-logging of
  held records with real paths falls to the install's test suite.

### [Shared behaviors](PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md)

**CODE:** Refactor. Every print under `devpro/dicing/` and `devpro/doccheck/` becomes a logger
call at the level the SPEC output levels assign: a breach, a broken link, a reported heading or a
duplicate number at `WARNING`; a refusal, a usage error the verb reports, `cannot read` or
`cannot write` at `ERROR`; a result or summary at `INFO`. The stream parameters these modules thread
only to print (`err`, `out`, `stdout`, `stderr`) are removed, and their callers updated. The text of
every line stays as it is, and so does its stream, apart from the lines the dice and Section
references entries move. A SPEC-stated stderr line that the SPEC output levels place as neither a
`warning` nor an `error` is logged at `WARNING`, so its stream is unchanged. The executing agent's
report names it as a line the output levels do not place.

**TEST:** Changes each existing test under `tests/dicing/` whose run produces a `warning`, `error`
or `fatal` record. Each one adds a `logged.expect` for each such record, at the level the SPEC output
levels assign to its printed line, with that line's exact text. Its other assertions stay as they
are. Where a test already accepts either of two messages, its expectation holds both. Which
tests need changing is found by running the suite once with the `logged` fixture in place: each test
that fails on an unconsumed record is one. A test whose unconsumed record is not a line it already
asserts or produces by design is reported as a finding, and not given an expectation. Oracle: the
SPEC output levels and the test's own stated expected output. Fails on: a breach or refusal that
stops being produced, or one that starts being produced where the test expects a clean run.

That run cannot find one test, so it is named here.
`tests/dicing/test_dicing.py::test_reassembly_reports_the_first_difference` calls `plan_sections`
and `check_reassembly` with the stream parameters this entry removes. It changes as follows:
- after its `run_verb(["dice", ...])` call, it clears `capsys`;
- it calls `log.configure()` before the direct `check_reassembly` call;
- it reads the expected stdout and stderr lines from `capsys.readouterr()`;
- each case states one `logged.expect("warning", line)` per stderr line it expects. The
  `APPENDED_LINE_FAULTS` case first asserts, as now, that the stderr lines are one of that list's
  entries, then states one expectation for each line of the entry that occurred.
Its own tables stay its oracle.

### [dice](PROJECT_DOCS/SPEC/dicing-and-checks/dice.md)

**CODE:** Fix. `dice`'s `=== volume head <path>` and `=== section <path>` lines are logged at
`INFO`, so they print on stdout, as the changed leaf states.

**TEST:** Changes `tests/dicing/test_dicing.py::test_dice_writes_each_form`: it reads the `===` lines
from stdout instead of stderr. The test also asserts that stderr holds no `===` line. Oracle: the
changed dice leaf. Fails on: the lines left on stderr.

### [Section references](PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md)

**CODE:** Fix. The `refs linked: …` summary line is logged at `INFO`, so it prints on stdout.

**TEST:** Changes `tests/dicing/test_dicing.py::test_section_references_link_their_sections`. That
test already pins the line's text, and now reads it from stdout instead of stderr. It also asserts
that stderr holds no `refs linked:` line. Oracle: the changed Section references leaf. Fails on: the
line left on stderr.

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**CODE:** `devpro/profiler/cli.py`'s `run` calls `log.console_to_stderr()` before dispatching
`capture`, `gate` or `report`, and keeps `silent_stdout()`. `capture`'s `except Exception` branch,
which today names nothing, logs `capture: <failure>: nothing recorded` at `ERROR`, as the changed
leaf states, and the subcommand still exits 0. Every other print
in `devpro/profiler/` becomes a logger call at the level the SPEC output levels assign. These log at
`ERROR`: the `gate` refusals, the gate's own-failure line `refused: the dispatch gate failed, not
the brief: …`, and `report`'s `report: …: nothing reported` line. `tree`, `init` and the usage
text log at `INFO`, one call per line.

**TEST:** New, integration, `tests/profiler/test_profiler.py::test_failed_capture_is_named_on_stderr`.
- **Shows:** a capture that fails exits 0 and names the failure on stderr, and the log holds it as an
  `error` record.
- **Setup:** `monkeypatch` replaces `devpro.profiler.capture.capture`, which `run` imports when it
  dispatches, with one that raises `RuntimeError("boom")`.
  `run_verb(["profiler", "capture", "claude"])` runs. The test states
  `logged.expect("error", "capture: RuntimeError: boom: nothing recorded")`.
- **Oracle:** the changed leaf's `capture: <failure>: nothing recorded` and the `<failure>` form.
- **Asserts:** exit 0, and stderr exactly that line and its newline. Stdout is not asserted:
  `silent_stdout()` points it at the null device, so nothing reaches the capture.
- **Fails on:** the failure swallowed silently, which is today's code.

The placeholder `tests/profiler/test_profiler.py::test_placeholder` is deleted.

### [kanban](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md)

**CODE:** New behavior for the request lines, refactor for the rest. `log_message` in
`devpro/dashboard/server.py` and in `devpro/kanban/server.py`, which today writes nothing, logs its
request line at `DEBUG`. Every other print in `devpro/dashboard/` and `devpro/kanban/` becomes a logger call
at the level the SPEC output levels assign. That puts the URL line at `INFO` and `error: <message>`
at `ERROR`. The leaf's "stdout carries the URL line only, and stderr carries only the diagnostics
named in this section" stays true.

**TEST:** none. No existing test is expected to break, and the done-line run confirms it. That the
request lines reach no stream is not tested here. It falls to the dashboard's test suite, which
starts its servers.

### Logging

**CODE:** Refactor. Every print in `devpro/install/`, `devpro/preflight.py` and the remaining
modules under `devpro/` becomes a logger call at the level the SPEC output levels assign. The install
reports and `wrote`/`unchanged` lines are `INFO`. What the install leaves alone or skips, and the
user-level precedence report, are `WARNING`. A refusal is `ERROR`. `devpro/preflight.py`'s
`preflight` replaces its `redirect_stdout` and `redirect_stderr` with `log.held()`, as the Logging
leaf's Held records bullet states. Its `Difference.reports` holds the held `WARNING`-and-above
records with their levels and real paths, and `_print_reports` logs each at its own level.

**TEST:** none. No existing test is expected to break, and the done-line run confirms it. The
`log.held()` interface is tested under the Package and Command entry.

### [Serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md)

**CODE:** Fix. `DashboardServer.handle_error` in `devpro/dashboard/server.py` logs a failure other
than a `ConnectionError` at `ERROR` as `request failed: <failure>`, the failure's type name, `: `
and its text, with no exception attached, so neither the console nor the log's record carries a
traceback. Today it logs socketserver's wording with the exception attached. A `ConnectionError`
still logs nothing, and the docstring says both. `serve` logs the URL line as an argument of a
`%s` format, where today it passes the URL as the format string.

**TEST:**

- New, unit (the interface socketserver calls),
  `tests/dashboard/test_dashboard.py::test_failed_request_is_one_error_line`.
  - **Shows:** a request failure is the kanban leaf's `error` line `request failed: <failure>`,
    with no traceback on the console or in the log, and a client gone mid-request logs nothing.
  - **Setup:** a real `DashboardServer(str(tmp_path))`, port 0, with `server_close()` in a
    `finally`. `tmp_path` holds no project files, so the board reads every document as absent.
    `RuntimeError("boom")` is raised and caught, and inside the `except`,
    `server.handle_error(None, ("127.0.0.1", 0))` is called, as socketserver calls it, the failure
    read from `sys.exc_info()`. The same is then done with `ConnectionResetError()`. Stderr is read
    through `capsys`. The test states `logged.expect("error", "request failed: RuntimeError: boom")`.
  - **Oracle:** the kanban leaf's `request failed: <failure>` line, SPEC's `<failure>` form, and
    SPEC's log paragraph, which puts `traceback` on a `fatal` record alone.
  - **Asserts:** stderr is exactly `request failed: RuntimeError: boom` and its newline. The log's
    `error` records are that one message, with no `traceback` member.
  - **Fails on:** the exception attached, which today's code does, printing the traceback after
    the line and writing it to the record; socketserver's wording, which today's code logs; a
    `ConnectionError` logged.
- `tests/dashboard/test_dashboard.py::test_placeholder` is deleted.
- Not tested: `serve`'s `%s` format. A URL holds no `%`, so no output tells the two forms apart.
