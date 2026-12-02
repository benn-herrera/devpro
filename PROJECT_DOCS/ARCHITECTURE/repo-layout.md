# Repo Layout

```
PROJECT_DOCS/           the contract trees — THESIS, SPEC, ARCHITECTURE, CONVENTIONS — as small leaf files, one `entry-point.md` per volume; the root `THESIS.md`, `SPEC.md`, `ARCHITECTURE.md` and `CONVENTIONS.md` are pointers to them, not sources; checked by `just check-links`
agent-sandboxing/       setup for running a coding agent as an unprivileged local user — never installed
images/                 the images README.md shows — never installed and not package data; checked by `just check-links` through README's links
pyproject.toml          the package's build configuration — setuptools, the version read from `devpro.__version__`, the package-data globs, the `devpro` console script (Packaging)
dist/                   gitignored build product — what `just build` writes: the wheel and sdist; created on demand
rendered/               gitignored build product — this repo's own rendered tree, one slot per rendering, each holding one slot project (`rendered/<slug>/devpro/`), and the four `reference*` slots, one per harness plus gemma, `render-diff` compares against (justfile RENDERED_DIR); created on demand
homebrew-tap/           gitignored hosted clone — the tap this project's formula lives in (`Formula/devpro.rb`), cloned beside this repository by `just tap-repo` and updated by `just tap-update` (Homebrew Delivery); never installed and not package data
devpro/                 the generator package, run as python3 -m devpro — definitions as Python values rendered into a named output root; the package docstring lists its modules
  components.py         the definition selection: the member lists of the optional components (`kbase`), the required set being every discovered definition no component names, with `ships(name)` (Rendering, Harnesses and families); which definitions ship is SPEC.md, Deployed Surfaces, Plugins (CONVENTIONS.md, Plugin membership has one home)
  kb-tools/             shipped package, owned by `kbase` and so delivered only with the kbase component — the runner snippets (kb.just, kb.mk) a project install writes the consuming project's include line for, which run `kbase` from `PATH`; nothing importable; installed under <install-dir>/skills/kbase/kb-tools/, inside the kbase skill's own directory (KB_TOOLS_DIR, devpro/install/install_base.py)
  preflight.py          the install preflight — the unchanged install run into a scratch copy of the paths it manages and compared with the real paths, behind the up-to-date report and `--dry-run` (Install, Renders and copies)
  profiler/             the absorbed activity profiler — the harness-profiler project's capture, tree, page render and committed-hook wiring as devpro code, run as the `profiler` verb's `capture`, `gate`, `report`, `tree` and `init`, its records served by the `dashboard` verb's profiler view (Harness profiler); importable Python, standard library only, carrying `view.html` and the decoration's `deco.js` as the package data its render and the dashboard's pages read (Packaging), its stores and the install migration devpro/install/install.py calls (`stores.py`), beside the committed-hook wiring in `hooks.py`, and the dashboard's address in `address.py` — the file a serving dashboard writes its URL to and the board panel's routes a bridge posts to — which the harness bridges and the dashboard's server both import; it ships no harness resource, its commands running the tree's own wrapper (Harness profiler)
  dashboard/            the dashboard verb and devpro's one loopback server — `cli.py` the verb's argparse surface, `server.py` the server on `127.0.0.1`, the `/` redirect to `/board/`, the `/profiler/` and `/page/<session-id>` routes of the profiler view, the `/api/state` endpoint the nav's deco polls on every view, the `/board/` and `/api/*` routes it hands to the board panel, and the one host guard and reply both panels' handlers share; the rendering is neither file's, the profiler view `devpro/profiler/pages/`' index and session pages as they stand and the board panel `devpro/kanban`'s (Harness profiler); importable Python, standard library only. Its project root is `dashboard_root`'s walk, the check verbs' `planform.find_project_root`'s deliberate twin: the walk is repeated rather than shared, so the dashboard's root walk calls nothing of the check seam; through its board panel the dashboard loads `doccheck/`'s model, and runs none of the check verbs. The two differ where their callers do: `find_project_root` answers None where no `.git` sits above, and the check verbs refuse; `dashboard_root` falls back to the directory named — or the directory the command runs in — and serves it
  dicing/               the absorbed dicing package — the docdicer project's dicer and its tree and link checks as devpro code, run as devpro's dicing verbs, `check-links` and `check-tree` among them (Dicing and Checks); importable Python, the absorbed project's contract documents carried into Dicing and Checks, its tests joining the devpro test surface
  doccheck/             the workflow documents' validation — `planform.py` the model of the plan, design and roadmap forms, `plancheck.py` the check verbs' implementation, `cli.py` the `check-plan`, `check-design` and `check-roadmap` verbs' argparse and dispatch (Packaging); importable Python
  kanban/               the board, the dashboard's board panel — it presents the document set `doccheck/`'s model reads and validates nothing itself; importable Python, its assets (kanban/assets/) package data (Packaging)
  runner-snippets/      shipped in the devpro tools package, delivered by every install — the runner snippets (devpro.just, devpro.mk) a project install writes the consuming project's include line for, which run devpro through the installation's wrapper, `tools/devpro.sh`; nothing importable; installed under <install-dir>/tools/runner-snippets/ (the `SHIPPED_PACKAGES` row, devpro/install/install.py)
  development-tools/    shipped package, owned by `development` and so delivered by every project install — `cold-read.sh`, a bash script that runs one agent on one brief with no tools; nothing importable; installed under <install-dir>/skills/development/scripts/, inside the development skill's own directory (DEVELOPMENT_SCRIPTS_PACKAGE, devpro/install/install.py)
  harnesses/resources/  one directory per harness, named for it — the harness resources that harness ships, copied into the plugin's install directory as they stand and never rendered (HARNESS_RESOURCES_SOURCE, devpro/install/install.py); `opencode/index.ts` (the plugin entry), `opencode/guardrail.ts` and `opencode/profiler.ts` (the activity capture, Harness profiler), and `claude/hooks/guardrail.pl` and `claude/hooks/state-table-reminder.sh`, and no `__init__.py`, so `load` still reads one harness per module; mage ships none
devtools/               repository-maintenance tooling — never installed; imported from the devpro project root as `devtools.*`
  scripts/              the shell scripts behind the justfile recipes (justfile)
  reference-maps/       the two static devpro settings files `retake-reference` names with --config-file, one harness's model map each (justfile)
  render_diff.py        the text comparison of two rendered slots (justfile `render-diff`); reads rendered output only and never imports the generator
  tsconfig.json         the TypeScript program for the repository's own `devtools/` scripts, `devtools/screenshot.ts` alone today — separate from the root `tsconfig.json`, which holds the shipped opencode resources' program to what ships (justfile `_lint-typescript`)
  clause_join_sites.py  the list of definition-body units that join a `clauses.*` interpolation to the module's own text (justfile `clause-join-sites`); splits units with `render_diff.py`'s line classification, `line_kinds`
  screenshot.ts         the development loop's page screenshot (justfile `screenshot`); run under bun, never imported
  dupe_sweep/           the duplication sweep, run as `python3 -m devtools.dupe_sweep` — enumerates one-idea-two-places candidates over the owned python trees, the string literals the rendered-prose modules carry — `devpro/definitions/`, `devpro/harnesses/`, `devpro/clauses.py`, `devpro/families/` (definition_text.py's `DEFINITION_TEXT_PREFIXES`) — among its sentence units (justfile `sweep-python`)
    __init__.py         package docstring (what the sweep is for, its passes, candidates not verdicts)
    __main__.py         the `-m` entry
    corpus.py           the corpus read from git, never a directory walk; the sweep's error
    clustering.py       units, containment scoring, shingle-blocked clustering, union-find grouping
    normalization.py    text to lower-cased words, `@!…!@` placeholders dropped
    python_corpus.py    what the python pass reads: `CODE_PREFIXES` — devpro, devtools — less `CODE_UNSWEPT`, parsed
    shapes.py           one concept, two implementations: function structural shapes
    constants.py        one constant, two definitions: module-level literals and their candidates
    doc_sentences.py    one rule, two homes: docstring and comment sentences
    definition_text.py  one rule, two homes: the sentences the definition modules carry as string literals, docstrings left to `doc_sentences.py`
    report.py           headers, candidate lists, the file-pair tally
    passes.py           the `python` pass and its defaults
    cli.py              argparse surface and dispatch
  tests/                the devtools test suite — dupe_sweep (`test_dupe_sweep` and its import-structure test), clause_join_sites, render_diff and screenshot — run as the `dupe_sweep` test surface (`just test dupe_sweep`), except that `render_diff`'s and `clause_join_sites`' tests are the `render` surface's too, its screenshot cases marked `slow`, run as the `slow` surface (`just test slow`)
tests/                  the root test suite, the `devpro` package's tests and the repository-wide checks, run as the `devpro` test surface (`just test devpro`) with the `cold_read` and `slow` markers excluded by default — the cold-read suite's subprocess cases run as the `cold-read` surface (`just test cold-read`) — never installed; the double-delivery check among the repository-wide checks compares sentences
  profiler/*.test.ts    the profiler's TypeScript tests, beside `tests/opencode_plugin_stub.ts`, the host stub they and the pytest-driven runners import, run under `bun test` as the `bun` surface (`just test bun`) and not through pytest; an unscoped `just test` runs it, and `test-changed` selects it for a change to `devpro/harnesses/resources/opencode/` or to these files. The record files under `tests/fixtures/profiler-records/` are the format's one fixture set: these tests assert `profiler.ts` writes them, and the Python reader's tests read them, so no side drifts from the others without a test failing. pytest drives `bun` only where a case crosses the two languages
```

The test routing has one home: the justfile's `TEST_SURFACE_MAP` (justfile, `test` and
`test-changed`). Which surfaces exist and which paths each one runs is one answer the runner prints,
`devtools/scripts/test.sh --list`; the derivation's rules are stated once, in that script's header,
and this leaf does not restate them — that the targets pytest receives from a surface's rows are
directories and test-named `.py` files among them, so a row's source module or exact non-test file
selects the surface and reaches no pytest argument. The map's rows stand most specific first and a
broader row below a specific one is shadowed — the specific surface runs the change, the broad row
catches what no specific row names — and `devtools/tests/test_changed_map.py` holds that ordering,
the names of the rows' surface fields, and that every test file routes to a surface that runs it.
The full run — no surface, `just test` — runs pytest, then the `bun` surface, `just check-links` and
`just check-wheel`. The derivation runs only where the surface's case arm set no paths: `cold-read`
and `slow` keep the directories their arms set — a path argument narrows them — and run their
markers; the `docs`, `wheel` and `bun` surfaces are the non-pytest cases the script's header names.

The suite earns its keep: a test exists only where a defect exists that it dies on while the source
reads correct to its author, and it asserts behavior, not text — a source literal restated in the
test and compared back, a module's own contents mirrored against a hand copy, and a hash or exact
output compared against a literal is a checksum: it fails on a change outside its subject, not on a
defect; where detecting change is load-bearing, the mechanism is the regeneration check or the
integration test over the behavior. A test is commissioned only with the run that fails under its
defect, shown. A test whose setup, call and teardown exceed 100ms justifies its existence — it pins
a real defect no cheaper test pins, or exercises a real integration no fixture can stand in for —
or loses the weight: rewritten to a fixture, merged into a sibling, retired, or marked `slow`, the
marker for a test that earns its cost but not its place in the default run; every default run
excludes it, and `just test slow` runs the marked tests. `just test-durations [surface]` reports a
pytest surface's default run by file and by test, each test's setup, call and teardown summed, slowest
first, and names every test over the 100ms line that is not marked `slow`.

The package's modules depend one way: `kanban/` imports `doccheck/` and `dicing/`,
`doccheck/` imports `dicing/`, `profiler/` reads `kanban/`'s stylesheet as package data,
`dashboard/` imports the panels it serves, and none of them depends on a module that depends on it.

The three deployed surfaces are absent from this listing: no rendered definition is checked in, so
there is no copy to serve from, compare against or drift from; each is rendered to order into the
output root an invocation names.
