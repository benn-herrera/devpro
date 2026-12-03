# Active plan — the December 2026 periodic review

A review over work accumulated across the plans landed since the last periodic review, directed
by the user. It has no design: it delivers findings, not a contract delta, and the findings are
synthesized into `ACTIVE_PLAN_REVIEW.md` for the user to go over before any fix is planned.

## Aperture

- **Range**: `bde40ff6..HEAD` — everything since the last periodic review's plan landed
  (`git log --oneline bde40ff6..HEAD`; `git diff --stat bde40ff6..HEAD`: 980 files changed,
  8360 insertions, 35111 deletions).
- **What it covers** (each fact carries its command): the agents-column plan landed
  (`git log --oneline --grep 'agents-column plan' -1` → `5d69a252`), the test suite was reset
  (`git log --oneline --grep 'Reset the test suite' -1` → `cfacc9d1`) and the placeholder suite
  restored (`743ff709`, `6e7e8421`), the capture-only-appends plan landed
  (`git log --oneline --grep 'Land the capture-only-appends plan' -1` → `55716c38`), and the
  dispatch gate changed (`0e278a7d`).

## Review rules

- **Panel**: the default of eight — two seats each for `devpro-architect`,
  `devpro-prompt-engineer`, `devpro-tech-writer` and `devpro-python-coder` (the project's code is
  Python; ARCHITECTURE.md, Repo Layout). Each kind has one consistency seat, owning the pair
  `references/periodic-review.md` assigns, and one conformance seat, judging to its own criteria
  and owning no pair.
- Each seat judges only what changed since `bde40ff6` and reopens nothing settled.
- **The absence of a tracked test suite is a non-fault.** The owner reset the suite deliberately
  (`cfacc9d1`) and revisits test suites as their own tasking. No finding may name the missing
  suite, a missing test, or coverage lost with it; defects in the code and documents stand on
  their own.
- **Probes are scratch-only.** Any verification a seat runs is a throwaway probe under
  `.devpro-temp/` (CONVENTIONS.md, Planning and Execution, Scratch for tests and recipes); no
  tracked test is written. A probe a seat keeps is named in its findings and the session deletes
  it when the review lands.
- **Seats modify nothing they review.** Findings return in the dispatch's reply; the session
  synthesizes them into `ACTIVE_PLAN_REVIEW.md`, one ID and one entry per defect naming every
  seat that reported them. No dispatched seat writes the status table.

## Packages

### R1 — architect consistency: SPEC.md against ARCHITECTURE.md

- **Seat**: `devpro-architect`, consistency seat. It owns the SPEC.md ↔ ARCHITECTURE.md pair and
  reads both documents whole (`PROJECT_DOCS/SPEC/`, `PROJECT_DOCS/ARCHITECTURE/`).
- **Scope**: departures of ARCHITECTURE.md from SPEC.md, over the aperture above. A finding names
  the claim, the file and line on both sides, and the smallest fix. The changed leaves it reads
  first are the ones the aperture touched (`git diff --name-only bde40ff6..HEAD -- PROJECT_DOCS`:
  22 SPEC leaves, 32 ARCHITECTURE leaves, 13 of them harness-profiler).
- **Lifetime**: persistent — the seat edits nothing; its findings land in
  `ACTIVE_PLAN_REVIEW.md`.
- **Rating**: expert.
- **Done**: the findings reply returns and the seat leaves no tree change
  (`git status --porcelain` carries nothing it wrote). No runner target applies: a review that
  writes nothing changes nothing to check.

### R2 — architect conformance: the contract documents by its own criteria

- **Seat**: `devpro-architect`, conformance seat. It owns no pair and reports the departures from
  THESIS.md, SPEC.md, ARCHITECTURE.md and CONVENTIONS.md its own review criteria
  (its definition, Review Dimensions) surface over the aperture.
- **Scope**: the code and documents the aperture touched, judged by its criteria — excess
  complexity, DRY violations, machine guarantees, separation of concerns, project-document claims
  against the code. `git diff --name-only bde40ff6..HEAD` enumerates the surface.
- **Lifetime**: persistent — findings only, into `ACTIVE_PLAN_REVIEW.md`.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R3 — prompt-engineer consistency: THESIS.md against SPEC.md

- **Seat**: `devpro-prompt-engineer`, consistency seat. It owns the THESIS.md ↔ SPEC.md pair and
  reads both documents whole (`PROJECT_DOCS/entry-point.md`, `PROJECT_DOCS/SPEC/entry-point.md`).
- **Scope**: departures of SPEC.md from THESIS.md over the aperture. A finding names the claim,
  both sites, and the smallest fix. The aperture touched 22 SPEC leaves
  (`git diff --name-only bde40ff6..HEAD -- PROJECT_DOCS/SPEC`), among them
  `dicing-and-checks/kanban/the-agents-column.md`.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R4 — prompt-engineer conformance: the documents by its own criteria

- **Seat**: `devpro-prompt-engineer`, conformance seat. It owns no pair and reviews the
  model-facing texts the aperture touched by its definition's Discipline criteria — dangling
  references, contradictions, machine guarantees in prose, emphasis economy, owner intent.
- **Scope**: the model-facing texts changed since `bde40ff6`: the 22 agent-definition modules and
  the development skill's leaves (`git diff --name-only bde40ff6..HEAD -- devpro/definitions`),
  and the PROJECT_DOCS leaves the aperture touched. Links it opens by hand where `check-links`
  cannot.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R5 — tech-writer consistency: SPEC.md's coverage of README.md and the guides

- **Seat**: `devpro-tech-writer`, consistency seat. It owns the pair: SPEC.md's coverage of
  `README.md` and the human-facing guides against those texts.
- **Scope**: `README.md` and the human-facing guides against SPEC.md, over the aperture. The
  changed guides it reads first: the README and the human-facing files
  `git diff --name-only bde40ff6..HEAD -- README.md docs/` names.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R6 — tech-writer conformance: the human-facing texts by its own criteria

- **Seat**: `devpro-tech-writer`, conformance seat. It owns no pair and reviews the human-facing
  texts by its own criteria — variance against the code, mixed audiences, code examples, the
  README structure conventions.
- **Scope**: `README.md` and the human-facing guides the aperture touched, judged against the
  code they describe (`git diff --name-only bde40ff6..HEAD -- README.md docs/ devtools/`).
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R7 — coder consistency: ARCHITECTURE.md against the code, CONVENTIONS.md against the repository

- **Seat**: `devpro-python-coder`, consistency seat. It owns two pairs: ARCHITECTURE.md against
  the code, and each CONVENTIONS.md rule against how the repository behaves.
- **Scope**: the code the aperture touched against the ARCHITECTURE leaves that describe it
  (`git diff --name-only bde40ff6..HEAD -- devpro/ devtools/ tests/`; the harness-profiler
  leaves changed with it), and every CONVENTIONS.md rule the repository's current behavior could
  contradict.
- **The owner's question**: the agents column and the agents-to-cards dot association are
  verified still functional after the capture-only-appends rework. The seat runs a throwaway
  probe under `.devpro-temp/`: a scratch project root, a dashboard board panel started from it,
  a snapshot of the shape ARCHITECTURE.md's *The agents column* states posted to
  `POST /api/snapshot` (a live pid, agents targeting a package ID, `design` and `plan`), and the
  board's served state read back — the agent's card in the agents column, its hue stable across
  polls, a dot in its color on the card of the package its target names (`dispatch_colors`), and
  header dots for the `design` and `plan` targets. Evidence is the probe's path and what it
  returned.
- **Lifetime**: persistent — findings only; the probe is scratch and deleted when the review
  lands.
- **Rating**: expert.
- **Done**: findings returned, probe named, no tracked test written, no tree change outside
  `.devpro-temp/` (`git status --porcelain -- . ':!.devpro-temp'` carries nothing it wrote). No
  runner target applies: the seat writes nothing the targets check.

### R8 — coder conformance: the code by its own criteria

- **Seat**: `devpro-python-coder`, conformance seat. It owns no pair and reviews the changed code
  by its own criteria — type hints, error handling, stdlib-first, the testing clause's current
  shape, boundary checks.
- **Scope**: the Python the aperture touched: `devpro/`, `devtools/`, `tests/`
  (`git diff --name-only bde40ff6..HEAD -- devpro/ devtools/ tests/`).
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R9 — draft the review's plan from the findings

- **Seat**: `devpro-architect`, plan drafting. From the synthesized findings in
  `ACTIVE_PLAN_REVIEW.md`, the burndown packages are drafted into this plan, grouped by root
  cause, each citing the finding IDs it fixes.
- **Scope**: `ACTIVE_PLAN_REVIEW.md`, this plan's package list. Not dispatched until the user
  has gone over the findings.
- **Lifetime**: persistent — the drafted packages are tracked work.
- **Rating**: expert.
- **Done**: the drafted packages are in this plan and `just dev-check-plan` passes over it.
