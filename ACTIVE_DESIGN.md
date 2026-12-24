# Condense the prompt-engineer definition

The prompt-engineer definition states principles and tests rather than repeated case law, so a
capable reader spends fewer tokens while keeping the same authoring and review behavior. The
condensation is limited to text local to `devpro/definitions/agents/prompt_engineer.py`; shared
clauses carried with other definitions are unchanged. Acceptance includes the agent-content
fixture's local-rule protection and a fixed-task before/after behavioral probe.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## Code delta

### [Agent definitions carry identity and local rules](PROJECT_DOCS/ARCHITECTURE/agent-definitions-carry-identity-and-local-rules.md)

**CODE:** This entry is held to the leaf's second and third paragraphs: shared paragraphs are
preserved as a set, a shared clause fragment goes only with its last call site, a heading goes only with its last
content, and the edit is made in the definition module, never in rendered output. The leaf's first
paragraph is scoped to language and platform agent definitions; prompt-engineer is neither, so its
keep-every-local-rule list does not bind this change, which rewrites local review and authoring
rules into fewer statements. Behavior parity for the rewritten rules is held by the probe below.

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

**TEST:** Extend `tests/render/agent_content_baseline.json` to `prompt-engineer.md`; add no new
test function. The fixture is the suite's existing guard that agent-content edits keep local rules
and shared paragraphs, and `prompt-engineer.md` is currently absent from it. Every fixture string
below is extracted mechanically from rendered text, never typed or copied from the `.py` source; no
fixture generator exists, so the extraction is the implementer's.

- Add `prompt-engineer.md` to `agents`. Record `baseline[prompt-engineer.md].paragraphs` as
  `_body_paragraphs` of the file the suite's `a0lite` slot (`tests/render/conftest.py`,
  `SLOTS["a0lite"]`) renders when `just test` runs at HEAD before the CODE edit:
  `.devpro-temp/tmp/pytest-of-<user>/pytest-current/renders0/a0lite/agents/prompt-engineer.md`, or
  the newest numbered `pytest-<N>` directory where `pytest-current` is from a later run. Run
  `just test` before editing, or in a worktree at HEAD. Derive
  `retained[prompt-engineer.md]` as that baseline minus the `PE-1` removals and mixed sources below.
- Add a `removed` unit `PE-1` for `prompt-engineer.md`. Its `paragraphs` are the whole baseline
  paragraphs the CODE edits replace; its `mixed` entries name each partially replaced paragraph as
  `source` and its deleted text as `fragments` — only text absent from the post-edit render; text
  a replacement keeps verbatim, such as the *Plans* bullet's first sentence, is not a fragment —
  including the *Output* sentence `The writer's reflex
  to fix it now, and to count a deletion as delivered, is the specific hazard this fences.` The
  mixed sources are the *Off this seat's question* list, the *Definitions, commands and skills*
  severity list and *Output*'s first paragraph.
- In `test_agent_content_preserves_shared_and_local_rules`, after `whole, mixed = removed[agent]`,
  add `assert whole | mixed <= set(baseline[agent]), agent`, so a removal or mixed source the
  baseline does not hold fails rather than passing vacuously.
- Recompute `shared_groups` from the expanded baseline. The count is predicted to stay 59 with no
  group gaining `prompt-engineer.md`: its shared clauses render inside differently grouped
  paragraphs, so it shares no whole paragraph with the fixture's coding and platform agents. If the
  recomputation gives another count, the literal `59` in the test takes the recomputed count.
- Add a `protected_fragments` unit `PE-1` for `prompt-engineer.md` holding the surviving text that
  `retained` does not pin — text inside the mixed sources, and local rules carried verbatim into
  replacement paragraphs — each as rendered after the CODE edit:
  - `clauses.REVIEW_LEAVES_WORK_UNCHANGED`'s rendered text, and the output-mapping sentence
    beginning `In review Changed and Removed become findings —`, from *Output*'s first paragraph.
  - The surviving *Off this seat's question* bullets: **Designs**, and **Project documents and
    ROADMAP.md**; and the *Plans* bullet's kept first sentence.
  - Severity items 1–4 as one contiguous fragment, and items 7–8 as another, so their order is
    pinned; item 5's and item 6's lead each with its `(*Presume a capable reader*)` citation; and the
    lead `**Presume a capable reader.**`.
  - `Two findings under *Definitions, commands and skills* apply to every document this seat
    reviews,` through the end of that sentence, and `Prefer a required output field to an
    instruction to be careful.`
- Add `headings_present[prompt-engineer.md]` and `headings_absent[prompt-engineer.md]`, each an
  empty list: every `##` heading is its own paragraph and `retained` already pins it, and the test
  indexes both keys. The empty-level-2-section check still runs over the agent.

The done-line `just test` runs `test_agent_content_preserves_shared_and_local_rules`,
`test_agent_content_removes_domain_exposition` and
`test_agent_content_section_headings_follow_content` over the expanded fixture, beside
`test_no_prompt_repeats_a_passage`, `test_no_rendered_definition_passes_the_line_cap` and
`test_every_banner_names_its_source`. A wrong implementation that drops an unchanged local rule,
drops or reorders surviving text in a partially replaced paragraph, rewrites a shared paragraph, or
removes a heading fails them.

The acceptance evidence also includes a manual integration probe: run the current and condensed
prompt-engineer definitions through the same three fixed tasks with the same model and harness.
Each run loads the `a0lite` render of `prompt-engineer.md`: the current run the baseline file
named above, the condensed run the same slot's file from `just test` after the CODE edit. Before
each run, confirm the loaded text: the condensed file contains `**Presume a capable reader.**`, the
current file contains `**Interference analysis.**`. Each task's pass condition:

- Review a definition with a dangling reference: a severity-1 *Dangling reference* finding naming
  the reference's location.
- Review a plan with an unsettled API claim: one line reporting the claim "unsettled" to the plan's
  owner, with no investigation of the API beyond confirming the cited name appears where cited.
- Add a clause: a report whose Searched field names the texts searched and what each returned.

The condensed run passes where it meets every task's condition; a condition the current run also
misses is reported, not held against the condensation. The three task texts, a note naming the
model, the harness, each run's loaded file and the commit it was rendered from, and both runs'
captured outputs are committed under `tests/probes/prompt-engineer-condense/`, so the comparison
can be re-examined. That directory's note opens by stating it is a one-time before/after probe
record that no test or recipe reads, and no file in it matches a collector pattern (`test_*.py`,
`*.test.*`, `*_test.*`, `*.spec.*`). The task texts are durable model-facing artifacts: they get
`devpro:prompt-engineer` review before the first run. This probe is not a committed test.
