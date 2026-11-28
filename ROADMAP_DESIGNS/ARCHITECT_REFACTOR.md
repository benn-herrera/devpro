# Recommendation: integrate the architect agent with the development skill

Sources:
- `.claude/skills/devpro/agents/architect.md`
- `.claude/skills/devpro/skills/development/SKILL.md`
- `.claude/skills/devpro/agents/prompt-engineer.md`, for the single-source rule

These are the 0.18.0 rendered claude target. The skill's `references/*.md` have not been read; a
recommendation that leans on them says so.

## The problem

The architect definition predates the development skill. It describes its own workflow: initial
design, a review loop, security synthesis, a burn-down list. The skill later took over design,
planning and review, and gave the architect specific seats in that process, but the definition was
never reorganized around them. The two now describe overlapping artifacts in different forms, and
the definition says nothing about the job the skill gives it most often: writing the plan.

Owner direction: where they disagree, the skill's form prevails.

## What the skill asks of the architect

| Seat | Skill source | What the definition says about it now |
| --- | --- | --- |
| Draft the plan from an accepted design | SKILL.md:133–137 | "plans … are yours" (L15–16); no plan form at all |
| Draft the plan from findings (periodic review) | SKILL.md:455–458 | nothing |
| Draft the post-plan burndown items from the review document (owner decision, MB15; the skill currently gives this to the session) | SKILL.md:393–399 | nothing |
| Revise the plan after prompt-engineer review | SKILL.md:135, 287 | nothing |
| Post-plan reviewer where structure, or project documents' claims about the code, changed | SKILL.md:39 | Review Dimensions, incl. #12 Project Documents' Claims; fits |
| Periodic review: conformance seat, and consistency seat for SPEC.md against ARCHITECTURE.md | SKILL.md:462–476 | nothing on reading a pair whole; the brief must carry it |
| Settle claims about the code that prompt-engineer reports as unsettled | prompt-engineer.md:167–168 | fits Review Dimensions #12 |
| New project: produce the initial design (invariants, skeleton) that ARCHITECTURE.md is drafted from | references/new-project.md:18–21 | "Initial Design Mode" (L47–152); fits |
| Draw up the active design when dispatched to (owner, Q1) | SKILL.md *Design*; references/design.md | nothing in the delta form |

## Where they collide

1. **Two artifacts called "design".** *(corrected after reading the skill's references)*
   - architect.md:47–152, "Initial Design Mode": output is *Invariants*, *Module skeleton*,
     *Acceptance criteria*.
   - That mode is live. references/new-project.md:18–21 dispatches it when a new project has code:
     "ARCHITECTURE.md is drafted from that initial design's invariants and skeleton". A behavioral
     acceptance criterion it holds that SPEC.md lacks is "a SPEC.md gap raised with the user".
   - SKILL.md:89–97: the active design is intent plus `## SPEC delta`, `## ARCHITECTURE delta` and
     `## Code delta`, and nothing else. The owner says the architect drafts it when dispatched.
   - So there are two artifacts, the bootstrap initial design and the active design, under one
     word, and the definition describes only the first. The collision is in the vocabulary, not a
     stale mode.
2. **The acceptance criteria are the exit condition of a "review loop" the skill does not have.**
   - architect.md:136–138: acceptance criteria "become the exit condition for the review loop".
   - In the skill, a package is done when its done-line run passes (SKILL.md:277–283).
3. **"Burn-down list" means two things.**
   - architect.md:216–242: a findings list with Severity / Finding / Location / Guidance items,
     produced from security findings.
   - SKILL.md:390–406: the burndown is plan packages, each with an ID, a status row, a rating and a
     one-commit close.
   - The security synthesis mode it belongs to is not part of the skill's process (FINDINGS A3).
4. **"You neither build nor run" (architect.md:19–20), against what planning needs.**
   - `check-plan` after each plan edit (SKILL.md:238–239) and `check-design` are runs. Without them
     the architect cannot close the draft → check → revise loop on its own artifact.
   - Dispatchability needs "each fact it acts on carries the command and its answer" and "the
     reference search and its answer" (SKILL.md:264, 266–267). These are queries, which
     "Verification evidence" (L25) already permits, but the rule does not say so.
   - "A before/after measurement done-line carries a passing run on the base commit, taken during
     planning" (SKILL.md:284–286). That is a runner-target run, and nothing names who takes it.
5. **Plan-writing rules are split.**
   - The definition holds one good plan rule: the mechanism-retirement ordering at L116–119.
   - Everything else about plan form is in the skill: Plan status, Dispatchability, Rating, lifetime,
     done-lines, one-commit close.
   - The architect reads none of it unless the brief carries it, and SKILL.md:318–319 says a brief
     "never widens or replaces the question the definition gives the agent".
6. **Change routing has two homes.**
   - architect.md:66–70: behavior → SPEC.md first; mechanism → ARCHITECTURE.md and code; bug fix →
     no document change; future intent → ROADMAP.md.
   - The skill routes through its design deltas (SKILL.md:89–99), and probably through
     `references/project-documents.md` (unread).
7. **Standing invariants with no project precedence.**
   - architect.md:55–97: logging, metrics, build system and boundary validation go "in every
     initial design".
   - The definition has no project-precedence clause (FINDINGS A9), so these read as overriding the
     project's own documents. That contradicts the owner's resolution in MB6.
8. **"Keep the whole output short enough to hold in working memory"** (L150), against a plan size
   limit of 800 lines with dicing past it (SKILL.md:50, 173–176).

## Recommendations

**R1. Single-source the forms: the architect reads the skill and runs the checks.**
- When dispatched to write or revise a plan or design, the architect reads the development skill's
  rules for that artifact, then runs `check-plan` or `check-design` and fixes what they report until
  they report nothing.
- The definition carries no copy of either form. This is the prompt-engineer's "Text shared by two
  definitions is single-sourced" (prompt-engineer.md:53–54), and it puts the architect inside the
  deterministic loop the tooling exists for.
- *Assumes* the skill's sections and `references/design.md` are readable by a dispatched agent on
  every harness target.

**R2. Organize the definition by the seats it actually fills.**
- Replace "Initial Design Mode" and "Integrating Security Findings" with modes named for the
  skill's seats: plan drafting (from a design, or from findings), plan revision, post-plan review,
  and periodic-review seat.
- Each mode says what that seat must produce and defers to the skill for the form. This also
  answers the prompt-engineer's invocation-mode hazard (prompt-engineer.md:48–51): the seat knows
  which job it has.

**R3. Keep Initial Design Mode for new-project bootstrap, rename it, and add an active-design
mode.** *(corrected: an earlier draft recommended retiring the mode, before
references/new-project.md showed it in use)*
- Keep the *Invariants / Module skeleton / Acceptance criteria* output for the seat
  references/new-project.md dispatches. Give it a name that does not collide with the active
  design, for example "project skeleton" or "bootstrap design", and use the same name in both
  texts.
- Its "review loop" framing (L136–138) has no counterpart. In bootstrap, the acceptance criteria
  feed SPEC.md (new-project.md:20–21), so state that instead.
- Add an active-design drafting mode that reads the skill's design form (R1) and runs
  `check-design`.
- The Pre-output Reasoning steps (L33–40) serve both modes, and plan drafting too: enumerate
  failure modes, name the constraint that prevents each one, and check that each omission is real
  flexibility.

**R4. Narrow "neither builds nor runs" to what it guards.**
- The rule exists to keep the architect from changing code and build files. State that: it changes
  no source, test or build file, in place or through a shell.
- Allow read-only queries and the form checks.
- Whether the architect also takes the planning-time baseline run for a before/after done-line is
  for the owner to decide (Q2 below).

**R5. Move plan-writing rules in the definition into the skill.**
- The mechanism-retirement ordering (L116–119) is a plan-form rule. Once the architect reads the
  skill (R1), it belongs there, beside Dispatchability, not in the definition.

**R6. Retire security synthesis and the "burn-down list".** The owner has resolved this: the
pipeline is not part of the process. Tracked as MECHANICAL_BURNDOWN MB10.

**R7. Standing invariants are defaults.**
- State them as what the architect brings to a project whose documents say nothing, under the same
  precedence MB6 establishes. They stop being "in every initial design".

**R8. One home for change routing.**
- Keep the routing table where the skill's design-delta and project-document rules live, and have
  the definition defer to it.
- Checking whether `references/project-documents.md` already carries it is part of the fix.

## Questions for the owner

- **Q1, resolved.**
  - Both happen. When the session dispatches an agent to draw up the design, the architect gets
    it, so the definition needs an active-design drafting mode in the skill's delta form, beside
    the bootstrap mode (R1–R3).
  - The user can always work on the design with the session directly. No rule is needed for
    that.
  - The prompt-engineer does not draft designs (MB8).
- **Q2.** Who takes the planning-time baseline run for a before/after done-line (SKILL.md:284–286):
  the architect, the session, or a separate dispatch?
