"""The development skill's `references/project-setup.md` body."""

from .skill import STEP_DOWN_APPLICATION_TERM, STEP_DOWN_MODEL_TERM

PROJECT_SETUP_BODY = f"""Bind the terms this skill's rules need and the project has not bound. Ask the owner about each,
and record each answer as a binding (SKILL.md, *Terms*). Where the project has no CONVENTIONS.md,
propose creating one to hold them. Reached because a rule needs one term, ask for that term alone.

- **Each term marked — in the *Bindable terms* table in SKILL.md's *Terms*, other than any this
  list names below.** Ask for its value; for a gate, the runner targets by name. Record every answer.
- **The {STEP_DOWN_MODEL_TERM}.** Offer the default named in the sentence after the *Bindable terms*
  table, where one is there; where none is, it is a term with no default. Record the answer only
  where it departs from the default.
- **The {STEP_DOWN_APPLICATION_TERM}.** Only where this session's dispatch tool cannot set a model:
  ask how a mechanical dispatch gets the {STEP_DOWN_MODEL_TERM}. Record the answer.

A term with no default that the owner leaves unanswered is written into CONVENTIONS.md as a note
`TODO: <term>:`, so the lookup in SKILL.md's *Terms* finds it, and setup moves on to the next.
*Purpose:* setup reaches its end, and the gap sits where the term's binding will go."""
