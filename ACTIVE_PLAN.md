# Condense the prompt-engineer definition

This plan implements the accepted [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md): the prompt-engineer
definition is rewritten to fewer, principle-level statements. The design's one entry is
[Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules);
this plan cites it and does not restate it. No test changes. No release package and no `Release:`
line.

## Execution frame

- **Sequence.** `P1 -> P2 -> B1`, one package at a time.
- **One commit per package.** Stage only the package's own paths and the session's
  `ACTIVE_PLAN_STATUS.md` row (`command git commit -- <paths> ACTIVE_PLAN_STATUS.md`). Other sessions
  share this working tree: a modified path outside a package's scope is theirs, and no package
  stages, edits or reverts it.
- **Checkpoint gate.** [The gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md) binds
  it: `command just test`, then `command just lint`, then `command just sweep-python`, each once,
  before a checkpoint commit, never between edits. `command just test` takes about 60 s.
- **Reference retake.** After accepting P1, which changes rendered output, run
  `command just retake-reference`
  ([Reference retakes follow acceptance](PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md)).
  It is no done-line or gate member.
- **Scope guard.** No package edits `ACTIVE_DESIGN.md`, `ROADMAP.md`, any `PROJECT_DOCS/` leaf,
  `devpro/clauses.py`, any other definition module, any test or fixture, or `justfile`. No
  dispatched agent creates or edits `ACTIVE_PLAN_STATUS.md`; the dispatching session owns it, and
  every brief says so. A test failing on behavior its package does not state it changes is reported
  as a finding, never edited to pass.

## Package index

| ID | Title | Rating | Lifetime |
|---|---|---|---|
| P1 | Condense the prompt-engineer definition | expert | shipped |
| P2 | Post-plan review | expert | persistent |
| B1 | Post-plan burndown drafting | expert | persistent |

## Packages

### P1 Condense the prompt-engineer definition

**Rating:** expert. **Lifetime:** shipped. **Depends on:** none.

**Design entry.**
[Agent definitions carry identity and local rules](ACTIVE_DESIGN.md#agent-definitions-carry-identity-and-local-rules),
its **CODE:** part.

**Dispatch.** One `devpro:prompt-engineer` dispatch makes the edits and runs the gate.

**Scope.** One commit touching only `devpro/definitions/agents/prompt_engineer.py` and
`ACTIVE_PLAN_STATUS.md`.

**Checkable facts.**

- In `devpro/definitions/agents/prompt_engineer.py`: *Before Writing or Reviewing* is lines 44-52;
  *Emphasis economy* 56, *Find the standing text* 76, *Interference analysis* 80, *Strip first,
  observe, patch* 93, *Model-audience calibration* 101; *Doc review* 161, the bold gap paragraph
  170, the *Durable model-facing artifacts* paragraph 172; severity items 5 and 6 at 242-245; the
  *Output* section at 252
  (`command grep -n -E '^## |^\*\*[A-Z]|^[0-9]\. ' devpro/definitions/agents/prompt_engineer.py`).
- The names the edit retires are cited nowhere else:
  `command git grep -n -E 'Interference analysis|Strip first, observe|Model-audience calibration|Find the standing text' -- . ':!ACTIVE_DESIGN.md' ':!ACTIVE_PLAN.md'`
  finds only `devpro/definitions/agents/prompt_engineer.py` lines 76, 80, 93, 101 and 243. No
  signature, type or test double changes.

**Tests.** None: the design's **TEST:** part is none.

**Done-line.** The full checkpoint gate in order, each once: `command just test`, then
`command just lint`, then `command just sweep-python`; all pass. After the commit,
`command git show --name-only --format= HEAD` lists only the two **Scope** paths.

### P2 Post-plan review

**Rating:** expert. **Lifetime:** persistent. **Depends on:** P1 landed.

**Scope.** `devpro:prompt-engineer` reviews the condensed definition against the project's
standards and fitness for purpose, given the project documents and `ACTIVE_DESIGN.md`, not this
plan, writing its review under `.devpro-temp/`; the session synthesizes it into
`ACTIVE_PLAN_REVIEW.md`. One commit adds the review document; the package changes no source, test,
contract document or plan text.

No `devpro:python-coder`: no code or test changed. No `devpro:architect`: no structure and no
project document changed. No `devpro:tech-writer`: no README or human-facing guide changed.

**Tests.** None.

**Done-line.** `command just check-links`, once at the package's end; it passes.

## Post-plan burndown

### B1 Post-plan burndown drafting

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
