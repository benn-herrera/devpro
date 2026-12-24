# Coding-agent excision and a0lite target-gate parity

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). It has two shipped outcomes: the 15 coding/platform agent definitions keep their identity, routing, shared operating core and local house rules while losing domain tutorials, with a pre-change rendered baseline and preservation tests; and a0lite dispatch validates a parsed header target against the active plan's status-table package IDs plus `design`, `plan` and `no-doc-or-ticket` before any launch or record. The target set does not grow: no column, ticket, Roadmap or Design-entry target is added.

## Execution frame

- **Planning state.** The plan's one whole-document `devpro-prompt-engineer` usability review and one `devpro-architect` revision are complete. The dispatching session assessed Dispatchability and set all seven packages `dispatchable` through `edit-plan-ticket` when offering the plan; `ACTIVE_PLAN_STATUS.md` holds their live states.
- **Sequence.** Run `P1 -> P2 -> P3 -> P4 -> P5 -> P6 -> B1 -> B2 -> B3 -> B4 -> B5 -> B6 -> B7`, with no concurrent package dispatches. Every package shares this build tree; P2/P3 also share `tests/render/test_render.py`, P2 must capture the pre-change baseline before P3 edits a definition, and P5 needs P4's installed `profiler gate a0lite --target <target>` command.
- **One commit per package.** Stage only the package's paths. A package's closing commit is the commit carrying its work; a missing status row is corrected in the immediately following commit, not by a second closing commit.
- **Checkpoint gate.** The bound gate in [The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md) is `just test`, then `just lint`, then `just sweep-python`. Run it once before a checkpoint commit, never between edits, read the sweep's candidates, and state which pairs are one idea. It is additional to, never a substitute for, the package done-lines below. The final landing gate runs over the last landing commit. A formatting failure is fixed with `just format-python`, then the gate restarts at `just test`.
- **Runner targets.** No needed runner target is missing. `grep -nE '^(render|test|test-slow|lint|sweep-python|dev-check-plan|dev-check-design-deltas-applied|check-links)( |:|\\*)' justfile` lists `render` at 136, `check-links` at 179, `test` at 209, `test-slow` at 216, `lint` at 243, `sweep-python` at 315, `dev-check-plan` at 386, and `dev-check-design-deltas-applied` at 394. `just test` forwards pytest arguments; `just test-slow` exists for owner-requested slow tests; `just render` exists for the one-time pre-change baseline render. `just test-slow` is not a package done-line or checkpoint-gate member. No browser test is added.
- **Terms.** The checkpoint gate is bound. `git grep -n -F 'plan size limit:' -- '*CONVENTIONS*'` returns nothing, so the plan size limit uses the development skill's default of 800 lines (skill line 46); this draft is below it. No rule here needs an unbound term with no default.
- **Scope guard.** Research/analysis agents are untouched. Notes, follow-up behavior, board rendering, Claude Code and OpenCode keep their current behavior except where P1/P4/P5 implement the accepted target-validation parity. This planning act changes no source, test, rendered file, contract document, `ROADMAP.md`, or review document; `ACTIVE_PLAN_STATUS.md` carries package state separately.

## Package index

| ID | Rating | Lifetime | One-commit outcome |
|---|---|---|---|
| P1 | mechanical | persistent | Apply every accepted SPEC/ARCHITECTURE delta. |
| P2 | mechanical | persistent | Capture the pre-change agent-content baseline fixture and its preservation test. |
| P3 | mechanical | shipped | Excise the named agent exposition and retired C/C++ clauses; add removal/structure tests. |
| P4 | expert | shipped | Add the shared target judgment and a0lite target-only profiler gate while preserving Claude's gate. |
| P5 | expert | shipped | Enforce the target gate in a0lite's dispatch tool before id, record, report or child launch. |
| P6 | expert | persistent | Run the post-plan review and synthesize `ACTIVE_PLAN_REVIEW.md`. |
| B1 | expert | persistent | Draft post-plan burndown items B2-B7 from the landed review. |
| B2 | expert | shipped | Restore the excised local rules and reclassify their fixture entries (H1, H2, M1, M2). |
| B3 | expert | shipped | Refuse a gate target the OS cannot put on the command line (M3). |
| B4 | expert | shipped | Bring a0lite refusal text to the documented contract (M4). |
| B5 | mechanical | persistent | Use the repository shell in the gate-failure stubs (L1). |
| B6 | mechanical | shipped | Remove the empty Critical gotchas banner (L2). |
| B7 | mechanical | persistent | Make the heading test's fence detector follow backtick info-string rules (L3). |

## Packages

### P1 Apply accepted contract-document deltas

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** none.

**Design entries.** Apply, without reinterpretation, [Plan Status Form](ACTIVE_DESIGN.md#plan-status-form), [Shipped files](ACTIVE_DESIGN.md#shipped-files), [Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules), [ARCHITECTURE entry point](ACTIVE_DESIGN.md#architecture--devpro), [The dispatch gate](ACTIVE_DESIGN.md#the-dispatch-gate), [a0lite entry](ACTIVE_DESIGN.md#a0lite-entry), and [Wiring](ACTIVE_DESIGN.md#wiring). The two `Agent definitions carry identity and local rules`, `The dispatch gate`, and `a0lite entry` links above name the first (ARCHITECTURE) occurrences; P3-P5 cite the later Code delta occurrences separately.

**Scope.** One commit touching only:

- `PROJECT_DOCS/SPEC/plan-status-form.md`: replace the design entry's `As it stands` passage with its `Becomes` passage.
- `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`: apply its passage pair.
- `PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md`: create the leaf with the whole text in the design entry.
- `PROJECT_DOCS/ARCHITECTURE/entry-point.md`: add the new leaf's Contents entry.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md`: apply its passage pair.
- `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`: apply its passage pair.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`: apply its passage pair.

Do not edit the root pointer files or any code/test file.

**Checkable facts.**

- `git ls-files PROJECT_DOCS/SPEC/plan-status-form.md PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md PROJECT_DOCS/ARCHITECTURE/entry-point.md PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md` lists all six existing targets.
- `git ls-files PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md` returns nothing: the leaf is new.
- `git grep -n 'Agent definitions carry identity and local rules' -- PROJECT_DOCS` returns nothing, so there is no existing leaf or Contents entry to preserve.

**Tests.** None; this is a document-only package.

**Done-line.** `just dev-check-design-deltas-applied`, then `just check-links`, each once at package end. Both must pass. `dev-check-design-deltas-applied` is the repository's mechanical passage-pair check; `check-links` also covers the new leaf and its entry-point link. After applying the deltas, search the document set for each replaced behavior: `git grep -l '<the replaced phrase>' -- PROJECT_DOCS`, plus a rule-level alternate-phrasing search where the behavior may be stated in other words; read every hit and report any statement the delta makes false to the session. Fixes to other leaves stay out of P1.

### P2 Capture the agent-content baseline and preservation test

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** P1.

**Design/test entry.** Implement test 1 and the complete fixture contract in the Code delta's [Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules-1) entry, including its `baseline`, `retained`, `shared_groups`, `removed`, `protected_fragments`, `headings_present`, and `headings_absent` requirements. The fixture is authored once from pre-change text and is never regenerated from post-change output.

**Scope.** One commit touching only:

- `tests/render/agent_content_baseline.json`: new static fixture for the 15 named agent filenames, complete pre-change a0lite paragraph/heading baselines, exactly 59 shared paragraph groups and their memberships, the design's removal/protected-fragment partition, and the complete heading partition.
- `tests/render/test_render.py`: add `test_agent_content_preserves_shared_and_local_rules` and any private helpers it needs. Reuse module-scoped `shared_renders`; add no render invocation and mock nothing.

No definition module, `devpro/clauses.py`, or other test changes in this package.

**Checkable facts.**

- `git ls-files tests/render/agent_content_baseline.json` returns nothing: the fixture is new.
- `git grep -n 'def shared_renders\|"a0lite"' -- tests/render/conftest.py` finds the module-scoped real-render fixture and its a0lite slot.
- `git grep -n 'test_agent_content_preserves_shared_and_local_rules' -- tests` returns nothing: the test is new.
- `git check-ignore -v rendered/agent-content-baseline` reports `.gitignore:15:rendered/`; rendered evidence is untracked and is not committed.
- `just render agent-content-baseline --harness=a0lite` is the existing runner target for obtaining the pre-change a0lite render before P3 changes any definition. Use those rendered bodies and the design's unit table to author the static fixture; generated `rendered/` output is evidence only, never hand-edited or staged.

**Tests.** The new preservation test reads the 15 `agents/<name>.md` bodies from `shared_renders.slots["a0lite"]`, checks the 59 groups, exact wholly surviving `retained` set, shared-group membership and protected fragments. Existing tests are unchanged and none is deleted. This is a preservation check, not a new-behavior check: after fixture authoring and before any P3 edit it must pass; a failure here means the fixture or classifier is wrong and blocks P3.

**Done-line.** `just test tests/render/test_render.py -k 'agent_content_preserves_shared_and_local_rules'`, then `just lint`, each once at package end. Both must pass. The test command still uses the real shared-render setup and its warning-or-above log reconciliation.

### P3 Excise domain tutorials and retired C/C++ clauses

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** P2, including its landed static fixture.

**Design/test entry.** Implement the Code delta's [Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules-1) entry. Its preservation contract and unit table are authoritative; the unit IDs below are scope locators, not permission to copy or broaden the deltas. Every unlisted paragraph survives verbatim, all 59 shared groups and memberships survive, and mixed paragraphs retain their named protected islands.

**Scope.** One commit touching only:

| File | Units |
|---|---|
| `devpro/definitions/agents/c_coder.py` | C-1 through C-6 |
| `devpro/definitions/agents/cpp_coder.py` | CPP-1 through CPP-6 |
| `devpro/definitions/agents/go_coder.py` | GO-1 through GO-3 |
| `devpro/definitions/agents/lua_coder.py` | LUA-1 through LUA-10 |
| `devpro/definitions/agents/python_coder.py` | PY-1 through PY-6 |
| `devpro/definitions/agents/rust_coder.py` | RS-1 through RS-5, including the provenance hold |
| `devpro/definitions/agents/shell_dsl_coder.py` | SH-1 through SH-3, including the same-line exception |
| `devpro/definitions/agents/typescript_coder.py` | TS-1 through TS-3 |
| `devpro/definitions/agents/android_app_expert.py` | AN-1 through AN-3 |
| `devpro/definitions/agents/ios_app_expert.py` | IO-1 through IO-3 |
| `devpro/definitions/agents/linux_app_expert.py` | LX-1 through LX-3 |
| `devpro/definitions/agents/linux_kernel_driver_expert.py` | KE-1 through KE-3, including the development-loop hold |
| `devpro/definitions/agents/macos_app_expert.py` | MC-1 through MC-3 |
| `devpro/definitions/agents/web_app_expert.py` | WE-1 through WE-3 |
| `devpro/definitions/agents/windows_app_expert.py` | WI-1 through WI-3 |
| `devpro/clauses.py` | remove `data_race_frame`, `TSAN_VISIBILITY`, `USERSPACE_C_HAZARDS` and the CL-2 comment only after their C/C++ call sites are gone |
| `tests/render/test_render.py` | add `test_agent_content_removes_domain_exposition`, `test_agent_content_section_headings_follow_content`, and `test_retired_c_clause_definitions_and_comment_are_gone` |

Do not edit `rendered/`, any other definition, or the fixture's baseline after the source edit.

**Checkable facts.**

- `git grep -n 'data_race_frame\\|TSAN_VISIBILITY\\|USERSPACE_C_HAZARDS' -- devpro tests` finds only `devpro/clauses.py` and the C/C++ call sites in `c_coder.py` and `cpp_coder.py`; these are all references that must disappear together.
- `git grep -n 'test_no_prompt_repeats_a_passage\\|test_no_rendered_definition_passes_the_line_cap\\|test_every_banner_names_its_source' -- tests` finds the three existing regression tests in `tests/render/test_render.py`; they remain unchanged.
- At P3 start, `git ls-files tests/render/agent_content_baseline.json` must list the fixture P2 landed.
- No type, public signature, or test double changes. The three removed clause symbols are covered by the exhaustive reference search above; the render tests use real modules and the real renderer.

**Tests.** The three new tests implement tests 2-4 of the cited design test entry. The existing `test_no_prompt_repeats_a_passage`, `test_no_rendered_definition_passes_the_line_cap`, and `test_every_banner_names_its_source` run unchanged over `shared_renders`. No existing test is changed, split, or deleted.

**Required pre-completion failure.** After adding tests 2-4 but before the excision, run `just test tests/render/test_render.py -k 'agent_content_removes_domain_exposition or agent_content_section_headings_follow_content or retired_c_clause_definitions_and_comment_are_gone'`. All three must fail substantively: named tutorial text is still rendered, headings intended for removal are still present, and the retired clause attributes/references still exist. A collection error or missing fixture is not the required failure. Then complete the excision.

**Done-line.** `just test tests/render/test_render.py`, then `just lint`, each once at package end. Both must pass, including the new tests and all three unchanged regressions.

### P4 Add the shared target judgment and a0lite profiler gate

**Rating:** expert. **Lifetime:** shipped. **Depends on:** P1 and P3. P3 is a serialization dependency only; P4 does not consume the agent fixture.

**Design/test entries.** Implement the Code delta's [The dispatch gate](ACTIVE_DESIGN.md#the-dispatch-gate-1) and [Wiring](ACTIVE_DESIGN.md#wiring-1) entries, including both test entries.

**Scope.** One commit touching only:

- `devpro/profiler/gate.py`: `_package_ids`, a new shared target-judgment helper, and `dispatch_refusal`. Keep `dispatch_refusal(text: str) -> str | None` and Claude's missing-header, description-bracket, refusal-text and exit behavior. Both Claude and the a0lite target-only path call the shared helper. The a0lite path judges an already parsed target and no description: a package row or whole document passes; any other target is refused naming the target, accepted header form and every valid target, using Claude's no-plan/unreadable-table reason where applicable.
- `devpro/profiler/cli.py`: `run` and the gate parsing path. Preserve bounded stdin for `gate claude`; add `gate a0lite --target <target>` reading no stdin, resolving the project root as other profiler commands do, writing nothing to stdout, exiting 0 on pass and 2 on refusal/gate failure. A malformed a0lite gate line is a gate failure, not a successful usage path.
- `devpro/profiler/hooks.py`: add the design's exact a0lite line to `USAGE`; leave `gate_command` and Claude hook wiring unchanged.
- `tests/profiler/test_profiler.py`: add `test_claude_dispatch_refusal_keeps_target_and_description_contract`; add the six tests named in the Wiring test entry; change only the no-subcommand branch of `test_non_hook_output_prints_on_stdout` as that entry directs.

Do not change `devpro/profiler/values.py`, `capture.py`, opencode resources, notes, board or follow-up behavior.

**Checkable facts.**

- `git grep -n 'dispatch_refusal\\|_package_ids' -- devpro tests` finds only `gate.py`'s definitions/internal call and `cli.py:172-174`'s import/call; no test currently references either symbol.
- `git grep -n 'USAGE' -- devpro tests` finds `hooks.py`'s definition, `cli.py`'s import/use, and `test_profiler.py`'s import and existing no-subcommand assertion.
- `sed -n '168,176p' devpro/profiler/cli.py` shows the current gate branch calling `dispatch_refusal(read_stdin())` with no `rest` dispatch, so the new a0lite tests cannot pass before the completing CLI edit.
- `git grep -n 'gate claude\\|dispatch_refusal' -- tests` returns nothing: there is no existing CLI/Claude gate test to preserve by accident; the new unit test pins that contract.
- `tests/conftest.py:13-21` defines `STATUS_PLAN` with P1/P2; `tests/profiler/test_profiler.py:71-75` defines `scratch_project`; `grep -n 'def run_verb' tests/conftest.py` finds the shared fixture at line 81. The new tests reuse them with nothing mocked.
- No type, signature, or test double changes: `dispatch_refusal`'s public signature and `WHOLE_DOCUMENTS` stay fixed, and the reference searches above cover their consumers.

**Tests.** The dispatch-gate unit test and six CLI integration tests implement the two cited test entries. Existing `test_a_background_start_for_no_package_row_writes_no_note` remains unchanged direct-capture defensive coverage. Existing `test_non_hook_output_prints_on_stdout` changes only as designed; no test is deleted.

**Required pre-completion failure.** After adding the tests but before the gate/CLI implementation, run `just test tests/profiler/test_profiler.py -k 'a0lite_gate or claude_dispatch_refusal_keeps_target_and_description_contract or gate_claude_payload_contract_through_cli'`. The a0lite cases must fail because the current gate reads the Claude stdin payload and has no target-only form: accepting cases exit 2, and refusal cases lack the target/valid-target text. The Claude unit `test_claude_dispatch_refusal_keeps_target_and_description_contract` and `test_gate_claude_payload_contract_through_cli` are controls and must pass in this same pre-completion run and after the implementation. A missing-test/collection failure is not the required failure. Then complete the implementation.

**Done-line.** `just test tests/profiler/test_profiler.py`, then `just lint`, each once at package end. Both must pass.

### P5 Enforce the a0lite target gate before launch

**Rating:** expert. **Lifetime:** shipped. **Depends on:** P4's landed CLI gate.

**Design/test entry.** Implement the Code delta's [a0lite entry](ACTIVE_DESIGN.md#a0lite-entry-1) entry and its test entry.

**Scope.** One commit touching only:

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: `dispatch`, `WRAPPER`, the existing time-bound subprocess discipline, and a private gate helper if used. Where a header yields a target, run the installed wrapper as `profiler gate a0lite --target <target>` in a worker thread before `secrets.token_hex`, `pending`, launch capture, `_report`, or terminal creation. Join a target refusal to header/agent/model failures. A nonzero gate contributes its stderr refusal; empty stderr, failure to start, or timeout is a named gate failure. No such path is a pass. Keep imports limited to `address` and `values` from devpro.
- `tests/install/test_a0lite_entry.py`: add `test_a_dispatch_with_an_unknown_target_is_refused_before_launch`, `test_a_dispatch_with_a_whole_document_target_needs_no_plan`, and parametrized `test_a_dispatch_gate_failures_are_refused_before_launch`; change `test_a_dispatch_out_of_form_is_refused_naming_why` exactly as designed.

Do not change `_capture`'s never-block behavior, capture, notes, bridge, board, follow-up, Claude/OpenCode resources, or the stub provider.

**Checkable facts.**

- `sed -n '127,160p' devpro/harnesses/resources/a0lite/extensions/devpro.py` shows the current order: header/agent/model checks, then `dispatch_id = secrets.token_hex(8)`, launch capture/report and terminal creation, with no target gate.
- `sed -n '244,266p' devpro/harnesses/resources/a0lite/extensions/devpro.py` shows `_capture` swallowing start/timeout/nonzero failures for its never-block contract; it cannot be the refusal-bearing gate.
- `git grep -n 'CAPTURE_TIMEOUT_S\\|_capture(' -- tests` returns nothing, so no test is coupled to the private capture helper.
- `git grep -n 'devpro-dispatch:' -- tests/install/test_a0lite_entry.py` finds P1 at line 337, P2 at 393, P9 at 423, P1/P2 at 449-450, and P1 at 492. Those existing P1/P2 launches and note tests must remain green; only the P9 assertion changes.
- `tests/install/test_a0lite_entry.py:485` already uses `@pytest.mark.slow` for a test that waits out a harness limit. The new `timeout` parameter waits out the gate bound, so mark that parameter slow; the other two gate-failure parameters remain in the ordinary suite.
- Reuse the real `a0lite`, `provider` and `status_plan` fixtures and `_parent`, `_tool_texts` and `_stores`. No devpro code is mocked and no test double changes.

**Tests.** Existing `test_a_dispatch_runs_its_child_shows_on_the_board_and_is_recorded`, `test_a_background_dispatch_notes_its_package_and_records_its_end_later`, `test_two_dispatches_of_one_reply_run_apart_and_end_with_the_parent`, and slow `test_a_foreground_dispatch_that_outlasts_its_call_still_ends` remain unchanged. `test_a_background_start_for_no_package_row_writes_no_note` in `tests/profiler/test_profiler.py` also remains unchanged. No test is deleted.

The gate-failure test restores the scratch wrapper in `finally`; the whole-document test removes `ACTIVE_PLAN.md` only for its run and restores any prior file in `finally`, because `a0lite` is module-scoped.

**Required pre-completion failure.** After adding the tests but before the `dispatch` edit, run `just test tests/install/test_a0lite_entry.py -k 'unknown_target or whole_document_target_needs_no_plan or dispatch_gate_failures'`. The unknown-target case must fail because P9 currently launches a child and changes stores; the two non-slow gate-failure cases must fail because the wrapper is never consulted. The whole-document case is a control and passes on the current form-only check. A missing-fixture or collection failure is not the required failure. Then complete the entry edit.

The `timeout` parameter is excluded by its slow marker. Its only runner is the owner-requested `just test-slow tests/install/test_a0lite_entry.py -k 'test_a_dispatch_gate_failures_are_refused_before_launch and timeout'`; it is deliberately not a package done-line or a required pre-completion run. On pre-completion code its launch/store assertions fail because no gate runs; after completion it must refuse after the bound with no child or store change.

**Done-line.** `just test tests/install/test_a0lite_entry.py`, then `just lint`, each once at package end. Both must pass; the ordinary test run excludes the slow timeout parameter, and no done-line claim includes it.

### P6 Post-plan review

**Rating:** expert. **Lifetime:** persistent. **Depends on:** P1-P5 landed.

**Scope.** Review the shipped changes and their tests, not the plan's account of itself. Reviewers receive the project documents and `ACTIVE_DESIGN.md`, not this plan. Each writes an independent review under `.devpro-temp/`; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`, de-duplicating and reconciling findings without waiting for approval between the last report and the write-up. The package changes no source, test, contract document, or plan text. Its one commit adds the review document and lands its status row.

**Reviewers.**

- `devpro-python-coder`: the Python implementation and tests.
- `devpro-architect`: structure and the project documents' claims about the code.
- `devpro-prompt-engineer`: the model-facing agent definitions and project documents.

No README or human-facing guide changed, so no tech-writer seat is required. Each reviewer judges against the project's standards and fitness for purpose and writes its own review in the scratch directory. `git grep -n 'name="python-coder"\|name="architect"\|name="prompt-engineer"' -- devpro/definitions/agents/python_coder.py devpro/definitions/agents/architect.py devpro/definitions/agents/prompt_engineer.py` confirms the three source agent names at line 9, 9 and 12 respectively.

**Tests.** None. Reviewers may inspect the evidence and diffs; they do not implement fixes in this package.

**Done-line.** `just check-links`, once at package end, covering the new top-level review document. The review document is never diced.

**Handoff to B1.** B1's scope is `ACTIVE_PLAN.md`'s `## Post-plan burndown` section and the status rows written through `edit-plan-ticket`. After the review lands, B1 dispatches `devpro-architect` to draft one work package per root-cause group from `ACTIVE_PLAN_REVIEW.md`, each with its own ID, status row, rating and one-commit scope; then one `devpro-prompt-engineer` usability review over the drafted items together, the architect revision, and each row set by its state. Drafting the items replaces the placeholder body in this section, and the `## Post-plan burndown` opening names `ACTIVE_PLAN_REVIEW.md` as their source. B1 closes in one commit with done-line `just dev-check-plan`, then `just check-links`. If the review finds nothing needing a fix, B1 lands having drafted no items and the plan ends. Burndown items move through states individually; the drafting ticket stays landed. `ACTIVE_PLAN_REVIEW.md` is deleted only in the commit that lands the plan.

## Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md`, P6's synthesized review of the landed range `2536b61c^..6cdbaf94`. Its relationships section groups the findings by root cause: the excision boundary (H1, H2, M1 and the dangling references M2), the malformed-target gate exception (M3), the refusal-text contract (M4), and three independent small fixes (L1, L2, L3). The items below are one package per root-cause group, in the serial order `B2 -> B3 -> B4 -> B5 -> B6 -> B7`.

### B1 Post-plan burndown

### B2 Restore excised local rules and reclassify their fixture entries

**Rating:** expert. **Lifetime:** shipped. **Depends on:** B1 and P3's landed definitions and fixture.

**Findings.** H1 and H2 (High), M1 and M2 (Medium): this is the excision-boundary root cause shared by H1, H2 and M1, and it resolves M2's three dangling references. H1: `SH-3`, `TS-3`, `C-6`, `CPP-6` and `LUA-10` removed local testing rules and the fixture now requires their absence. H2: `PY-2` and `PY-5` removed Python's floor/target and venv/packaging rules. M1: `IO-2`, `LUA-1`, `LX-1`, `KE-1`, `WE-1` and `AN-1` removed normative seat rules while comparable rules stayed protected. M2: `python_coder.py:18`, `typescript_coder.py:54-55` and `lua_coder.py:76` still point at referents those units removed.

**Scope.** One commit touching only the 15 modules in `devpro/definitions/agents/` named by the fixture's `agents` list, `tests/render/agent_content_baseline.json`, and `ACTIVE_PLAN_STATUS.md` (this package's row, written by the dispatching session through `edit-plan-ticket`). Restore the local rule verbatim from `2536b61c^`; do not restore neighboring exposition, rewrite a shared clause, modify a retained baseline paragraph, edit `tests/render/test_render.py`, or touch `rendered/`. At minimum:

- H1: restore shell's `the framework the project already uses, or bats where it has none.` after `*Unit tests*:` at `shell_dsl_coder.py:79`; typescript's runner/awaited-assertion/fake-timer/`expectTypeOf` paragraph before the shared clauses at `typescript_coder.py:127`; C's test-runner/plain-table paragraph and `*Unit tests*:` label before `c_coder.py:66`; C++'s GoogleTest/Catch2/parametrization paragraph and label before `cpp_coder.py:70`; Lua's busted/luaunit/assertion/table/target-interpreter/Neovim paragraph and label before `lua_coder.py:78`.
- H2: restore `**Python floor**` (the floor, `requires-python`, type-checker/linter target rules) into `## Core Expertise` and `**Virtual environments and packaging**` (venv, `pyproject.toml`, no global installs, the requirements/pyproject split) into `## Build and Dependencies`; keep `VENV_PROBE_RULE` for probe imports. The `**Type hints**` and future-import paragraphs stay removed.
- M1: restore ios's `Never force-unwrap in production unless invariant is provably maintained` as a `## Critical Gotchas` bullet; Lua's `**Failure is a return or a raise, chosen by who can act**` paragraph before `**Stdlib and host first**`; linux's ``Desktop integration ships its `.desktop` file, icons and MIME type XML.`` and `A service ships with its complete unit file.` as bullets under a restored `## Core Expertise`; the kernel's `A change lands with the Kbuild and Kconfig entries that build it.` as a `## Core Expertise` bullet; web's `a real device the tests did not run on is unverified` as a `## Core Expertise` bullet; Android's ``Avoid `!!` except where the invariant is provably maintained — add a comment.`` as a `## Core Expertise` bullet. Restore the android and linux `## Core Expertise` headings and move them from `headings_absent` to `headings_present`.
- M2: the restored `**Python floor**`, typescript `*Unit tests*:` label and Lua failure rule resolve all three pointers. Do not repoint a pointer whose referent is restored.

The review quotes each removed paragraph in full; where a bullet above abbreviates one, `git show 2536b61c^:<file>` is the authoritative text to restore.

Then re-review every entry of the fixture's `removed` map against `PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md`. Restore any further normative local rule the same way and list each additional restoration in the commit body; a merely descriptive API/tutorial paragraph stays removed.

**Fixture reclassification.** Keep the tests' oracle in the fixture, not in post-change output. `retained` entries stay in baseline order: insert each restored paragraph at its baseline position, or regenerate `retained[agent]` as the baseline paragraphs minus the wholly removed and mixed sources. For `SH-3`, `TS-3`, `C-6`, `CPP-6`, `LUA-10`, `PY-5` and `LUA-1`, delete the unit key from `removed`, add each restored baseline paragraph to `retained`, and drop `SH-3` from `protected_fragments`. For `PY-2`, remove only the `**Python floor**` paragraph from `removed["PY-2"]["python-coder.md"]["paragraphs"]` and add it to `retained`; the other two paragraphs stay removed. For `IO-2`, keep the existing `mixed` entry and remove only the force-unwrap rule from its `fragments`. For each other partially restored source paragraph (`LX-1`'s Desktop/systemd rules, `KE-1`'s Kbuild rule, `WE-1`'s Mobile rule, `AN-1`'s Kotlin rule), move the source from `paragraphs` to a `mixed` entry whose `source` is the full pre-change paragraph and whose `fragments` are the removed clauses. Add each restored rule to `protected_fragments`, and never list the whole source as absent. Where the re-review finds a whole removed paragraph normative, keep it whole: remove it from `removed` and add it to `retained`, as for `LUA-1`. For restored `## Core Expertise` headings, remove the heading string from `removed` and add it to `retained` as well as moving its `headings_present`/`headings_absent` entry. Apply the same pattern to anything the re-review adds.

**Checkable facts.**

- `git show 2536b61c^:devpro/definitions/agents/shell_dsl_coder.py | sed -n '108p'` prints the `*Unit tests*: the framework the project already uses, or bats where it has none.` line; the same `git show ... | sed -n '<range>p'` form gives typescript `230-233`, C `141-142`, C++ `160-161`, Lua `226-231`, python `46-51` and `128-131`, ios `75`, Lua `30-35`, linux `44-51`, kernel `79-84`, web `77-79`, and Android `29-31` quoted above.
- `python -c 'import json; d=json.load(open("tests/render/agent_content_baseline.json")); print({u: u in d["removed"] for u in ("SH-3","TS-3","C-6","CPP-6","LUA-10","PY-2","PY-5","IO-2","LUA-1","LX-1","KE-1","WE-1","AN-1")})'` prints every value `True`: those entries currently enforce the over-removal.
- `grep -n 'Python floor' devpro/definitions/agents/python_coder.py` returns only line 18's `(*Python floor*)` pointer; `grep -n 'Unit tests' devpro/definitions/agents/typescript_coder.py` only line 55's `(*Unit tests*)`; `grep -n 'failure rule' devpro/definitions/agents/lua_coder.py` only line 76's pointer. After the edit the first two greps must also find their restored referents. Keep `grep -n 'failure rule'` for the Lua pointer and check its restored referent with `grep -n 'Failure is a return or a raise' devpro/definitions/agents/lua_coder.py` (or another phrase from the restored paragraph): the paragraph never contains `failure rule`.
- `grep -n '^def test_agent_content_preserves_shared_and_local_rules\|^def test_agent_content_removes_domain_exposition\|^def test_agent_content_section_headings_follow_content' tests/render/test_render.py` finds the existing tests at 651, 693 and 772; they are the fixture's only readers and are not edited.
- No type, public signature or test double changes. The restored text adds no symbol reference; the only source references involved are the three prose pointers above.

**Tests.** Satisfy the three existing tests over the revised fixture: `test_agent_content_preserves_shared_and_local_rules`, `test_agent_content_removes_domain_exposition` and `test_agent_content_section_headings_follow_content`. `ACTIVE_DESIGN.md`'s `Agent definitions carry identity and local rules` entry supplies the test logic, but this package's explicit reclassifications supersede the design's original fixture-state descriptions: SH-3 is restored to `retained` and dropped from `protected_fragments`, `protected_fragments` gains LX-1/KE-1/AN-1 and loses SH-3, and the android/linux `## Core Expertise` headings move to `headings_present`. The existing tests stay unchanged and none is deleted; their oracle is the pre-change baseline plus the revised retained/removed/protected partition. A wrong implementation that leaves a restored rule absent, deletes a protected island, restores the whole tutorial paragraph, or leaves a restored heading absent fails them.

**Required pre-completion failure.** After the fixture reclassification but before restoring the definitions, run `just test tests/render/test_render.py -k 'agent_content_preserves_shared_and_local_rules or agent_content_removes_domain_exposition or agent_content_section_headings_follow_content'`. The preservation test must fail naming the missing restored paragraphs/fragments, and the heading test must fail for the restored android/linux `## Core Expertise` headings. The removal test is a control and must pass: the narrowed `removed` entries no longer require the restored rules' absence. A collection error or missing fixture is not the required failure. Then restore the definitions.

**Done-line.** `just test tests/render/test_render.py`, then `just lint`, each once at package end. Both must pass.

### B3 Refuse a gate target the OS cannot put on the command line

**Rating:** expert. **Lifetime:** shipped. **Depends on:** B1 and P5's landed `_gate`.

**Finding.** M3, High: `_gate` catches only `subprocess.TimeoutExpired` and `OSError`, but a NUL-bearing target raises `ValueError: embedded null byte` and a lone-surrogate target raises `UnicodeEncodeError`. Both pass `values.header_line_target`, so the exception escapes `dispatch` through `asyncio.to_thread(_gate, target)` and a0lite's tool runner returns the generic `Error: ...` instead of the contracted gate-failure refusal. No child starts, but the dispatcher gets no target/accepted-form refusal.

**Scope.** One commit touching only:

- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: in `_gate`, catch `(ValueError, UnicodeError)` around `subprocess.run` and return the following, keeping the `TimeoutExpired`/`OSError` arms, the fail-closed behavior and the imports unchanged:
  ```python
  f"dispatch gate failure: the target cannot be passed to the gate: {error}; accepted form: `{values.HEADER_WORD}: <target>`"
  ```
- `tests/install/test_a0lite_entry.py`: add the test below.
- `ACTIVE_PLAN_STATUS.md`: this package's row, written by the dispatching session through `edit-plan-ticket`.

Do not change `values.header_line_target`, the gate CLI, `_capture`, or Claude's gate.

**Checkable facts.**

- `sed -n '252,270p' devpro/harnesses/resources/a0lite/extensions/devpro.py` shows only the `TimeoutExpired` and `OSError` handlers around the gate subprocess.
- This command prints `nul ValueError embedded null byte` and `surrogate UnicodeEncodeError 'utf-8' codec can't encode character '\ud800' in position 2: surrogates not allowed`:
  ```sh
  python - <<'PY'
  import subprocess
  for label, target in (("nul", "P1\x00x"), ("surrogate", "P1\ud800x")):
      try:
          subprocess.run(["/bin/echo", target], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.PIPE, encoding="utf-8", errors="replace", timeout=30)
      except Exception as error:
          print(label, type(error).__name__, error)
  PY
  ```
- `grep -n 'DISPATCH_HEADER = ' -A1 devpro/profiler/values.py` gives `DISPATCH_HEADER = re.compile(r"^devpro-dispatch:\s*(\S+)$")`, which accepts both targets.
- `sed -n '128,134p' .venv/lib/python3.15/site-packages/a0lite/extensions/tools.py` shows the runner catching any exception into `Result(f"Error: {e}", False)`.
- `grep -n '^def test_a_dispatch_gate_failures_are_refused_before_launch' tests/install/test_a0lite_entry.py` finds line 490; its `cannot-start`, `empty-stderr` and `timeout` parameters do not cover an argument the OS refuses.
- No type, signature or test double changes; the new test reuses the real `a0lite`, `provider` and `status_plan` fixtures and the `_parent`, `_tool_texts` and `_stores` helpers.

**Tests.** Add `test_a_dispatch_with_a_nul_target_is_refused_before_launch` to `tests/install/test_a0lite_entry.py`: a valid architect dispatch whose brief is `devpro-dispatch: P1\x00junk` (the header pattern accepts it), a parent follow-up reply, a sentinel child answer, and `before = _stores(a0lite.project)`. Assert the tool result names `dispatch gate failure`, `embedded null byte` and `devpro-dispatch: <target>`; `provider.child_requests == []`; and `_stores(a0lite.project) == before`. Its oracle is M3's fail-closed requirement and `PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md`'s statement that a failed call names each failure and the accepted form. A wrong implementation that lets the exception escape, returns the generic tool-runner error, or launches/records fails it. No existing test changes or is deleted.

**Required pre-completion failure.** After adding the test but before the `_gate` edit, run `just test tests/install/test_a0lite_entry.py -k 'nul_target'`. It must fail on the refusal-text assertions because the tool returns `Error: embedded null byte`; the no-child and unchanged-store assertions are controls and pass. A collection error is not the required failure. Then add the catch.

**Done-line.** `just test tests/install/test_a0lite_entry.py`, then `just lint`, each once at package end. Both must pass; the slow `timeout` parameter remains excluded.

### B4 Bring a0lite refusal text to the documented contract

**Rating:** expert. **Lifetime:** shipped. **Depends on:** B3, so its new operational failure string is covered too.

**Finding.** M4, Medium: SPEC says a refusal names the line or target, the accepted form and the valid targets, but a0lite's missing-header refusal names only the line and header form because no target exists to run the gate with. ARCHITECTURE's a0lite entry requires each failure and the accepted form, but the operational gate-failure strings name only the gate failure. A target refusal is also joined as `dispatch refused: refused: ...`. Fail-closed behavior is sound; the text and documents disagree.

**Scope.** One commit touching only:

- `PROJECT_DOCS/SPEC/plan-status-form.md`: narrow the valid-targets clause to the target-refusal branch, matching `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md`'s existing missing-header statement. Replace `the refusal names the line it found or the target, the accepted form and the valid targets, no child starts` with `a missing header line's refusal names the line it found and the accepted form, a target refusal names the target, the accepted form and the valid targets, no child starts`. Claude's behavior is unchanged and already satisfies the target branch; its missing-header refusal may keep naming the valid targets.
- `devpro/harnesses/resources/a0lite/extensions/devpro.py`: add one constant and use it in the timeout, wrapper-start, empty-stderr and B3 argument-failure strings:
  ```python
  ACCEPTED_FORM = f"accepted form: `{values.HEADER_WORD}: <target>`"
  ```
  In `dispatch`, append `gate_failure.removeprefix("refused: ")` so a target refusal keeps one lead. Do not change `_gate`'s pass/fail logic, `a0lite_refusal`, the CLI, or Claude's `dispatch_refusal`.
- `tests/install/test_a0lite_entry.py`: make the exact-text assertions below.
- `ACTIVE_PLAN_STATUS.md`: this package's row, written by the dispatching session through `edit-plan-ticket`.

**Checkable facts.**

- `sed -n '80,84p' PROJECT_DOCS/SPEC/plan-status-form.md` holds the sentence quoted above; `grep -n 'naming the line it found and' -A2 PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-gate.md` shows ARCHITECTURE already limits the missing-header text to the line and accepted form.
- `sed -n '132,146p' devpro/harnesses/resources/a0lite/extensions/devpro.py` shows the missing-header failure and the `dispatch refused: ` prefix; `sed -n '262,270p'` shows the three operational strings without an accepted form.
- `grep -n 'return f"refused: ' devpro/profiler/gate.py` shows both `a0lite_refusal` and `dispatch_refusal` carrying the lead that doubles only in a0lite's tool result.
- `sed -n '419,460p' tests/install/test_a0lite_entry.py` shows the current substring assertions; `sed -n '93,110p' tests/profiler/test_profiler.py` shows Claude's contract test, which must pass unchanged.
- `grep -n 'WHOLE_DOCUMENTS = ' devpro/profiler/values.py` gives `("design", "plan", "no-doc-or-ticket")`, the order in the exact expected text below.
- No type, signature or test double changes. `a0lite_refusal(root, target)`, `dispatch_refusal(text)` and `_gate(target)` keep their signatures; the only callers are the CLI, the extension and the tests named here.

**Tests.** In `tests/install/test_a0lite_entry.py`, keep every existing case and strengthen it:

- `test_a_dispatch_with_an_unknown_target_is_refused_before_launch`: replace the substring loop with the exact one-lead text:
  ```python
  assert refusal == (
      "dispatch refused: no row of the plan's status table names the target P9. A dispatched agent's own"
      " dispatches take the target its own brief's header line names. accepted form:"
      " `devpro-dispatch: <target>` as the brief's first non-blank line, `<target>` one of design, plan,"
      " no-doc-or-ticket, P1, P2."
  )
  ```
- `test_a_dispatch_out_of_form_is_refused_naming_why`: assert the first result exactly, keep the second call's agent/model/target assertions and add the one-lead assertion:
  ```python
  assert _tool_texts(provider.requests[1])[-1] == (
      "dispatch refused: the brief's first non-blank line is `no header here`, not the header line"
      " `devpro-dispatch: <target>`"
  )
  assert "refused: refused:" not in second
  ```
- `test_a_dispatch_gate_failures_are_refused_before_launch`: for every case assert the accepted form; in the matching `case` branch, assert the exact `empty-stderr` and `timeout` text, and for `cannot-start` assert the prefix and accepted-form suffix, since the `OSError` text carries a scratch path:
  ```python
  assert "accepted form: `devpro-dispatch: <target>`" in refusal
  # empty-stderr
  assert refusal == (
      "dispatch refused: dispatch gate failure: the gate returned no refusal text (exit status 7);"
      " accepted form: `devpro-dispatch: <target>`"
  )
  # timeout
  assert refusal == (
      "dispatch refused: dispatch gate failure: the gate ran past its bound of 10s and was killed;"
      " accepted form: `devpro-dispatch: <target>`"
  )
  # cannot-start
  assert refusal.startswith("dispatch refused: dispatch gate failure: the wrapper did not start:")
  assert refusal.endswith("accepted form: `devpro-dispatch: <target>`")
  ```

The oracles are the narrowed SPEC sentence, ARCHITECTURE's a0lite-entry accepted-form requirement, and M4's one-lead requirement. `tests/profiler/test_profiler.py`'s Claude tests are controls and stay unchanged. No test is deleted.

**Required pre-completion failure.** After the test and SPEC edits but before the extension edit, run `just test tests/install/test_a0lite_entry.py -k 'unknown_target or out_of_form or dispatch_gate_failures'`. The unknown-target exact assertion must fail on the doubled `refused:` lead, and the gate-failure accepted-form assertions must fail on the current strings. The missing-header exact assertion is a control and passes on current code. A collection error is not the required failure. Then edit the extension.

**Done-line.** `just test tests/profiler/test_profiler.py tests/install/test_a0lite_entry.py`, then `just lint`, then `just check-links`, each once at package end. All must pass; the slow timeout parameter is excluded from the ordinary run.

### B5 Use the repository shell in the gate-failure stubs

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** B1, P5's landed stubs, and B4.

**Finding.** L1, Low: the `empty-stderr` and `timeout` stubs in `test_a_dispatch_gate_failures_are_refused_before_launch` (`tests/install/test_a0lite_entry.py`) write `#!/bin/sh`, contrary to `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shell-in-this-repository-is-bash.md`, which requires `#!/usr/bin/env bash` or a stated reason; `clauses.SHELL_HOUSE_STYLE` explicitly covers test stubs.

**Scope.** One commit touching only `tests/install/test_a0lite_entry.py` (the two stub shebangs in `test_a_dispatch_gate_failures_are_refused_before_launch`) and `ACTIVE_PLAN_STATUS.md` (this package's row, written by the dispatching session through `edit-plan-ticket`). Replace both `#!/bin/sh` with `#!/usr/bin/env bash`; change no test logic and add no test.

**Checkable facts.**

- Within `test_a_dispatch_gate_failures_are_refused_before_launch` in `tests/install/test_a0lite_entry.py`, the two stub writes are exactly `wrapper.write_text("#!/bin/sh\nexit 7\n", encoding="utf-8")` and `wrapper.write_text("#!/bin/sh\nexec sleep 60\n", encoding="utf-8")`. Locate them by the test name and that exact text, not by line number: B4 edits this test first. Bash runs both unchanged.
- `sed -n '1,8p' PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shell-in-this-repository-is-bash.md` states the `#!/usr/bin/env bash` rule; `sed -n '310,314p' devpro/clauses.py` shows `SHELL_HOUSE_STYLE` applying it to test stubs and generated scripts.
- No type, signature or test double changes; the stubs are test-local executables, and no other file references their shebang.

**Tests.** No test is added, changed in intent or deleted. `test_a_dispatch_gate_failures_are_refused_before_launch` exercises both stubs and must stay green; no design test entry applies to this convention-only edit.

**Required pre-completion failure.** None: this package adds no new-behavior check.

**Done-line.** `just test tests/install/test_a0lite_entry.py -k 'gate_failures'`, then `just lint`, each once at package end. Both must pass.

### B6 Remove the empty Critical gotchas banner

**Rating:** mechanical. **Lifetime:** shipped. **Depends on:** B1 and P3's CL-2 removal.

**Finding.** L2, Low: `devpro/clauses.py:409-411` has the `# ─── Critical gotchas ─...` banner immediately followed by the `# ─── Parallel execution ─...` banner. CL-2 removed the section's last content but not its banner, contrary to `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/obviated-code-is-deleted-not-parked.md`.

**Scope.** One commit touching only `devpro/clauses.py` (delete the empty `Critical gotchas` banner line and its now-doubled blank separation, leaving `Parallel execution` intact) and `ACTIVE_PLAN_STATUS.md` (this package's row, written by the dispatching session through `edit-plan-ticket`). Do not remove any clause or touch another banner.

**Checkable facts.**

- `sed -n '405,414p' devpro/clauses.py` shows the empty `Critical gotchas` banner followed directly by the `Parallel execution` banner.
- `grep -n 'Critical gotchas' devpro/clauses.py` returns only that banner; no clause or reference names the section.
- `grep -n 'USERSPACE_C_HAZARDS' devpro/clauses.py devpro/definitions/agents/c_coder.py devpro/definitions/agents/cpp_coder.py` returns nothing, confirming the section's last content is gone; `grep -n 'USERSPACE_C_HAZARDS' tests/render/test_render.py` finds only the absence assertion at line 790.
- No type, signature or test double changes; this is a comment-only deletion.

**Tests.** No test is added, changed or deleted. `tests/render/test_render.py` renders the definitions and must stay green; no design test entry applies.

**Required pre-completion failure.** None: this package adds no new-behavior check.

**Done-line.** `just test tests/render/test_render.py`, then `just lint`, each once at package end. Both must pass.

### B7 Make the heading test's fence detector follow backtick info-string rules

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** B1 and P3's landed heading tests.

**Finding.** L3, Low: `_body_headings` (`tests/render/test_render.py:721-729`) and `_empty_level_two_sections` (`:744-752`) open a fence on any line beginning with three backticks or tildes. A backtick fence's info string cannot contain a backtick, so a wrapped line beginning ` ```def get_subtyped... ` is not a fence; and a closing fence is only the run plus whitespace. The pre-change Python definition had that wrapped shape, so a future definition can make both helpers drop every later heading and fail `headings_present` spuriously.

**Scope.** One commit touching only `tests/render/test_render.py` and `ACTIVE_PLAN_STATUS.md` (this package's row, written by the dispatching session through `edit-plan-ticket`). In both helpers, open a backtick fence only when the text after the run contains no backtick; open a tilde fence as before; close a fence only on a line holding the same character run at least as long as the opener plus whitespace. Leave the heading regex, section-empty logic and all other tests unchanged.

**Checkable facts.**

- `sed -n '716,760p' tests/render/test_render.py` shows both helpers opening on ``^\s*(`{3,}|~{3,})`` and closing on any same-character run of sufficient length, with no info-string check.
- `git show 2536b61c^:devpro/definitions/agents/python_coder.py | sed -n '37,38p'` shows the inline ` ```def get_subtyped(...)``` ` example whose second source line begins with a backtick run; the review verified the pre-change render wrapped it to a line start and the nine baseline Python headings correctly excluded it.
- `python -c 'import re; print(re.match(r"^\s*(`{3,}|~{3,})", "```def f():```").group(1))'` prints `` ``` ``, the run the current helper wrongly treats as a fence.
- No type, public signature or test double changes; both helpers are private to this test module, and `grep -n '_body_headings\|_empty_level_two_sections' tests/render/test_render.py` finds only their definitions and `test_agent_content_section_headings_follow_content`.

**Tests.** Add `test_heading_fence_detection_follows_backtick_info_strings` to `tests/render/test_render.py`. It calls `_body_headings` and `_empty_level_two_sections` on two synthetic carrier-plus-body strings. In the inline case, a line beginning ` ```def f():``` ` (the second backtick run is required, so the line is not a fence) sits between `## Before` and a later `## After` heading. In the fenced case, a ` ```python ` fence holds a ` ```not a close ` line, a `## Not a heading` line and the real closing run before `## After`. Every real `##` section in both strings, including `## After`, has a non-empty body line. Assert `_body_headings` returns `[(2, "Before"), (2, "After")]` for both and `_empty_level_two_sections` returns `[]`; the `## Not a heading` line must stay inside the fence. Its oracle is CommonMark's backtick info-string and closing-fence rules, not the implementation's output. A wrong implementation that opens on inline triple-backtick text or closes on an info-bearing line drops `## After` or reports the code-block line as an empty section and fails it. No existing test changes or is deleted.

**Required pre-completion failure.** After adding the test but before the helper edits, run `just test tests/render/test_render.py -k 'heading_fence_detection'`. It must fail because both synthetic bodies lose `## After`; a collection error is not the required failure. Then fix both helpers.

**Done-line.** `just test tests/render/test_render.py`, then `just lint`, each once at package end. Both must pass.
