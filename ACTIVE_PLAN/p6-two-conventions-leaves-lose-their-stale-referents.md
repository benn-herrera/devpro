# P6 Two CONVENTIONS leaves lose their stale referents

Lifetime: persistent. Rating: expert.

Carries what the design cannot carry: the CONVENTIONS text P4's and P5's removals leave stale.
Dispatched to `devpro:prompt-engineer`.

Scope:

- **`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`**,
  its last paragraph (:22-28). It uses `const RESUME = "resume"`, `read.py`'s `RESUME` and
  `test_the_resume_event_name_is_one_text_both_sides_carry` as its example, and P4 and P5 delete
  all three. The paragraph stays, its subject reworded from "a record-name constant one side writes
  and the other matches" to a token constant both sides carry. Its example becomes
  `WHOLE_DOCUMENTS`: `devpro/profiler/read.py:136` and `profiler.ts:702`, held by
  `tests/profiler/test_dispatch_note.py`'s
  `test_the_whole_document_targets_are_one_text_profiler_ts_and_read_carry`. Its closing
  consequence names what a one-sided change breaks once P4 lands: the two harnesses' captures and
  gates part on which targets write no note, so one harness runs the verb for a target the other
  treats as a whole document.
- **`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`**,
  :15-16.
  - The clause "and the host serves `session.list`, whose held set the resolver's tick reads"
    goes: no code reads `session.list`.
  - "the `background` array the capture's reconciliation reads" stays true of the code:
    `profiler.ts`'s `reconcile` (:1148) reads `idle.background` to stamp its count. But "the
    reconciliation" is no longer the leaf's name for it once P5's pairs land, so the clause
    becomes "the `background` array the capture's idle record stamps".

Facts:

- Each passage, as quoted above.
- `git grep -n 'ctx.session.list\|session\.list(' -- devpro` at `95aaf93c` answers nothing.
- `git grep -n 'reconcil' -- devpro/harnesses/resources/opencode/profiler.ts`: :90, 1123,
  1129-1148 (`reconcileIdle`, `reconcile`), which P5 leaves in place.

Tests pinning it: none. Done-line: `just check-links` (under 1s).

