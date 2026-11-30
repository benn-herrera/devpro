# PR1 Post-plan review

Lifetime: persistent. The reviewers are given the project documents and
[ACTIVE_DESIGN/entry-point.md](../../ACTIVE_DESIGN/entry-point.md), not this plan: the coder for
each changed language (Python; TypeScript — the opencode plugin resources), `devpro-architect`
(structure and the project documents' claims changed), and `devpro-prompt-engineer` (the
definitions' model-facing text and the project documents changed). Each reviewer writes their own
review in `.devpro-temp/`, independently; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`,
de-duplicating findings and reconciling them into one account, without waiting for an approval
between the last report and the write-up. The review document is never diced; this row is `landed`
in the commit that adds it; the review document is deleted in the commit that lands the plan, not
before.

Done-line: `just test docs` reports `broken: 0` and no orphan.

