# [Reassembly](../../PROJECT_DOCS/SPEC/dicing-and-checks/reassembly.md)

Refactor, in `devpro/dicing/reassemble.py` and `devpro/dicing/dicedoc.py`. The leaf's shift back —
a rebased file's top compares at its section's source level and every other heading gains that level
minus 1, fenced lines as they stand — and SPEC.md's undice, which puts a rebased file back at the
level its place in the tree fixes, stay true.

The shift back is implemented twice: `check_reassembly` shifts each unfenced heading line with
`_rebased(got, delta=s.level - 1, top=s.level if index == 0 else None)` under its own fence tracker,
and `restore_ladder`, inside `dicedoc._restored`, does the same with
`_rebased(line, delta=level - 1, top=level if no == 0 else None)` under another. One function restores
a rebased file's ladder: given a file's lines and the level its top restores to, it returns the lines
with every unfenced heading shifted back. It sits in `reassemble.py`, beside `top_is_rebased`, which
`dicedoc.py` already imports. `check_reassembly` calls it with the section's level, `_restored` with
`placed_level(path)`, and neither restates the `level - 1` delta or the top rule; the comment "the
writer moved the ladder up by 1 - s.level; the compare moves it back down" goes with the name.

Each caller keeps its order. `check_reassembly` canonicalizes a leaf's lines through
`Linker.canonical` first and restores the ladder on the result; `_restored` restores the raw part
before its links are restored. The function tracks fences over the lines it is handed, and over
`check_reassembly`'s canonicalized lines that is the state today's raw-line tracker sees:
`check_reassembly` canonicalizes only lines its tracker reads as outside fenced code, a fence
delimiter line among the fenced ones, and canonicalization rewrites link targets, never a line's
leading backtick or tilde run.

Every byte `undice` writes, every message of the reassembly check and of undice, the signatures of
`own_end`, `top_is_rebased` and `placed_level`, which `devpro/doccheck/planform.py` imports, and
`check_reassembly`'s signature and results are unchanged.

