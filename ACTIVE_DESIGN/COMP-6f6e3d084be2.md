# One home for a section's heading-ladder shift, both directions (devpro/dicing/split.py, reassemble.py, dicedoc.py)

Merged findings: `COMP-6f6e3d084be2` (`check_reassembly`) and `COMP-6494af6b629e` (`write_tree`),
both Archify complexity/function. Their machine-readable twins stay in `.archify/burndown/`.

## What is wrong

**The shift back is implemented twice.** SPEC.md states one rule twice — Dicing and Checks,
Reassembly: a re-based file's top compares at its section's source level and every other heading
gains that level minus 1, fenced lines as they stand; and undice: a re-based file is put back at the
level its place in the tree fixes. The code carries the rule twice as well:

- `check_reassembly` in `devpro/dicing/reassemble.py` shifts each unfenced heading line with
  `_rebased(got, delta=s.level - 1, top=s.level if index == 0 else None)`, under its own fence
  tracker;
- `restore_ladder`, inside `_restored` in `devpro/dicing/dicedoc.py`, does the same over a part with
  `_rebased(line, delta=level - 1, top=level if no == 0 else None)`, under another.

In `check_reassembly` the comment "the writer moved the ladder up by 1 - s.level; the compare moves it
back down" stands in for the name of that shift.

**The write side decides the top line in three places.** In `devpro/dicing/split.py`,
`_overflow`, `_above_level_one` and `write_tree` each walk the section's unfenced heading lines and
each decide `top=1 if k == s.first - 1 else None`. `_placed`'s docstring calls it "one home for the
arithmetic, so the test that a section fits and the write of it cannot disagree", yet `write_tree`
does not use it: it calls `_rebased(line, delta=_shift(s), top=...)` with its own arguments.

## Change

- One function restores a re-based file's ladder: given a file's lines and the level its top
  restores to, it returns the lines with every unfenced heading shifted back. `check_reassembly`
  calls it with the section's level, and `_restored` with `placed_level(path)`. `reassemble.py`,
  beside `top_is_rebased`, is a natural home: `dicedoc.py` already imports from it.
- `check_reassembly` tests heading-ness on the line after link canonicalization (`Linker.canonical`);
  `_restored` tests it on the raw line before its links are restored. Keep each caller's order:
  `check_reassembly` canonicalizes the leaf's lines first and then restores the ladder on the result.
- In `split.py`, decide a section line's placed level — the top test and `_shift(s)` together — in
  one place, and have `_overflow`, `_above_level_one` and `write_tree` all take it from there.
  `write_tree` stops calling `_rebased` with a delta and top of its own.

## Keep unchanged

- Every byte `dice` and `undice` write, and every message of the reassembly check and of undice
  (SPEC.md, Dicing and Checks, Reassembly and undice).
- The signatures of `own_end`, `top_is_rebased` and `placed_level`:
  `devpro/doccheck/planform.py` imports them.
- `write_tree`'s and `check_reassembly`'s signatures and results.

## Done when

- The shift back has one implementation, called by `check_reassembly` and by undice's `_restored`;
  neither restates the `level - 1` delta or the top rule.
- In `split.py` the section-top decision and the shift a heading takes are made in one place, and
  `write_tree` reaches them through it.
- `just test` passes.
- `just test-undice-spec`, `just test-undice-architecture` and `just test-undice-conventions` exit 0.
  Each undices a real tree, using the restore in `_restored`, then self-checks the result with
  `check_reassembly`.
- Re-dicing one of those outputs exits 0 and prints `reassemble ok`, which exercises `write_tree` and
  `check_reassembly` over a real document. The directory it writes must be absent or empty.

## Verification

- `just test`
- `just test-undice-spec`, `just test-undice-architecture`, `just test-undice-conventions`
- `command rm -rf .devpro-temp/redice-spec`, then
  `just dice --out .devpro-temp/redice-spec .devpro-temp/undice-mono-spec/SPEC.md`, run after
  `just test-undice-spec`
