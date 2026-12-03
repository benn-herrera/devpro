"""The development skill's `references/periodic-review.md` body."""

from devpro import clauses

from .skill import REVIEW_DOCUMENT_TERM

PERIODIC_REVIEW_BODY = f"""The periodic review's count, its members, its panel and its product. Its trigger is SKILL.md's
*Periodic review*.

- The count is read from the history: a plan's landing commit says it lands a plan, and a periodic
  review's landing commit says it lands a periodic review. *Purpose:* the count needs no file of its
  own to keep current.
- Its members are the reviews it comprises, each with its own subject and last-run date, skipped when
  its subject has had no substantive change since then: one entry, the full review of the project
  documents (`references/project-documents.md`, *Full review*), whose seats are the panel's. Each
  member judges only what changed since it last ran, and reopens nothing settled. *Purpose:* the
  review converges instead of re-litigating the whole project every round.
- The review runs like the burndown section, wider in panel and aperture: its tracking plan opens
  as the panel is dispatched, carrying a ticket per seat beside a ticket for drafting the review's
  plan from the findings; that drafting is the {clauses.ref(name="architect")} definition's to write
  (*Plans*), and the drafted items become dispatchable as any plan's packages do
  (*Dispatchability*). *Purpose:* the review's running state is on the board as any plan's is, and
  its plan is drafted from findings, never before them.
- The full review is staffed by a default panel of eight, two seats for each of
  `{clauses.ref(name="architect")}`, `{clauses.ref(name="prompt-engineer")}`,
  `{clauses.ref(name="tech-writer")}` and the project's coder agent
  (`{clauses.ref(name="tech-writer")}` for a project with no code). Each kind's conformance seat
  judges to that agent's own review criteria and owns no consistency pair, reporting the departures
  from THESIS.md, SPEC.md, ARCHITECTURE.md or CONVENTIONS.md those criteria surface, and its
  consistency seat is the one the pairs below assign. *Purpose:* one seat given both questions
  answers the first and skims the second, so the split is what buys the second question.
- Each consistency seat owns its pairs and reads both sides whole:
  - `{clauses.ref(name="prompt-engineer")}`: THESIS.md against SPEC.md;
  - `{clauses.ref(name="architect")}`: SPEC.md against ARCHITECTURE.md;
  - `{clauses.ref(name="tech-writer")}`: SPEC.md's coverage of `README.md` and the human-facing
    guides against those texts;
  - the project's coder agent: ARCHITECTURE.md against the code, and each CONVENTIONS.md rule
    against how the repository behaves.

  *Purpose:* one owner per pair keeps a single defect from being reported by three seats, and a text
  read in part hides contradictions a whole read shows.
- A review over work accumulated across several landed plans — the periodic review, or one the user
  directs — has no design: it delivers findings, not a contract delta, so it goes straight to a plan,
  which is no skip, and the plan is what the user approves. *Purpose:* a design written before the
  review runs would state findings it has not produced.
- Its members' findings are its post-plan review, written to the {REVIEW_DOCUMENT_TERM} with one ID
  and one entry per defect, naming every seat that reported it, and fixed in its burndown items,
  outside any release's hardening; the items cite those IDs, grouped by root cause. *Purpose:*
  cleanup has a home that is not a release; a defect every seat can see is still one defect, and one
  cause is fixed once."""
