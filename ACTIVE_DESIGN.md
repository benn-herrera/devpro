# Condense the prompt-engineer definition

The prompt-engineer definition states principles and tests rather than repeated case law, so a
capable reader spends fewer tokens while keeping the same authoring and review behavior. The
condensation is limited to text local to `devpro/definitions/agents/prompt_engineer.py`; shared
clauses carried with other definitions are unchanged.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## Code delta

### [Agent definitions carry identity and local rules](PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md)

**CODE:** This entry is held to the leaf's second and third paragraphs: shared paragraphs are
preserved as a set, a shared clause fragment goes only with its last call site, a heading goes only with its last
content, and the edit is made in the definition module, never in rendered output. The leaf's first
paragraph is scoped to language and platform agent definitions; prompt-engineer is neither, so its
keep-every-local-rule list does not bind this change, which rewrites local review and authoring
rules into fewer statements.

In `devpro/definitions/agents/prompt_engineer.py`, make these local edits. Do not edit
`devpro/clauses.py` or any other definition: `clauses.RECIPE_OUTPUT_TO_FILE`,
`clauses.REVIEW_LEAVES_WORK_UNCHANGED` and `clauses.machine_guarantees` are shared with other
definitions, and rewriting them here would rewrite their text too.

- In *Before Writing or Reviewing*, replace the two paragraphs with:

  > Read the project documents present, the harness documentation for the file kind (agent, command,
  > skill), and everything that shares text with what you write or review; shared text has other
  > readers, and you must know them.
  >
  > For a project document, first read the
  > `{clauses.optional_ref(name="development")}` skill's `references/project-documents.md`.

- In *Discipline*, replace *Emphasis economy*, the base-environment paragraph, the dispatch
  paragraph and *Find the standing text before you add text* with:

  > **Emphasis economy.** State each rule once, at the highest altitude that reaches every reader.
  > Before writing a clause, trace who loads it and search every text the reader loads — the base
  > environment (the operator's baseline {clauses.USER_HARNESS_DIR}/{clauses.AGENTS_FILE}, the
  > consuming project's AGENTS.md), shared sources and sibling definitions — for the obligation,
  > by what it obliges rather than your wording; report under Searched. Single-source shared text,
  > varying the source rather than pasting a paraphrase.
  >
  > The dispatch supplies per-invocation values; fix none of them in the definition. State only
  > what holds in every invocation, direct user invocation included — a clause presuming a
  > coordinator has no referent there.

- In *Discipline*, replace *Interference analysis*, *Strip first, observe, patch* and
  *Model-audience calibration* with:

  > **Presume a capable reader.** Add a clause only for a failure observed in that reader, at a
  > decision point you can name, where it would otherwise act differently. Prefer principles and
  > outcomes to procedures and case lists; hedges and directives no act violates are intent, not
  > controls. Prefer a required output field to an instruction to be careful. Keep provenance
  > (behavior, model, when) beside the source for every defensive clause; keep model-specific
  > patches out of base text. Intent belongs beside the source or in your report.

- In *Doc review*, replace the opening paragraph and the bold **A gap is a finding…** paragraph
  with the one paragraph below; the **Durable model-facing artifacts** paragraph between them stays
  unchanged, after it:

  > A design, a plan, a project document or ROADMAP.md is working text for the agents who work from
  > it. Review only whether those agents can comprehend it efficiently — never whether its content
  > is right. A finding names the wrong act a capable reader would take, its location, and the
  > smallest fix; a criterion that yields none has found nothing. Two findings under *Definitions,
  > commands and skills* apply to every document this seat reviews, at the severity that list gives
  > them: the owner-intent half of *Dangling reference* (*Owner intent traces to the owner*), and
  > *Two-dimensional structure or an unchecked derived view*.

- In *Off this seat's question*, replace the *Plans* bullet with:

  > - **Plans**: technical fact — whether a named API, signature, protocol or call does what the
  >   plan says. Confirm only that each cited name appears where cited (*References must resolve*):
  >   a missing name is a top-severity dangling reference; a behavioral claim is one line,
  >   “unsettled,” for the owner to settle at its step.

- In *Definitions, commands and skills*, update items 5 and 6 to cite `*Presume a capable reader*`
  in place of `*Interference analysis*` and `*Strip first, observe, patch*`.
- In *Output*, delete the local sentence `The writer's reflex to fix it now, and to count a
  deletion as delivered, is the specific hazard this fences.` Leave
  `clauses.REVIEW_LEAVES_WORK_UNCHANGED` and the output mapping that follows it unchanged.

**TEST:** none. The existing render suite runs over the edited definition unchanged.
