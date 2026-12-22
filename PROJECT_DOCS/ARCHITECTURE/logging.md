# Logging

How the output levels and the log of SPEC.md, Package and Command are produced.

- **One layer.** Every line under `devpro/` that has a level goes through the standard library's
  `logging`. A module takes `logging.getLogger(__name__)` and calls it at the line's level; the
  logger's name is the record's `source`. No module calls `print`, writes to `sys.stdout` or
  `sys.stderr`, or takes an output stream as a parameter in order to print to it. Three writers stand outside the layer: argparse, for its own help, usage and `--version` text;
  `devpro/__init__.py`'s refusal of an unsupported Python, which runs before any other module of
  the package can load; and `undice` to stdout, whose document is the verb's data rather than a
  line with a level, written by `dicing/textfile.py`'s `write_stdout`. `devtools/` is the repository's maintainer tooling, not the package, and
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
  dispatch calls it before running `capture`, `gate` or `report`, and for no other subcommand. The
  dicing verbs' dispatch calls it for `undice` to stdout. A
  stream whose write or flush fails, as a pipe's does once its reader has closed it, is written no
  more for the run, and nothing is printed about it, then or as the run exits; the other stream is
  still written. The standard `Handler.handleError` traceback is never printed. A record whose
  message cannot be formatted from its arguments raises from the logging call, as a failure of
  devpro itself, whether `DEVPRO_LOG` is set or not.
- **Held records.** `log.held()` is a context in which the `devpro` logger's records reach neither
  the console nor the file: they are kept, each with its level, and the context yields them. It
  swaps the logger's handlers for its own while it is open, so it serves single-threaded code
  alone: a record another thread logs meanwhile is held with the rest. The preflight runs the
  install into its scratch copy inside it, in place of its stream redirects. It then logs each held
  record at `DEBUG`, through the logger that produced it and with its message as it stands, whether
  the install returned or raised, so the log keeps the scratch run's sequence under each record's
  own `source`, and the console never shows it. It also logs each held `WARNING`-and-above record
  again at that record's own level, with each scratch base replaced by the real one, on the
  outcomes that print the reports today. `undice` plans the document it restores inside it, for
  the document's links alone, and drops the held records.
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
