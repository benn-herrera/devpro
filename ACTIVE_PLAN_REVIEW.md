# Post-plan review — Condense the prompt-engineer definition

One reviewer, `devpro:prompt-engineer`; its review follows unchanged.


Subject: commit d6ae4ed2, `devpro/definitions/agents/prompt_engineer.py`, against `ACTIVE_DESIGN.md`
and the project documents. The shipped text matches the design's replacement text verbatim; every
finding below is against text the design specified, so its fix is a design-text revision of the
same local paragraph, within the design's accepted scope.

Checked: every removed section name (*Interference analysis*, *Strip first, observe, patch*,
*Model-audience calibration*, *Find the standing text*) by `grep` over `devpro/`, `PROJECT_DOCS/`,
`AGENTS.md` and `tests/` — no remaining citation outside `ACTIVE_PLAN.md`'s own step text. Severity
items 5 and 6 now cite *Presume a capable reader*, which exists and carries both rules.

## Findings

### F1 — the observed-failure gate now covers every clause, not only defensive ones (medium)

- Location: *Discipline*, *Presume a capable reader*, first sentence: "Add a clause only for a
  failure observed in that reader, at a decision point you can name, where it would otherwise act
  differently."
- Lost act: the old *Strip first, observe, patch* scoped the gate to defensive clauses and
  explicitly licensed "the leanest text that states the job". The new sentence gates every clause.
- Wrong act: writing a new definition (or a new rule the user directs), the seat has no observed
  failure for the clauses that state the job, so it either strips job-stating text or, under
  *Dissent*, dissents against every directed rule as unobserved. Decision point: each clause added
  while authoring.
- Same sentence leaves "defensive clause" (later in the paragraph, and severity item 6) without the
  contrast that defined it.
- Smallest fix: "Beyond the leanest text that states the job, add a clause only for a failure
  observed in that reader, …" — or "Add a defensive clause only for …".

### F2 — "observed" drops documented model failures (low)

- Location: same sentence, "a failure observed in that reader".
- Lost act: the old text admitted failures "seen in a run or review, or documented for that model".
- Wrong act: the seat refuses, or flags under item 6, a patch for a tendency the model's vendor
  documents but nobody here has seen in a run.
- Smallest fix: "a failure observed or documented for that reader".

### F3 — provenance location stated twice, at two strengths (low, Concision/Consistency)

- Locations: *Presume a capable reader*: "Keep provenance (behavior, model, when) beside the source
  for every defensive clause … Intent belongs beside the source or in your report." and *Working
  Method*, last bullet: "Text addressed to a maintainer — provenance, history, review ids — stays out
  of the body, beside the source or in your report."
- Wrong act: the first says provenance goes beside the source; the second allows the report. A seat
  recording provenance only in its report satisfies one and breaches the other; a reviewer applying
  item 6 cannot tell which governs.
- Smallest fix: in *Presume a capable reader* keep only what Working Method lacks — "Every defensive
  clause carries provenance (behavior, model, when); keep model-specific patches out of base text."
  — and drop "beside the source" and the closing "Intent belongs …" sentence, which Working Method's
  bullet already carries. (The duplication predates the commit; the rewrite kept it.)

### F4 — "interference source" lost its definition (nit)

- Location: *Structure in line-oriented form; one authoritative view*, "unchecked redundancy is an
  interference source, not reinforcement".
- The term was defined by the removed *Interference analysis* paragraph. A capable reader still
  reads it generically; no wrong act beyond a slightly vaguer rationale.
- Smallest fix: "unchecked redundancy drifts from its source rather than reinforcing it".

### F5 — curly quotes in the Plans bullet (nit)

- Location: *Off this seat's question*, *Plans*: `“unsettled,”` — the only curly quotes in
  `devpro/definitions/`.
- No wrong act; a consistency nit against the rest of the source's straight quotes.
- Smallest fix: `*unsettled*` in the house italic form.

## Not findings

- *Plans* bullet "Confirm only that each cited name appears where cited" narrows *References must
  resolve* ("says what the citing text claims") for plans; the old text carried the same exception
  more verbosely. The "only" states it as an exception; no contradiction.
- Dispatch paragraph lost its examples (work unit, output location, peer count); the rule still
  names the act (fix no dispatched value) and the decision point. No wrong act identified.
- Removed Output hazard sentence was purpose text; `REVIEW_LEAVES_WORK_UNCHANGED` and *Removed*'s
  "A deletion is a result, not a side effect" still carry the act.

## Unverified

- Whether F1 actually fires on a capable model is a behavioral question; it rests on the literal
  reading of "only". Per the user's direction no probe is proposed.
