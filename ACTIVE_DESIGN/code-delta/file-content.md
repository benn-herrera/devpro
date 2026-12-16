# [File content](../../PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/file-content.md)

Refactor, in `devpro/dicing/split.py`. The leaf's heading ladder — a section's top written at level 1
and every other heading shifted with it — stays true.

`_overflow`, `_above_level_one` and `write_tree` each walk a section's unfenced heading lines and each
decide `top=1 if k == s.first - 1 else None`. `_placed`'s docstring names it the one home for that
arithmetic, so the test that a section fits and the write of it cannot disagree, yet `write_tree`
calls `_rebased(line, delta=_shift(s), top=…)` with arguments of its own. A section line's placed
level — the top test and `_shift(s)` together — is decided in one place, and `_overflow`,
`_above_level_one` and `write_tree` all take it from there; `write_tree` stops calling `_rebased` with
a delta and a top of its own. Every byte `dice` writes, and `write_tree`'s signature and results, are
unchanged.

