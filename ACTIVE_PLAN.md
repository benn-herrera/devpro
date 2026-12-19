# Active plan — Centralized logging

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted. Each package cites the entries it implements
by their heading's anchor; the plan does not restate them. A package that implements a SPEC or
ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**` part is its package's
code scope, and the package writes the tests its `**TEST:**` part designs, as that part designs them,
and no others.

The design repeats several headings across its sections, so its anchors carry suffixes: the SPEC
delta's entries are `#package-and-command`, `#shared-behaviors`, `#shipped-files`, `#dice` and
`#section-references`; the ARCHITECTURE delta's are `#architecture-entry-point`, `#logging` and
`#renders-and-copies`; the Code delta's are `#package-and-command-1`, `#shared-behaviors-1`,
`#dice-1`, `#section-references-1`, `#shipped-files-1`, `#kanban` and `#logging-1`.

## Kickoff

**Base.** HEAD `1b94d3b8`, clean working tree at drafting. Every `file:line` below is HEAD's. A
package that runs after another may find lines moved; the quoted text and the named symbol are the
locators.

**The design.** `just dev-check-design` read `entries: 15, problems: 0` at drafting.
`just dev-check-design-deltas-applied` read
`pairs: 7, landed: 0, pending: 7, drifted: 0, conflicting: 0, problems: 0`, exit 1. L1 applies two
pairs, L2 three, L3 one and L5 one; after L5 every pair has landed and the run exits 0. The
ARCHITECTURE delta's new leaf, [Logging](ACTIVE_DESIGN.md#logging), is a whole-leaf entry, not a
pair, so that check does not read it; L1's done-line checks it by its hash.

**Applying a delta.** Write each `**Becomes:**` block over its `**As it stands:**` block in the
target leaf, byte for byte. Every relative link in a Becomes is already written as it resolves from
its target leaf (`../../../` climbs from the leaf's directory to the repository root), so write it
as it stands, with its fragment, if any, unchanged. After each pair, run the doc-set search
[A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)
requires, and report each hit; edit no leaf the entry does not target.

**Rendered definitions do not change.** No package touches `devpro/definitions/`,
`devpro/families/`, `devpro/harnesses/` or `devpro/clauses.py`, so no package runs
`just render-diff` or `just retake-reference`.

**No version bump.** `devpro/__init__.py` holds `__version__ = "0.20.1"` and
`git tag --sort=-v:refname | head -1` answers `v0.20.0`: this release cycle has bumped once already
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

**How the fixture gates the conversions.** The `logged` fixture fails a test only on a `warning`,
`error` or `fatal` record in its log file. A module writes records only once it is converted to the
logging layer. So L1 lands the layer and the fixture with the suite green, and each conversion
package after it adds the `logged.expect` calls its own conversion makes necessary, in the same
commit.

**Usage errors stay argparse's.** A `parser.error(...)` call in verb code
(`git grep -n 'parser.error' -- devpro` → `devpro/dicing/cli.py:46`, `devpro/doccheck/cli.py:103`,
`:111`, `:119`, `devpro/doccheck/ticketedit.py:110`, `:112`, `:114`) stays as it is: argparse prints
its usage line and message, which the [Logging](ACTIVE_DESIGN.md#logging) leaf places outside the
layer ("argparse, for its own help, usage and `--version` text"). The usage errors a verb prints
itself, such as the profiler's `error: <message>`, are converted at `ERROR`.

**Interim state of the documents.** L1 lands SPEC's output levels and the Logging leaf, which state
that every printed line has a level and that no module under `devpro/` calls `print`. Until L5 lands,
the modules L2 to L5 convert still print directly. No check reads that claim until L5, which adds
it to `just lint`: flake8-print's T201 over `devpro/`, and a search for direct stream writes.

**Battery cost.** `just test` takes about 6 s: pytest over `tests/` and `devtools/tests/` (180
tests, 0.8 s at drafting), then bun, `check-links` and `check-wheel`. `just lint` takes about 2 s.
`just sweep-python` takes under 1 s. The document checks take about 1 s each. Each executor reports
the measured time beside each run, and pytest's own `N passed in X.XXs` line.

**Rules for every package.**

- **Verification is proportionate.** Reading the edited file is the default check. A test runs only
  where an edit's correctness is genuinely in doubt, and then as one `just test` run (about 6 s),
  to its own log. The done-line runs once, at the package's end, never between edits.
- **Levels come from SPEC.** Each converted line takes the level SPEC's output levels paragraph
  ([Package and Command](PROJECT_DOCS/SPEC/package-and-command.md), as L1 lands it) assigns. Its
  text stays exactly as it is.
- **Expected messages come from the test's own stated expected output.** A `logged.expect` names
  text the test already asserts, or its SPEC leaf states. A line read from the run's output
  qualifies only after the test has asserted it against its own tables, as the Shared behaviors
  **TEST:** part directs for `test_reassembly_reports_the_first_difference`.
- **A failing test this package does not state it changes is a Blocker.** Report the test, the
  record or assertion it failed on, and what the code printed. Do not edit code or the test to make
  it pass. One exception, in L2's `logged.expect` additions only: where a test would pin one of two
  messages SPEC states for the same fault, both truthful, the test accepts either exact message.
  Correct it in place, as
  `logged.expect(level, {first, second})`, and report the correction under Verification. It is not
  a Blocker.
- **A test that cannot be written as its entry designs it is a Blocker.** Do not redesign it.
- **The real `ACTIVE_*` files stay untouched.** Record
  `shasum ACTIVE_DESIGN.md ACTIVE_PLAN.md ACTIVE_PLAN_STATUS.md` at the package's start, before any
  recipe run, and again after the done-line run. The two outputs match. Report both.
- **Recipe output goes to a log.** Each runner recipe writes to `.devpro-temp/<ID>-<target>.log`.
- **The status document is not yours.** No package edits `ACTIVE_PLAN_STATUS.md`. Scratch goes under
  `.devpro-temp/` only.
- **Commits.** A package that reports no Blocker closes in one commit that carries its work and its
  own paths. A package that reports a Blocker commits nothing and leaves its edits in place. The
  commit has a body and the attribution line from the development skill's *Commits and pull
  requests*.
- **Dispatch.** Every brief opens with `devpro-dispatch: <ID>`. Its description opens with
  `[<ID>] `.

## Order

Every package shares one build: `just test` runs pytest over all of `tests/`, and `just lint`
covers `tests/`, `devpro/` and `devtools/`. So packages run serially, in table order.

L1 lays down the layer, the `logged` fixture and `main`'s wiring. L2 to L5 each convert one part of
`devpro/` to the layer. L2 runs first among them because the dicing and check tests are the suite's
only users of `run_verb`, and its conversion is the one that makes the existing tests produce
records. L6 reviews the shipped packages. L7 drafts L6's findings into items under *Post-plan
burndown*.

No package adds a CONVENTIONS rule. L5 corrects one leaf's description of the lint recipe, which
its lint change would otherwise make false. The `logged` fixture already fails every test that leaves a
`warning`-and-above record undeclared, so a house rule stating that tests declare them would restate
a guarantee a tool already gives.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| L1 | The logging layer, the `logged` fixture and `main`'s wiring | shipped | expert | first |
| L2 | The dicing and check verbs log through the layer | shipped | expert | after L1 lands |
| L3 | The profiler logs through the layer | shipped | mechanical | after L2 lands |
| L4 | The dashboard and the board log through the layer | shipped | mechanical | after L3 lands |
| L5 | The install, the preflight and the command's own lines log through the layer | shipped | expert | after L4 lands |
| L6 | Post-plan review of L1 to L5 | persistent | expert | after L5 lands |
| L7 | Post-plan burndown: draft L6's items | persistent | expert | after L6 lands |

## L1 — The logging layer, the `logged` fixture and `main`'s wiring

**Agent.** `devpro:python-coder`.

**Implements**

- [Package and Command](ACTIVE_DESIGN.md#package-and-command), the SPEC pair.
- [ARCHITECTURE entry point](ACTIVE_DESIGN.md#architecture-entry-point), the pair, and
  [Logging](ACTIVE_DESIGN.md#logging), the new leaf `PROJECT_DOCS/ARCHITECTURE/logging.md`, written
  as the fenced block's content, byte for byte.
- [Package and Command](ACTIVE_DESIGN.md#package-and-command-1), the Code delta entry: its
  `**CODE:**` part, and these tests of its `**TEST:**` part: `test_reconcile`,
  `test_console_routes_by_level`, `test_held_records_reach_no_handler` and
  `test_escaping_exception_is_fatal`. Its other two tests are L2's:
  `test_log_tees_every_printed_line` asserts that `check-links`'s breach and summary are records,
  and `test_unwritable_log_is_reported_once` fails on a message repeated per record. Both need
  `check-links`'s lines to be records, which they become only when L2 converts `devpro/dicing/`.

**Scope.**

- `devpro/log.py`: new. `configure()`, `console_to_stderr()` and `held()`, with the console handler
  and the JSON-lines file handler, as the Logging leaf states. The console handler writes through
  the stream it looks up, never through `print`: L5 enables flake8-print's T201 over `devpro/`.
- `devpro/cli.py`: `main` calls `log.configure()` before `parser.parse_args`. It catches an exception
  escaping `_run`, other than `SystemExit` and `KeyboardInterrupt`, logs `fatal: <failure>` at
  `CRITICAL` with the exception attached, and exits 1. Its `InputError`/`OSError` branch logs
  `error: <message>` at `ERROR` and still exits 2. `main`'s docstring (Fact 1) says the branch logs
  `error: <msg>` at `ERROR`, and that an escaping exception logs `fatal: <failure>` and exits 1.
  The module docstring loses its second paragraph. The module's other `print` calls are L5's.
- `tests/conftest.py`: new. It holds `run_verb`, moved unchanged from `tests/dicing/conftest.py`, and
  the `logged` fixture, with `autouse`, as the Logging leaf's Tests bullet states: it calls
  `log.configure()` at setup.
- `tests/dicing/conftest.py`: deleted. It holds `run_verb` alone.
- `tests/logcheck.py`: new. `reconcile(records, expectations)`.
- `tests/test_logcheck.py` and `tests/test_log.py`: new, holding the four tests.
  `test_escaping_exception_is_fatal` calls `monkeypatch.chdir(tmp_path)` before its `run_verb`, a
  setup step added to the designed test so `.` is the test's empty directory (Fact 5).
- `PROJECT_DOCS/SPEC/package-and-command.md`, `PROJECT_DOCS/ARCHITECTURE/entry-point.md`: the pairs.
- `PROJECT_DOCS/ARCHITECTURE/logging.md`: new.

**Facts.**

1. `main` today. `sed -n 254,262p devpro/cli.py` → `parser = build_parser()`,
   `args = parser.parse_args(argv)`, then `_run` inside `try`, and
   `except (InputError, OSError) as exc:` → `print(f"error: {exc}", file=sys.stderr)` and
   `sys.exit(2)`. `sed -n 255p devpro/cli.py` →
   ``"""Run the verb. An InputError or OSError prints `error: <msg>` on stderr and exits 2."""``.
2. The docstring paragraph to remove. `sed -n 3,4p devpro/cli.py` →
   ``The report is `print`: a short-lived CLI whose exit code is its contract, where`` /
   `a logging setup would be a second reporting regime.`
3. `run_verb`'s users. `git grep -l 'run_verb' -- tests devtools` → `tests/dicing/conftest.py` and
   the six `tests/dicing/test_*.py` modules other than `test_check_design_parts.py`. Each takes it as
   a fixture by name, so a fixture in `tests/conftest.py` reaches them unchanged; no test module
   edits.
4. No existing test reaches `main`'s `error:` branch.
   `git grep -n -E '"error: |error: \{' -- tests` → nothing. No existing test produces a record
   after this package, so the suite stays green with the fixture in place.
5. The fatal test's verb walks its current directory. `_refuse_unreadable` in
   `devpro/dicing/cli.py:16` reads every markdown file under `check-links`'s roots before the
   patched `check_markdown_links` is reached, so `run_verb(["check-links", "."])` run from this
   repository's root reads this repository.
6. The new leaf's text. `sed -n '153,210p' ACTIVE_DESIGN.md | shasum` →
   `9669cbfbc56666be8105d3186266d327111e22b9`. `PROJECT_DOCS/ARCHITECTURE/logging.md` does not
   exist (`ls` → `No such file or directory`).
7. The doc-set searches for the replaced text.
   ``git grep -l -F 'report is `print`' -- PROJECT_DOCS devpro tests`` → `devpro/cli.py` alone,
   which this package edits.

**Done-line.** Run once, at the package's end:

- `just test` passes. It runs the link check, which confirms the entry point's new link.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict:
  one idea, or not.
- `shasum PROJECT_DOCS/ARCHITECTURE/logging.md` → `9669cbfbc56666be8105d3186266d327111e22b9`.
- `just dev-check-design-deltas-applied` reads `landed: 2, pending: 5, drifted: 0, conflicting: 0,
  problems: 0` and exits 1. Its `pending:` lines name `shared-behaviors.md`, `shipped-files.md`,
  `dice.md`, `section-references.md` and `renders-and-copies.md`, which L2, L3 and L5 apply.

**Commit.** `devpro/log.py`, `devpro/cli.py`, `tests/conftest.py`, `tests/dicing/conftest.py` (its
deletion), `tests/logcheck.py`, `tests/test_logcheck.py`, `tests/test_log.py`,
`PROJECT_DOCS/SPEC/package-and-command.md`, `PROJECT_DOCS/ARCHITECTURE/entry-point.md` and
`PROJECT_DOCS/ARCHITECTURE/logging.md`.

## L2 — The dicing and check verbs log through the layer

**Agent.** `devpro:python-coder`.

**Precondition.** L1 is `landed`.

**Implements**

- [Shared behaviors](ACTIVE_DESIGN.md#shared-behaviors), [dice](ACTIVE_DESIGN.md#dice) and
  [Section references](ACTIVE_DESIGN.md#section-references): the three SPEC pairs.
- [Shared behaviors](ACTIVE_DESIGN.md#shared-behaviors-1): its `**CODE:**` part and its `**TEST:**`
  part, the `test_reassembly_reports_the_first_difference` change included.
- [dice](ACTIVE_DESIGN.md#dice-1) and [Section references](ACTIVE_DESIGN.md#section-references-1):
  their `**CODE:**` parts, which converting `devpro/dicing/split.py`'s two lines at `INFO` carries
  out, and their `**TEST:**` parts, the changes to `test_dice_writes_each_form` and
  `test_section_references_link_their_sections`.
- [Package and Command](ACTIVE_DESIGN.md#package-and-command-1): its tests
  `test_log_tees_every_printed_line` and `test_unwritable_log_is_reported_once`, added to
  `tests/test_log.py`.

**Scope.**

- Every `print` under `devpro/dicing/` and `devpro/doccheck/` becomes a logger call through
  `logging.getLogger(__name__)`, at the level the Shared behaviors Code delta entry gives its class
  of line. A multi-line text, such as reassembly's first-difference report
  (`devpro/dicing/reassemble.py:88`), is logged one call per line.
- The stream parameters these modules thread only to print are removed, with every caller updated,
  along with the `TextIO` imports and `sys.stdout`/`sys.stderr` bindings that served only them. The
  two `reconfigure(encoding="utf-8", errors="surrogateescape")` loops in `devpro/dicing/cli.py` and
  `devpro/doccheck/cli.py` stay.
- `devpro/dicing/dicedoc.py:356`, in `_restored`, plans the restored document with
  `plan_sections(whole, err=io.StringIO(), deepest=deepest)`, discarding its reports on purpose.
  It becomes `plan_sections(whole, deepest=deepest)` inside `with log.held():`, and the held records
  are dropped, so it still prints nothing.
- `tests/dicing/*.py`: the `logged.expect` additions the Shared behaviors `**TEST:**` part directs,
  and the three named test changes.
- `tests/test_log.py`: `test_log_tees_every_printed_line` and
  `test_unwritable_log_is_reported_once`.
- `PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md`,
  `PROJECT_DOCS/SPEC/dicing-and-checks/dice.md`,
  `PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md`: the pairs.

**Facts.**

1. The lines to convert.
   `git grep -c -E '(^|[^a-z_.])print\(' -- devpro/dicing devpro/doccheck` →
   `dicing/cli.py:2`, `dicing/dicedoc.py:14`, `dicing/linkcheck.py:4`, `dicing/outline.py:3`,
   `dicing/reassemble.py:5`, `dicing/split.py:3`, `dicing/treecheck.py:6`,
   `doccheck/plancheck.py:8`, `doccheck/ticketedit.py:5`. After the package the same command
   answers nothing.
2. The signatures that lose a stream parameter, and every file that names them
   (`git grep -l -w '<name>' -- devpro tests devtools`):
   - `_refuse_unreadable`, `_Check`, `_run_check` → `devpro/dicing/cli.py`.
   - `_warn_duplicate_numbers`, `_out_ready`, `_refusals`, `_head_refusals`, `_walk`, `_restored`,
     `_write_check`, `_self_check`, `_reproduced` → `devpro/dicing/dicedoc.py`.
   - `_plan` and `_document` → `devpro/dicing/dicedoc.py`, `devpro/kanban/server.py` and
     `tests/dicing/test_check_plan.py`. The last two define unrelated symbols of the same name
     (`git grep -n -w -e _plan -e _document -- devpro/kanban/server.py tests/dicing/test_check_plan.py`
     → `self._plan`, `def _document(root, url_path)` and a test helper `def _plan(`), which this
     package does not touch.
   - `dice` and `undice` → `git grep -l -E '(^|[^_a-z])(un)?dice\(' -- devpro tests devtools` →
     `devpro/dicing/cli.py` and `devpro/dicing/dicedoc.py`.
   - `write_tree` → `devpro/dicing/dicedoc.py`, `devpro/dicing/split.py`.
   - `plan_sections` → `devpro/dicing/dicedoc.py`, `devpro/dicing/outline.py`,
     `devpro/dicing/reassemble.py`, `tests/dicing/test_dicing.py`.
   - `_split_headings` → `devpro/dicing/outline.py`.
   - `check_reassembly` → `devpro/dicing/dicedoc.py`, `devpro/dicing/reassemble.py`,
     `tests/dicing/test_dicing.py`.
   - `check_links` → `devpro/dicing/dicedoc.py`, `devpro/dicing/linkcheck.py`.
   - `check_markdown_links` → `devpro/dicing/cli.py`, `devpro/dicing/linkcheck.py`.
   - `check_tree` → `devpro/dicing/treecheck.py`; `check_trees` → `devpro/dicing/cli.py`,
     `devpro/dicing/treecheck.py`.
   - `check_plan`, `check_design`, `check_roadmap` → `devpro/doccheck/cli.py`,
     `devpro/doccheck/plancheck.py`; `_check` → `devpro/doccheck/plancheck.py`.
3. The only test calling these functions directly. `sed -n 1215,1220p tests/dicing/test_dicing.py`
   → `plan_sections(lines, err=io.StringIO())` and
   `check_reassembly(sections, lines, tree, out=out, err=err)`, in
   `test_reassembly_reports_the_first_difference`.
4. The moved lines. `sed -n 119,121p devpro/dicing/split.py` → `print(f"=== {_written_kind(s)} {written}", file=err)`
   and `print(f"refs linked: …", file=err)`. Their tests read them from stderr:
   `tests/dicing/test_dicing.py:947` (`… in err.splitlines()`) and `:1045-1047` (`for line in
   err.splitlines()` matching `=== (?:volume head|section) (.+)`). No other test or recipe reads them:
   `git grep -l -e 'refs linked' -e 'volume head' -- tests devtools justfile` →
   `tests/dicing/test_dicing.py` alone.
5. The doc-set searches for the replaced text.
   `git grep -l -F 'diagnostics, warnings and failure details' -- PROJECT_DOCS` →
   `PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md`.
   `git grep -l -e 'refs linked' -e 'volume head' -- PROJECT_DOCS` →
   `PROJECT_DOCS/SPEC/dicing-and-checks/dice.md` and
   `PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/section-references.md`. Read each hit after
   the pairs land for a statement that still puts these lines on stderr.

**The run that finds the tests to change.** After converting the code and making the three named
test changes, and before adding any other `logged.expect`, run
`just test > .devpro-temp/L2-test-find.log 2>&1`. Each test that fails on an unconsumed record is
one the Shared behaviors `**TEST:**` part changes; add its expectations as that part directs. A
test whose unconsumed record is not a line it already asserts or produces by design is a Blocker:
report the test and the record, and give it no expectation. Report the list of tests the run named.
Report each SPEC-stated stderr line that the output levels place as neither `warning` nor `error`
and that you logged at `WARNING`, as the Shared behaviors Code delta entry directs.

**The real-tree runs.** `just test-undice-spec`, `just test-undice-architecture` and
`just test-undice-conventions` each undice one `PROJECT_DOCS/` volume and run `undice`'s
self-check, through `_restored`'s held planning. Each run writes both streams to one log
(`> <log> 2>&1`). Before
editing, run each of the three to `.devpro-temp/L2-<target>-before.log`; as part of the done-line,
run each again to `.devpro-temp/L2-<target>-after.log`. Each after-run exits as its before-run
did. The architecture and conventions logs are byte-identical (`cmp`). The spec log differs only
in `links checked:`, one higher, for the link the Shared behaviors Becomes adds. Report both exits
of each.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- The three real-tree after-runs above.
- `just dev-check-design-deltas-applied` reads `landed: 5, pending: 2, drifted: 0, conflicting: 0,
  problems: 0` and exits 1. Its `pending:` lines name `shipped-files.md` and
  `renders-and-copies.md`, which L3 and L5 apply.

**Commit.** The changed files under `devpro/dicing/`, `devpro/doccheck/` and `tests/dicing/`,
`tests/test_log.py`, and the three SPEC leaves.

## L3 — The profiler logs through the layer

**Agent.** `devpro:python-coder`.

**Precondition.** L2 is `landed`.

**Implements**

- [Shipped files](ACTIVE_DESIGN.md#shipped-files): the SPEC pair.
- [Shipped files](ACTIVE_DESIGN.md#shipped-files-1): its `**CODE:**` part, and its `**TEST:**`
  part, `test_failed_capture_is_named_on_stderr` and the deletion of `test_placeholder`.

**Scope.** Every edit, with the level each line takes:

- `devpro/profiler/cli.py`, `run`:
  - `log.console_to_stderr()` is called before `capture`, `gate` and `report` are dispatched;
    `silent_stdout()` stays where it is.
  - `capture`'s `except Exception: pass` becomes `except Exception as error:` logging
    `capture: {type(error).__name__}: {error}: nothing recorded` at `ERROR`; the subcommand still
    returns 0.
  - `report: {error!r}: nothing reported` (`:91`): `ERROR`, text unchanged.
  - `refused: the dispatch gate failed, not the brief: …` (`:102-106`): `ERROR`, text unchanged.
  - `print(refusal, file=sys.stderr)` (`:110`): `ERROR`.
  - `tree(...)`'s output (`:115`) and `init(...)`'s (`:118`): `INFO`, one call per line of the text.
  - `error: {error}` (`:121`): `ERROR`.
  - `USAGE` (`:123`): `INFO`, one call per line.
  - `silent_stdout`'s docstring, which names `print(..., file=sys.stdout)` as what takes the null
    device, names the console handler instead, which looks up `sys.stdout` at each record.
- `devpro/profiler/capture.py`:
  - `no header line, so no note for the call …` (`:164`): `WARNING`, a finding about the payload the
    capture examined, which it proceeds past.
  - `cannot write the note for …` (`:179`): `ERROR`.
  - `cannot stamp the session at …` (`:298`): `ERROR`, a failure the capture caught.
- `devpro/profiler/report.py`: `report` loses its `stderr` parameter, and its five lines (`:34`,
  `:38`, `:47`, `:50`, `:55`) log at `ERROR`, text unchanged. Its caller, `devpro/profiler/cli.py:89`,
  drops `stderr=sys.stderr`.
- `tests/profiler/test_profiler.py`: `test_placeholder` deleted, the new test added.
- `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`: the pair.

**Facts.**

1. The lines. `git grep -n -E '(^|[^a-z_.])print\(' -- devpro/profiler` → `capture.py:164`, `:179`,
   `:298`; `cli.py:50` (the docstring), `:91`, `:102`, `:110`, `:115`, `:118`, `:121`, `:123`;
   `report.py:34`, `:38`, `:47`, `:50`, `:55`. After the package it answers nothing.
2. `report`'s signature and every caller. `sed -n 26p devpro/profiler/report.py` →
   `def report(argv: list[str], text: str, *, stderr: TextIO, taken_at: str) -> None:`.
   `git grep -n -F 'report(rest' -- devpro tests devtools` → `devpro/profiler/cli.py:89` alone;
   `git grep -l -F 'from .report import report' -- devpro` → `devpro/profiler/cli.py`.
3. The capture's swallow. `sed -n 74,79p devpro/profiler/cli.py` → `silent_stdout()`, then
   `capture(rest[0] if rest else "unknown", read_stdin())` under `try`, and `except Exception:` /
   `pass`.
4. The test's patch point. `run` imports `capture` inside its body (`from .capture import capture`,
   `devpro/profiler/cli.py:60`), so patching `devpro.profiler.capture.capture` before `run_verb`
   reaches it.
5. The placeholder. `cat tests/profiler/test_profiler.py` → `def test_placeholder() -> None:` /
   `assert True`.
6. The doc-set search. `git grep -l -F 'the failure named on stderr' -- PROJECT_DOCS` →
   `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` alone. Its other occurrence there, line
   116's statement of the never-block contract, stays true.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- `just dev-check-design-deltas-applied` reads `landed: 6, pending: 1, drifted: 0, conflicting: 0,
  problems: 0` and exits 1. Its one `pending:` line names `renders-and-copies.md`, which L5 applies.

**Commit.** `devpro/profiler/cli.py`, `devpro/profiler/capture.py`, `devpro/profiler/report.py`,
`tests/profiler/test_profiler.py` and `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`.

## L4 — The dashboard and the board log through the layer

**Agent.** `devpro:python-coder`.

**Precondition.** L3 is `landed`.

**Implements** [kanban](ACTIVE_DESIGN.md#kanban): its `**CODE:**` part. Its `**TEST:**` part is
none: no existing test is expected to break, which the done-line run confirms. It also overrides
`DashboardServer.handle_error`'s fallback, which the user decided at plan review and no design
entry carries.

**Scope.** Every edit, with the level each line takes:

- `devpro/dashboard/server.py`:
  - `DashboardServer.__init__` loses its `stderr` parameter and `self._stderr`, and passes none to
    `KanbanServer` (`:157`).
  - `cannot write: {file}` (`:247`) and `cannot remove: {file}` (`:260`): `ERROR`.
  - `serve` (`:403`) constructs `DashboardServer` without `stderr=sys.stderr`, and the URL line
    (`:408`) logs at `INFO`.
  - `_Handler.log_message` (`:284`) logs `format % args` at `DEBUG`; its docstring says so.
  - `DashboardServer.handle_error` (`:262`, Fact 5) keeps its `ConnectionError` pass. In place of
    `super().handle_error(...)`, which writes a traceback straight to stderr, it logs
    `Exception occurred during processing of request from {client_address}`, socketserver's own
    text, at `ERROR` with the exception attached. SPEC makes a failure a verb catches and reports an
    `error`, and the Logging leaf has no module write to `sys.stderr`. Its docstring says so.
  - The `TextIO` import goes where nothing else uses it.
- `devpro/kanban/server.py`:
  - `KanbanServer.__init__` loses its `stderr` parameter and `self._stderr`.
  - `cannot read: {path}` (`:402`): `ERROR`.
  - Its handler's `log_message` (`:485`) logs `format % args` at `DEBUG`; its docstring says so.
  - The `TextIO` import goes where nothing else uses it.

**Facts.**

1. The lines. `git grep -n -E '(^|[^a-z_.])print\(' -- devpro/dashboard devpro/kanban` →
   `devpro/dashboard/server.py:247`, `:260`, `:408`, `devpro/kanban/server.py:402`. After the package
   it answers nothing.
2. Every reference to the two constructors. `git grep -l -w 'DashboardServer' -- devpro tests devtools`
   → `devpro/dashboard/server.py`. `git grep -l -w 'KanbanServer' -- devpro tests devtools` →
   `devpro/dashboard/server.py`, `devpro/kanban/server.py`.
   `git grep -n -F 'stderr' -- devpro/dashboard/server.py devpro/kanban/server.py` → the
   constructors' parameters and assignments, `:157`, `:247`, `:260`, `:403`, `:402`, and three
   docstring and comment lines (`dashboard/server.py:240`, `kanban/server.py:231`, `:312`) that say
   "named on stderr", which stay true.
3. `log_message` today. `git grep -n -A1 'def log_message' -- devpro` →
   `devpro/dashboard/server.py:284` and `devpro/kanban/server.py:485`, each with the docstring
   `Nothing is written per request.` and no body.
4. No test covers the servers. `cat tests/dashboard/test_dashboard.py` → `test_placeholder` alone.
5. The one `handle_error`. `git grep -n 'def handle_error' -- devpro` →
   `devpro/dashboard/server.py:262` alone. `class KanbanServer:` (`devpro/kanban/server.py:212`) is
   not a socketserver, so the board has none.
6. The kanban CODE part's `error: <message>` at `ERROR` is `main`'s `InputError` branch, which L1
   converts. ``git grep -n -F 'error:' -- 'devpro/dashboard/*.py' 'devpro/kanban/*.py'`` →
   `devpro/dashboard/server.py:134` (a docstring) and `:367` (`def _fail(self, error: …)`); neither
   is a print.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.

**Commit.** `devpro/dashboard/server.py` and `devpro/kanban/server.py`.

## L5 — The install, the preflight and the command's own lines log through the layer

**Agent.** `devpro:python-coder`.

**Precondition.** L4 is `landed`.

**Implements**

- [Renders and copies](ACTIVE_DESIGN.md#renders-and-copies): the ARCHITECTURE pair.
- [Logging](ACTIVE_DESIGN.md#logging-1): its `**CODE:**` part. Its `**TEST:**` part is none: no
  existing test is expected to break, which the done-line run confirms.
- The lint gate for the layer, which the user decided at plan review and no design entry carries:
  the Scope's last bullet.

**Scope.**

- `devpro/cli.py`: the `tuning:` line (`:162`), the two `wrote` lines (`:184`, `:232`) and the
  `harness` verb's value (`:251`) log at `INFO`.
- `devpro/install/install_base.py`: `report_left_alone` logs its message at `WARNING`; its signature
  stays, and its docstring no longer says the preflight discards stdout.
- `devpro/install/agents_file.py`: `write.left` (`:293`) at `WARNING`; `unchanged`, `wrote` and
  `removed the devpro block` (`:295`, `:303`, `:306`, `:415`) at `INFO`.
- `devpro/install/install.py`: `:625` to `:650`, the install report, the version lines, the
  verbose `wrote` lines, the store-migration lines and the reload rule, at `INFO`.
- `devpro/install/runner_file.py`: `:62`, `:211`, `:224` at `INFO`.
- `devpro/preflight.py`:
  - `preflight` runs `install(scratch_bases)` inside `log.held()` in place of its
    `redirect_stdout`/`redirect_stderr` pair, then logs each held record at `DEBUG` with its message
    as it stands.
  - `Difference.reports` holds the held `WARNING`-and-above records, each with its level and its
    message with each scratch base replaced by the real one. Its form is yours; it carries the level.
  - `_print_reports` logs each at its own level. The up-to-date and dry-run lines (`:304`, `:310`,
    `:318`, `:320`) log at `INFO`.
  - `preflight`'s and `run_preflighted`'s docstrings say the run is held, not redirected.
- `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`: the pair.
- The lint gate for the layer, so the Logging leaf's no-`print` claim has a check:
  - `pyproject.toml`: `[dependency-groups] dev` gains `flake8-print` with a compatible-release
    specifier on its current release. Confirm the release from the registry (the venv's pip, e.g.
    `.venv/bin/python -m pip index versions flake8-print`) and name it in your report; `5.0.0` at
    drafting (Fact 8).
  - `justfile`: flake8-print reports T201 under `devpro/` only. A new justfile variable beside
    `FLAKE8_IGNORE` holds the per-file ignore for `tests/` and `devtools/`, and both the `lint`
    recipe and `format-python` pass it as `--per-file-ignores`: `format-python`'s flake8 runs with
    the plugin installed too, over `devtools/`, which prints (Fact 9).
    `devtools/scripts/format-python.sh` takes it from the environment, as it takes `FLAKE8_IGNORE`.
    Neither `devpro/__init__.py` (it calls `sys.stderr.write`) nor `devpro/log.py` calls `print`,
    so `devpro/` takes no per-file exemption.
  - `justfile`, `lint`: one more step,
    `git grep -n -E '\b(sys\.)?std(out|err)\.write\(' -- 'devpro/**.py' ':!devpro/__init__.py' ':!devpro/log.py'`,
    which fails the lint on any match and prints the matches. It matches nothing at drafting
    (Fact 10). The comment and `[doc]` line above `lint` name both additions.
  - `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md`: its
    sentence "`flake8`'s live rule set is the justfile's `FLAKE8_IGNORE`, its ignore list the whole
    of what the check leaves out" is false once a per-file ignore exists. Rewrite that sentence and
    the one after it to name both variables as the whole of what the check leaves out, and add the
    stream-write search to the leaf's list of what `lint` runs. Change nothing else in the leaf.
    Search `PROJECT_DOCS/` for `FLAKE8_IGNORE` and for `[dependency-groups]`, read each hit, and
    correct any statement the change makes false; report each hit with its verdict.

**Facts.**

1. The lines. `git grep -c -E '(^|[^a-z_.])print\(' -- devpro/cli.py devpro/install devpro/preflight.py`
   → `devpro/cli.py:4` once L1 has landed (`:5` at drafting, the fifth being `main`'s), and
   `install/agents_file.py:5`, `install/install.py:6`, `install/install_base.py:1`,
   `install/runner_file.py:3`, `preflight.py:5`.
2. The preflight's redirect. `sed -n 169,178p devpro/preflight.py` → `stderr = io.StringIO()`,
   `with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):`,
   `install(scratch_bases)`, and `reports = tuple(_in_real_terms(line, …) for line in
   stderr.getvalue().splitlines())`.
3. `Difference.reports` and every reference. `sed -n 33p devpro/preflight.py` →
   `reports: tuple[str, ...]`. `git grep -l -w 'Difference' -- devpro tests devtools` →
   `devpro/preflight.py`. `git grep -n -F '.reports' -- devpro tests devtools` →
   `devpro/preflight.py:325`. `git grep -n -F 'reports=' -- devpro tests devtools` →
   `devpro/preflight.py:188`, `:229`.
4. `report_left_alone`'s callers keep their calls.
   `git grep -l -w 'report_left_alone' -- devpro tests devtools` → `devpro/install/install.py`,
   `devpro/install/install_base.py`, `devpro/install/runner_file.py`.
5. No test runs the install. `cat tests/install/test_install.py` → `test_placeholder` alone.
6. The doc-set search. `git grep -l -F 'Its stdout, the write log, is discarded' -- PROJECT_DOCS` →
   `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`. Also search for the rule in its other
   form: `git grep -n -e 'redirect' -e 'captures and prints again' -- PROJECT_DOCS/ARCHITECTURE`,
   and read each hit.
7. The flake8 invocations. `git grep -n -F 'FLAKE8_IGNORE' -- justfile devtools` →
   `justfile:210` (the variable), `:215` (`format-python`), `:228` (`lint`) and
   `devtools/scripts/format-python.sh`, which runs `flake8 --ignore="${FLAKE8_IGNORE}"`.
   `git grep -l -F 'FLAKE8_IGNORE' -- PROJECT_DOCS` →
   `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md`.
8. flake8-print on PyPI: 5.0.0, released 2022-04-30, MIT, requiring `flake8>=3.0` and
   `pycodestyle` (both already in the venv through `flake8`), about 835,000 downloads a month at
   drafting.
9. Prints outside `devpro/`. `git grep -l -E '(^|[^a-z_.])print\(' -- tests devtools` names
   modules under `devtools/` (`devtools/render_diff.py`, `devtools/dupe_sweep/report.py` among
   them), so T201 without the per-file ignore fails both `lint` and `format-python`.
10. The stream-write search today.
    `git grep -n -E '\b(sys\.)?std(out|err)\.write\(' -- 'devpro/**.py' ':!devpro/__init__.py' ':!devpro/log.py'`
    → nothing, exit 1.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes, with flake8-print installed in the venv and its T201 and the stream-write
  search among its steps.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- `just dev-check-design-deltas-applied` reads `landed: 7, pending: 0` and exits 0.
- `git grep -n -E '(^|[^a-z_.])print\(|sys\.std(out|err)\.write' -- 'devpro/*.py'` → exactly
  `devpro/__init__.py:71` (the Python-version refusal, outside the layer),
  `devpro/clauses.py:383` (definition text that names `print()`), and any lines in
  `devpro/log.py` where its console handler writes to the stream it looks up. Report each
  `devpro/log.py` line; none of them is a `print` call.

**Commit.** `devpro/cli.py`, the changed files under `devpro/install/`, `devpro/preflight.py`,
`pyproject.toml`, `justfile`, `devtools/scripts/format-python.sh`,
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`, the CONVENTIONS leaf
`a-lint-recipe-is-read-only.md`, and any leaf the `FLAKE8_IGNORE` and `[dependency-groups]`
searches corrected.

## L6 — Post-plan review of L1 to L5

- **Reviewers.** These are the post-plan reviewers for what L1 to L5 changed substantively:
  - `devpro:python-coder`: `devpro/log.py`, the conversions under `devpro/`, and the tests in
    `tests/conftest.py`, `tests/logcheck.py`, `tests/test_logcheck.py`, `tests/test_log.py`,
    `tests/profiler/test_profiler.py` and the changed `tests/dicing/` modules;
  - `devpro:architect`: the structure of the layer — one configuration point, the stream parameters
    removed, `held()` used by the preflight and by `undice`'s restored-document planning — and the
    new Logging leaf's claims about the code;
  - `devpro:shell-dsl-coder`: L5's `lint` and `format-python` recipe changes in `justfile`, and
    `devtools/scripts/format-python.sh`;
  - `devpro:prompt-engineer`: L5's rewrite of
    `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md`, and any
    leaf its searches corrected, the only project document text not taken from the design.

  No README or human-facing guide changes, so there is no `devpro:tech-writer` seat. The other
  project document changes are the design's accepted text, applied verbatim and verified by
  `check-design --deltas-applied` and, for the new leaf, its hash. Each reviewer gets the project documents and the design, not this
  plan, and writes their own review under `.devpro-temp/`. The session synthesizes the reviews into
  `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes L1 to L5 landed, judged against the project documents and fitness for
  purpose.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just dev-check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp'` is taken before the reviewers are dispatched
    and again when they return, and the two outputs match.
- **Commit.** `ACTIVE_PLAN_REVIEW.md`, with L6's status row, which the session writes.

## Post-plan burndown

### L7 — Post-plan burndown: draft L6's items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
