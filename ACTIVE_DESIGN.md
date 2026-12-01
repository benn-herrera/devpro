# Maintenance batch: check, render and board fixes, module splits, test-suite cost

Plain `check-design` passes on a design while its plan applies it, so the check holds through a
burndown. Where an optional reference drops, a table loses only the row that holds it, not the whole
table. The board and the profiler pages show agent names without the plugin's namespace, and a
dispatch resumed with a new header line moves to the target that line names. For
maintainers, the profiler's page renderer, the development skill's source and the dashboard server's
tests split along their seams. Each cross-module error, level function and hook event list gets one
public home. The test suite runs under an absolute time limit, the profiler's TypeScript is
tested under bun against record fixtures the Python reader shares, every test's scratch goes under
the project, and the test runners' Bun calls are type-checked.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The
summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [check-design](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md)

**As it stands:**

```
`devpro check-design [--deltas-applied] [<design>]` checks that a design is in its final form,
ready to plan from: beside the form, every pair's from passage still matches its target, so a
design is accepted only against the targets it changes.
```

**Becomes:**

```
`devpro check-design [--deltas-applied] [<design>]` checks that a design is in its final form,
ready to plan from: beside the form, every pair's from passage still matches its target, or its
becomes passage does where its from does not — the pair landed — so a design is accepted only
against the targets it changes, and still passes while its plan applies it.
```

**As it stands:**

```
character exact. Without `--deltas-applied`, every pair's from must match; one that does not is
a breach.
```

**Becomes:**

```
character exact. Without `--deltas-applied`, every pair's from must match or, where it does not,
its becomes must: a landed pair, as a running plan leaves it, passes. A pair where neither matches
is a breach. A removal passes while its from matches, and once its from is gone it passes where
its becomes matches, as an empty becomes always does.
```

**As it stands:**

```
| a pair whose from does not match | the pair's `**As it stands:**` line | the from passage's first line |
```

**Becomes:**

```
| a pair whose from does not match and whose becomes does not either | the pair's `**As it stands:**` line | the from passage's first line |
```

**As it stands:**

```
| a pair whose from does not match | `from not found` |
```

**Becomes:**

```
| a pair whose from does not match and whose becomes does not either | `from not found` |
```

**As it stands:**

```
the target's text with each run of whitespace on either side read as one space, every other
character exact.
```

**Becomes:**

```
the target's text with each run of whitespace on either side read as one space, and each relative
link target on either side read as the file it names: a passage's link resolved from the directory
of the design file the entry is in, and the target's own links from the target's directory. So a
pair applied with its links rebased to the target leaf matches. An empty link target, a bare
`#fragment`, a root-absolute path and a URL are read as written, a link's fragment is kept, and a
link inside code is text, every other
character exact.
```

### [Rendering](PROJECT_DOCS/SPEC/rendering.md)

**As it stands:**

```
Apart from the namespace, text differs between installs only
by an optional reference's paragraph being present or absent.
```

**Becomes:**

```
Apart from the namespace, text differs between installs only
by an optional reference's paragraph, or table row, being present or absent.
```

**As it stands:**

```
reference** is the one exception: where its referent does not ship, the paragraph holding it is
dropped whole, and the rest of the definition is unchanged.
```

**Becomes:**

```
reference** is the one exception: where its referent does not ship, the paragraph holding it is
dropped whole — or, where it stands in a table's body row, that row alone — and the rest of the
definition is unchanged.
```

### [The agents column](PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md)

**As it stands:**

```
A dispatch card shows the agent's name, the child's model where the capture's records name it, the
```

**Becomes:**

```
A dispatch card shows the agent's name without the plugin's namespace
([Rendering](PROJECT_DOCS/SPEC/rendering.md#rendering)), the child's model where the capture's records name it, the
```

**As it stands:**

```
A dispatched brief's header line names its target:
```

**Becomes:**

```
A dispatch's target is the one its latest header line names: the dispatched brief's, or that of
a follow-up that resumes the dispatch with a message opening with a header line. A follow-up
whose message opens with none leaves the earlier target standing, under either harness.
A header line names a target:
```

### [Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md)

**As it stands:**

```
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**: `devpro-dispatch: <target>` as the brief's first line holding
  a non-whitespace character,
```

**Becomes:**

```
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**, and so does a follow-up message that resumes a dispatch to
  work under a work package, the whole design or the whole plan: `devpro-dispatch: <target>` as
  the first line of the brief or follow-up message holding a non-whitespace character,
```

**As it stands:**

```
the row of the package the dispatched brief's header line names, and nothing is read
  from the brief beyond that line's declaration.
```

**Becomes:**

```
the row of the package the dispatched brief's header line names, or a resuming follow-up's
  header line names, and nothing is read from the brief or the follow-up beyond that line's
  declaration.
```

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```
A dispatch row's agent names read
without the `devpro-` prefix the delivered set gives them.
```

**Becomes:**

```
A dispatch row's agent names read
without the plugin's namespace ([Rendering](PROJECT_DOCS/SPEC/rendering.md#rendering)).
```

## ARCHITECTURE delta

### [Repo Layout](PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```
the rendering is neither file's, the profiler view `devpro/profiler/pages.py`'s index and pages as they stand
```

**Becomes:**

```
the rendering is neither file's, the profiler view `devpro/profiler/pages/`' index and session pages as they stand
```

**As it stands:**

```
tests/                  the root test suite, the `devpro` package's tests and the repository-wide checks, run as the `devpro` test surface (`just test devpro`) with the `cold_read` and `slow` markers excluded by default — the cold-read suite's subprocess cases run as the `cold-read` surface (`just test cold-read`) — never installed; the double-delivery check among the repository-wide checks compares sentences
```

**Becomes:**

```
tests/                  the root test suite, the `devpro` package's tests and the repository-wide checks, run as the `devpro` test surface (`just test devpro`) with the `cold_read` and `slow` markers excluded by default — the cold-read suite's subprocess cases run as the `cold-read` surface (`just test cold-read`) — never installed; the double-delivery check among the repository-wide checks compares sentences
  profiler/*.test.ts    the profiler's TypeScript tests, run under `bun test` as the `bun` surface (`just test bun`) and not through pytest; an unscoped `just test` runs it, and `test-changed` selects it for a change to `devpro/harnesses/resources/opencode/` or to these files. The record files under `tests/fixtures/profiler-records/` are the format's one fixture set: these tests assert `profiler.ts` writes them and read them through its readers (the resolver's scan, the close-set and candidate reads), and the Python reader's tests read them too, so no side drifts from the others without a test failing. pytest drives `bun` only where a case crosses the two languages
```

**As it stands:**

```
or loses the weight: rewritten to a fixture, merged into a sibling, retired, or marked `slow`, the
marker for a test that earns its cost but not its place in the default run; every default run
excludes it, and `just test slow` runs the marked tests.
```

**Becomes:**

```
or loses the weight: rewritten to a fixture, merged into a sibling, retired, or marked `slow`, the
marker for a test that earns its cost but not its place in the default run; every default run
excludes it, and `just test slow` runs the marked tests. `just test-durations [surface]` reports a
surface's default run by file and by test, each test's setup, call and teardown summed, slowest
first, and names every test over the 100ms line that is not marked `slow`. The suite's default
run, `just test` with no surface, has an absolute limit on its whole wall time, every step it runs
(the link check and the wheel check included), in seconds, written in the test runner. A run that
takes longer fails, naming the limit and the time it took, so the change that slows the suite is
caught by its own run. The limit changes only by an edit to it.
```

### [The code belongs to devpro](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-code-belongs-to-devpro.md)

**As it stands:**

```
threads to the render, `pages.py` the tree and page render, `hooks.py` the committed hook's wiring —
```

**Becomes:**

```
threads to the render, `pages/` the tree and page render, `hooks.py` the committed hook's wiring —
```

**As it stands:**

```
and `cli.py` the `profiler` verb's dispatch.
```

**Becomes:**

```
and `cli.py` the `profiler` verb's dispatch. In `pages/`, `presentation.py` holds what every
rendering shares (the template marks, the shared stylesheet, the legend, the hues, the moment,
duration and count formats, the strict fill), `session.py` a session's contexts, its text tree and
its page, and `index.py` the traces feed and the index page. `session.py` and `index.py` import
`presentation.py` and not each other, and the package's `__init__.py` imports none of them, so an
import of one module loads no other page module.
```

### [The page template and its presentation](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md)

**As it stands:**

```
`devpro/profiler/view.html`, read by `pages.py` through `importlib.resources` beside the module that
renders it:
```

**Becomes:**

```
`devpro/profiler/view.html`, read by `pages/session.py` through `importlib.resources` from the
profiler package that holds it:
```

**As it stands:**

```
One CSS source serves both views, and `pages.SHARED_CSS` is that text:
```

**Becomes:**

```
One CSS source serves both views, and `pages.presentation.SHARED_CSS` is that text:
```

**As it stands:**

```
The frame band's `<!--LEGEND-->` mark is where the how-to-read legend goes: `pages.LEGEND` holds the
```

**Becomes:**

```
The frame band's `<!--LEGEND-->` mark is where the how-to-read legend goes: `pages.presentation.LEGEND` holds the
```

### [Serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md)

**As it stands:**

```
(`pages.contexts_of`). A page nothing dispatched names
```

**Becomes:**

```
(`pages.session.contexts_of`). A page nothing dispatched names
```

### [The agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**As it stands:**

```
A dispatch card's fields are the records': the agent's
name, the child's model where the records name one
```

**Becomes:**

```
A dispatch card's fields are the records': the agent's
name as `read.rendered_name` renders it, on the card and the dots' titles
alike ([serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md#serving) states the rule) — the child's model where the records name one
```

**As it stands:**

```
Each entry carries the dispatch's `plan_target` where the dispatched brief's header line named
one;
```

**Becomes:**

```
Each entry carries the dispatch's `plan_target`: the target its latest record carrying one names,
by the rule [the dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write)
states;
```

**As it stands:**

```
store whose `tool_use_id` it is, and copies that record's `plan_target` onto the `SubagentStart`
record. Where the metadata file,
```

**Becomes:**

```
store whose `tool_use_id` it is, and copies that record's `plan_target` onto the `SubagentStart`
record, on the child's first start only. A resumed start, a `SubagentStart` for a child whose
`SubagentStart` the store already holds, carries no target. Its metadata file still names the
launching call, whose target the resume may have replaced. Where the metadata file,
```

**As it stands:**

```
`SubagentStart` record as it follows the `Agent` record, the verb's idempotence making the second
write no second note.
```

**Becomes:**

```
`SubagentStart` record as it follows the `Agent` record, the verb's idempotence making the second
write no second note. A `SendMessage` call that resumes a child carries, in its `PostToolUse`
record beside `resumes`, the `plan_target` its `message`'s header line names, read by the rule an
`Agent` call's brief is read by. The resumed child's dispatch note is written as
[the dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md#the-dispatch-note-write) states.
```

### [The dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

**As it stands:**

```
The board takes a
dispatch's target from the first of its records that names one, so a resume whose brief carries no
header line leaves the launch's target standing.
```

**Becomes:**

```
The board takes a
dispatch's target from the latest of its records that names one, by the records' `at`. Where two
such records share an `at`, the one standing later in its store file is the later one, and between
two files, the one whose file name sorts later; the stores' read order is a directory listing's
and settles nothing. So a resume whose message opens with a header line moves the dispatch to the
target it names, and a resume whose message carries none leaves the earlier target standing.
Under opencode the follow-up's
acknowledgment already carries the target its message's header line names and writes its note
([the opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)),
so the latest-target read completes the rule there. Under claude the `SendMessage` record carries
it ([the agents column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**As it stands:**

```
Under either harness the note is written as the child starts, so the dispatch's dot is live for its
run.
```

**Becomes:**

```
Under either harness the note is written as the child starts, so the dispatch's dot is live for its
run.
```

**As it stands:**

```
A `SubagentStart` record that carries no target —
the child's metadata file or the `PreToolUse` record not found, the reason named on stderr — writes
no note, and the note falls to the `Agent` call's `PostToolUse`: at the launch for a call that
returns there, at the child's end for one that waits on it.
```

**Becomes:**

```
A first `SubagentStart` record that carries no target —
the child's metadata file or the `PreToolUse` record not found, the reason named on stderr — writes
no note, and the note falls to the `Agent` call's `PostToolUse`: at the launch for a call that
returns there, at the child's end for one that waits on it. A resumed start carries no target and
writes no note; the resume's note falls to the `SendMessage` call's `PostToolUse`, which comes back once the message is delivered, as the resumed run begins.
```

### [Placeholders](PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md)

**As it stands:**

```
reference. It stands in a paragraph of its own, so the drop takes a bullet and not the heading
beside it.
```

**Becomes:**

```
reference. It stands in a paragraph of its own, or in a table's body row, so the drop takes a
bullet or a row and not the heading or the table beside it.
```

**As it stands:**

```
whatever else the paragraph says, so a sentence that cites the value goes with it.
```

**Becomes:**

```
whatever else the paragraph says, so a sentence that cites the value goes with it. A table is the
one unit finer than a paragraph, for every placeholder that drops its paragraph whole: a paragraph every line of
which opens with `|` is a table, and where such a placeholder stands in a body row — a line below
the delimiter row — that row alone is dropped and the table stands; one in the header or the
delimiter row drops the table whole.
```

### [Rendering](PROJECT_DOCS/ARCHITECTURE/rendering/index.md)

**As it stands:**

```
A module is
registered by existing in the package or one of its subpackages (`definitions.discover` walks both);
```

**Becomes:**

```
A module is
registered by existing in the package or one of its subpackages (`definitions.discover` walks both);
a definition package (Structural rules) is one such module, and the modules inside it are never discovered on their own;
```

### [Structural rules](PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md)

**As it stands:**

```
A module-level constant is a string literal or an f-string over
  constants in the same module, never a call;
```

**Becomes:**

```
A module-level constant is a string literal or an f-string over
  constants in the same module or imported by name from a sibling module of its definition package (below), never a call, save a definition package module's body constant (below);
```

**As it stands:**

```
The same
  walk confirms a definition module's top level holds only imports, string constants and
  `DEFINITIONS`.
```

**Becomes:**

```
The same
  walk confirms a definition module's top level holds only imports, string constants and
  `DEFINITIONS`.
- **A definition package is one definition.** A **definition package** is a subpackage under
  `skills/` whose `__init__.py` assigns `DEFINITIONS`: one module per file the skill renders, in
  place of the one module that would otherwise hold them all. It is named as its module would be:
  `skill.py` holds the `SKILL.md` body and the constants
  the skill's files share, one module per supporting file holds that file's body and is named for
  it (`design.py` for `references/design.md`), importing by name what it uses from `skill.py` and
  from nothing else in the package, and `__init__.py` imports the others and assembles
  `DEFINITIONS`, so the imports run one way. `development` is the one such package. Every module
  in it holds imports and string constants only, `__init__.py` with its `DEFINITIONS`, under the
  rules above, a `body=` taking a name imported from a sibling module as it takes a constant of
  its own. The walk reads the package's kind from the folder that holds the package. The prose
  check renders the package as one definition: its sentinel render stands the `clauses` constants
  and functions and the private constants of every module in the package as sentinels, not
  `__init__.py`'s alone, while the body each module holds renders as written, so its prose stays
  under the check. That body is the one module-level constant that may name `clauses`: it is walked
  under the `body=` rule, and stands only as a whole `body=` value, never interpolated or passed. Discovery imports the package
  and tests `DEFINITIONS` on it; the walk, which imports nothing, tests the assignment in
  `__init__.py`'s syntax tree. `tests/render/test_structural_rules.py`'s agreement test asserts
  `definition_sources()` equals the modules `discover()` names, so the two tests cannot part on the
  tree.
```

### [Subsystem Map](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```
- **Development skill** — `development` (`definitions/skills/development.py`): one `SKILL.md` and the
  supporting files under `references/` that its *Route* table names, carried as `SkillFile`s,
```

**Becomes:**

```
- **Development skill** — `development` (`definitions/skills/development/`, a definition package
  (Rendering, Structural rules)): one `SKILL.md` and the
  supporting files under `references/` that its *Route* table names, carried as `SkillFile`s,
```

**As it stands:**

```
`development.py` writes
  the roadmap's tickets, plan, review document, design and set-aside locations
```

**Becomes:**

```
`development/skill.py` writes
  the roadmap's tickets, plan, review document, design and set-aside locations
```

**As it stands:**

```
is one module-level `*_TERM` constant that every mention
  in `SKILL.md` and every supporting file interpolates; a test reads `development.py` and fails
  where a term's value is written literally in a body string, so no two mentions can name a term
  differently.
```

**Becomes:**

```
is one `*_TERM` constant in `development/skill.py` that every mention
  in `SKILL.md` and every supporting file interpolates; a test reads every module of the
  `development/` package and fails where a term's value is written literally in a body or in a
  module-level string constant other than the term's own, and other than `CHECK_ROADMAP_COMMAND`, docdicer's
  verb name, which holds the roadmap term's value as part of a command, so no two mentions can name a term
  differently.
```

### [The package lifetime scale](PROJECT_DOCS/ARCHITECTURE/the-package-lifetime-scale.md)

**As it stands:**

```
The scale is held in the definition sources alone — `devpro/definitions/skills/development.py` and
`devpro/definitions/skills/guide.py`;
```

**Becomes:**

```
The scale is held in the definition sources alone — `devpro/definitions/skills/development/skill.py`
and `devpro/definitions/skills/guide.py`;
```

## Code delta

### [The dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

Refactor. `devpro/profiler/capture.py`'s `write_dispatch_note` imports `_Refused` and `_Unreadable`
from `devpro/doccheck/ticketedit.py` to name a failed edit's reason on stderr. `ticketedit` exposes
one public error for a refused or unreadable edit, with the reason as its message, the same text
the capture prints today (the refusal's message, or `cannot read: <path>`). `apply_edit` raises it,
and the capture catches it in place of the two private classes. The leaf stays true: a failure
leaves the record standing, names the reason on stderr and raises nothing out of the hook.

### [Reassembly](PROJECT_DOCS/SPEC/dicing-and-checks/reassembly.md)

Refactor. `devpro/doccheck/planform.py` and `tests/dicing/test_reassemble.py` import `_placed_level`
from `devpro/dicing/dicedoc.py`. `dicedoc` exposes it as the public `placed_level`, and both callers
import it under that name. The leaf stays true: a rebased part's top compares at the level its place
in the tree fixes.

### [Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md)

Refactor. The profiler's eight asynchronous claude hook events are listed three times: in
`devpro/harnesses/claude.py` (`_PROFILER_EVENTS`), in `devpro/profiler/values.py` (`TOOL_EVENTS`
with `SESSION_EVENTS`) and in `tests/install/conftest.py` (`_PROFILER_EVENTS`). After this change
they are one tuple in `values.py`. `CAPTURED_EVENTS` is built from it, and the registration in
`harnesses/claude.py` and the install tests both read it, so an event added there is registered and
captured together. The leaf stays true: nine entries, eight asynchronous on `"*"` and the
synchronous `PreToolUse` on `Agent`.

### [The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)

Fix. `tests/dashboard/test_server.py` holds the board payload's tests, the profiler view's tests
(the traces feed and the pages) and the server's own tests (routes, the host guard, the headers and
the `dashboard` verb), all on the `kanban` surface. So a change under `devpro/profiler/` does not
select the profiler view's tests, and a change to the board re-runs them. The file splits along
those three seams. Each new file sits on the surface its subject's source maps to: the board
payload on `kanban`, the profiler view on `profiler`, the server on `devpro`. The justfile's
`TEST_SURFACE_MAP` and the test runner's surface lists name each file. At the split, every
checksum test among the moved tests is deleted or loosened to the behavior it stands for; joining
tests is the Repo Layout entry's below.

### [Repo Layout](PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

Fix. The paragraph after the listing says that a test whose setup, call and teardown exceed 100ms
justifies its existence or loses the weight. The suite holds tests over that line that do neither
and carry no `slow` marker. The suite's time limit, which the ARCHITECTURE delta's Repo Layout
entry states, lands set to the slowest of three timed runs of `just test`'s default run, its whole
wall time, plus 1 second, rounded up to a whole second, so the suite starts green.
The test-suite work then lowers the limit as it cuts the runtime, in three changes.
First, each spot `just test-durations` names over the 100ms line is fixed where the fix is
structural; spawning a process per case is the first suspect. Second, tests that each rebuild the
same expensive setup take it from one fixture of the widest scope its state allows. Third, tests
that make the same or nearly the same call to check different things become one test with those
checks, as long as no defect that one of them catches would go uncaught. A test that still costs
more than 100ms either justifies itself as the paragraph requires, or is marked `slow`. The
paragraph holds once every default-run test over the line justifies its cost or carries `slow`.

### [AGENTS.md, Scratch space](AGENTS.md#scratch-space)

Fix. pytest's `tmp_path` and `tmp_path_factory` create their directories under the system temp
directory, which the scratch invariant forbids. Every scratch directory a test run makes moves
under `.devpro-temp/`: pytest's base temp directory and the `bun` surface's scratch alike. Each run
gets a directory of its own, so concurrent runs neither share a base nor clear one another's.
`devtools/tests/test_render_diff.py`'s `tempfile.TemporaryDirectory` moves with them.

### [A runner's stand-in is type-checked](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-runner-s-stand-in-is-type-checked.md)

Fix. The test runners call `Bun.stdin`, `Bun.write` and `Bun.plugin`. `tests/opencode_entry_runner.ts`
and `tests/profiler/profiler_contract_runner.ts` type those calls through a hand-written `Bun` global,
a stand-in checked against nothing, and the other runners are in no program at all. `@types/bun` is
added to `package.json`'s `devDependencies`, and `bun.lock` is rewritten through `just js-lock`.
In `tests/tsconfig.json`, `types` becomes `["node", "bun"]` and `include` takes every TypeScript
file under `tests/`, the `*.test.ts` files included. The hand-written `Bun` declarations are
deleted. The root `tsconfig.json` keeps `["node"]` alone, so the shipped opencode resources stay
checked against Node's APIs only.
