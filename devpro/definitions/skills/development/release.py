"""The development skill's `references/release.md` body."""

from .skill import ACTIVE_DESIGN_TERM, ACTIVE_PLAN_TERM, CHECKPOINT_GATE_TERM, PARKED_DESIGNS_TERM

RELEASE_BODY = f"""A release is a sequence of plans under one owner, each one job — the work one engineer would
contribute — taken through the {ACTIVE_DESIGN_TERM} and the {ACTIVE_PLAN_TERM} like any other work. Its membership
is the plans that carry its `Release:` line and land before the owner activates the hardening plan.
Free development activates plans for the release one at a time, each an ordinary plan with its own
post-plan review and burndown section; the hardening plan, whose H1 heading opens with `Release hardening`, hardens the
release and delivers it. A plan names the release when it is activated for it: the first non-blank
line after the plan's H1 heading is `Release: <version>`, exactly that form. Work in the
{PARKED_DESIGNS_TERM}, plan or design, names no release. *Purpose:* the plan under way shows the
release it serves, and no release is promised for work not yet taken up.

## Scope

- Planning a release's jobs ahead is optional and the owner's choice; a release may also be
  assembled plan by plan. Where the owner plans ahead, the list of intended jobs is the owner's to
  keep, for example in `ROADMAP.md`. *Purpose:* the release's shape is the owner's to set, and the
  skill keeps no list of it.
- Each feature considered and not chosen goes into `ROADMAP.md`, and design already done for it into
  the {PARKED_DESIGNS_TERM} with no release named. *Purpose:* scoping a feature out loses nothing, so
  nothing is kept in to save it.
- Every package in the release's plans is shipped (SKILL.md, *Plans*): persistent work's lifetime is set to shipped
  when its plan is taken into the release. *Purpose:* the process a shipped package owes is paid
  before hardening, not during it.

## The line

- Free development ends when the owner activates the hardening plan; never activate it yourself,
  whatever has landed. *Purpose:* the scope closes when the owner decides it has.
- After the line, nothing new is activated for the release: a new feature or improvement goes into
  `ROADMAP.md`. *Purpose:* hardening converges only on a fixed scope.

## Hardening

- A fix changes only what its defect needs; no refactor, rename or cleanup rides along — those go
  into `ROADMAP.md`. *Purpose:* each fix leaves intact everything already verified, including
  checks a person made that no test repeats.
- A livable issue whose fix needs more change than the defect's own site is deferred: record it in
  `ROADMAP.md` and name it in the hardening plan's status. *Purpose:* the release ships a known issue
  rather than an unverified change of mechanism.
- Each fix's report and commit message state what else it can affect: callers, data, behavior
  outside the defect's own path. Whether hardening is converging is the owner's judgment of those
  consequences, never a measure of the change's size. *Purpose:* the owner judges from what a fix
  can reach, which its size does not show.

## Delivery

- The release is tagged after the hardening plan's drafting ticket lands, on a commit the
  {CHECKPOINT_GATE_TERM} passed on; any change after that run, a version bump included, runs it again.
  *Purpose:* what ships is what was reviewed and verified."""
