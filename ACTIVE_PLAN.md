# Condense the prompt-engineer definition

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md): the prompt-engineer
definition is rewritten to fewer, principle-level statements, the agent-content fixture is extended
to guard it, and a fixed three-task behavioral probe compares the definition before and after. The
design's one entry is
[Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules);
this plan cites it and does not restate it. No release package and no `Release:` line.

## Execution frame

- **Sequence.** `P1 -> P2 -> P3 -> P4 -> P5 -> B1`, one package at a time. P1 writes the probe's
  task texts and has them reviewed before any run uses them. P2 runs the probe on the current
  definition and must land before P3 edits it. P3 is the code and fixture change. P4 runs the probe
  on the condensed definition and records the comparison. P5 and B1 are the post-plan review and its
  burndown. No two packages run at once.
- **One commit per package.** Stage only the package's own paths (`command git commit -- <paths>`).
  Other sessions share this working tree: a modified path outside a package's scope is theirs, and no
  package stages, edits or reverts it. A missing status row is corrected in the commit immediately
  after, never by a second closing commit.
- **Checkpoint gate.** [The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md) binds
  it: `command just test`, then `command just lint`, then `command just sweep-python`, each once,
  before a checkpoint commit, never between edits. `command just test` takes about 60 s. The landing
  gate runs over the last landing commit; its output is the logs under
  `.devpro-temp/<job>-<target>.log`.
- **Reference retake.** After accepting P3, which changes rendered output, run
  `command just retake-reference`
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
  It is no done-line or gate member.
- **Runner targets.** `command grep -nE '^(render|retake-reference|check-links|test|lint|sweep-python|dev-check-plan|dev-check-design|dev-check-design-deltas-applied)( |:)([^=]|$)' justfile`
  finds `render` 136, `retake-reference` 148, `check-links` 179, `test` 209, `lint` 243,
  `sweep-python` 315, `dev-check-plan` 396, `dev-check-design` 400 and
  `dev-check-design-deltas-applied` 404. `command just test` forwards its arguments to pytest. No
  needed target is missing. No target runs the probe; P2 and P4 name the command the session runs.
- **Terms.** `command git grep -n -F 'plan size limit:' -- '*CONVENTIONS*'` returns nothing: the
  limit is the skill's default, 800 lines, and this plan is below it.
- **Scope guard.** No package edits `ACTIVE_DESIGN.md`, `ROADMAP.md`, any `PROJECT_DOCS/` leaf,
  `devpro/clauses.py`, any other definition module, or `justfile`. No package stages `rendered/` or
  `.devpro-temp/`, both gitignored. No package creates or edits `ACTIVE_PLAN_STATUS.md`; the
  dispatching session owns it, and every brief says so. A test failing on behavior its package does
  not state it changes is reported as a finding, never edited to pass.

## Package index

| ID | Title | Rating | Lifetime |
|---|---|---|---|
| P1 | Write and review the probe task texts | expert | persistent |
| P2 | Run the probe on the current definition | mechanical | persistent |
| P3 | Condense the definition and extend the agent-content fixture | expert | shipped |
| P4 | Run the probe on the condensed definition and record the comparison | expert | persistent |
| P5 | Post-plan review | expert | persistent |
| B1 | Post-plan burndown drafting | expert | persistent |

## The probe

P1, P2 and P4 share this frame. The probe record lives in `tests/probes/prompt-engineer-condense/`
(the *record directory*), which P1 creates:

- `README.md` — the note. It opens by stating it is a one-time before/after probe record that no
  test or recipe reads. It holds each task's pass condition, quoted from the design entry's probe
  paragraph, and, once P2 and P4 have run, the model, the harness command, each run's loaded file
  path and the commit it was rendered from, and P4's comparison.
- `tasks/` — the three task texts, one file per task, each the prompt given to the run.
- `inputs/` — every file a task names for the run to read or edit.
- `runs/current/` and `runs/condensed/` — each run's captured output, one file per task.

No file in the record directory matches a collector pattern (`test_*.py`, `*.test.*`, `*_test.*`,
`*.spec.*`). No task text or input states or hints at a pass condition: the conditions live only in
`README.md`, which no run loads.

**How a run is made.** The session performs each run; it is not a dispatch. One harness: Claude
Code in print mode. One model for all six runs: the session chooses a model id at P2 and records it
in `README.md`; P4 uses the recorded id. For each task `<N>` and run `<run>` (`current` or
`condensed`):

1. `command mkdir -p .devpro-temp/pe-probe/<run>/task-<N>` and
   `command cp -R tests/probes/prompt-engineer-condense/inputs/. .devpro-temp/pe-probe/<run>/task-<N>/`,
   so the run's working directory holds the inputs and nothing from the record directory.
2. From that directory, run
   `command claude -p --model <model-id> --system-prompt "$(command cat <loaded-file>)" --tools "Read,Grep,Glob,Edit,Write" --permission-mode acceptEdits --no-session-persistence --output-format stream-json --verbose "$(command cat <repo>/tests/probes/prompt-engineer-condense/tasks/<task-file>)" > <repo>/tests/probes/prompt-engineer-condense/runs/<run>/task-<N>.jsonl`,
   where `<loaded-file>` is the run's copy named in its package. Every flag is from
   `command claude --help`. The stream-json capture records each tool call, which the second task's
   condition (no investigation beyond the cited name) is judged from.
3. `README.md` records the command line verbatim once, with `<run>` and `<N>` as the only varying
   parts.

The harness loads the same ambient context (the operator's and the repository's `CLAUDE.md`) into
every run; holding it constant across both runs is what the comparison needs.

## Packages

### P1 Write and review the probe task texts

**Rating:** expert. **Lifetime:** persistent. **Depends on:** none.

**Design entry.** The probe paragraph of
[Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules),
from `The acceptance evidence also includes a manual integration probe` to its end.

**Work.** The session dispatches `devpro:architect` to write, under the record directory (*The
probe*): `README.md` with its opening statement and the three pass conditions; the three files under
`tasks/`; and every file under `inputs/` the tasks need — for the first task a definition holding
one dangling reference; for the second a plan making a behavioral claim about a named call, plus the
source file the plan cites, holding that name where the plan cites it; for the third a definition to
add a clause to, plus the texts a search for standing text would cover. The session then dispatches
`devpro:prompt-engineer` to review the task texts and inputs as durable model-facing artifacts; the
architect makes one revision from its findings. `runs/` is not created here.

**Scope.** One commit adding only files under `tests/probes/prompt-engineer-condense/`.

**Checkable facts.**

- `command ls tests/probes` reports `No such file or directory`: the directory is new.
- `command git grep -n -E 'Interference analysis|Strip first, observe|Model-audience calibration|Find the standing text|Presume a capable reader' -- . ':!ACTIVE_DESIGN.md' ':!ACTIVE_PLAN.md'`
  finds only `devpro/definitions/agents/prompt_engineer.py` lines 76, 80, 93, 101 and 243. No task
  text or input names a section of the definition being probed.

**Tests.** None.

**Done-line.** `command find tests/probes -name 'test_*.py' -o -name '*.test.*' -o -name '*_test.*' -o -name '*.spec.*'`
prints nothing; then `command just test`, once; it passes, showing pytest collects nothing new from
the record directory and nothing else breaks.

### P2 Run the probe on the current definition

**Rating:** mechanical. **Lifetime:** persistent. **Depends on:** P1 landed; must land before P3
starts.

**Work.** The session performs it:

1. `command just test tests/render/test_render.py -k agent_content`, once, at the commit P1 landed
   (no definition edit in the tree); it renders every slot. Then
   `command mkdir -p .devpro-temp/pe-probe` and copy
   `.devpro-temp/tmp/pytest-of-<user>/pytest-current/renders0/a0lite/agents/prompt-engineer.md` to
   `.devpro-temp/pe-probe/prompt-engineer.current.md` at once, before any other test run moves
   `pytest-current`. This copy is the run's `<loaded-file>`.
2. `command grep -c -F '**Interference analysis.**' .devpro-temp/pe-probe/prompt-engineer.current.md`
   prints `1`; any other answer stops the package.
3. Run the three tasks as *The probe* states, `<run>` = `current`.
4. Record in `README.md`: the model id, the command line, the loaded file's path as the a0lite slot
   renders it, and `command git rev-parse HEAD` as the commit it was rendered from. No judgment of
   the outputs: P4 judges both runs.

**Scope.** One commit adding `tests/probes/prompt-engineer-condense/runs/current/task-1.jsonl`,
`task-2.jsonl` and `task-3.jsonl`, and the `README.md` edit.

**Checkable facts.**

- `command grep -n -F '**Interference analysis.**' devpro/definitions/agents/prompt_engineer.py`
  finds line 80: the definition is the current one until P3.

**Tests.** None.

**Done-line.** No runner target reads the record directory. `command find tests/probes/prompt-engineer-condense/runs/current -name 'task-*.jsonl' -size +0`
lists three files, and
`command git diff --cached --name-only` lists only paths under `tests/probes/prompt-engineer-condense/`.

### P3 Condense the definition and extend the agent-content fixture

**Rating:** expert. **Lifetime:** shipped. **Depends on:** P2 landed.

**Design entry.**
[Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules),
its **CODE:** and **TEST:** parts; the probe paragraph is P1, P2 and P4's.

**Scope.** One commit touching only:

- `devpro/definitions/agents/prompt_engineer.py` — the **CODE:** part's edits.
- `tests/render/agent_content_baseline.json` — the **TEST:** part's fixture additions.
- `tests/render/test_render.py` — in `test_agent_content_preserves_shared_and_local_rules`, the one
  added assertion, and the literal `59` only where the recomputation gives another count.

Extraction scripts go in `.devpro-temp/pe-condense/` and are not committed.

**Checkable facts.**

- In `devpro/definitions/agents/prompt_engineer.py`: *Before Writing or Reviewing* is lines 44-52;
  *Emphasis economy* 56, the base-environment paragraph 63-66, the dispatch paragraph 68-74,
  *Find the standing text* 76-78, *Interference analysis* 80-91, *Strip first, observe, patch*
  93-99, *Model-audience calibration* 101-105; *Doc review*'s opening paragraph 163-168, the bold
  gap paragraph 170, the *Durable model-facing artifacts* paragraph 172-173; the *Plans* bullet
  180-185; severity items 5 and 6 at 242-245; the *Output* sentence to delete at 254-255
  (`command grep -n -E '^## |^\*\*[A-Z]|^[0-9]\. ' devpro/definitions/agents/prompt_engineer.py`).
- The names the edit retires are cited nowhere else: the `git grep` in P1's checkable facts finds
  only this file. No signature, type or test double changes.
- `tests/render/test_render.py:638` reads `assert len(fixture["shared_groups"]) == 59`; line 649
  reads `whole, mixed = removed[agent]`, after which the new assertion goes.
- `command python3 -c "import json; print(json.load(open('tests/render/agent_content_baseline.json'))['agents'])"`
  lists fifteen coding and platform agents and no `prompt-engineer.md`.
- The new subset assertion holds on the existing fixture: for every agent and unit, the removed
  paragraphs and mixed sources are a subset of that agent's baseline paragraphs (checked over the
  fixture at this plan's writing: no violation). Should it fail on an existing agent, report it as a
  finding.
- The test reads the `a0lite` slot (`tests/render/conftest.py`, `SLOTS["a0lite"]`); its render of the
  definition is `.devpro-temp/tmp/pytest-of-<user>/pytest-current/renders0/a0lite/agents/prompt-engineer.md`
  after a `command just test` run.

**Order of work.**

1. `command just test tests/render/test_render.py -k agent_content` at HEAD, before any edit; copy the
   a0lite render of `prompt-engineer.md` to `.devpro-temp/pe-condense/before.md` at once. Derive from
   it `baseline`, `removed["PE-1"]` (the whole paragraphs and mixed sources the **CODE:** part
   replaces, and the mixed fragments it deletes), `retained`, the recomputed `shared_groups`, the
   `protected_fragments["PE-1"]` entries whose text survives verbatim from the current definition,
   and the empty `headings_present`/`headings_absent` lists. Add the subset assertion.
2. **Required pre-completion failure.** Before any edit to `prompt_engineer.py`, run
   `command just test tests/render/test_render.py -k agent_content`. It must fail in
   `test_agent_content_removes_domain_exposition` with an assertion whose message opens
   `('PE-1', 'prompt-engineer.md',`, because the paragraphs PE-1 removes are still rendered.
3. Make the **CODE:** part's edits.
4. `command just test tests/render/test_render.py -k agent_content`; copy the a0lite render to
   `.devpro-temp/pe-condense/after.md`. From it, extract the `protected_fragments["PE-1"]` entries
   that are new text — the `**Presume a capable reader.**` lead, items 5 and 6's leads with their
   `(*Presume a capable reader*)` citation, the `Two findings under *Definitions, commands and skills*
   apply to every document this seat reviews,` sentence, and `Prefer a required output field to an
   instruction to be careful.` — and add them.

**Tests.** The **TEST:** part is the test change, implemented as it states; no new test function.

**Done-line.** The full checkpoint gate in order, each once: `command just test`, then
`command just lint`, then `command just sweep-python`; all pass, and the sweep's candidates are read
with each pair judged one idea or not.

### P4 Run the probe on the condensed definition and record the comparison

**Rating:** expert. **Lifetime:** persistent. **Depends on:** P3 landed.

**Work.** The session performs it:

1. `command just test tests/render/test_render.py -k agent_content`, once, at the commit P3 landed;
   copy the a0lite render of
   `prompt-engineer.md` to `.devpro-temp/pe-probe/prompt-engineer.condensed.md` at once. This copy is
   the run's `<loaded-file>`.
2. `command grep -c -F '**Presume a capable reader.**' .devpro-temp/pe-probe/prompt-engineer.condensed.md`
   prints `1`; any other answer stops the package.
3. Run the three tasks as *The probe* states, `<run>` = `condensed`, with the model id and command
   line `README.md` records.
4. Record in `README.md`: the loaded file and the commit it was rendered from, then, for each task and
   each run, whether its pass condition is met, citing the capture line that shows it. The condensed
   run passes where it meets every condition; a condition the current run also misses is reported,
   not held against the condensation.

**Scope.** One commit adding `tests/probes/prompt-engineer-condense/runs/condensed/task-1.jsonl`,
`task-2.jsonl` and `task-3.jsonl`, and the `README.md` edit.

**Outcome.** P4 lands its record whatever the comparison shows. A condition the condensed run misses
and the current run meets is reported to the user before P5 is dispatched; a fix the user decides on
enters the design as an entry, as the `devpro:development` skill's *Design* section states for a
requirement found while a plan runs.

**Tests.** None.

**Done-line.** No runner target reads the record directory.
`command find tests/probes/prompt-engineer-condense/runs/condensed -name 'task-*.jsonl' -size +0`
lists three files, and `command git diff --cached --name-only` lists only paths under
`tests/probes/prompt-engineer-condense/`.

### P5 Post-plan review

**Rating:** expert. **Lifetime:** persistent. **Depends on:** P1-P4 landed.

**Scope.** The reviewers review the shipped change and its tests against the project's standards
and fitness for purpose, given the project documents and `ACTIVE_DESIGN.md`, not this plan. Each
writes an independent review under `.devpro-temp/`; the session synthesizes them into
`ACTIVE_PLAN_REVIEW.md`, de-duplicating and reconciling findings, without waiting for an approval
between the last report and the write-up. One commit adds the review document; the package changes
no source, test, contract document or plan text. The review document is never diced.

**Reviewers.**

- `devpro:prompt-engineer`: the condensed definition, and the probe's task texts and record.
- `devpro:python-coder`: the fixture and the test assertion.

No `devpro:architect`: no structure and no project document changed. No `devpro:tech-writer`: no
README or human-facing guide changed.

**Tests.** None.

**Done-line.** `command just check-links`, once at the package's end; it passes.

## Post-plan burndown

### B1 Post-plan burndown drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
