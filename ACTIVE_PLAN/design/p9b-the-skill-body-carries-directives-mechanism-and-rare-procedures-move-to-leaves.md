# P9b The skill body carries directives; mechanism and rare procedures move to leaves

Lifetime: shipped. No design entry to apply — the restructure is the development skill's own body
and references, acting on the owner's directive-vs-mechanism decision. The skill renders into
consuming projects that carry no PROJECT_DOCS, so
mechanism in the body is kept, deleted, or leaf-moved — never cited; where the stripped mechanism's
full account already lives in SPEC (`edit-plan-ticket.md`, `plan-status-form.md`) and ARCHITECTURE
(`the-dispatch-note-write.md`), the body's directive survives and the machinery's restatement goes.

Scope: `devpro/definitions/skills/development.py` (the body strips, the two new reference leaves
with their Route rows, and the *Full review*'s Periodic-review pointer repointed to its leaf),
`devpro/definitions/skills/guide.py` (the stale line naming a removed plan-count target,
:295-297), `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md` (the seven-sites sentence, the
"render whole" claim, and "one SKILL.md and seven supporting files" — all describe body sections
that thin or move).

Facts it acts on:

- The rendered body stands at 502 against the 500 cap; the cap test
  (`tests/render/test_prose.py::test_no_rendered_definition_exceeds_the_line_cap`) is the guard
  this package satisfies, and no new test is added — the cap is the check.
- Tier 1, mechanism strips in place (headings stay; ≈ −29): *Plan status*'s dispatch-note bullet
  keeps the term's name, the header-line format, "the capture's to write" and the ids-are-not-
  removed clause (that clause has no other home — the *Plan status* section keeps it), dropping the when-written
  and inference machinery (`edit-plan-ticket.md` and `the-dispatch-note-write.md` carry it);
  *Design*'s delta-application bullet keeps cite-by-link, apply-verbatim, rebase and the
  deltas-applied completion, dropping the whitespace/pair-matching semantics
  (`check-design.md` carries them); *Plans*'s set-aside bullet keeps the rename, citation rewrite,
  Release drop and return rule as the directive skeleton, dropping the per-file spelling examples and what SPEC's Plan Status
   Form restates (plan-status-form.md:16-24) — the prohibition's
  single-home rule holds: *Plan status* keeps the prohibition's definition, *Dispatch* keeps its
  directive lines and citation — no duplication.
- Tier 2, access-moment moves (≈ −82): *Periodic review* (−47) moves to a new
  `references/periodic-review.md` and *Post-plan review* (−35) to
  `references/post-plan-review.md`, each replaced by a stub that carries the section's TRIGGER —
  the count-plus-direction rule for the first, the shipped-package presence rule for the second —
  since a bare pointer never fires; each leaf gains its Route row. The by-name citations
  (guide.py and the architect definition for both; `references/project-documents.md`'s Full review
  for *Periodic review*) resolve because the stubs keep the section names.
- Constraint from the tuning-hole invariant
  (`tests/render/test_families.py::test_no_tuning_hole_shares_a_paragraph_with_a_list_or_table`):
  the step-down default's tuned literal cannot sit in or beside a table — the F1 form the owner
  first approved is unavailable, and the strip leaves that paragraph standing.

Tests: no case is added — the cap test is the guard this package satisfies, and it fails at the
current tree (502 > 500). The term-spelling and tuning-hole tests pin the restructure's edges.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and no orphan;
`just dev-check-plan` reports no problem.

