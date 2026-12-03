"""The development skill's `references/post-plan-review.md` body."""

from devpro import clauses

from .skill import POST_PLAN_REVIEWERS_TERM, REVIEW_DOCUMENT_TERM, SCRATCH_TERM

POST_PLAN_REVIEW_BODY = f"""The post-plan review's reviewers, the {REVIEW_DOCUMENT_TERM}, the burndown items and the release's
user-flow audit (SKILL.md, *Post-plan review*).

- The {POST_PLAN_REVIEWERS_TERM} are given the project documents and the design, where there is
  one, not the plan, and review the changes and their tests against the project's standards and
  fitness for purpose. *Purpose:* they judge what shipped, not how well it matches the plan's
  account of itself.
- Each reviewer writes their own review in the {SCRATCH_TERM}, independently, and the session
  synthesizes the reviewers' reviews into the {REVIEW_DOCUMENT_TERM}, de-duplicating findings and
  reconciling them into one account, without waiting for an approval between the last report and
  the write-up. The {REVIEW_DOCUMENT_TERM} is never diced. The review's row is
  `landed` in the commit that adds the {REVIEW_DOCUMENT_TERM}. *Purpose:* the
  burndown items are drafted from one record of what was found.
- Until the review lands, the drafting ticket's body holds only: "Drafted from `ACTIVE_PLAN_REVIEW.md`
  once the post-plan review lands." Drafting the items removes that body, and the section's opening
  names the {REVIEW_DOCUMENT_TERM} they were drafted from.
- The drafting ticket's work: a dispatch to the {clauses.ref(name="architect")}, which drafts the
  section's items from the {REVIEW_DOCUMENT_TERM} — work packages under the section, one per
  root-cause group, each with its own ID, status-table row, rating and one-commit close — then one
  `{clauses.ref(name="prompt-engineer")}` usability review over the drafted items together, the
  revision applied, and each item's row set by its state. The ticket's row still moves through the
  states. *Purpose:* the burndown items' real dispatches are visible on the board, each with its own
  rating.
- The items move through the states individually, and the plan lands once the last item's
  row is `landed`; the drafting ticket stays `landed` throughout. Where the review finds
  nothing needing a fix, the drafting ticket lands having drafted no items, and the plan
  ends — a normal landing. *Purpose:* the count of burndown items per plan is recorded
  data the process's tuning reads.
- The {REVIEW_DOCUMENT_TERM} is deleted in the commit that lands the plan, not before. *Purpose:*
  the burndown items cite it until it lands, and a review left in place after reads as findings still
  open.
- The review of a release's hardening plan (`references/release.md`), and any review the user asks
  to include one, includes a user-flow audit, in the {REVIEW_DOCUMENT_TERM}: of the project's user-facing commands and flows, for
  elements that are redundant, over-composed, split finer than any use needs, ordered against how
  they are used, unnecessary or poorly named. It executes nothing and feeds the next design.
  *Purpose:* friction that no single change caused is found before it accumulates across releases."""
