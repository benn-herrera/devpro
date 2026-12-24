# Coding-agent excision and a0lite target-gate parity

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). It has two shipped outcomes: the 15 coding/platform agent definitions keep their identity, routing, shared operating core and local house rules while losing domain tutorials, with a pre-change rendered baseline and preservation tests; and a0lite dispatch validates a parsed header target against the active plan's status-table package IDs plus `design`, `plan` and `no-doc-or-ticket` before any launch or record. The target set does not grow: no column, ticket, Roadmap or Design-entry target is added.

## Execution frame

- **Planning state.** The plan's one whole-document `devpro-prompt-engineer` usability review and one `devpro-architect` revision are complete. The dispatching session assessed Dispatchability and set all seven packages `dispatchable` through `edit-plan-ticket` when offering the plan; `ACTIVE_PLAN_STATUS.md` holds their live states.
- **Sequence.** Run `P1 -> P2 -> P3 -> P4 -> P5 -> P6 -> B1`, with no concurrent package dispatches. Every package shares this build tree; P2/P3 also share `tests/render/test_render.py`, P2 must capture the pre-change baseline before P3 edits a definition, and P5 needs P4's installed `profiler gate a0lite --target <target>` command.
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
| B1 | expert | persistent | Draft post-plan burndown items from the landed review; the drafting ticket below holds the required pre-review body. |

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

### B1 Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
