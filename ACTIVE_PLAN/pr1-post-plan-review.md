# PR1 Post-plan review

Lifetime: persistent. Rating: expert.

The post-plan review of this plan's changes and their tests, under the `development` skill's
post-plan review reference (`devpro/definitions/skills/development/post_plan_review.py`). The
reviewers are the post-plan reviewers for the domains changed:

- `devpro:python-coder`: the board panel's hold, the bridge, the gate, the capture and read
  deletions, the dashboard takeover, and the tests;
- `devpro:typescript-coder`: `profiler.ts`'s deletions and its `.ts` tests;
- `devpro:architect`: the snapshot boundary, the module homes, and the project documents' claims
  about the code;
- `devpro:prompt-engineer`: the skill and harness text P3b wrote, the applied leaves and the CONVENTIONS
  leaves, which are model-facing text.

**Dispatchable once P6 has landed.** The review's `git diff` base is `95aaf93c`, the design's
commit before the plan's first landing. Under the gate in force, each reviewer's dispatch carries
`devpro-dispatch: PR1` and a description opening `[PR1] `. The review runs as the reference
states it, and lands in the commit that adds `ACTIVE_PLAN_REVIEW.md`.

Done-line: `just check-links` (under 1s); `just dev-check-plan` (under 1s).

