# P5a The page-template hue pin follows the palette pair

Lifetime: persistent. No design entry to apply — the pin updates to the behavior P5's landed pairs
state.

Scope: `tests/dashboard/test_server.py`
(`test_a_child_pages_fresh_context_skips_the_roots_hue`, failing at HEAD: expects hue `1` for
`s-grand` where the derivation gives `3`), and `devtools/scripts/test.sh`'s kanban list (:40),
which gains the file — the kanban surface list predates P4's `TEST_SURFACE_MAP` row, so without
this line `just test kanban` collects nothing from the file and the done-line is not evidential.

Facts it acts on:

- The failure shows under `just test devpro` at HEAD (observed by the P2a review; confirmed by
  this package's isolated run) — the `devpro` catch-all collects `tests/dashboard/`; the plan's
  earlier claim that the `kanban` surface carried it was P4's latent routing drift, corrected by
  the scope's test.sh line.
- The page-template pair (landed) moves dispatch-opening contexts onto the derivation's hue; the
  remaining contexts keep the sequence hues from 1 up, skipping the root's, and no longer consume
  sequence numbers for the dispatch contexts they follow — the pin asserts the numbering as it was
  before that shift.
- The verification is reading the shifted expectation against the pair's rule as the derivation
  implements it, then updating the pin to the value the rule gives and naming the pair in the
  test's docstring.

Tests: the updated pin fails on the pre-P5 derivation — the numbering that lets a dispatch-opening
context consume a sequence number.

Done-line: `just test kanban` passes (exit 0).

