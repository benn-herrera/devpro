# Post-plan review — D2 and D3

Reviewed: `9cec4231` (`undice` ends a Contents block at its first line that is neither blank nor a
Contents line) and `dbaaec40` (`Tree.documents` keyed by resolved path). Seats: `devpro:python-coder`
and `devpro:architect`, each given the project documents and the design. No Critical finding. No
ARCHITECTURE claim covers either change, so neither leaves it stale.

## Findings

### R1 — A symlinked directory before `..` fails `dice`'s own reassembly check

`devpro/dicing/linkrewrite.py`, `resolved_path`, used by `_rebase`. `os.path.realpath` follows a
symbolic link before it applies a following `..`; the ordinary rebase in `_rebase`, `_unrebase` and
markdown renderers read `..` textually. With `docs/sub` a link to `../elsewhere/deep` and a link
`docs/sub/../B.md` in `docs/A.md`, `dice docs/A.md docs/B.md --out T` exits 1:
`reassemble: first difference at monolith line 7 (T/A/part.md)`, want `../../docs/B.md`, got
`../B/entry-point.md`. Reproduced by the python seat and confirmed by the session against its log.
Fix: normalize before resolving, `os.path.realpath(os.path.normpath(os.path.join(root, path)))`.
Test gap: no case exercises symbolic-link resolution; a text-only comparison passes all four cases of
`test_a_link_to_a_second_document_targets_its_head`. Both seats (python W1, architect N3).

### R2 — `below_block` keeps a guard the new `block_end` made dead

`devpro/dicing/heads.py`, `below_block`: `max(block_end(lines, cut), cut + 1)`. `block_end` now starts
at `start + 1` and only counts up, so the guard never changes the result. Breaks CONVENTIONS
*Obviated code is deleted, not parked*. Both seats.

### R3 — The kanban board holds a second, conflicting definition of a Contents block

`devpro/kanban/board.py`, `_ITEM` (any `-`, `*` or `+` list item) and `_listing` (the block ends at
the first non-item line after leading blanks). It disagrees with `heads.block_end` on what a block
line is and where the block ends, so the rule has two homes in the package. Consequence: a board move
into a head holding a stray `- note` writes its new Contents line after the note, and `undice` then
refuses that tree. Fix: one Contents-line predicate in `heads.py`, read by `_listing`. The kanban SPEC
leaf's wording ("the list under the last `Contents:` line") would then cite *The head files*; that is
a SPEC change. Architect W1.

### R4 — The name `undice` writes a document under has two homes

`devpro/dicing/dicedoc.py`: `_volume_documents` sets `volume.source` to the directory's base name plus
`.md`, and `undice` separately computes the written path from `volume.directory` or the tree's base.
`dbaaec40` keys the restoring map on the first; the link is correct only while the two agree. Fix: one
computation of the written name, used for both. Architect W4.

### R5 — No test holds a stray line that carries a link

`tests/dicing/test_dicing.py`, `test_undice_refusals_write_nothing`: both stray-line cases hold no
link, so a predicate accepting any line opening `- [` passes every test and would drop
`- [A](a.md) and a note` with the block. Fix: one more case. It changes the design's test list.
Python W3.

### R6 — SPEC never states how a path in a verb's message is spelled

`undice`, `check-links`, `check-tree`, `check-design`, the reassembly check and the link check print
`<file>`, `<target>` or `<document path>` without a leaf saying how the path is written. Every test
package of this plan met it (D2, D5, D7, D8, D9) and pinned only a path's ending. The dicing code
writes the root as given joined with the tree path; `undice`'s too-deep message writes the path
relative to its volume, which in an omnibus names no file one can open. Fix: one *Paths in messages*
paragraph in `PROJECT_DOCS/SPEC/dicing-and-checks/shared-behaviors.md`, after confirming how
`devpro/doccheck` builds its paths, and the too-deep message brought to it. A SPEC change. Both seats.

## Notes

- `check-tree` passes a root head whose Contents block holds a non-Contents line that `undice`
  refuses. SPEC-consistent; a SPEC change could align them. No head under `PROJECT_DOCS/` has such a
  line. Architect N1.
- `undice`'s refusal says "below the Contents block" for a stray line between two Contents lines.
  Architect N2.

## Reviews

The seats' own reviews, untracked: `.devpro-temp/D11-review-python.md` and
`.devpro-temp/D11-review-architect.md`.
