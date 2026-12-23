# The guardrail hook is removed

## Drafts

### The guardrail hook is removed whole

The guardrail hook (claude's `guardrail.pl`, opencode's `guardrail.ts`) refuses tool calls by
policy: file changes made other than through the edit and write tools, and writes to the kbase
`.index`. Its refusals are prescriptive and heavyweight, and the verdict on it is negative: it is
removed whole. That covers both resources, their registration, the install probe, and the SPEC.md
and ARCHITECTURE.md text that states it. a0lite carries none, so its render does not change.
CONVENTIONS.md's *Guardrails change together*, and any other house rule that exists for the hook,
goes with it; that is the plan's to carry, not a delta of this design.
