# P6 post-plan review

## Scope and synthesis

Three independent seats reviewed the landed P1-P5 range `2536b61c^..6cdbaf94`, the current source
and tests, the project documents and `ACTIVE_DESIGN.md`: `devpro-architect` for structure and the
project documents' claims, `devpro-python-coder` for implementation and tests, and
`devpro-prompt-engineer` for the agent definitions and project documents. None read
`ACTIVE_PLAN.md`; each judged what shipped against the project's standards and fitness for purpose.
This document de-duplicates and reconciles their reports. No fix is made in P6.

Severity is synthesized as High, Medium and Low. Overlapping findings are merged: the malformed-target
gate failure (architect W2, Python 1), the dangling references (architect W3, Python 2,
prompt-engineer 4), and the refusal-text contract (architect W1/N1/N2, prompt-engineer 5).

## Findings

### H1 — Local testing rules were excised, and the fixture requires their absence

`PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md:3-7` says every local
rule for testing survives. Several removed paragraphs are project conventions, not API exposition:

- `devpro/definitions/agents/shell_dsl_coder.py` at `2536b61c^:108` carried "the framework the
  project already uses, or bats where it has none." Current `shell_dsl_coder.py:79` keeps only the
  `*Unit tests*:` label and shared clauses. Fixture `SH-3`
  (`tests/render/agent_content_baseline.json:4153`) requires the fragment to be absent.
- `devpro/definitions/agents/typescript_coder.py` at `2536b61c^:230-233` carried the runner
  convention, awaited promise assertions, fake timers/"never real sleeps", and `expectTypeOf`.
  Current `typescript_coder.py:127-128` has only generic shared clauses. Fixture `TS-3`
  (`agent_content_baseline.json:3868`) requires the whole paragraph to be absent.
- The same project-convention pattern is removed from C (`2536b61c^:141-142`, fixture `C-6`), C++
  (`2536b61c^:160-161`, `CPP-6`), and Lua (`2536b61c^:226-231`, `LUA-10`).

The fixture's `removed` classification is the defect: the passing preservation test enforces the
over-removal rather than detecting it.

**Recommendation:** restore the local testing rules, reclassify the affected fixture entries as
retained or protected, and keep the shared clauses. Re-run the preservation tests against the
restored rules.

*Source: prompt-engineer finding 1.*

### H2 — Python's local build, dependency and target rules were excised

- `devpro/definitions/agents/python_coder.py` at `2536b61c^:46-51` defined the Python floor and
  required a created project to declare `requires-python`, the type checker's and linter's targets
  to be set to the floor, and an existing config that sets neither to be reported and left alone.
  This is local build/target behavior, not language tutorial. It is gone from current
  `python_coder.py:52-58`, and fixture `PY-2` (`agent_content_baseline.json:3727`) marks the whole
  paragraph removed.
- `python_coder.py` at `2536b61c^:128-131` required a venv, `pyproject.toml` for new work, no global
  installs, and the `requirements.txt`/`pyproject.toml` split. No equivalent survives in current
  `python_coder.py:60-75`; `VENV_PROBE_RULE` (`devpro/clauses.py:277-278`) covers only probe
  imports. Fixture `PY-5` (`agent_content_baseline.json:3769`) marks it removed.

Both fall under the ARCHITECTURE leaf's "build" and "dependencies" categories.

**Recommendation:** restore the Python floor/target rules and the venv/packaging rules, and
reclassify their fixture entries. Keep `VENV_PROBE_RULE` for its narrower probe-import job.

*Source: prompt-engineer finding 2.*

### M1 — Other normative local rules were excised inconsistently

The protected-fragment mechanism saved some agent-specific rules but not analogous ones elsewhere.
Examples of normative local rules now classified as removable exposition:

- `devpro/definitions/agents/ios_app_expert.py` at `2536b61c^:75`: "Never force-unwrap in production
  unless invariant is provably maintained." Fixture `IO-2`
  (`agent_content_baseline.json:4108`) requires its absence, while the comparable Python
  mutable-default rule is protected (`PY-4`, `agent_content_baseline.json:4168`). Current
  `ios_app_expert.py:30-32` keeps only the Blockers bullet.
- `devpro/definitions/agents/lua_coder.py` at `2536b61c^:30-35`: the `nil, err` versus
  `error(msg, 2)`/`pcall` convention (fixture `LUA-1`).
- `devpro/definitions/agents/linux_app_expert.py` at `2536b61c^:44-51`: "Desktop integration ships
  its `.desktop` file, icons and MIME type XML" and "A service ships with its complete unit file"
  (fixture `LX-1`). Current `linux_app_expert.py:31` goes straight from principles to build clauses.
- `devpro/definitions/agents/linux_kernel_driver_expert.py` at `2536b61c^:79-84`: "A change lands
  with the Kbuild and Kconfig entries that build it" (fixture `KE-1`). Current
  `linux_kernel_driver_expert.py:33-36` keeps only the development-loop rule.
- `devpro/definitions/agents/web_app_expert.py` at `2536b61c^:77-79`: "a real device the tests did
  not run on is unverified" (fixture `WE-1` mixed fragments). Current `web_app_expert.py:67-68`
  covers only browsers the run did not cover.
- `devpro/definitions/agents/android_app_expert.py` at `2536b61c^:29-31`: "Avoid `!!` except where
  the invariant is provably maintained — add a comment" (fixture `AN-1`).

These are normative seat rules for design, build, testing and reporting, not descriptive API facts.

**Recommendation:** re-review the removed set against the ARCHITECTURE leaf, restore the normative
rules, and give them the same fixture protection as `PY-4`, `IO-2`, `MC-2`, `WE-1`, `WE-2` and
`SH-3`.

*Source: prompt-engineer finding 3.*

### M2 — Three rendered definitions carry dangling internal references

The excision removed the referents but left the pointers, and the fixture requires the surrounding
paragraphs verbatim:

- `devpro/definitions/agents/python_coder.py:18` still says "establishes the Python you write for
  (*Python floor*)". PY-2 removed the `**Python floor**` section; current `## Core Expertise`
  (`python_coder.py:32-42`) holds only the text-I/O rule. `grep -n "Python floor"
  devpro/definitions/agents/python_coder.py` returns only line 18.
- `devpro/definitions/agents/typescript_coder.py:54-55` still calls the test runner "the exception
  (*Unit tests*)". TS-3 removed the `*Unit tests*:` paragraph; current `typescript_coder.py:127`
  starts directly with the shared scope clause. `grep -n "Unit tests"
  devpro/definitions/agents/typescript_coder.py` returns only line 55.
- `devpro/definitions/agents/lua_coder.py:76` still routes boundary violations "ahead of the
  `nil, err` or `error(msg, 2)` the failure rule above calls for". LUA-1 removed that failure rule;
  current `## Core Principles` (`lua_coder.py:22-37`) has no failure rule. `grep -n "failure rule"
  devpro/definitions/agents/lua_coder.py` returns only line 76.

The retained-paragraph assertions cannot see that the referenced section or rule is gone.

**Recommendation:** restore the referents under H1/H2/M1, or remove/repoint the three references and
update the fixture's retained/removed entries. The Lua reference is also a symptom of M1.

*Source: architect W3, Python 2, prompt-engineer 4.*

### M3 — A malformed a0lite target can raise out of the gate instead of returning a refusal

`devpro/harnesses/resources/a0lite/extensions/devpro.py:252-270` catches only
`subprocess.TimeoutExpired` and `OSError` around the gate subprocess. `subprocess.run` also raises
for arguments it cannot put on the command line:

- a NUL-bearing target raises `ValueError: embedded null byte`;
- a lone-surrogate target raises `UnicodeEncodeError`.

Both targets are accepted by `values.header_line_target`, whose pattern is
`^devpro-dispatch:\s*(\S+)$` (`devpro/profiler/values.py:146-154`). The exception propagates through
`asyncio.to_thread(_gate, target)` and out of `dispatch`. The pinned a0lite tool runner catches it
and returns `Result(f"Error: {e}", False)`
(`.venv/lib/python3.15/site-packages/a0lite/extensions/tools.py:128-134`), so no child starts, but
the dispatcher gets a generic exception rather than the contracted gate-failure refusal naming the
target, accepted form and valid targets. The existing gate-failure tests cover a missing wrapper,
empty stderr and a timeout, not an argument the OS refuses.

**Recommendation:** catch `ValueError`/`UnicodeError` (or `Exception`) in `_gate` and return a named
gate failure, preserving the fail-closed refusal; add a test driving a NUL-bearing target through
the tool.

*Source: architect W2, Python 1.*

### M4 — The a0lite refusal text does not meet the documented contract

Three related text defects:

- `PROJECT_DOCS/SPEC/plan-status-form.md:80-84` says a refusal names "the line it found or the
  target, the accepted form and the valid targets." For a missing header,
  `devpro/harnesses/resources/a0lite/extensions/devpro.py:132-135` names the line and header form
  only; because `target` is None, the gate that computes valid targets is not run
  (`devpro.py:141-144`). Claude's missing-header refusal does carry the list
  (`devpro/profiler/gate.py:129-133`).
- `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md:55-58` says a failed call names "each failure
  and the accepted form," but the operational gate-failure strings at
  `devpro/harnesses/resources/a0lite/extensions/devpro.py:262-270` name only the gate failure ("the
  wrapper did not start", "ran past its bound", "returned no refusal text").
- A target refusal is joined with a doubled lead: `a0lite_refusal` returns `refused: ...`
  (`devpro/profiler/gate.py:93-97`) and `dispatch` prefixes `dispatch refused: `
  (`devpro/harnesses/resources/a0lite/extensions/devpro.py:145-146`), producing
  `dispatch refused: refused: no row ...`.

The fail-closed behavior is sound; the text and the documents disagree.

**Recommendation:** decide whether code or documents change. Include valid targets in the
missing-header refusal and the accepted form in operational gate failures, or narrow the documents
to the target-refusal branch; remove the doubled `refused:` lead and assert the exact refusal text.

*Source: architect W1/N1/N2, prompt-engineer 5.*

### L1 — The new test stubs use `/bin/sh`, contrary to the repository shell convention

`tests/install/test_a0lite_entry.py:509` and `:512` write executable stubs beginning `#!/bin/sh`
with no stated reason. `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shell-in-this-repository-is-bash.md:3-7`
requires `#!/usr/bin/env bash` or a stated reason for another shell;
`clauses.SHELL_HOUSE_STYLE` (`devpro/clauses.py:312`) explicitly includes test stubs.

**Recommendation:** use `#!/usr/bin/env bash` for the stubs, or state in the test why `sh` is
required.

*Source: architect N3.*

### L2 — The `clauses.py` "Critical gotchas" section banner is left empty

`devpro/clauses.py:409-411` now has the `# ─── Critical gotchas ─...` banner immediately followed
by the `# ─── Parallel execution ─...` banner. CL-2 removed `USERSPACE_C_HAZARDS`, the section's
last content, but not its banner. The new ARCH leaf states the heading rule for agent definitions
(`PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md:16-18`);
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/obviated-code-is-deleted-not-parked.md`
says obviated structure is deleted, not parked.

**Recommendation:** remove the empty banner, or record why the section is being kept.

*Source: architect N4.*

### L3 — The heading test's fence detector misreads inline triple-backtick text

`tests/render/test_render.py:721-729` and `:744-752` open a fence on any line beginning with three
backticks or tildes. A backtick fence's info string cannot contain a backtick, so a wrapped line
beginning ```` ```def get_subtyped... ```` is not a fence. The pre-change Python definition
(`git show 2536b61c^:devpro/definitions/agents/python_coder.py`) wrapped its keyword-only-parameter
example so that a line began exactly that way, and the fixture's nine Python baseline headings
correctly show it was not treated as one. No current agent in the 15 has that shape, so the tests
pass, but a future definition that wraps inline code to the start of a line will make
`_body_headings` drop every later heading and fail `headings_present` spuriously.

**Recommendation:** open a backtick fence only when the text after the run contains no backtick, and
close a fence only on a line holding the run plus whitespace.

*Source: Python 3.*

## Strengths

- The a0lite gate reuses Claude's package-target logic through one `_target_judgment` rather than
  reimplementing the status-table read (`devpro/profiler/gate.py:49-66`), so the two harnesses
  cannot drift on the target set.
- The plugin entry remains import-light and fail-closed for the expected operational failures: the
  gate runs in a worker thread before the dispatch id, capture, running set or terminal
  (`devpro/harnesses/resources/a0lite/extensions/devpro.py:141-150`), and the entry still imports
  only `address` and `values` from devpro.
- The agent-content fixture's `baseline` matches the pre-change render exactly for all 15 agents;
  the current render preserves all 59 shared paragraph groups, all protected local-rule fragments,
  and no empty heading at any level.
- The removed C/C++ clause names have no remaining source call sites, and the source edits stayed in
  definition modules and `clauses.py`, not in the untracked rendered/install trees.
- Identity and routing metadata is unchanged in all 15 definitions (`name`, `description`, `tools`,
  `category`, `color`), and the opening target-discovery paragraphs survive.

## Verification reported by the reviewers

- `just test tests/render/test_render.py tests/profiler/test_profiler.py -q`: 341 passed,
  2 deselected; bun, `check-links` and `check-wheel` passed.
- `just test-slow tests/install/test_a0lite_entry.py -k gate_failures -q`: 1 passed (the timeout
  gate-failure case).
- `just lint`: passed.
- `just check-links`: 528 links, 0 broken; 152 documents, 0 problems.
- Independent checks against a render of `2536b61c^`: the fixture's baseline paragraphs and headings
  match the pre-change a0lite render for all 15 agents; the post-change render's actual
  removals/additions are exactly the fixture's classified removals plus the expected mixed-paragraph
  results; all 59 shared groups retain every non-removed member. Claude's `dispatch_refusal` output
  was identical before and after the change for missing-header, valid, mismatched-description,
  unknown-target, no-description and whole-document cases with a plan, no plan, and an unreadable
  status table.

## Relationships for burndown grouping

H1, H2 and M1 share one excision-boundary root cause: local rules were classified as exposition,
and the fixture now enforces their absence. M2 is largely a consequence of those removals; restoring
the referents resolves it, and any remaining pointers can be repointed in the same change. M3 and
M4 are separate gate-refusal contract defects. L1-L3 are independent small fixes.
