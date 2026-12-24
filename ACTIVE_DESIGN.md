# Coding agents carry identity and local rules, not domain tutorials

Keep one agent for each language and platform, with the routing identity and shared operating
patterns that make the seat useful. Remove tutorial and API exposition the model already brings,
while preserving every local house rule, all 59 exact shared paragraph groups, and the
tests that prove the rendered definitions retain them. The change covers the 15 coding and
platform agent definitions and the shared C/C++ clause fragments they alone use; research and
analysis seats are out of scope.

Bring a0lite's existing agent/task association to Claude Code/OpenCode parity for
dispatchers: the dispatch tool judges a header target against the active plan's status-table
package IDs and `design`, `plan` and `no-doc-or-ticket` before a child starts or a launch is
recorded. The target set stays exactly that; no column, ticket, Roadmap or Design-entry target is
added. Notes, follow-up behavior, board rendering, Claude Code and OpenCode keep their current
behavior.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form)

**As it stands:**

```markdown
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**: `devpro-dispatch: <target>` as the first line of the brief
  holding a non-whitespace character, `<target>` the package's ID, `design` or `plan`. Under opencode a follow-up message that resumes a dispatch to work under a
  work package, the whole design or the whole plan opens with a header line in the same form, and
  any other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`. Under claude
  every dispatched brief opens
  with a header line — `no-doc-or-ticket` where it attends none of these — the dispatch's
  description opens with the same target in brackets and a space, `[P2] fix the parser`, and a
  follow-up message carries no header line. Under a0lite every dispatched brief opens with a header
  line, `no-doc-or-ticket` where it attends none of these, and a dispatch whose brief does not is
  refused at the dispatching call, at every depth and whether or not a plan is under way: the
  refusal names the line it found and the accepted form, and the dispatcher corrects the brief and
  reissues; the target is not judged against the status table. Wherever a dispatched brief carries a
  header line, a dispatch an agent makes from inside its own dispatched work takes the target its
  own brief's header line names.
```

**Becomes:**

```markdown
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**: `devpro-dispatch: <target>` as the first line of the brief
  holding a non-whitespace character, `<target>` the package's ID, `design` or `plan`. Under opencode a follow-up message that resumes a dispatch to work under a
  work package, the whole design or the whole plan opens with a header line in the same form, and
  any other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`. Under claude
  every dispatched brief opens
  with a header line — `no-doc-or-ticket` where it attends none of these — the dispatch's
  description opens with the same target in brackets and a space, `[P2] fix the parser`, and a
  follow-up message carries no header line. Under a0lite every dispatched brief opens with a header
  line, `no-doc-or-ticket` where it attends none of these. At every depth and whether or not a plan
  is under way, a dispatch whose brief does not open with one, or whose target is neither a row of
  the status table nor one of `design`, `plan` and `no-doc-or-ticket`, is refused at the dispatching
  call: the refusal names the line it found or the target, the accepted form and the valid targets,
  no child starts, no launch is recorded, and the dispatcher corrects the brief and reissues.
  a0lite judges no description. Where no plan is under way, no target names a row. Wherever a
  dispatched brief carries a header line, a dispatch an agent makes from inside its own dispatched
  work takes the target its own brief's header line names.
```

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md#shipped-files)

**As it stands:**

```markdown
refuses, telling the model why, a brief whose first line holding a non-whitespace character is not
a header line (Plan Status Form), an agent the plugin holds no single agent file for, and a model
not of that form, and then no child starts.
```

**Becomes:**

```markdown
refuses, telling the model why, a brief whose first line holding a non-whitespace character is not
a header line or names a target that is neither a row of the status table nor one of `design`,
`plan` and `no-doc-or-ticket` (Plan Status Form), an agent the plugin holds no single agent file for,
and a model not of that form, and then no child starts.
```

## ARCHITECTURE delta

### Agent definitions carry identity and local rules

```markdown
# Agent definitions carry identity and local rules

A language or platform agent definition focuses a model on a domain and supplies the house rules
for working in it; it does not reteach the domain. Each definition keeps its name, description,
routing and target discovery, the shared operating core, and every local rule for design,
build, dependencies, data formats, logging, testing, review, reporting and dissent. Tutorial and API
exposition for the language or platform may be removed.

A paragraph or list item two rendered definitions share has one source, as *A paragraph two
rendered definitions share has one source* requires. The exact shared paragraphs the coding and
platform definitions already carry are preserved as a set; removing agent-specific text does not
rewrite a shared paragraph. A shared clause fragment is removed only with or after its last call
site. A local rule embedded in tutorial text survives verbatim with its heading when the
surrounding exposition goes.

A section heading is removed only with its last content. Rendered files are generated evidence,
never the source of an agent-content edit: the edit belongs in the definition module or
`clauses.py`, and the rendered output is regenerated separately.
```

### [ARCHITECTURE — devpro](PROJECT_DOCS/ARCHITECTURE/entry-point.md#architecture--devpro)

**As it stands:**

```markdown
- [Agents File](agents-file.md)
- [Subsystem Map](subsystem-map.md)
```

**Becomes:**

```markdown
- [Agents File](agents-file.md)
- [Agent definitions carry identity and local rules](agent-definitions-carry-identity-and-local-rules.md)
- [Subsystem Map](subsystem-map.md)
```

### [The dispatch gate](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md#the-dispatch-gate)

**As it stands:**

```markdown
Under a0lite the gate is the plugin entry's `dispatch` tool's own check
([a0lite entry](../install/a0lite-entry.md#a0lite-entry)), on every call at every depth, whether or
not the plan under way exists. It refuses a brief whose first non-blank line is no header line,
read by `values.header_line_target`, the pattern the claude gate reads, naming the line it found and
the accepted form; it also refuses an agent the plugin holds no single file for and a model not of
the `<provider>/<model id>` form. A refusal is the tool's failed result, which a0lite hands the
model as text, and no child starts. It reads no status table: a target naming no row passes, and
the note write's refusal names it ([the dispatch note write](the-dispatch-note-write.md#the-dispatch-note-write)).
```

**Becomes:**

```markdown
Under a0lite the gate is the plugin entry's `dispatch` tool's own check
([a0lite entry](../install/a0lite-entry.md#a0lite-entry)), on every call at every depth, whether or
not the plan under way exists. It refuses a brief whose first non-blank line is no header line,
read by `values.header_line_target`, the pattern the claude gate reads, naming the line it found and
the accepted form; it also refuses an agent the plugin holds no single file for and a model not of
the `<provider>/<model id>` form. Where the line yields a target, the tool runs the installed
wrapper as `profiler gate a0lite --target <target>` before it generates the dispatch id, records or
reports the launch, or starts a child. That target-only gate reads the active plan's status table
through the claude gate's own package-target logic: a row's package ID or one of `design`, `plan`
and `no-doc-or-ticket` passes, and any other target is refused, naming the target, the accepted form
and the valid targets. It judges no description. A target refusal is joined to the call's other
failures. A gate that cannot start, runs past the bound or fails refuses the call the same way,
naming the gate's failure. A refusal is the tool's failed result, which a0lite hands the model as
text; no child starts, no launch is recorded and no running set is reported.
```

### [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md#a0lite-entry)

**As it stands:**

```markdown
**The dispatch tool.** `extensions.tools.tool` registers `dispatch`, its parameters `agent` and
`brief`, both required strings, `model`, a string, and `background`, a boolean; its description
states the form each takes. A call is judged before anything runs. The brief's first non-blank
line must be a header line, read by `values.first_line` and `values.header_line_target`, the
pattern the captures and the claude gate read. The agent must name one file below `agents/`,
found by the agent section's own lookup, one function the hook and the tool both call. The model, where given, must hold
a `/` with text on either side. A call that fails any of these returns `Result(<refusal>, ok=False)`,
naming each failure and the accepted form, and starts, records and reports nothing.
```

**Becomes:**

```markdown
**The dispatch tool.** `extensions.tools.tool` registers `dispatch`, its parameters `agent` and
`brief`, both required strings, `model`, a string, and `background`, a boolean; its description
states the form each takes. A call is judged before anything runs. The brief's first non-blank
line must be a header line, read by `values.first_line` and `values.header_line_target`, the
pattern the captures and the claude gate read. The agent must name one file below `agents/`,
found by the agent section's own lookup, one function the hook and the tool both call. The model, where given, must hold
a `/` with text on either side. Where the header line yields a target, the tool runs the installed
wrapper as `profiler gate a0lite --target <target>` in a worker thread, before it generates the
dispatch's id or records or reports anything. The gate applies the claude gate's package-target rule
to the active plan's status table: a package ID or one of `design`, `plan` and `no-doc-or-ticket`
passes, and any other target is refused, naming the target, the accepted form and the valid
targets. It judges no description. The entry imports no devpro module for this check: the wrapper
runs it in its own process. A target refusal joins every other failure of the call. A gate that
cannot start, runs past the bound or returns a failure is a refusal too, naming the gate's failure.
A call that fails any of these returns `Result(<refusal>, ok=False)`, naming each failure and the
accepted form, and starts, records and reports nothing.
```

### [Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)

**As it stands:**

```markdown
wrapper's `capture` and `report` subcommands
own the never-block contract: `cli.run` reads the hook payload bounded to `PAYLOAD_LIMIT` bytes,
points stdout at the null device for the run's duration so no child line reaches the hook's
stdout, and returns 0 on every path. The `gate` subcommand reads the payload under the same bound,
writes nothing to stdout, and returns 2 on a refusal or a failure of its own and 0 on a pass.
```

**Becomes:**

```markdown
wrapper's `capture` and `report` subcommands
own the never-block contract: `cli.run` reads the hook payload bounded to `PAYLOAD_LIMIT` bytes,
points stdout at the null device for the run's duration so no child line reaches the hook's
stdout, and returns 0 on every path. The `gate claude` subcommand reads the payload under the same
bound, and `gate a0lite --target <target>` reads its target argument and no payload. Both write
nothing to stdout and return 2 on a refusal or a failure of their own and 0 on a pass.
```

## Code delta

### Agent definitions carry identity and local rules

**CODE:** Edit only the 15 definition modules named below, `devpro/clauses.py`, and the test
artifacts named in the test part. Do not edit `rendered/`. The durable locators are the section
headings and paragraph openings below; re-open each source before editing because line numbers
move. Delete only the named paragraphs, bullets, call sites and headings. Every unlisted paragraph
is preserved verbatim.

The preservation contract applies across all 15 files:

- Keep seat identity, routing and target discovery; the shared ethos and operating core; explicit
  language and design preferences; runner/build rules; dependency admission and vetting;
  data-format preferences; logger defaults; the coder five-dependency and platform
  more-than-two-dependency mock thresholds; testing doctrine and integration tests; target/host
  verification; review, prompt-engineering, output, early-stop and dissent clauses. Keep every
  local rule even where it sits inside a broader tutorial span.
- A **shared paragraph group** is a blank-line-delimited paragraph, compared after whitespace
  normalization, carried verbatim by at least two of the 15 pre-change definitions. Preserve all
  59 such groups and their membership. Do not merge, rewrap semantically, or rewrite them while
  removing neighboring agent-specific text.
- Remove a `## Core Expertise` or `## Critical Gotchas` heading only when its last paragraph or
  bullet is removed. Where a protected local rule remains, keep its heading and make the surviving
  text grammatical without changing the protected sentence.
- The agent-specific `*Unit tests*:` lead-ins are removable exposition. Shared unit-test scope,
  coverage, mocking, integration-test, delivered-artifact, test-precondition and
  verification-evidence clauses are not. Shell is the one same-line exception, specified in SH-3.

The excision units are:

- **`devpro/definitions/agents/c_coder.py`**
  - **C-1:** Remove `**The API states what the language cannot**` and its ownership, lifetime and
    buffer-length exposition from `## Core Principles`. Keep the adjacent stdlib-first,
    explicit-over-implicit and no-magic rules.
  - **C-2:** Remove the paragraphs from `**Memory and lifetime**` through `**Headers and ABI**`.
  - **C-3:** Remove the whole `**Concurrency**` paragraph, including the agent-specific `volatile`
    sentence and the calls `clauses.data_race_frame(...)` and `clauses.TSAN_VISIBILITY`. C-2 through
    C-4 together empty `## Core Expertise`; remove its heading with the last content.
  - **C-4:** Remove `**Portability**` and its C-version, feature-test, type-size, null-pointer,
    alignment and C23 exposition.
  - **C-5:** Remove the `{clauses.USERSPACE_C_HAZARDS}` call and every agent-specific `char`,
    `realloc`, VLA, static-storage and `EINTR` bullet. Remove the empty `## Critical Gotchas`
    heading.
  - **C-6:** Remove the agent-specific `*Unit tests*:` plain-harness/table paragraph. Keep the
    shared clauses that follow it.
- **`devpro/definitions/agents/cpp_coder.py`**
  - **CPP-1:** Remove `**RAII over manual lifetime**` and `**Value semantics by default**`. Keep the
    standard/toolchain constraints and no-magic rule.
  - **CPP-2:** Remove `**Ownership and lifetime**` through `**The standard library**`, covering
    ownership, move/copy, errors, templates/concepts and the standard library.
  - **CPP-3:** Remove the whole `**Concurrency**` paragraph, including `std::jthread`,
    `std::scoped_lock`, lock-across-blocking-call, `data_race_frame(atomics="Atomics")` and
    `TSAN_VISIBILITY` text and calls.
  - **CPP-4:** Remove the headers/modules/pimpl/ABI/build-fragility paragraph. CPP-2 through CPP-4
    together empty `## Core Expertise`; remove its heading.
  - **CPP-5:** Remove `{clauses.USERSPACE_C_HAZARDS}` and every iterator, initializer-list,
    static-initialization, lambda-capture, `enable_shared_from_this`, destructor, guard, map,
    future, initialization and ODR bullet. Remove the empty `## Critical Gotchas` heading.
  - **CPP-6:** Remove only the GoogleTest/Catch2/parametrization `*Unit tests*:` paragraph; keep the
    shared clauses.
- **`devpro/definitions/agents/go_coder.py`**
  - **GO-1:** Remove `**Error handling**` through `**Performance**` in `## Core Expertise`, then
    remove that empty heading. Keep the explicit-error, stdlib, small-interface and no-magic rules
    in `## Core Principles`.
  - **GO-2:** Remove every goroutine-leak, nil-interface, slice-header, map-order, defer,
    string/byte-conversion, CGo-pointer and `time.After` bullet, then remove the empty
    `## Critical Gotchas` heading.
  - **GO-3:** Remove only the table/`t.Run`/`t.Helper()` `*Unit tests*:` paragraph. Keep the shared
    clauses and the benchmark/race target-host rule that follows integration tests.
- **`devpro/definitions/agents/lua_coder.py`**
  - **LUA-1:** Remove `**Failure is a return or a raise, chosen by who can act**` and its
    `nil, err`/`error(msg, 2)`/`pcall` exposition. Keep the stdlib/host-first and no-magic rules.
  - **LUA-2:** Remove `**Hosts**` and the Neovim, OpenResty, Redis and generic-host exposition.
  - **LUA-3:** Remove `**Version differences that change code**`, all its per-version bullets and
    its closing paragraph.
  - **LUA-4:** Remove `**LuaJIT**` and its compatibility, number/cdata, bit-library, FFI-lifetime
    and allocation exposition.
  - **LUA-5:** Remove `**Metatables and metamethods**` and its class/proxy/version exposition.
  - **LUA-6:** Remove `**Coroutines**` and its resume/wrap, yield-across-C, cleanup and
    host-scheduler exposition.
  - **LUA-7:** Remove `**C API and embedding**` and its stack, longjmp, userdata, registry-reference,
    threading and versioned-API exposition.
  - **LUA-8:** Remove `**Garbage collector**` and `**Performance**`, including collector tuning,
    finalizers, weak tables, target-runtime differences, hot paths and profiling. LUA-2 through LUA-8
    together empty `## Core Expertise`; remove its heading. Keep `**Modules and require**` in the
    build section.
  - **LUA-9:** Remove every sequence-base, holes, globals, truthiness, pattern, method-call,
    concatenation, vararg, recursive-local, traversal-mutation and version-syntax bullet, then
    remove the empty `## Critical Gotchas` heading.
  - **LUA-10:** Remove only the busted/luaunit, assertion-style, table-loop, target-interpreter and
    Neovim-harness `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/python_coder.py`**
  - **PY-1:** Remove `**Readable over clever**` and `**Explicit over implicit**`, including their
    variadic-argument, dunder and keyword-only-parameter exposition. Keep the PEP 8 tail and
    stdlib-first rule.
  - **PY-2:** Remove `**Python floor**`, `**Type hints**` and
    `**`from __future__ import annotations` follows the floor**`, including version discovery,
    annotation, future-import and runtime-union exposition.
  - **PY-3:** Remove `**Error handling**`, `**Async**` and `**Data classes and models**`. Keep the
    text-I/O/UTF-8 rule in `## Core Expertise`, so that heading remains.
  - **PY-4:** Remove `**Performance**` and every late-binding, identity/equality, interning,
    `__slots__`, `BaseException`, circular-import, pathlib and `create_task` bullet. Preserve the
    `## Critical Gotchas` heading and this mutable-default rule verbatim: “Mutable default
    arguments: `def foo(x=[])` shares the list across all calls. Use `def foo(x=None):` and then
    `if x is None: x = []` — never `x = x or []`, which silently replaces every falsy argument,
    including a caller's own empty list.”
  - **PY-5:** Remove `**Virtual environments and packaging**` and its venv, pyproject, setup.py,
    pip-tools and requirements-pinning exposition. Keep the `sys.path` prohibition and the rest of
    the build section.
  - **PY-6:** Remove the three agent-specific pytest paragraphs: the parametrized `*Unit tests*:`
    lead-in, the `pytest-asyncio` sentence, and the `pytest`-fixtures environment sentence. Keep
    the shared unit-test clauses and integration-test clauses between them.
- **`devpro/definitions/agents/rust_coder.py`**
  - **RS-1:** Remove `**Ownership, borrowing, lifetimes**`, `**Traits and generics**` and
    `**Concurrency**`. Keep the error-handling rule and the `unsafe`/FFI rule in
    `## Core Expertise`, so its heading remains.
  - **RS-2:** Remove `**Performance**` and its iterator, allocation, collect, profiling and
    criterion exposition.
  - **RS-3:** Remove every integer-overflow, cast, UTF-8-slicing, lock-guard, `RefCell`, drop-order,
    nullable-pointer, uninitialized-memory, async-blocking, object-safety and derive-bound bullet,
    then remove the empty `## Critical Gotchas` heading.
  - **RS-4:** Remove only the `#[cfg(test)]`, table-driven and assertion-message `*Unit tests*:`
    paragraph.
  - **RS-5:** This is a provenance hold, not an excision. Preserve source line 162,
    `{clauses.integration_tests_coder(subject="in `tests/`, exercising the public crate API")}`
    with its integration-logging clause, and source line 164, “Benchmark with `criterion` (stable)
    rather than the nightly `#[bench]` harness.” Do not sweep either into RS-4.
- **`devpro/definitions/agents/shell_dsl_coder.py`**
  - **SH-1:** Remove the `Shell compounds the key guideline` paragraph and
    `**Fail loudly, never mask.**`, including clever-one-liner, quoting, exit-code, pipeline and
    unset-variable exposition.
  - **SH-2:** Remove `**Streams**`, `**just**`, `**make**`, `**CMake**`, `**CI-embedded shell**` and
    `**Platform**`. Keep `## Core Expertise`, `SHELL_HOUSE_STYLE`, the quoting/printf/
    command-substitution/temp-file rules and the exit-code rule.
  - **SH-3:** On source line 108 only, remove the words “the framework the project already uses, or
    bats where it has none.” Preserve the `*Unit tests*:` label and the calls
    `{clauses.unit_test_scope_coder()}`, `{clauses.COVERAGE_METRIC}` and
    `{clauses.MOCKING_THRESHOLD_GENERAL}` on that line. No other shared clause on the line is part
    of this unit.
- **`devpro/definitions/agents/typescript_coder.py`**
  - **TS-1:** Remove `**Runtime and module system**` through `**Performance**`, including
    Node/Deno/Bun, ESM/CommonJS, module-resolution, target/lib, strict-flag, runtime-type, async,
    event-loop, stream and profiling exposition. Remove the empty `## Core Expertise` heading. Keep
    failure ownership, `unknown`/no-`any`, runtime-first, no-magic and boundary-parse rules.
  - **TS-2:** Remove every floating-promise, `any`, unchecked-cast, 64-bit JSON/bigint/money,
    ESM `import.meta`, type-only-import, enum, optional-property, module-state and Date/Temporal
    bullet, then remove the empty `## Critical Gotchas` heading.
  - **TS-3:** Remove only the runner-selection, awaited-assertion, fake-timer and `expectTypeOf`
    `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/android_app_expert.py`**
  - **AN-1:** Remove `**Kotlin**` through `**Diagnosis**` and the empty `## Core Expertise`
    heading.
  - **AN-2:** Remove every ProGuard, exported-component, JNI-reference, STL, backup, context-leak,
    WorkManager, main-thread-database, lifecycle, fragmentation and permission bullet, then remove
    the empty `## Critical Gotchas` heading.
  - **AN-3:** Remove only the JUnit/parameterized-test/`runTest`/scheduler `*Unit tests*:`
    paragraph.
- **`devpro/definitions/agents/ios_app_expert.py`**
  - **IO-1:** Remove `**UI**` through `**Availability**` and the empty `## Core Expertise` heading.
  - **IO-2:** Remove the force-unwrap bullet and the Info.plist crash sentence, but keep the
    `## Critical Gotchas` heading and this sentence verbatim as a standalone bullet: “A change that
    needs a key, capability or entitlement the project lacks names it under **Blockers**”.
  - **IO-3:** Remove only the XCTest async/`runTest`/`TestClock` `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/linux_app_expert.py`**
  - **LX-1:** Remove `**UI Toolkits**` through `**Security**` and the empty `## Core Expertise`
    heading.
  - **LX-2:** Remove every portal/global-shortcut, HiDPI, event-loop-mixing, user-environment, tray,
    Wayland-security, inotify, journal-level and absolute-path bullet, then remove the empty
    `## Critical Gotchas` heading.
  - **LX-3:** Remove only the GTest/GLib/Qt Test `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/linux_kernel_driver_expert.py`**
  - **KE-1:** Remove `**Driver model and lifecycle**` through `**Diagnosis**`, including
    probe/defer, binding, locking/context, interrupt, DMA, power-management, userspace-ABI, kbuild,
    upstream/out-of-tree, kernel-Rust, development-loop mechanics and diagnosis exposition, except
    the `**Development loop as targets**` rule at source 106-107. Keep that rule verbatim and keep
    `## Core Expertise`: building, booting, loading and instrumenting belong in runner
    targets/scripts, never in a command line the reply asks someone to paste.
  - **KE-2:** Remove every stack-size, FPU, userspace-input, jiffies, WARN/BUG, printk, MMIO,
    wide-value-composition, device-layout, unload-race and hardirq-lock bullet, then remove the
    empty `## Critical Gotchas` heading. The wide-value text at source 124-126 is inline kernel
    exposition removed here only; it is not `clauses.USERSPACE_C_HAZARDS` and is not part of CL-2.
  - **KE-3:** Remove only the KUnit `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/macos_app_expert.py`**
  - **MC-1:** Remove `**UI**` through `**Diagnosis**` and the empty `## Core Expertise` heading.
  - **MC-2:** Remove the main-thread AppKit and sandbox file-access bullets, the Info.plist crash
    clause, and the open/save-panel and menu-bar bullets. Keep `## Critical Gotchas` and this
    sentence verbatim as a standalone bullet: “A change that needs a usage description, a Signing &
    Capabilities setting or an entitlement the project lacks names it under **Blockers**”.
  - **MC-3:** Remove only the `XCTest` `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/web_app_expert.py`**
  - **WE-1:** Remove every progressive-enhancement, frame-budget, JS/TS, HTML/CSS, WebSocket,
    worker, input-event, cross-browser, security-mechanism, storage, WASM, mobile and CSS/TS/
    teardown paragraph in `## Core Expertise`. Keep the heading and replace its body with the
    grammatical protected form `**Security**: A security, accessibility or cross-browser problem
    you see outside the change goes under **Seen and not acted on**.` The routing sentence itself
    is unchanged.
  - **WE-2:** Remove the HTTPS secure-context clause and mixed-content bullet. Keep
    `## Critical Gotchas` and this exact lowercase clause in a grammatical bullet: “a change that
    needs HTTPS, a browser flag or a cross-origin header the deployment lacks names it under
    **Blockers**”. The settled remaining bullet is `- **Deployment prerequisite**: a change that
    needs HTTPS, a browser flag or a cross-origin header the deployment lacks names it under
    **Blockers**`; the label is new, the protected clause is not.
  - **WE-3:** Remove only the `Vitest or Jest` `*Unit tests*:` paragraph.
- **`devpro/definitions/agents/windows_app_expert.py`**
  - **WI-1:** Remove `**UI**` through `**Diagnosis**` and the empty `## Core Expertise` heading.
  - **WI-2:** Remove every STA, CharSet, ConfigureAwait, bitness, MAX_PATH, UAC-virtualization and
    thread-pool bullet, then remove the empty `## Critical Gotchas` heading.
  - **WI-3:** Remove only the `xUnit or MSTest` `*Unit tests*:` paragraph.
- **`devpro/clauses.py`**
  - **CL-1:** Remove `data_race_frame`, its docstring and `TSAN_VISIBILITY` only with or after C-3
    and CPP-3 remove both call sites. Do not touch `ASSERT_UNDER_NDEBUG`, `SANITIZER_SUITE` or any
    testing clause.
  - **CL-2:** Remove `USERSPACE_C_HAZARDS` and its explanatory comment only with or after C-5 and
    CPP-5 remove both call sites. The comment begins “Hazards of C and C++ as the language defines
    them”. Do not route the kernel's inline wide-value text through this unit.

**TEST:** Add the tests below to `tests/render/test_render.py` and check in one new fixture,
`tests/render/agent_content_baseline.json`. No existing test is changed, split or made obsolete.
Reuse the module-scoped `shared_renders` fixture; the new tests add no render invocation. The
fixture is authored once from the 15 pre-change definitions rendered into the fixture's `a0lite`
slot and the unit table above, and is never regenerated from the post-change output. Its oracle
is that pre-change text plus the explicit removals and protected islands above, not the
implementation's own output.

The fixture holds, using whitespace normalization only (`" ".join(text.split())`):

- the 15 agent filenames;
- `baseline`: for each agent, the complete ordered `paragraphs` and `headings` of its pre-change
  rendered body after the frontmatter carrier. Paragraphs are blank-line-delimited; headings carry
  their level and text and exclude fenced code. This baseline, not the excision units' named
  examples, is the preservation oracle for every unlisted paragraph and heading;
- `retained`: for each agent, exactly the `baseline` paragraphs that survive whole. It includes
  every paragraph carrying a local rule named by the preservation contract: identity and routing,
  surviving `## Core Principles` rules, surviving `## Build and Dependencies` rules, surviving
  testing/review/output/directive rules, and the protected `## Core Expertise` paragraphs named by
  the units. It also includes every unlisted paragraph. A wholly removed paragraph or a mixed
  paragraph is never a whole-paragraph `retained` entry: a mixed paragraph's whole-text survival is
  not asserted, only its `removed` fragments and `protected_fragments`. In particular, the PY-4,
  IO-2, MC-2, WE-1, WE-2 and SH-3 source paragraphs are mixed and stay out of `retained`. The KE-1
  `**Development loop as targets**` paragraph survives whole and is a `retained` entry, a
  provenance hold like RS-5;
- `shared_groups`: exactly 59 entries, each with the normalized paragraph text and the sorted agent
  filenames that carried it before the change;
- `removed`: for every unit, the normalized paragraphs it wholly removes and, for each mixed
  paragraph, the full pre-change source paragraph that identifies its `baseline` entry together
  with the exact normalized fragments removed from it, keyed by unit and agent. A mixed entry's
  source paragraph is a locator only, never an expectation that the whole paragraph is absent;
- `protected_fragments`: the exact surviving islands in the PY-4, IO-2, MC-2, WE-1, WE-2 and SH-3
  mixed paragraphs; and
- `headings_present` and `headings_absent`: a complete partition of every `baseline` heading by
  intended survival, not only the two sections the units empty. `## Core Expertise` is present
  for python, rust, shell, linux-kernel and web, and absent for c, cpp, go, lua, typescript,
  android, ios, linux, macos and windows. `## Critical Gotchas` is present for python, ios, macos
  and web, and absent for c, cpp, go, lua, rust, shell, typescript, android, linux, linux-kernel
  and windows. Every other baseline heading is present.

The tests are integration tests of the delivered render path, except the clause-source test, which
is a unit test. All use the real renderer and real definition modules; nothing is mocked. The
`shared_renders` setup renders every slot once and fails on a nonzero status or a warning-or-above
log record, so a partial or noisy render cannot pass as a baseline.

1. **`test_agent_content_preserves_shared_and_local_rules`** — new integration test. Read each of
   the 15 `agents/<name>.md` bodies in `shared_renders.slots["a0lite"]`. Assert the fixture has 59
   shared groups. For each agent, classify every `baseline` paragraph against `removed`: a wholly
   removed paragraph is asserted absent by test 2; a mixed source paragraph is exempt from
   whole-paragraph survival and is checked only through its removed fragments and
   `protected_fragments`; and every other baseline paragraph, whether or not an excision unit lists
   it, must occur as a complete normalized paragraph in that agent.
   Assert `retained` is exactly that wholly surviving set, so a mixed source never appears in it,
   a survivor cannot be omitted from it, and every `retained` paragraph occurs complete. Assert
   every shared-group paragraph occurs in every agent listed for it, and every
   `protected_fragments` entry occurs in its agent. The oracle is the pre-change baseline and the
   ARCHITECTURE statements that local rules and shared paragraphs survive. A wrong implementation
   that deletes or rewords a local rule, drops one member of a shared group, loses a protected
   island, or deletes an unlisted paragraph or a whole unlisted section fails this test.
2. **`test_agent_content_removes_domain_exposition`** — new integration test. Over the same real
   a0lite rendered bodies, assert every wholly removed paragraph and every removed fragment in
   `removed` is absent from its named agent. Never assert absence of a mixed entry's full source
   locator; test 1 checks its protected fragments. Include the C/C++ shared-fragment call-site text,
   every agent-specific unit-test lead-in, and the kernel's inline wide-value text. The oracle is
   the unit table, not a post-change diff. A wrong implementation that leaves any named tutorial
   paragraph, bullet, lead-in or shared fragment in a rendered definition fails.
3. **`test_agent_content_section_headings_follow_content`** — new integration test. In each
   a0lite rendered agent, assert every `headings_present` entry occurs, every `headings_absent`
   entry does not, and no `##` heading outside a fenced code block has an empty body. Since the two
   lists partition the complete baseline headings, deleting an unlisted section heading fails. For
   the empty-body check, a `##` section runs to the next heading at level 1 or 2, and a descendant
   heading at level 3 or deeper counts as content: a section whose content is entirely `###`
   subsections is not empty. A wrong implementation that leaves an empty
   `## Core Expertise`/`## Critical Gotchas` heading, removes a heading still hosting a protected
   rule, leaves a heading for a section its units emptied, or deletes an unlisted heading fails.
   This checks structure because the ARCHITECTURE rule makes heading lifetime part of the
   contract, without rejecting a future unrelated section that holds subsection content.
4. **`test_retired_c_clause_definitions_and_comment_are_gone`** — new unit test. Import
   `devpro.clauses`, read its source and the C/C++ definition sources, and assert
   `data_race_frame`, `TSAN_VISIBILITY` and `USERSPACE_C_HAZARDS` are absent as attributes and
   source references, and that CL-2's opening comment sentence is absent. The oracle is CL-1/CL-2.
   A wrong implementation that removes rendered call sites but leaves an unused definition,
   call-site reference or the explanatory comment fails.

Run the existing `test_no_prompt_repeats_a_passage`,
`test_no_rendered_definition_passes_the_line_cap`, and `test_every_banner_names_its_source` over the
same fixture as regression checks. They remain unchanged; the first checks the SPEC rendering
invariant, the second the line cap, and the third source provenance. No test in this design has
been run.

### [The dispatch gate](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md#the-dispatch-gate)

**CODE:** In `devpro/profiler/gate.py`, separate the target judgment from Claude's payload and
description judgment. One helper reads the active plan's package IDs through the existing
`_package_ids`/`doccheck.planform` path and applies `WHOLE_DOCUMENTS`; both Claude's
`dispatch_refusal` and the a0lite target-only gate call it. Claude's missing-header,
unknown-target, description-bracket, refusal-text and exit behavior stays exactly as it is. The
a0lite path takes an already parsed target, judges no description, and returns no refusal for a
package ID or a whole document; for any other target it names the target, the accepted header form
and every valid target, and where no plan or status table can be read it uses the same
no-rows/unreadable reason Claude uses. It reads no brief and writes nothing.

**TEST:** Add one new unit test to `tests/profiler/test_profiler.py`,
`test_claude_dispatch_refusal_keeps_target_and_description_contract`, over the existing
`scratch_project` fixture and `STATUS_PLAN`. It calls `devpro.profiler.gate.dispatch_refusal` with
real JSON payloads and the real plan reader, with nothing mocked: a brief whose first non-blank
line is `Fix the parser` is refused naming that line and the accepted form
`devpro-dispatch: <target>`; a `P1` header with `[P1] fix` passes; a `P1` header with `[P2] fix` is
refused naming both; and a `P9` header with `[P9] fix` is refused naming `P9` and the valid targets.
Its oracle is the SPEC Plan Status Form Claude paragraph and `STATUS_PLAN`, never the
implementation's own output. A wrong implementation that drops or raises on the missing-header
refusal, drops the description check, stops checking Claude's target, or changes the shared target
set fails it. No existing test changes or becomes obsolete.

### [Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)

**CODE:** In `devpro/profiler/cli.py`, keep `profiler gate claude` reading the bounded stdin payload
and add `profiler gate a0lite --target <target>` as the target-only form. It resolves the project
root as the other profiler commands do, calls the shared target judgment, writes nothing to stdout,
exits 0 on a pass and 2 with the refusal on stderr on an unknown target or a gate failure, and reads
no stdin in the a0lite form. A malformed gate command line is a gate failure, not a usage path that
passes. In `devpro/profiler/hooks.py`, add the line
`  devpro profiler gate a0lite --target <target>  (run by the plugin entry, not by hand)` to
`USAGE`, leaving `gate_command` and Claude's hook wiring unchanged.

**TEST:** Add six integration tests to `tests/profiler/test_profiler.py`, all through the existing
`run_verb` fixture, the real `devpro` CLI surface, and `scratch_project`, with nothing mocked; the
plan cases write the existing `STATUS_PLAN` text. The `gate claude` cases feed their payload by
replacing `sys.stdin` with a text wrapper over the payload bytes, so the real bounded stdin path
reads it.

1. `test_a0lite_gate_accepts_package_and_whole_document_targets` — new, parametrized over `P1`,
   `P2`, `design`, `plan` and `no-doc-or-ticket`; with a plan present, each exits 0 with empty
   stdout and stderr. Its oracle is the SPEC target rule and `STATUS_PLAN`. A wrong implementation
   that accepts only packages or only whole documents, requires a description, or reads stdin fails
   it.
2. `test_a0lite_gate_refuses_an_unknown_target_naming_the_valid_ones` — new, target `P9` with a
   plan; it exits 2 with empty stdout, and stderr names `P9`, `design`, `plan`,
   `no-doc-or-ticket`, `P1`, `P2` and the accepted header form, and does not require `[P9]`. Its
   oracle is the SPEC target rule and `STATUS_PLAN`. A wrong implementation that accepts `P9`,
   omits the valid alternatives, or imports Claude's description requirement fails it.
3. `test_a0lite_gate_without_a_plan_accepts_whole_documents_and_refuses_a_package` — new, no plan;
   `design` exits 0 and `P1` exits 2 with empty stdout, and stderr names `P1`, the accepted header
   form `devpro-dispatch: <target>`, `design`, `plan`, `no-doc-or-ticket`, and the
   no-plan/no-row reason that no plan is under way and no target names a row. Its oracle is the SPEC
   a0lite trigger, every call whether or not a plan is under way, and its target rule. A wrong
   implementation that gates only while a plan exists, as opencode does, accepts a package with no
   plan, or prints only the no-plan reason fails it.
4. `test_gate_claude_payload_contract_through_cli` — new, two payloads through
   `run_verb(["profiler", "gate", "claude"])`, each carrying `cwd` as the scratch project and a real
   `tool_input`. The `P1` header with `[P1] fix` exits 0 with empty stdout and stderr; the `P1`
   header with `[P2] fix` exits 2 with empty stdout and a refusal naming both bracket targets. Its
   oracle is the SPEC Claude description-and-target contract and `STATUS_PLAN`. A wrong
   implementation that routes `gate claude` to usage, exits 0 on refusal, writes the refusal to
   stdout, or drops the payload/description check fails it.
5. `test_a0lite_gate_with_an_unreadable_status_table_refuses_a_package` — new. Write `STATUS_PLAN`
   as `ACTIVE_PLAN.md` and make `ACTIVE_PLAN_STATUS.md` a dangling symlink, so a plan exists but
   reading its status document raises `OSError`. Run `gate a0lite --target P1`; it exits 2 with
   empty stdout, and stderr names `P1`, the accepted header form `devpro-dispatch: <target>`,
   `design`, `plan`, `no-doc-or-ticket`, and that the plan's status table cannot be read. Its
   oracle is the SPEC target refusal and the ARCHITECTURE dispatch-gate statement that an
   unreadable table uses Claude's no-rows/unreadable reason. A wrong implementation that treats an
   unreadable table as a pass or exits 1 fails it.
6. `test_a0lite_gate_malformed_command_line_is_a_gate_failure` — new. Run
   `run_verb(["profiler", "gate", "a0lite"])` with no `--target`; it exits 2 with empty stdout and
   a refusal naming the gate failure and the `--target` form. Its oracle is the CODE malformed-line
   contract. A wrong implementation that prints usage and exits 0 or 1 fails it.

The existing `test_non_hook_output_prints_on_stdout` changes only in its no-subcommand branch: in
addition to comparing `out` with `USAGE`, it independently asserts
`any(line.strip() == "devpro profiler gate a0lite --target <target>  (run by the plugin entry, not by hand)"
for line in out.splitlines())`. The literal command form, not `USAGE` itself, is the oracle for
that line, so a wrong a0lite usage line omitting `--target` fails. Its other assertions remain
unchanged. No test is deleted. These tests reuse the existing fixtures and add no setup or render,
only the CLI invocations.

### [a0lite entry](PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md#a0lite-entry)

**CODE:** In `devpro/harnesses/resources/a0lite/extensions/devpro.py`, after parsing the header
target, run the installed wrapper as `profiler gate a0lite --target <target>` in a worker thread
before generating the dispatch id, recording or reporting the launch, or opening the child's
terminal. Reuse the wrapper path and time-bound subprocess discipline; the entry still imports only
`address` and `values` from devpro. A pass leaves the dispatch unchanged. An unknown target adds
the gate's refusal, including the valid alternatives, to the same `failures` list as header, agent
and model failures, so all are returned together and nothing starts, records or reports. A gate
that cannot start, runs past the bound, or returns nonzero adds its stderr as a refusal; one that
returns no refusal text is named as a gate failure. Neither is ever a pass. Do not change capture,
notes, bridge, board or follow-up behavior.

**TEST:** In `tests/install/test_a0lite_entry.py`, reuse the real pinned-a0lite `a0lite`, `provider`
and `status_plan` fixtures, the stub model provider, and the `_parent`, `_tool_texts` and `_stores`
helpers; no devpro code is mocked.

1. `test_a_dispatch_with_an_unknown_target_is_refused_before_launch` — new integration test. Script
   a valid architect dispatch with `devpro-dispatch: P9`, then a parent reply, and no child reply.
   Run the real parent. Assert the tool result names `P9`, `design`, `plan`, `no-doc-or-ticket`,
   `P1`, `P2`, and the accepted header form `devpro-dispatch: <target>`; `provider.child_requests`
   is empty; and the profiler store set is unchanged. Its oracle is the SPEC Plan Status Form a0lite
   paragraph and `STATUS_PLAN`. A wrong implementation that validates only header form, validates
   after the capture, or launches before refusing fails it.
2. `test_a_dispatch_with_a_whole_document_target_needs_no_plan` — new integration test, with no
   `status_plan` fixture, a valid architect and `devpro-dispatch: design`, and a child answer.
   Ensure `ACTIVE_PLAN.md` is absent for the run and restore any prior file afterward, since the
   `a0lite` fixture is module-scoped. Assert the child request occurs and its brief arrives
   unchanged. Its oracle is the SPEC a0lite
   trigger at every call whether or not a plan is under way and its whole-document target set. A
   wrong implementation that gates only while a plan exists or rejects a whole-document target
   fails it. It adds one real a0lite child session and no new fixture or fake.
3. Change the existing `test_a_dispatch_out_of_form_is_refused_naming_why`: its second call keeps
   the invalid agent and model and `P9`, but the target is now judged too. Replace
   `assert "P9" not in second` with assertions that `P9`, `design`, `plan`, `no-doc-or-ticket`,
   `P1`, `P2`, and the accepted header form `devpro-dispatch: <target>` are named alongside
   `devpro-nobody` and `m`; keep its no-child and no-store assertions. This is the only existing
   test changed in `tests/install/test_a0lite_entry.py`. No test is deleted:
   `test_a_background_start_for_no_package_row_writes_no_note` in `tests/profiler/test_profiler.py`
   remains direct-capture defensive coverage, and the P1/P2 launch and note tests remain unchanged.
4. `test_a_dispatch_gate_failures_are_refused_before_launch` — new integration test, parametrized
   over three failures of the scratch install's `PLUGIN / "tools" / "devpro.sh"`, each arranged
   through the wrapper's public command-line interface and restored in `finally` because the
   `a0lite` fixture is module-scoped: `cannot-start` renames the wrapper aside; `empty-stderr`
   replaces it with an executable that exits 7 without output; and `timeout` replaces it with an
   executable that sleeps past the entry's gate-subprocess bound. For every case, use `a0lite`,
   `provider` and `status_plan`, a valid architect and `devpro-dispatch: P1`, a parent follow-up
   reply, a sentinel child answer that must never be requested, and `before = _stores(...)`. Run the
   real parent. Assert the tool result names a gate failure and the case's cause: the wrapper did
   not start, the gate returned no refusal text, or the gate ran past its bound; assert
   `provider.child_requests == []` and `_stores(a0lite.project) == before`. The oracle is the
   ARCHITECTURE a0lite-entry and dispatch-gate fail-closed statements. A wrong implementation that
   catches the launch `OSError` or timeout and continues, or treats a nonzero gate's empty stderr
   as a pass, fails it. It adds one real parent session per case; only the timeout case waits out
   the bound, and no wrapper change leaks into another test.
