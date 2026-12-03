"""The development skill's `references/adopting.md` body."""

from .skill import ACTIVE_DESIGN_TERM, ACTIVE_PLAN_TERM, PARKED_DESIGNS_TERM

ADOPTING_BODY = f"""Bring a project whose process is already written somewhere under this skill. Nothing moves
without the user's go.

1. **Find every place the project states process**, wherever it lives: a CONVENTIONS tree or single
   file, CONTRIBUTING, README, AGENTS.md, a harness agents file, a linked wiki. Text between the
   `vvv-devpro` and `^^^-devpro` marker lines, or in a file under a `!GENERATED!` or
   `!INSTALLED!` banner, belongs to the installed agent set, not the project: skip it. When this
   step finds no process statement in any place it searched, there is nothing to classify: go to
   `references/project-setup.md`.
2. **Classify each statement** against this skill's rules:
   - **duplicate** of a rule here → propose removing the local copy;
   - **value** for a bindable term here → propose recording it as a binding (SKILL.md, *Terms*);
   - **refinement**, a stricter or narrower version of a rule here → propose stating it in
     CONVENTIONS.md as a local rule;
   - **contradiction** of a rule here, or of what a fixed term is fixed as → propose stating it in
     CONVENTIONS.md as a local rule, which overrules this skill's; where it relocates the
     {ACTIVE_PLAN_TERM}, {ACTIVE_DESIGN_TERM}, {PARKED_DESIGNS_TERM} or `ROADMAP.md`, say that a
     tool reading them will not find them there;
   - **no counterpart** → the project's own; it stays where it is.

   Where the project has no CONVENTIONS.md, propose creating one for the values, refinements and
   contradictions. *Purpose:* each rule has one home, and the project's departures are written
   where this skill's reader looks for them.
3. **Present the classification** with a count per class and the sections of this skill the
   contradictions hit. A statement no class fits cleanly is a question for the user.
4. **Where contradictions hit *Dispatch*, *Acceptance*, or *Gates and checkpoints*, say plainly that
   this skill does not fit the project.** *Purpose:* overruling those sections leaves a different
   process running under this one's name."""
