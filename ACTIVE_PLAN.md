# ACTIVE_PLAN — the guardrail hook is removed

Release: 0.22.0

The source is the accepted design, `ACTIVE_DESIGN/`, read from its
[entry point](ACTIVE_DESIGN/entry-point.md). Each package cites the entry leaves it implements. A
package restates an entry's clause only under **Constraints**, where it rules out a likely wrong
turn. Where a package's text and its entry disagree, the entry governs, and the report names the
line.

The version is already bumped for this cycle, so no package bumps it:
`grep -n '__version__ = ' devpro/__init__.py` → `76:__version__ = "0.22.0"`, above the latest tag
(`git tag --sort=-creatordate | head -1` → `v0.21.0`)
([Version has one home](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/version-has-one-home.md)).

Every package is shipped. The plan is in release 0.22.0, and the `development` skill's
`references/release.md`, *Scope*, sets every package of a release's plans to shipped.

## Packages

| ID | Title | Lifetime | Rating | Agent | Runs after |
| --- | --- | --- | --- | --- | --- |
| P1 | The kbase skill states its `.index/` rule | shipped | mechanical | `devpro:python-coder` | — |
| P2 | The opencode guardrail goes, and a user-level install copies the entry alone | shipped | mechanical | `devpro:python-coder` | P1 |
| P3 | The claude guardrail goes, and its registration file stays as the hook registration | shipped | expert | `devpro:python-coder` | P2 |
| P4 | The agents file's edit-tools rule goes | shipped | mechanical | `devpro:python-coder` | P3 |
| P5 | The installation reference stops naming the guardrail | shipped | mechanical | `devpro:python-coder` | P4 |
| P6 | The README stops naming the guardrail | shipped | mechanical | `devpro:tech-writer` | P5 |
| D1 | The contract documents | shipped | mechanical | `devpro:prompt-engineer` | P6 |
| C1 | The CONVENTIONS changes | shipped | mechanical | `devpro:prompt-engineer` | D1 |
| R1 | Post-plan review | shipped | expert | the post-plan reviewers | C1 |
| B1 | Post-plan burndown — drafting | shipped | expert | `devpro:architect` | R1 |

## Sequencing

- Every package runs alone, in the order of the table. P1 to P5 share the build and the test
  suite. P2 and P3 each edit `devpro/install/install.py`, `devpro/harnesses/opencode.py` and
  `tests/install/test_install.py`. P3 and P4 each edit `devpro/harness.py` and the four harness
  modules, `devpro/harnesses/claude.py`, `opencode.py`, `mage.py` and `a0lite.py`.
- P1 runs first. The guardrails' `.index/` check does a job that stays: kbase's tooling alone
  touches `.index/`. P1's rule takes that job over, so P2 and P3, which delete both guardrails,
  name P1's `render-diff` runs as their precondition. The guardrails' check on shell writes and the
  agents file's edit-tools rule go with nothing in their place: a pure removal.
- P2 runs before P3. P3's change to `test_a0lite_project_install_writes_its_plugin_folder` takes
  the form of P2's new test. `Harness.guardrail` has no default until P3, so P2 deletes only the
  comment above `devpro/harnesses/opencode.py`'s `guardrail=None`, which P2 makes false, and P3
  deletes the line.
- P4 runs after P2 and P3. No commit ships the guardrails' shell-write check without the rule it
  enforces.
- P5 and P6 run after P3. The sentences they delete stay true until both guardrails are gone.
- D1 runs after P6. Its pairs state what P2 to P6 make true of the code, the guide and the README,
  so applied earlier they would be false at the commits between.
- C1 runs after P3. The leaf it deletes governs the two guardrail scripts until both are gone.
- **Deleted leaves and links.** No commit of this plan fails `just check-links` on a leaf D1 or
  C1 deletes.
  - The recipe reads `PROJECT_DOCS` and the root `*.md` files alone:
    `grep -n -A1 '^check-links:' justfile` → `179:check-links:`, then
    `180-  @PYTHONPATH="{{PROJECT_ROOT}}" python3 -m devpro check-links PROJECT_DOCS *.md`.
    A directory root contributes the `.md` files beneath it, and a file root is checked alone
    ([check-links](PROJECT_DOCS/SPEC/dicing-and-checks/check-links.md)). `ACTIVE_DESIGN/` is
    neither.
  - The design's two removed-leaf entries link to the leaves D1 deletes. No runner target reads
    those links: `check-design` leaves an entry heading's link unresolved
    ([check-design](PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md)), and the delta check
    reads pairs, which neither entry holds. The links stay broken from D1 until the landing commit
    deletes the design.
  - This plan names `PROJECT_DOCS/ARCHITECTURE/install/guardrail-hook.md`,
    `PROJECT_DOCS/ARCHITECTURE/install/guardrail-registration.md`,
    `PROJECT_DOCS/ARCHITECTURE/install/hook-registration.md` and
    `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/guardrails-change-together.md` in code
    spans, never as links, so its own links resolve at every commit.
- After accepting each of P1 to P5, the session runs `just retake-reference`
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
- The commit that lands the plan deletes the `ACTIVE_DESIGN/` tree, `ACTIVE_PLAN.md`,
  `ACTIVE_PLAN_STATUS.md` and `ACTIVE_PLAN_REVIEW.md`. The checkpoint gate runs over that commit:
  `just test`, then `just lint`, then `just sweep-python`. The session reads the sweep's list and
  says which pairs are one idea
  ([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md),
  [A checkpoint includes the sweep](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-checkpoint-includes-the-sweep.md)).
- After the plan lands, a step for the user, not a package: `just agents` reinstalls this
  repository's own plugin
  ([Installing this repository](PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)).
  Until then this repository's sessions still run `.claude/skills/devpro/hooks/guardrail.pl`. No
  package depends on that install.

## Every package

- **Status table.** No dispatched agent edits `ACTIVE_PLAN_STATUS.md`. The session writes every row.
- **Facts.** Before editing, re-run each fact and reference search the package states. Where the
  output does not contain the quoted answer, stop, report that fact, and edit nothing. A line
  number moved by an earlier package of this plan, the quoted text otherwise unchanged, is drift:
  report it and go on.
- **Tests.** Change the tests and fixtures the package names, as its test entry directs. A test that
  fails on behavior the package does not state it changes is reported as a finding. It is never
  edited to pass. A design entry's verbatim text that fails an existing test, such as
  `test_no_prompt_repeats_a_passage`, is reported the same way, and the text is not reworded.
- **Verification.** Check most edits by reading the file. Run a test only where an edit's
  correctness is genuinely in doubt, and then the smallest one that could fail it:
  `just test -k '<expression>'`, which forwards to pytest. It also runs bun, `check-links` and
  `check-wheel`, a build included, so it costs most of a full run. Run the done-line once, at the
  package's end, apart from observing the expected failures the package names. On this host
  `just test` takes about 16 s and `just lint` about 3 s.
- **Formatting.** A package that edits Python runs `just format-python` after its last edit and
  before its done-line. An import list the package shortens can fit on one line, and isort in
  `just lint` then refuses the parenthesized form.
- **Deletions.** Delete a file with `git rm -- <path>`, which stages the deletion. `just test` runs
  `check-wheel`, which reads the index and fails on a package-data deletion left unstaged
  ([The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md)).
- **Expected failures.** Each new-behavior check the package names states the failure it gives
  once enough of the change stands that it cannot fail on a missing file or function. Observe that
  failure before the edit that completes the change, and quote it in the report.
- **Render footprint.** A package with a **Render footprint** renders its "before" slots before
  its first edit:
  - `just render <ID>-before-claude`
  - `just render <ID>-before-gemma --family=gemma-4 --config-file=devtools/reference-maps/claude.toml`
  - `just render <ID>-before-opencode --harness=opencode`
  - `just render <ID>-before-mage --harness=mage`
  - `just render <ID>-before-a0lite --harness=a0lite`

  Each render removes and rebuilds its slot whole, so a slot of the same name left from an earlier
  plan is replaced. After the edits, render the same five as `<ID>-after-…`. Then run
  `just render-diff <ID>-before-<h> <ID>-after-<h>` for each of `claude`, `gemma`, `opencode`,
  `mage` and `a0lite`. The report quotes each `render-diff` output whole.

  Each `just render` run's output goes to `.devpro-temp/<ID>-render-<side>-<h>.log`, such as
  `P3-render-before-claude.log`. The recipe writes no log of its own, so redirect its output there.
  `render-diff` output is read and quoted, not logged.

  A footprint's paths are below the slot project, `rendered/<slot>/devpro/`. The installed tool
  tree carries a copy of the whole `devpro/` package tree at the same relative paths. It sits at
  `skills/devpro/tools/devpro/` under claude and gemma, `plugins/devpro/tools/devpro/` under
  opencode, `tools/devpro/` under mage, and `plugins/devpro/devpro/tools/devpro/` under a0lite. So
  a file the package edits under `devpro/` shows as a changed pair in every run, and a file it
  deletes shows as `Only in` the before slot. Every footprint below names the pairs beyond those
  copies.
- **Commit.** The executor does not commit. After accepting a package, the session lands it in one
  commit carrying the package's paths and its status-table row (`git commit -- <paths>`). A path
  the package creates is added first (`git add -- <path>`).
- **Report.** The report lists:
  - the done-line runs and what each returned;
  - every expected failure observed;
  - every path the package edited or deleted;
  - by path, what its runs produced: the rendered slots and each run's log
    ([A verification entry names what the run produced](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-verification-entry-names-what-the-run-produced.md)).

## P1 — The kbase skill states its `.index/` rule

**Implements:** [Code delta, Plugins](ACTIVE_DESIGN/code-delta/plugins.md). D1 applies its SPEC
side, the third pair of [SPEC delta, Plugins](ACTIVE_DESIGN/spec-delta/plugins.md).

**Scope:** `devpro/definitions/skills/kbase.py`, in two places:

- the *Locate the KB* probe paragraph's closing clause;
- *KB metadata goes through kbase*: a new second paragraph, after the one on statement markers.

**Facts:**

- `git grep -n -F 'can be refused' -- devpro/definitions` → `devpro/definitions/skills/kbase.py:40:`.
- `grep -n -E '## (Locate the KB|KB metadata goes through kbase|kbase.s own text governs)' devpro/definitions/skills/kbase.py`
  → `27:`, `59:`, `65:`. The statement-marker paragraph is lines 61 to 63.
- The body is an f-string: line 27 opens `body=f"""## Locate the KB`. Neither new text holds a
  brace.
- No test reads either passage:
  `git grep -n -E 'can be refused|statement markers in the documents' -- tests devtools` → nothing.

**Tests:** none. The entry's **TEST:** part is none.

**Expected failure:** none. No test is designed for the change, and the render footprint shows it.

**Render footprint:** beyond the copy of `definitions/skills/kbase.py`, the claude, gemma, opencode
and mage runs list the kbase skill's `SKILL.md` alone. It sits at `skills/devpro/skills/kbase/SKILL.md`
under claude and gemma, `plugins/devpro/skills/kbase/SKILL.md` under opencode and
`skills/kbase/SKILL.md` under mage. The a0lite run lists no pair beyond the copy: a0lite ships no
kbase skill. The report quotes the rendered *Locate the KB* paragraph and the new paragraph from
the claude after-slot.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## P2 — The opencode guardrail goes, and a user-level install copies the entry alone

**Implements:**

- [Code delta, Opencode entry](ACTIVE_DESIGN/code-delta/opencode-entry.md), all of it.
- From [Code delta, hook registration](ACTIVE_DESIGN/code-delta/project-docs-architecture-install-hook-registration-md.md),
  the comment above `devpro/harnesses/opencode.py`'s `guardrail=None` alone.

**Precondition:** P1 has landed; the session confirms it, with P1's `render-diff` runs, before
dispatching this package, and the executor does not repeat it (Sequencing).

**Scope:**

- `devpro/harnesses/resources/opencode/guardrail.ts`: deleted (Every package, Deletions).
- `devpro/install/install.py`: `GUARDRAIL_RESOURCE` and its docstring, and `_resource_copies` and
  its docstring.
- `devpro/harnesses/resources/opencode/index.ts`:
  - `guardrailPath`;
  - the `setup` line that imports `guardrail.ts` and awaits its `setup`, with the two comment lines
    above it;
  - the header comment's clause on the guardrail;
  - the comment opening "Nor".
- `devpro/harnesses/resources/opencode/profiler.ts`: the comment above `pluginId`.
- `devpro/harnesses/opencode.py`: the comment line above `guardrail=None`. The `guardrail=None`
  line stays: `Harness.guardrail` has no default until P3.
- `tests/install/test_install.py`: `test_opencode_user_level_install_copies_its_entry_alone`, new,
  and the imports it needs.

**Facts:**

- `git grep -n -E 'GUARDRAIL_RESOURCE|_resource_copies\(' -- devpro tests devtools` →
  `devpro/install/install.py:240:` (`harness_resource_copies`), `:377:` (`def _resource_copies`),
  `:382:`, `:388:` (`beside_the_entry`), `:392:` (`GUARDRAIL_RESOURCE = "guardrail.ts"`) and `:558:`
  (the call in `install`).
- `git grep -n -i guardrail -- devpro/harnesses/resources/opencode ':!*guardrail.ts'` →
  `index.ts:6:`, `index.ts:47:` (`const guardrailPath`), `index.ts:166:`, `index.ts:168:` and
  `profiler.ts:55:`. The comment above the import-and-await line on 168 runs over lines 166
  and 167.
- `grep -n 'Nor does it ship the capture' devpro/harnesses/resources/opencode/index.ts` → `169:`.
- `grep -n -B1 'guardrail=None' devpro/harnesses/opencode.py` →
  `150-    # The plugin entry runs the guardrail.` and `151:    guardrail=None,`.
- `grep -n 'entry_resource=' devpro/harnesses/opencode.py` → `105:    entry_resource="index.ts",`.
- `command ls devpro/harnesses/resources/opencode` → `bridge.ts`, `guardrail.ts`, `index.ts`,
  `profiler.ts`.
- `grep -n '"include"' tsconfig.json` →
  `12:  "include": ["devpro/harnesses/resources/opencode/*.ts"]`. The type check in `just lint`
  needs no edit for the deletion.
- The setup the new test follows:
  `grep -n 'def test_user_level_install_writes_the_agents_file_beside_the_plugin' tests/install/test_install.py`
  → `299:`. `grep -n -B1 'def scratch_home' tests/install/conftest.py` →
  `28-@pytest.fixture(autouse=True)`.
- The test name is free:
  `git grep -n opencode_user_level_install_copies_its_entry_alone -- tests` → nothing.

**Reference search:** the first fact's search lists every reader of `GUARDRAIL_RESOURCE` and of
`_resource_copies`. `_resource_copies`' signature does not change. After the change,
`git grep -n GUARDRAIL_RESOURCE -- devpro tests devtools` returns nothing, and the report quotes
that run.

**Tests:** the **TEST:** part of [Code delta, Opencode entry](ACTIVE_DESIGN/code-delta/opencode-entry.md),
as written: the new `test_opencode_user_level_install_copies_its_entry_alone`. No existing test
becomes obsolete or changes.

**Constraints:**

- At user level `_resource_copies` keeps the copy whose path is `harness.entry_resource`, and no
  other. No resource name is written into the filter. A harness with no entry still copies nothing
  at user level.
- The edits to `index.ts` and `profiler.ts` delete lines and reword comments. No other line
  changes. The capture's import-and-await line and its `existsSync` guard stay, and still run before
  anything is registered.
- The report quotes `index.ts`'s new comment above the capture's import-and-await line, and its
  header comment's changed sentence.

**Expected failure:** write the new test first. Then
`just test -k opencode_user_level_install_copies_its_entry_alone` fails: the copies standing in the
user-level plugin directory are `index.ts` and `guardrail.ts`, not `index.ts` alone. Observe it
before editing `_resource_copies` or deleting `guardrail.ts`: either edit alone makes it pass.

**Render footprint:** the copies are those of `install/install.py`, `harnesses/opencode.py`,
`harnesses/resources/opencode/index.ts` and `harnesses/resources/opencode/profiler.ts`, with
`harnesses/resources/opencode/guardrail.ts` `Only in` the before slot. Beyond them:

- the opencode run lists `plugins/devpro/guardrail.ts` `Only in` the before slot, and
  `plugins/devpro/index.ts` and `plugins/devpro/profiler.ts` as changed pairs;
- the claude, gemma, mage and a0lite runs list no pair.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## P3 — The claude guardrail goes, and its registration file stays as the hook registration

**Implements:** [Code delta, hook registration](ACTIVE_DESIGN/code-delta/project-docs-architecture-install-hook-registration-md.md),
all of it but the comment P2 deletes.

**Precondition:** P1 has landed; the session confirms it, with P1's `render-diff` runs, before
dispatching this package, and the executor does not repeat it (Sequencing).

**Scope:**

- `devpro/harness.py`: the module docstring's clause on the guardrail; `GuardrailHook`;
  `Harness.guardrail`, replaced by `hook_registration`; `__post_init__`'s guardrail check and its
  docstring's clause; `bound()` and its docstring.
- `devpro/harnesses/claude.py`:
  - deleted: `_GUARDRAIL_SCRIPT`, `_MISSING_SCRIPT_REPORT`, `_PLUGIN_GUARDRAIL_COMMAND`,
    `_GUARDRAIL_MATCHER`, `_guardrail_registration`, and the `GuardrailHook` import;
  - `_registration_hooks`, and `_reminder_registration`, renamed `_hook_registration`;
  - the comment above `_REGISTRATION_MARKER`;
  - `HARNESS`'s `hook_registration=`, in place of `guardrail=`.
- `devpro/harnesses/opencode.py`, `mage.py` and `a0lite.py`: the `guardrail=None` line.
- `devpro/install/install.py`:
  - deleted: `GUARDRAIL_INTERPRETER`, `GUARDRAIL_PROBE_SECONDS` and their comment,
    `_guardrail_probe`, `_guardrail_in_play`, and the `GuardrailHook`, `json`, `subprocess` and
    `clauses` imports;
  - in `install`: `guardrail_skipped`, the probe block and the closing `report_left_alone` call are
    deleted, and the `hook_registration` render is added;
  - reworded: the module docstring, `harness_resource_copies`' and `_install_managed_paths`'
    docstrings, and the comment listing `install`'s checks.
- `devpro/identity.py`: the `HARNESS_OWNERSHIP_MARKERS` comment.
- `devpro/harnesses/resources/claude/hooks/guardrail.pl`: deleted (Every package, Deletions).
- `tests/install/test_install.py`:
  - `test_claude_project_install_registers_the_hook_scripts_it_ships`, new;
  - `test_a0lite_project_install_writes_its_plugin_folder`: its copied-name assertion and the
    `copied` set it reads, with the comment above that set.

**Facts:**

- `grep -n -E '^class GuardrailHook|^    guardrail: |    def __post_init__|    def bound|the hooks it registers' devpro/harness.py`
  → `11:`, `189:`, `220:`, `254:`, `296:`.
  - The guardrail check in `__post_init__` opens on line 283, and its docstring clause is on
    lines 258 and 259.
  - `bound()`'s docstring names the guardrail registration on line 299. Its body reads
    `self.guardrail` on line 308 and replaces it from line 317.
- `grep -n -E '^_(GUARDRAIL_SCRIPT|MISSING_SCRIPT_REPORT|PLUGIN_GUARDRAIL_COMMAND|GUARDRAIL_MATCHER|REGISTRATION_MARKER) = |^def _(registration_hooks|guardrail_registration|reminder_registration)|^# The reminder entry outlives' devpro/harnesses/claude.py`
  → `57:`, `66:`, `80:`, `101:`, `103:`, `104:`, `125:`, `155:`, `160:`. `HARNESS`'s
  `guardrail=GuardrailHook(` is on line 209, and the import on line 16.
- `grep -n -E '^GUARDRAIL_(INTERPRETER|PROBE_SECONDS) = |^def _guardrail_(probe|in_play)|guardrail_skipped: str|report_left_alone\(f"guardrail|^def harness_resource_copies|^def _install_managed_paths' devpro/install/install.py`
  → `147:`, `148:`, `240:`, `286:`, `371:`, `566:`, `651:`, `657:`.
- The probe alone reads three imports:
  `grep -n -E '\b(json|subprocess|clauses)\b' devpro/install/install.py` → `34:`, `41:`, `47:`
  (the imports), then `288:`, `295:`, `301:`, `303:`, `314:`, all inside `_guardrail_probe`.
- `grep -n 'guardrail registrations' devpro/identity.py` → `31:`.
- `grep -n -E 'def test_a0lite_project_install_writes_its_plugin_folder|assert not \(plugin_folder / "hooks"\)|name.startswith\("guardrail\."\)' tests/install/test_install.py`
  → `485:`, `503:`, `511:`.
- `grep -n 'assert not (plugin / "hooks").exists()' tests/install/test_install.py` → `309:`.
- No existing test reads the registration: `git grep -n hooks.json -- tests devtools` → nothing.
- The install-time probe passes on this host, so today's shared install registers the guardrail:
  `perl -MJSON::PP -e 1; echo $?` → `0`.

**Reference search:**

- `git grep -n GuardrailHook -- devpro tests devtools` → `devpro/harness.py:189:`, `:220:`,
  `devpro/harnesses/claude.py:16:`, `:209:`, `devpro/install/install.py:51:`, `:371:`.
- `git grep -n -P '\.guardrail\b|\bguardrail=' -- devpro tests devtools` → `devpro/harness.py:283:`,
  `:308:`, `:317:`, `devpro/harnesses/a0lite.py:98:`, `devpro/harnesses/claude.py:209:`,
  `devpro/harnesses/mage.py:80:`, `devpro/harnesses/opencode.py:151:`, `devpro/install/install.py:374:`.
- `git grep -n -w _registration_hooks -- devpro tests devtools` → `devpro/harnesses/claude.py:125:`,
  `:157:`, `:163:`.
- `git grep -n -w _reminder_registration -- devpro tests devtools` → `devpro/harnesses/claude.py:160:`,
  `:213:`. The new names are free: `git grep -n -w -E '_?hook_registration' -- devpro tests devtools`
  → nothing.
- `grep -n '^HARNESS = Harness(' devpro/harnesses/*.py` → `a0lite.py:68:`, `claude.py:170:`,
  `mage.py:35:`, `opencode.py:96:`. No test builds a `Harness`. Two replace fields of a built one,
  and neither names `guardrail`:
  `git grep -n 'dataclasses.replace(' -- tests | grep HARNESS` →
  `tests/render/test_render.py:109:`, `:184:`.
- After the change the first two searches return nothing, and
  `git grep -n -i guardrail -- devpro tests devtools` returns the four
  `devpro/definitions/skills/guide.py` lines alone, P5's. The report quotes the three runs.

**Tests:** the **TEST:** part of
[Code delta, hook registration](ACTIVE_DESIGN/code-delta/project-docs-architecture-install-hook-registration-md.md),
as written:

- `test_claude_project_install_registers_the_hook_scripts_it_ships`, new, on the `shared_install`
  fixture;
- `test_a0lite_project_install_writes_its_plugin_folder`: the assertion opening
  `assert not {name for name in copied if name.startswith("guardrail.")` and the `copied` set it
  reads are replaced by the tree-reading assertion the entry gives, which is the form of P2's new
  test. Its `assert not (plugin_folder / "hooks").exists()` stays.

No existing test becomes obsolete.

**Constraints:**

- `test_user_level_install_writes_the_agents_file_beside_the_plugin` is not edited. Its
  `assert not (plugin / "hooks").exists()` already fails a user-level install that writes the
  registration.

- `hook_registration` is a field of its own, never an entry of `rendered_files`. Every install
  renders `rendered_files`, a user-level one included. `install` adds the registration on a
  project install alone.
- `_REGISTRATION_MARKER`'s value and the `HARNESS_OWNERSHIP_MARKERS` tuple do not change. An earlier
  install's `hooks/hooks.json` is read as this plugin's own by that marker.
- The `claude.py` names the entry lists as unchanged stay as they are.
  `devpro/harnesses/resources/claude/hooks/state-table-reminder.sh` stays: the directory is not
  deleted whole.
- Nothing reads the removed field under another name: no alias or fallback for `guardrail`.

**Expected failure:** write the new test first, before any edit under `devpro/`. Then
`just test -k claude_project_install_registers_the_hook_scripts_it_ships` fails at the
`PreToolUse` matcher assertion. The matchers are `["Bash|Read|Write|Edit|NotebookEdit|Grep|Glob", "Agent"]`,
not `["Agent"]`: `_GUARDRAIL_MATCHER` is on `claude.py:104`, and the last fact holds.

**Render footprint:** the copies are those of `harness.py`, `harnesses/claude.py`,
`harnesses/opencode.py`, `harnesses/mage.py`, `harnesses/a0lite.py`, `install/install.py` and
`identity.py`, with `harnesses/resources/claude/hooks/guardrail.pl` `Only in` the before slot.
Beyond them:

- the claude and gemma runs list `skills/devpro/hooks/guardrail.pl` `Only in` the before slot, and
  `skills/devpro/hooks/hooks.json` as a changed pair whose `PreToolUse` holds the gate's group
  alone;
- the opencode, mage and a0lite runs list no pair.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## P4 — The agents file's edit-tools rule goes

**Implements:** [Code delta, Placeholders](ACTIVE_DESIGN/code-delta/placeholders.md), all of it.

**Scope:**

- `devpro/harness.py`: `EDIT_TOOLS_RULE` and its docstring, and `Harness.edit_tools_rule`.
- `devpro/vocabulary.py`: `OptionalHarnessText.EDIT_TOOLS_RULE`.
- `devpro/clauses.py`: `EDIT_TOOLS_RULE`.
- `devpro/definitions/harness_agents_file.py`: the *Coding* list item `- {clauses.EDIT_TOOLS_RULE}`.
- `devpro/harnesses/claude.py`, `opencode.py` and `mage.py`: the `EDIT_TOOLS_RULE` import and
  `edit_tools_rule=EDIT_TOOLS_RULE`. `devpro/harnesses/a0lite.py`: `edit_tools_rule=""`.
- `tests/render/test_render.py`: `test_the_edit_tools_rule_renders_only_where_the_harness_has_edit_tools`,
  deleted, and `EDIT_TOOLS_RULE` in the module's `devpro.harness` import.

**Facts:**

- `grep -n '^EDIT_TOOLS_RULE = ' devpro/harness.py` → `134:`. The constant ends on line 139, and
  its docstring runs over lines 140 to 142.
- `grep -n 'edit_tools_rule: str' devpro/harness.py` → `248:`.

**Reference search:** `git grep -n -E 'edit_tools_rule|EDIT_TOOLS_RULE|edit-tools-rule' -- devpro tests devtools`
returns seventeen lines, every one in scope:

- `devpro/clauses.py:43:`
- `devpro/definitions/harness_agents_file.py:129:`
- `devpro/harness.py:134:`, `:248:`
- `devpro/harnesses/a0lite.py:93:`
- `devpro/harnesses/claude.py:11:`, `:188:`
- `devpro/harnesses/mage.py:8:`, `:54:`
- `devpro/harnesses/opencode.py:12:`, `:114:`
- `devpro/vocabulary.py:108:`
- `tests/render/test_render.py:21:`, `:112:`, `:115:`, `:116:`, `:117:`

After the change it returns nothing, and the report quotes that run.

**Tests:** the **TEST:** part of [Code delta, Placeholders](ACTIVE_DESIGN/code-delta/placeholders.md),
as written: the one test deleted, and no new test.

**Expected failure:** none. The change removes a rule, and no new behavior stands to fail.

**Render footprint:** beyond the copies of `harness.py`, `vocabulary.py`, `clauses.py`,
`definitions/harness_agents_file.py` and the four `harnesses/` modules:

- the claude and gemma runs list `AGENTS.md` and `harness/claude/CLAUDE.md`, and the opencode run
  `AGENTS.md` and `harness/opencode/AGENTS.md`. In each, the *Coding* list loses the item opening
  "**Create or change files only with the edit and write tools**" and its two nested exemptions,
  and the items before and after it are unchanged;
- the mage run lists no pair: a mage slot holds no agents file;
- the a0lite run lists no pair: its fill was already empty.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above.

## P5 — The installation reference stops naming the guardrail

**Implements:** [Code delta, Guide and README](ACTIVE_DESIGN/code-delta/guide-and-readme.md): its
`devpro/definitions/skills/guide.py` bullet. P6 makes the `README.md` bullet's edit.

**Scope:** `devpro/definitions/skills/guide.py`, in the `references/installing.md` text's three
places: *Requirements*, *a0lite* and *Global setup*.

**Facts:**

- `git grep -n -i -E 'guardrail|JSON::PP' -- devpro/definitions README.md` →
  `devpro/definitions/skills/guide.py:74:`, `:100:`, `:130:`, `:132:` and `README.md:55:`.
  - The *Requirements* bullet opens on line 74 and ends on line 75.
  - "It registers no guardrail." is on line 100.
  - The *Global setup* clause runs from "under opencode" on line 129 to "no guardrail" on line 132,
    "registers" ending line 131.
- No test reads these sentences:
  `git grep -n -E 'registers no guardrail|JSON::PP|guardrail resource beside' -- tests devtools`
  → nothing.

**Tests:** none. The entry's **TEST:** part is none.

**Expected failure:** none. No test is designed for the change, and the render footprint shows it.

**Render footprint:** beyond the copy of `definitions/skills/guide.py`, each of the five runs
lists the `guide` skill's `references/installing.md` alone, changed in the three places above. It
sits at `skills/devpro/skills/guide/references/installing.md` under claude and gemma,
`plugins/devpro/skills/guide/references/installing.md` under opencode,
`skills/guide/references/installing.md` under mage and
`plugins/devpro/devpro/skills/guide/references/installing.md` under a0lite.

**Done-line:** `just test`, then `just lint`, then the five `render-diff` runs, each listing the
footprint above. After it, `git grep -n -i guardrail -- devpro tests devtools` returns nothing, and
the report quotes that run.

## P6 — The README stops naming the guardrail

**Implements:** [Code delta, Guide and README](ACTIVE_DESIGN/code-delta/guide-and-readme.md): its
`README.md` bullet.

**Scope:** `README.md`, *Requirements and Supported Platforms*: the bullet on `perl`.

**Facts:**

- `grep -n -F 'for the claude guardrail hook' README.md` → `55:`. The bullet ends on line 56.
- No test reads `README.md`: `git grep -n -l README -- tests devtools` → nothing.

**Tests:** none. The entry's **TEST:** part is none.

**Expected failure:** none.

**Done-line:** `just check-links`. After it,
`git grep -n -i -E 'guardrail|JSON::PP' -- devpro/definitions README.md` returns nothing, and the
report quotes that run.

## D1 — The contract documents

**Implements:** every entry under [SPEC delta](ACTIVE_DESIGN/spec-delta/index.md) and
[ARCHITECTURE delta](ACTIVE_DESIGN/architecture-delta/index.md).

**Scope:** the 43 pairs, in twenty target leaves, one leaf added and two deleted.

- SPEC, 21 pairs:
  - `PROJECT_DOCS/SPEC/deployed-surfaces/surfaces-and-layout.md` (1)
  - `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md` (3)
  - `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md` (1)
  - `PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md` (1)
  - `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` (10)
  - `PROJECT_DOCS/SPEC/write-safety.md` (2)
  - `PROJECT_DOCS/SPEC/guide-and-readme.md` (3)
- ARCHITECTURE, 22 pairs:
  - `PROJECT_DOCS/ARCHITECTURE/entry-point.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/repo-layout.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/install/index.md` (3)
  - `PROJECT_DOCS/ARCHITECTURE/install/install-entry.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md` (3)
  - `PROJECT_DOCS/ARCHITECTURE/install/opencode-entry.md` (3)
  - `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md` (3)
  - `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` (2)
  - `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/banner.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md` (1)
  - `PROJECT_DOCS/ARCHITECTURE/recipes.md` (1)
- A new leaf, `PROJECT_DOCS/ARCHITECTURE/install/hook-registration.md`, from
  [its entry](ACTIVE_DESIGN/architecture-delta/project-docs-architecture-install-hook-registration-md.md).
- Two deleted leaves, `PROJECT_DOCS/ARCHITECTURE/install/guardrail-hook.md` and
  `PROJECT_DOCS/ARCHITECTURE/install/guardrail-registration.md`, from
  [Guardrail hook](ACTIVE_DESIGN/architecture-delta/guardrail-hook.md) and
  [Guardrail registration](ACTIVE_DESIGN/architecture-delta/guardrail-registration.md).

No other leaf is added, renamed or deleted. An entry added to either delta before D1 is dispatched
comes with a revision of this package's Scope, Facts and pair counts.

**Facts:**

- `just dev-check-design-deltas-applied` prints one line per pair,
  `<design leaf>:<line>: <state>: <target>`, and ends with the summary line
  `design checked: …/ACTIVE_DESIGN/entry-point.md, pairs: 43, landed: 0, pending: 39, drifted: 0, conflicting: 4, problems: 4`.
- The four conflicting pairs are `spec-delta/shipped-files.md:134`, `spec-delta/write-safety.md:16`,
  `architecture-delta/install.md:15` and `architecture-delta/why-there-is-no-verification-verb.md:3`.
  Each is a removal whose **Becomes** is the opening of its **As it stands**. The check finds both
  while the passage stands, and reads the pair `landed` once it is applied.
- `git grep -n -E 'guardrail-hook\.md|guardrail-registration\.md|hook-registration\.md' -- PROJECT_DOCS`
  → `PROJECT_DOCS/ARCHITECTURE/entry-point.md:17:`, `:18:` and
  `PROJECT_DOCS/ARCHITECTURE/install/index.md:26:`, `:27:`. These are the two listings the
  ARCHITECTURE and Install pairs move, and no other leaf links either deleted leaf.
- The new leaf's text is the fenced block of its entry: ``grep -n '^```' ACTIVE_DESIGN/architecture-delta/project-docs-architecture-install-hook-registration-md.md``
  → `3:`, `35:`, so the text is lines 4 to 34.

**Application:**

- Each pair's **Becomes** replaces its **As it stands**, verbatim
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md)).
  The leaf's line wrapping is not part of the match.
- Write the new leaf as lines 4 to 34 of its entry, verbatim, ending in a newline. Then
  `diff <(sed -n '4,34p' ACTIVE_DESIGN/architecture-delta/project-docs-architecture-install-hook-registration-md.md) PROJECT_DOCS/ARCHITECTURE/install/hook-registration.md`
  prints nothing. The delta check gives a whole-text entry no state, so this run is the new leaf's
  check, and the report quotes it.
- Delete the two leaves (Every package, Deletions).
- Search the document set for each replaced wording, and for the rule in other words
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md)):
  - `git grep -n -i -E 'guardrail|install-time probe|JSON::PP|GuardrailHook|edit_tools_rule|edit and write tools' -- PROJECT_DOCS`.
    Its hits are expected in the four CONVENTIONS files C1 changes alone:
    `code-definitions-and-install/guardrails-change-together.md`,
    `code-definitions-and-install/index.md`, `entry-point.md` and
    `code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`.
  - `git grep -n -i -E 'probe|perl|hook script|mutation check|\.index/' -- PROJECT_DOCS/SPEC PROJECT_DOCS/ARCHITECTURE`.
    Two hits hold. `PROJECT_DOCS/SPEC/dicing-and-checks/link-check.md` states the link check's own
    resolution. `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md`'s new sentence states the kbase
    skill's `.index/` rule.

  Read each hit. Report every statement the application leaves false, by file and line. Do not edit
  any of them.

**Constraints:**

- Two pairs hold links: the one pair of
  [ARCHITECTURE](ACTIVE_DESIGN/architecture-delta/architecture.md) and the third pair of
  [Install](ACTIVE_DESIGN/architecture-delta/install.md), each a Contents listing. Their links are
  written relative to the target leaf's own directory, as the **As it stands** beside each shows.
  Write them as the **Becomes** shows. A link rebased from the design leaf's directory names a file
  under `ACTIVE_DESIGN/`, and `just check-links` fails on it. No other passage, and not the new
  leaf's text, holds a link.
- The new leaf, the two deletions and the two Contents pairs land together. `just check-links`
  fails on a listing that names a deleted leaf, and its `check-tree` step fails on a leaf that no
  listing reaches.

**Expected failure:** the first Fact's run, before any edit; quote its summary line.

**Done-line:** `just dev-check-design-deltas-applied`, which reports
`pairs: 43, landed: 43, pending: 0, drifted: 0, conflicting: 0, problems: 0`; then
`just check-links`.

## C1 — The CONVENTIONS changes

**Implements:** the two CONVENTIONS changes the design's [opening](ACTIVE_DESIGN/entry-point.md)
lists. They are not deltas of the design, so no delta check reads them.

**Scope:**

- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/guardrails-change-together.md`: deleted
  (Every package, Deletions).
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/index.md` and
  `PROJECT_DOCS/CONVENTIONS/entry-point.md`: each one's listing of that leaf.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`:
  the sentence opening "The two guardrail scripts hold one policy this way", which becomes,
  verbatim, the sentence the design's opening quotes.

**Facts:**

- `git grep -n guardrails-change-together -- PROJECT_DOCS` →
  `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/index.md:17:` and
  `PROJECT_DOCS/CONVENTIONS/entry-point.md:27:`.
- `grep -n 'The two guardrail scripts hold one policy this way' PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`
  → `5:`. The sentence ends with "is one text the same way." on line 6.

**Application:** after the edits, `git grep -n -i guardrail -- PROJECT_DOCS` returns nothing.
Read each hit it returns instead, and report each by file and line. Do not edit any of them.

**Expected failure:** none.

**Done-line:** `just check-links`.

## R1 — Post-plan review

**Reviewers:**

- `devpro:python-coder`: the Python in `devpro/` and `tests/`.
- `devpro:architect`: the `Harness` field change and the install's flow without the probe, and the
  project documents' claims about the code after D1.
- `devpro:prompt-engineer`: the rendered kbase skill, agents file and `guide` skill's installation
  reference under every harness, and the project documents, CONVENTIONS included.
- `devpro:tech-writer`: `README.md`.
- `devpro:typescript-coder`: `devpro/harnesses/resources/opencode/index.ts` and `profiler.ts`
  after P2's deletions. A wiring mistake in the plugin entry passes `tsc` unseen.

No shell script or `justfile` changes, so no shell seat is convened.

**Work:** as the `development` skill's `references/post-plan-review.md` states. Each reviewer gets
the project documents and the design, `ACTIVE_DESIGN/` read from its `entry-point.md`, and not
this plan. Each writes its review in `.devpro-temp/`. Each brief names the change under review as
the commits landing P1 to P6, D1 and C1, by hash. The session synthesizes the reviews into
`ACTIVE_PLAN_REVIEW.md`. R1 is `landed` in the commit that adds that file.

**Done-line:** `just check-links`.

## Post-plan burndown

### B1 — Post-plan burndown — drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
