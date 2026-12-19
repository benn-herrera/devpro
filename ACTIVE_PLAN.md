# Active plan — Centralized logging

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), accepted. Each package cites the entries it implements
by their heading's anchor; the plan does not restate them. A package that implements a SPEC or
ARCHITECTURE delta entry applies it verbatim. A Code delta entry's `**CODE:**` part is its package's
code scope, and the package writes the tests its `**TEST:**` part designs, as that part designs them,
and no others.

The design repeats several headings across its sections, so its anchors carry suffixes: the SPEC
delta's entries are `#package-and-command`, `#shared-behaviors`, `#shipped-files`, `#dice`,
`#section-references` and `#kanban`; the ARCHITECTURE delta's are `#architecture-entry-point`,
`#logging`, `#renders-and-copies` and `#serving`; the Code delta's are `#package-and-command-1`,
`#shared-behaviors-1`, `#dice-1`, `#section-references-1`, `#shipped-files-1`, `#kanban-1`,
`#logging-1` and `#serving-1`.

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
- **Post-plan burndown items.** An item under *Post-plan burndown* also follows that section's
  opening, which adds to these rules and changes some of them.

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
| L8 | The profiler's non-hook subcommands print on stdout | shipped | mechanical | after L7 lands |
| L9 | The lint's stream-write search matches on this host | persistent | mechanical | after L8 lands |
| L10 | A console stream whose write fails is written no more | shipped | expert | after L9 lands |
| L11 | A dashboard request failure is one `error` line | shipped | mechanical | after L10 lands |
| L12 | Held records are logged again whatever the install does | shipped | mechanical | after L11 lands |
| L13 | Three corrections to the logging tests | persistent | mechanical | after L12 lands |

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

**Implements** [kanban](ACTIVE_DESIGN.md#kanban-1): its `**CODE:**` part. Its `**TEST:**` part is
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

L8 to L13 are drafted from `ACTIVE_PLAN_REVIEW.md`, one per root-cause group: L8 from R1 and R8's
second note, L9 from R2 and R3, L10 from R4 and R8's first note, L11 from R5, L12 from R6 and L13
from R7. R8's third note, in `devpro/profiler/capture.py`, is drafted into no item, because no item
touches that file. The review's *Seen, outside this plan's changes* items are not burndown work.
Every `file:line` in these items is HEAD `694946c9`'s. An item that runs after another may find
lines moved; the quoted text and the named symbol are the locators.

The Kickoff's rules hold for every item, with these additions and changes:

- **Test entries.** L11 implements design entries, which its **Implements** line cites. The other
  items fix code against SPEC and ARCHITECTURE as they stand, and no design entry covers those
  fixes. So each of them states its test entry under **Tests**, in the form of a Code delta entry's
  `**TEST:**` part. The item writes those tests and no others.
- **Line text.** The Kickoff's rule that a converted line's "text stays exactly as it is" holds,
  except for the lines an item gives new text.
- **Document corrections.** An item that corrects a project document gives the passage as it
  stands and what it becomes. Write the Becomes over the As-it-stands, byte for byte, then run the
  doc-set search the item names and report each hit. L10 and L12 correct
  `PROJECT_DOCS/ARCHITECTURE/logging.md` this way, not through a design entry.
- **The design's pairs.** `just dev-check-design-deltas-applied` reads
  `pairs: 9, landed: 7, pending: 2` and exits 1 until L11 applies the kanban and Serving pairs. No
  item before L11 runs it.
- **Battery cost.** `just test` takes about 6 s, of which pytest's 193 tests take about 0.95 s.
  `just lint` takes about 1.5 s and `just sweep-python` under 1 s. Each document check takes about
  0.2 s.

### L7 — Post-plan burndown: draft L6's items

### L8 — The profiler's non-hook subcommands print on stdout

**Agent.** `devpro:python-coder`.

**Finding.** R1 and R8's second note in `ACTIVE_PLAN_REVIEW.md`. `run` calls
`log.console_to_stderr()` before it dispatches on the subcommand. So `tree`, `init` and the usage
text print their `info` lines on stderr. SPEC's output levels
([Package and Command](PROJECT_DOCS/SPEC/package-and-command.md)) send `info` to stdout except
under the three hook subcommands. Separately, `report`'s failure line and the gate's own-failure
line show the failure as its repr, where `capture` and `fatal` use the `<failure>` form.

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.** `devpro/profiler/cli.py`, `run`:

- The `log.console_to_stderr()` call (`:82`) moves into the `capture`, `report` and `gate`
  branches, as each branch's first statement. `tree`, `init`, the `error: <message>` line and the
  usage text keep the default routing.
- `report: %r: nothing reported` (`:104`) becomes `report: <failure>: nothing reported`. Here
  `<failure>` is the error's type name, `: ` and its text, formed as `capture`'s line forms it
  (`:91`).
- The gate's own-failure line (`:115` to `:119`) names the failure in the same `<failure>` form in
  place of `%r`. The rest of its text stays.

`tests/profiler/test_profiler.py` gains the test below.

**Facts.**

1. The call. `sed -n 82p devpro/profiler/cli.py` → `    log.console_to_stderr()`, which comes
   before `if command == "capture":` (`:86`).
2. Every caller. `git grep -n 'console_to_stderr' -- devpro tests` → `devpro/log.py:121` (the
   definition), `devpro/profiler/cli.py:82` and `tests/test_log.py:98`. The signature does not
   change.
3. The two failure forms. `sed -n 91p devpro/profiler/cli.py` →
   `_logger.error("capture: %s: %s: nothing recorded", type(error).__name__, error)`.
   `sed -n 104p devpro/profiler/cli.py` → `_logger.error("report: %r: nothing reported", error)`.
4. Nothing pins the two failure lines.
   `git grep -n -e 'nothing reported' -e 'dispatch gate failed' -- PROJECT_DOCS tests` → nothing,
   exit 1.
5. The usage. `sed -n 55p devpro/profiler/hooks.py` → `USAGE = """Usage:`. `run` logs it through
   `_info_lines(USAGE)` (`:136`) and returns 0 where no subcommand is given (`:137`).
6. `init` in a test. `sed -n 179,229p devpro/profiler/hooks.py` → `init` finds the repository as the
   nearest directory holding a `.git` (`git_root`, `devpro/profiler/values.py:173`), refuses one
   inside `PACKAGE_ROOT` (`devpro/identity.py:18`, the `devpro/` package directory, which
   `tmp_path` is not under), reads `.claude/settings.json` only where it exists, and writes the
   skill and that file under the repository.

**Tests.**

- New, integration, `tests/profiler/test_profiler.py::test_non_hook_output_prints_on_stdout`,
  parametrized over two runs: the usage, and `init`.
  - **Shows:** outside the three hook subcommands, `info` lines go to stdout, as SPEC's output
    levels state.
  - **Setup:** the usage case is `run_verb(["profiler"])`. The `init` case makes `tmp_path / ".git"`
    a directory, calls `monkeypatch.chdir(tmp_path)`, then `run_verb(["profiler", "init",
    "claude"])`; `init` writes only under `tmp_path` and reads no settings file there, since none
    exists. Nothing is faked.
  - **Oracle:** SPEC's output levels. The usage case's expected text is read from
    `devpro.profiler.hooks.USAGE`, one line per line, never copied by hand.
  - **Asserts:** the usage case: exit 0, stdout is each line of `USAGE` followed by a newline, and
    stderr is `""`. The `init` case: exit 0, stdout is not empty, and stderr is `""`; it does not
    pin `init`'s wording.
  - **Fails on:** `console_to_stderr()` called before the dispatch for every subcommand, which is
    today's code and prints both on stderr; the routing set anywhere on the path `tree` and `init`
    share, with the usage alone special-cased to stdout.
- Not tested: whether each hook branch calls `console_to_stderr()`. No hook branch logs at `INFO`
  today, so no run shows that routing, and `test_console_routes_by_level` covers
  `console_to_stderr()` itself. Nor are the two failure lines' forms tested: no SPEC statement
  names either line, so a test of their wording would pin form.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.

**Commit.** One commit: `devpro/profiler/cli.py` and `tests/profiler/test_profiler.py`.

### L9 — The lint's stream-write search matches on this host

**Agent.** `devpro:shell-dsl-coder`.

**Finding.** R2 and R3 in `ACTIVE_PLAN_REVIEW.md`. The `lint` recipe's stream-write search relies on
`\b`. macOS `git grep -E` reads POSIX ERE, which has no `\b`, so the search never matches and the
step always passes. The step also skips untracked files and opens git's pager on a terminal. It
reports git's own failure as a stream write found. Its pathspec recurses only under git's default
pathspec matching. The CONVENTIONS leaf
[A lint recipe is read-only](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md)
misnames which variable a flake8 code goes in. Its "The checker caches" sentence now reads as
flake8, though the checker is mypy. Its list of what `lint` runs omits `lint-runner-typescript`, the
check of the tests' TypeScript, which `lint` depends on. The justfile comment above `lint` puts mypy's cache at the
root, which `pyproject.toml` does not.

**Lifetime.** persistent. **Rating.** mechanical.

**Scope.**

- `devtools/scripts/_lint-stream-writes.sh`: new, mode `100755`, with this text exactly:

  ```bash
  #!/usr/bin/env bash
  # `_lint-stream-writes`' body. Fails on a direct `stdout`/`stderr` write under `devpro/` outside the
  # logging layer (`devpro/log.py`) and the Python-version refusal (`devpro/__init__.py`), which runs
  # before the layer can load. The search is textual: `stdout.write(` or `stderr.write(` with no
  # letter, digit or underscore before it, in tracked and untracked files alike. macOS git reads `-E`
  # as POSIX ERE, which has no `\b`, so the boundary is a bracket class.
  set -euo pipefail
  : "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
  cd "${PROJECT_ROOT}"
  status=0
  git --no-pager grep --untracked -n -E '(^|[^[:alnum:]_])std(out|err)\.write\(' \
    -- ':(glob)devpro/**/*.py' ':!devpro/__init__.py' ':!devpro/log.py' || status=$?
  case "${status}" in
    1) exit 0 ;;
    0) printf '%s\n' "error: a direct stream write under devpro/ above; log through devpro/log.py" >&2 ;;
    *) printf '%s\n' "error: git grep failed (exit ${status}); the stream-write search did not run" >&2 ;;
  esac
  exit 1
  ```

- `justfile`:
  - A new private recipe directly after `_lint-shell`, with its note above it:

    ```just
    # A direct `stdout`/`stderr` write under `devpro/` fails the lint; the script states the search.
    _lint-stream-writes:
        @PROJECT_ROOT="{{PROJECT_ROOT}}" ./devtools/scripts/_lint-stream-writes.sh
    ```

  - `lint`'s dependency list (`:230`) becomes
    `lint: _venv _lint-shell _lint-stream-writes _lint-typescript lint-runner-typescript`.
  - `lint`'s last body line (`:235`, the `git grep -n -E '\b(sys\.)?std(out|err)\.write\('` step)
    is deleted.
  - The comment above `lint`, from `:224` to `:228`:

    **As it stands:**

    ```
    # its strict mode over the package and the dev tool, then a search for direct `stdout`/`stderr`
    # writes under `devpro/` outside the logging layer and the Python-version refusal, which fails on
    # any match and prints it. mypy writes its cache to `.mypy_cache/` at the
    # repository root — gitignored, a run artifact and never a check input. A reviewer runs this one,
    # and `format-python` is what fixes what it reports.
    ```

    **Becomes:**

    ```
    # its strict mode over the package and the dev tool, then `_lint-stream-writes`, which fails on a
    # direct `stdout`/`stderr` write under `devpro/` and prints it. mypy writes its cache to
    # `.devpro-temp/.mypy_cache`, as `pyproject.toml` sets — a run artifact and never a check input. A
    # reviewer runs this one, and `format-python` is what fixes what it reports.
    ```

- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md`:

  **As it stands:**

  ```markdown
  installs the declarations it reads and emits nothing, with a second `bunx tsc -p devtools/tsconfig.json
  --noEmit` over the repository's own dev tool, `devtools/screenshot.ts`, a file checked though it does
  not ship, and mypy in its strict mode over `devpro/` and `devtools/`, configured in `pyproject.toml`,
  its arguments the gate's paths — `tests/` stays outside them; a checker release changes what the
  gate reports only with a change to the group line, the pin being the record as the other tools' are.
  Last, a `git grep` for direct `stdout`/`stderr` writes under `devpro/` outside `devpro/log.py` and
  `devpro/__init__.py` fails the lint on any match.
  `flake8`'s live rule set is the justfile's `FLAKE8_IGNORE` and `FLAKE8_PER_FILE_IGNORES`, its ignore
  list and its per-path ignores together the whole of what the check leaves out; a rule added to
  either or dropped is that line's change, and nothing else states which codes the lint reports. The checker caches its analysis under the scratch directory and writes no
  source.
  ```

  **Becomes:**

  ```markdown
  installs the declarations it reads and emits nothing, with a second `bunx tsc -p devtools/tsconfig.json
  --noEmit` over the repository's own dev tool, `devtools/screenshot.ts`, a file checked though it does
  not ship, and a third, `bunx tsc -p tests/tsconfig.json --noEmit`, over the tests' TypeScript, which
  no other program compiles, and mypy in its strict mode over `devpro/` and `devtools/`, configured
  in `pyproject.toml`, its arguments the gate's paths — `tests/` stays outside them; a checker
  release changes what the gate reports only with a change to the group line, the pin being the
  record as the other tools' are.
  Last, a search of the tracked and untracked `.py` files under `devpro/`, outside `devpro/log.py`
  and `devpro/__init__.py`, for the text `stdout.write(` or `stderr.write(` with no letter, digit or
  underscore before it fails the lint on any match and prints the matches; the search's own failure
  fails the lint too.
  `flake8`'s live rule set is the justfile's `FLAKE8_IGNORE` and `FLAKE8_PER_FILE_IGNORES`, its ignore
  list and its per-path ignores together the whole of what the check leaves out. A code ignored
  everywhere is a change to `FLAKE8_IGNORE`, and a code ignored under some paths alone is a change
  to `FLAKE8_PER_FILE_IGNORES`; nothing else states which codes the lint reports. mypy caches its
  analysis under the scratch directory, as `pyproject.toml`'s `cache_dir` sets, and writes no
  source.
  ```

**Facts.**

1. The step today. `sed -n 235p justfile` → `@git grep -n -E '\b(sys\.)?std(out|err)\.write\(' …`.
   It finds nothing on this host:
   `git grep -n -E '\b(sys\.)?std(out|err)\.write\(' -- 'devpro/**.py'` → nothing, exit 1.
2. The new pattern matches. With only `devpro/log.py` excluded,
   `git --no-pager grep --untracked -n -E '(^|[^[:alnum:]_])std(out|err)\.write\(' -- ':(glob)devpro/**/*.py' ':!devpro/log.py'`
   → `devpro/__init__.py:71:    sys.stderr.write("error: devpro needs Python 3.11 …`, exit 0.
   With `':!devpro/__init__.py'` added, as the script runs it → nothing, exit 1.
3. The precedent. The `_render-slot` recipe (`justfile:140` to `:141`) runs
   `devtools/scripts/_render-slot.sh` with an env prefix. `git ls-files -s devtools/scripts/_render-slot.sh`
   → mode `100755`.
4. The cache. `sed -n 60p pyproject.toml` → `cache_dir = ".devpro-temp/.mypy_cache"`.
5. `_lint-shell` checks tracked scripts alone. `sed -n 240p justfile` →
   `@git ls-files -z '*.sh' | xargs -0 shellcheck`. So stage the new script
   (`git add devtools/scripts/_lint-stream-writes.sh`) before the done-line run, and shellcheck
   reads it.
6. The doc-set search. `git grep -n -e 'stream write' -e 'mypy_cache' -e 'direct `stdout`' -- PROJECT_DOCS justfile`
   → the leaf's line 11 and `justfile:224`, `:226`, `:229` and `:235`. Read each hit after the
   edits. The `[doc]` string at `:229` ("no print or stream write in the package") stays true.
7. The TypeScript checks. `sed -n 230p justfile` →
   `lint: _venv _lint-shell _lint-typescript lint-runner-typescript`. `sed -n 247,256p justfile` →
   `_lint-typescript` runs `bunx tsc --noEmit` and `bunx tsc -p devtools/tsconfig.json --noEmit`,
   and `lint-runner-typescript` runs `bunx tsc -p tests/tsconfig.json --noEmit`, whose note says
   that without it "the tests' TypeScript compiles nowhere". The leaf names the first two alone.

**Tests.** None. The step's own run over the real tree is its case
([A repository-wide check runs a real-tree case](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-repository-wide-check-runs-a-real-tree-case.md)).
Fact 2 is the record that the pattern matches on this host. No probe goes under `devpro/`.

**Done-line.** Run once, at the package's end, with the new script staged:

- `just lint` passes, with `_lint-stream-writes` and shellcheck over the new script among its steps.
- `just test` passes. It runs the link check over the changed leaf.

**Commit.** One commit: `justfile`, `devtools/scripts/_lint-stream-writes.sh` and
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-lint-recipe-is-read-only.md`.

### L10 — A console stream whose write fails is written no more

**Agent.** `devpro:python-coder`.

**Finding.** R4 and R8's first note in `ACTIVE_PLAN_REVIEW.md`. `_ConsoleHandler.emit` passes a
failed write, `BrokenPipeError` included, to `handleError`. That prints a `--- Logging error ---`
traceback for every later record: `devpro dice <a 3000-section document> | head -1` left 3002 such
blocks on stderr. SPEC's output levels put no traceback on a line that is not `fatal`. The
Logging leaf's File bullet already gives the standard answer for a failed write: stop writing
there, and never print `handleError`'s traceback. Separately, a log call whose arguments do not
match its format fails differently with `DEVPRO_LOG` set and unset, against SPEC's "What the
command prints is the same with `DEVPRO_LOG` set or unset". No such call exists today.

**Lifetime.** shipped. **Rating.** expert.

**Scope.**

- `devpro/log.py`, `_ConsoleHandler`:
  - `emit` catches a failed write or flush of the stream it looked up: `OSError`, and `ValueError`,
    which a closed file raises. That stream is written no more for the run: the handler keeps the
    streams that failed and skips them. Where the failed stream has a file descriptor, that
    descriptor is pointed at the null device, as the Python documentation's note on SIGPIPE in the
    `signal` module does. Then the interpreter's flush of the stream at exit prints nothing either.
    Nothing is printed about the failure, and `handleError` is never called. The other stream is
    still written.
  - Formatting stays outside the catch. A record whose message cannot be formatted from its
    arguments raises from the logging call. The console handler runs first, so the run fails the
    same way whether `DEVPRO_LOG` is set or not, and `main` reports it as `fatal`.
  - The class docstring states both.
- `tests/test_log.py`: the three tests below.
- `PROJECT_DOCS/ARCHITECTURE/logging.md`, the Console bullet:

  **As it stands:**

  ```markdown
  - **Console.** One handler formats a record as its bare message. It writes `INFO` to stdout and
    `WARNING` and above to stderr, writes nothing for `DEBUG`, and flushes after each record. It
    looks up `sys.stdout` and `sys.stderr` at each record, never at configuration, so pytest's capture
    and any `contextlib` redirect receive the lines. `log.console_to_stderr()` sends `INFO` to stderr
    as well, until the next `configure()`, which restores the default routing. The profiler verb's
    dispatch calls it before running `capture`, `gate` or `report`.
  ```

  **Becomes:**

  ```markdown
  - **Console.** One handler formats a record as its bare message. It writes `INFO` to stdout and
    `WARNING` and above to stderr, writes nothing for `DEBUG`, and flushes after each record. It
    looks up `sys.stdout` and `sys.stderr` at each record, never at configuration, so pytest's capture
    and any `contextlib` redirect receive the lines. `log.console_to_stderr()` sends `INFO` to stderr
    as well, until the next `configure()`, which restores the default routing. The profiler verb's
    dispatch calls it before running `capture`, `gate` or `report`, and for no other subcommand. A
    stream whose write or flush fails, as a pipe's does once its reader has closed it, is written no
    more for the run, and nothing is printed about it, then or as the run exits; the other stream is
    still written. The standard `Handler.handleError` traceback is never printed. A record whose
    message cannot be formatted from its arguments raises from the logging call, as a failure of
    devpro itself, whether `DEVPRO_LOG` is set or not.
  ```

**Facts.**

1. The handler today. `sed -n 34,41p devpro/log.py` → `emit`, whose `try` holds the format, the
   write and the flush, and whose `except Exception:` calls `self.handleError(record)`.
2. The file handler. `sed -n 77p devpro/log.py` → `"message": record.getMessage(),`, outside its
   `try`, which catches `OSError` alone (`:84`). It is unchanged.
3. Every reference to the class. `git grep -n '_ConsoleHandler' -- devpro tests` →
   `devpro/log.py:24`, `:109` and `:124`. No signature changes.
4. A child run imports the checkout. `sed -n 11,15p devtools/scripts/test.sh` → `export TMPDIR=…`
   and `PYTHONPATH="${PROJECT_ROOT}" "${VENV_PYTHON}" -m pytest`, so a child started as
   `sys.executable -m devpro` inherits both. `ls devpro/__main__.py` → the file exists.
5. No test starts a process yet. `git grep -l subprocess -- tests devtools/tests` → nothing,
   exit 1. The closed-stdout test is the suite's first: the exit flush happens only as a process
   ends, which no in-process run reaches.
6. The doc-set search. `git grep -n -e 'handleError' -e 'closed pipe' -e 'BrokenPipe' -- PROJECT_DOCS`
   → `PROJECT_DOCS/ARCHITECTURE/logging.md:38`, the File bullet, which stays true.

**Tests.**

- New, unit (the `devpro/log.py` interface), `tests/test_log.py::test_failed_stream_is_written_no_more`.
  - **Shows:** a stream whose write fails is written no more and nothing is printed about it,
    while the other stream is still written (the Console bullet as corrected).
  - **Setup:** under the `logged` fixture's configuration, inside
    `contextlib.redirect_stdout(stream)`, `stream` an `io.StringIO` subclass whose `write` counts
    its calls and raises `BrokenPipeError`; its `fileno()` raises `io.UnsupportedOperation`, as a
    real stream without a descriptor does. Through `logging.getLogger("devpro.test")`, `info`
    "one", `warning` "two" and `info` "three" are logged. The test states
    `logged.expect("warning", "two")`.
  - **Oracle:** the corrected Console bullet, and SPEC's output levels, which put no traceback on
    a `warning`.
  - **Asserts:** the failing stream's `write` was called once. Stderr, read through `capsys`, is
    exactly `two` and its newline. The log holds all three records.
  - **Fails on:** `handleError`'s traceback on stderr, which is today's code; the whole handler
    silenced, which loses the warning; the failed stream written again.
- New, integration, `tests/test_log.py::test_closed_stdout_prints_nothing`.
  - **Shows:** a run whose stdout is a pipe with no reader prints nothing on stderr, goes on to the
    end, and exits as it would otherwise.
  - **Setup:** `tmp_path` holds `d.md`, a level-1 heading and two level-2 sections. An `os.pipe()`
    has its read end closed at once. `subprocess.run([sys.executable, "-m", "devpro", "dice",
    "d.md", "--out", "tree"], cwd=tmp_path, stdin=subprocess.DEVNULL, stdout=<the write end>,
    stderr=subprocess.PIPE, text=True, timeout=60)` runs. The pipe's ends are opened and closed in
    a `try`/`finally`, so a `TimeoutExpired` leaks no descriptor. The child inherits the fixture's
    `DEVPRO_LOG`. Nothing is faked.
  - **Oracle:** the corrected Console bullet; SPEC's output levels; SPEC dice's lines on stdout,
    the last of them its `links checked:` summary.
  - **Asserts:** exit 0 and empty stderr. The run's last stdout line, the `links checked:` summary,
    has its `info` record in the log, so the run kept logging to the end after stdout failed.
  - **Facts:** the run costs about 0.05 s (measured). The child imports `devpro` only through the
    absolute `PYTHONPATH` that `test.sh` exports.
  - **Fails on:** today's `handleError` flood; the interpreter's `Exception ignored … BrokenPipeError`
    line at exit, where the stream is skipped but its descriptor is left on the pipe; today's exit
    120 from the interpreter's failed exit flush; the run stopped at the failed write.
- New, unit (the `devpro/log.py` interface), `tests/test_log.py::test_unformattable_record_raises`,
  parametrized over `DEVPRO_LOG` set and unset.
  - **Shows:** a record whose message cannot be formatted raises from the logging call, the same
    with `DEVPRO_LOG` set or unset (the Console bullet as corrected, and SPEC's "the same with
    `DEVPRO_LOG` set or unset").
  - **Setup:** for the unset case, `monkeypatch.delenv(log.LOG_PATH_VARIABLE)` then
    `log.configure()`. For the set case, the fixture's configuration. Then
    `logging.getLogger("devpro.test").info("%s %s", "one")` runs inside `pytest.raises(TypeError)`.
  - **Oracle:** the corrected Console bullet.
  - **Asserts:** `TypeError` is raised, and stderr, read through `capsys`, is empty.
  - **Fails on:** today's console handler, which passes the failure to `handleError`. That prints
    `--- Logging error ---` in both cases and raises nothing where `DEVPRO_LOG` is unset.
- Not tested: a failed write on stderr itself. It follows the same path as stdout, and making
  pytest's stderr fail would hide the test's own report.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.

**Commit.** One commit: `devpro/log.py`, `tests/test_log.py` and
`PROJECT_DOCS/ARCHITECTURE/logging.md`.

### L11 — A dashboard request failure is one `error` line

**Agent.** `devpro:python-coder`.

**Finding.** R5 in `ACTIVE_PLAN_REVIEW.md`. `DashboardServer.handle_error` logs a caught request
failure at `ERROR` with the exception attached. So the console prints a traceback and the log's
record carries `traceback`, which SPEC puts on a `fatal` record alone. The kanban leaf names
neither that line nor the two `.devpro-temp/.dashboard.url` lines. `serving.md` still says
"anything else gets the default traceback". `serve` passes the URL to the logger as its format
string. The review's fix also names the Logging leaf's Servers bullet. That bullet stays as it is:
it states the request lines' `DEBUG` level, which stays true, and the request-failure line is
stated in `serving.md` and the kanban leaf, so a third statement would be a second home.

**Implements**

- [kanban](ACTIVE_DESIGN.md#kanban), the SPEC pair, and [Serving](ACTIVE_DESIGN.md#serving), the
  ARCHITECTURE pair.
- [Serving](ACTIVE_DESIGN.md#serving-1), the Code delta entry: its `**CODE:**` part and its
  `**TEST:**` part.

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.**

- `devpro/dashboard/server.py`: `DashboardServer.handle_error`, its body and docstring, and
  `serve`'s URL line.
- `tests/dashboard/test_dashboard.py`: `test_placeholder` deleted, the new test added.
- `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md` and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md`: the pairs.

**Facts.**

1. The handler. `sed -n 264,269p devpro/dashboard/server.py` → `def handle_error(self, request:
   Any, client_address: Any) -> None:`, its docstring, `error = sys.exc_info()[1]`, and
   `_logger.error("Exception occurred during processing of request from %s", client_address,
   exc_info=error)` under `if not isinstance(error, ConnectionError):`.
2. The one `handle_error`. `git grep -n 'def handle_error' -- devpro` →
   `devpro/dashboard/server.py:264` alone. No signature changes.
3. The URL line. `sed -n 412p devpro/dashboard/server.py` → `        _logger.info(server.url)`.
4. Construction in a test. `DashboardServer.__init__` binds `HOST` at the given port and builds
   `KanbanServer(root, after=self)`. `_take_over` (`:104`) returns `None` where
   `<root>/.devpro-temp/.dashboard.url` cannot be read, so an empty `tmp_path` posts nothing.
5. The test file. `cat tests/dashboard/test_dashboard.py` → `test_placeholder` alone.
6. The doc-set searches. `git grep -n -F 'default traceback' -- PROJECT_DOCS` →
   `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md:145` alone, the pair's target.
   `git grep -n -F 'Exception occurred' -- devpro PROJECT_DOCS` → `devpro/dashboard/server.py:269`
   alone. `git grep -n -F 'dashboard.url' -- PROJECT_DOCS/SPEC` →
   `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md:31` alone. Run each again after the pairs
   land and read each hit.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.
- `just dev-check-design-deltas-applied` reads `pairs: 9, landed: 9, pending: 0, drifted: 0,
  conflicting: 0, problems: 0` and exits 0.

**Commit.** One commit: `devpro/dashboard/server.py`, `tests/dashboard/test_dashboard.py`,
`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md` and
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md`.

### L12 — Held records are logged again whatever the install does

**Agent.** `devpro:python-coder`.

**Finding.** R6 in `ACTIVE_PLAN_REVIEW.md`. `preflight` logs the held records again at `DEBUG` only
after a run that returns. A refusal or a crash raises first, so its records are lost, against the
Logging leaf's Held records bullet. The records it logs again carry `devpro.preflight` as their
`source`, not the source that produced them. The leaf does not state `held()`'s second use, in
`undice`, or that it serves single-threaded code alone. `renders-and-copies.md:182` still calls
the shadow report a "stderr line".

**Lifetime.** shipped. **Rating.** mechanical.

**Scope.**

- `devpro/preflight.py`, `preflight`:
  - `held` is bound to an empty `list[logging.LogRecord]` before the `try` that holds
    `with log.held() as held:`.
  - The loop that logs the held records again moves into a `finally` on that `try`. So it runs
    whether `install` returns, raises an `InputError` or `OSError` (converted as now) or raises
    anything else.
  - Each held record is logged again at `DEBUG` through `logging.getLogger(record.name)`, its own
    source, with `"%s"` and `record.getMessage()`, as now.
  - The `reports` computation stays after the `try`, reached only when `install` returns.
  - In the docstring, "each is logged again at `DEBUG` as it stands" becomes "each is logged again
    at `DEBUG` as it stands, under its own source, whether the run returns or raises".
- `tests/install/test_install.py`: `test_placeholder` deleted, the new test added.
- `PROJECT_DOCS/ARCHITECTURE/logging.md`, the Held records bullet:

  **As it stands:**

  ```markdown
  - **Held records.** `log.held()` is a context in which the `devpro` logger's records reach neither
    the console nor the file: they are kept, each with its level, and the context yields them. The
    preflight runs the install into its scratch copy inside it, in place of its stream redirects. It
    then logs each held record at `DEBUG`, with its message as it stands, so the log keeps the scratch
    run's sequence and the console never shows it. It also logs each held `WARNING`-and-above record
    again at that record's own level, with each scratch base replaced by the real one, on the
    outcomes that print the reports today.
  ```

  **Becomes:**

  ```markdown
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
  ```

- `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`:

  **As it stands:**

  ```markdown
  and its stderr line reaches the up-to-date and dry-run outcomes. `Harness.reload_rule`, where
  ```

  **Becomes:**

  ```markdown
  and its `WARNING` record reaches the up-to-date and dry-run outcomes. `Harness.reload_rule`, where
  ```

**Facts.**

1. The run today. `sed -n 172,180p devpro/preflight.py` → the `try`, `_copy_managed(…)`,
   `before = …`, `with log.held() as held:`, `install(scratch_bases)`, the
   `except (InputError, OSError) as exc:` that raises `InputError`, and after the `try`,
   `for record in held:` / `_logger.debug("%s", record.getMessage())`.
2. Every caller. `git grep -n -F 'preflight(' -- devpro tests devtools` →
   `devpro/preflight.py:152` (the definition) and `:308` (`run_preflighted`). The signature does
   not change.
3. The swap. `sed -n 143,154p devpro/log.py` → `held()` removes the `devpro` logger's handlers,
   adds its holding handler, and restores them in its `finally`.
4. `undice`'s use. `sed -n 351,352p devpro/dicing/dicedoc.py` → `with log.held():` and
   `links, _ = plan_sections(whole, deepest=deepest)`.
5. The test file. `cat tests/install/test_install.py` → `test_placeholder` alone.
6. The doc-set search. `git grep -n -F 'stderr line' -- PROJECT_DOCS/ARCHITECTURE` →
   `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:182` alone.
   `git grep -n -e 'held()' -e 'held records' -- PROJECT_DOCS` →
   `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:150` and
   `PROJECT_DOCS/ARCHITECTURE/logging.md:26`. Run both again after the edits and read each hit.

**Tests.**

- New, unit (the `preflight` interface),
  `tests/install/test_install.py::test_held_records_are_logged_again_under_their_source`,
  parametrized over how the install ends: it returns; it raises `InputError("refused")`; it raises
  `RuntimeError("boom")`.
  - **Shows:** every held record is logged again at `DEBUG`, with its message as it stands and its
    own `source`, whether the install returned or raised (the Held records bullet as corrected).
  - **Setup:** `tmp_path / "target"` is a directory, and `managed` is `[(target, [])]`. The
    `install` argument, the preflight's own parameter, is a function that logs `warning`
    `left alone: x` through `logging.getLogger("devpro.test")` and then ends as the case says.
    Nothing else is faked.
  - **Oracle:** the corrected Held records bullet.
  - **Asserts:** `preflight` returns, raises `InputError`, or raises `RuntimeError`, as the case
    says. The log holds exactly one record whose message is `left alone: x`, at level `debug`, with
    `source` `devpro.test`. The test states no `logged.expect`, so a held warning that reached the
    log at its own level fails the test at teardown.
  - **Fails on:** logging the records again only after the `try`, which is today's code and loses
    the record in both raising cases; logging them through the preflight's own logger, which is
    today's code and gives `source` `devpro.preflight`.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.
- `just sweep-python` runs. Report each candidate pair that touches a changed file, with a verdict.

**Commit.** One commit: `devpro/preflight.py`, `tests/install/test_install.py`,
`PROJECT_DOCS/ARCHITECTURE/logging.md` and
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md`.

### L13 — Three corrections to the logging tests

**Agent.** `devpro:python-coder`.

**Finding.** R7 in `ACTIVE_PLAN_REVIEW.md`. First, no row of `test_reconcile` tells a maximum
matching from first-fit. Second, `test_diced_design_breaches_follow_document_order`'s second run
expects every stderr line at `error` after only an `any()` check, so it absorbs any extra error
line. Third, two `tests/test_log.py` tests call `log.configure()` again after the autouse fixture
has.

**Lifetime.** persistent. **Rating.** mechanical.

**Scope.**

- `tests/test_logcheck.py`: `test_reconcile` gains one row.
- `tests/dicing/test_check_design.py`: `test_diced_design_breaches_follow_document_order`, its
  second run's assertions and expectations.
- `tests/test_log.py`: `test_console_routes_by_level` and `test_held_records_reach_no_handler` each
  lose their first line, `log.configure()`.

**Facts.**

1. The rows. `sed -n 19,44p tests/test_logcheck.py` → eight `pytest.param` rows, ids
   `unexpected-warning` to `order-ignored`, none with two expectations that compete for one record.
2. The second run. `sed -n 389,392p tests/dicing/test_check_design.py` → `assert status == 2`,
   `assert any(line.startswith("cannot read: ") and line.endswith("gone.md") …)`, then a loop that
   expects every stderr line at `error`.
3. The calls. `git grep -n 'log.configure()' -- tests/test_log.py` → `:79` and `:115`, the first
   lines of the two tests. `sed -n 18p tests/conftest.py` → `    log.configure()`, in the autouse
   `logged` fixture.

**Tests.**

- Changes `tests/test_logcheck.py::test_reconcile`: a new row, id `maximum-matching`. Its records
  are `warning` `a` and `warning` `b`, its expectations `warning` `{a, b}` then `warning` `{a}`, and
  it expects no unconsumed record and no unmet expectation.
  - **Shows:** each expectation consumes one record, and the pairing leaves nothing unmet where a
    pairing exists (the Logging leaf's Tests bullet; `reconcile`'s docstring).
  - **Oracle:** worked by hand: `{a, b}` takes `b` and `{a}` takes `a`.
  - **Fails on:** first-fit, which gives `{a, b}` the record `a`, leaving `{a}` unmet and `b`
    unconsumed.
- Changes `tests/dicing/test_check_design.py::test_diced_design_breaches_follow_document_order`:
  after `assert status == 2`, stderr is exactly one line, which opens with `cannot read: ` and ends
  with `gone.md`. The test states one `logged.expect("error", <that line>)`. The `any()` and the
  loop go.
  - **Shows:** a Contents link to a file that cannot be read is the one `cannot read: <file>` line,
    exit 2 (SPEC [check-design](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md), Exit status).
  - **Oracle:** that paragraph.
  - **Fails on:** a second error line beside it, which today's loop accepts as expected.
- Changes `tests/test_log.py::test_console_routes_by_level` and
  `tests/test_log.py::test_held_records_reach_no_handler`: the redundant `log.configure()` goes.
  Their assertions stay, and both still pass, which the done-line run confirms.

**Done-line.** Run once, at the package's end:

- `just test` passes.
- `just lint` passes.

**Commit.** One commit: `tests/test_logcheck.py`, `tests/dicing/test_check_design.py` and
`tests/test_log.py`.
