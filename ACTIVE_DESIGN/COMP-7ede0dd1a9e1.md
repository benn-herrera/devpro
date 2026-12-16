# dicing run: give the two check verbs one guard sequence (devpro/dicing/cli.py)

Finding `COMP-7ede0dd1a9e1` (Archify, complexity/function). Its machine-readable twin stays in
`.archify/burndown/`.

## What is wrong

`run` in `devpro/dicing/cli.py` is a dispatcher, one branch per verb, and keeps that shape. Its
`check-links` and `check-tree` branches carry one sequence twice:

1. refuse roots that fail an existence test, through `parser.error`;
2. refuse unreadable markdown through `_refuse_unreadable`, exit 2;
3. import the check where the verb is dispatched and map its result to exit 0 or 1;
4. catch an `OSError` raised after the pre-check and report `cannot read: <file or roots>`, exit 2,
   with the same message expression in both branches. The comment saying why the catch exists sits
   on the first copy only.

The branches differ only in the existence test (`os.path.exists` for `check-links`,
`os.path.isdir` for `check-tree`), the refusal wording (`no such root` against `no such directory`,
SPEC.md, Dicing and Checks, check-links and check-tree), and the check function.

Separately, `add_verbs`'s docstring says it adds five dicing verbs; it adds four (`dice`, `undice`,
`check-links`, `check-tree`), as `devpro/cli.py`'s `build_parser` docstring says.

## Change

- One helper carries steps 1-4 once; each check branch of `run` passes its existence test, its
  refusal wording and its check function. The check stays imported where its verb is dispatched:
  the module docstring's "registering the verbs imports none" holds, so pass the function the branch
  imported, or a callable that imports it.
- Keep the comment on the `OSError` catch, once, at the helper: it states what the code cannot, that
  the pre-check cannot exclude a file going unreadable after it.
- Correct `add_verbs`'s docstring to four verbs.

## Keep unchanged

- Exit codes, messages and the stream each goes to, per SPEC.md's check-links and check-tree leaves.
- `run`'s signature, its one branch per verb, and the `dice` and `undice` branches.

## Test

No run exercises the refusals this change moves: `just test` runs both verbs only over the real
tree, which passes. Add one test in `tests/dicing/`, parametrized over the two verbs, that runs
`devpro.cli.main` and asserts, per SPEC.md:

- a missing root exits 2 with the verb's own wording;
- a root holding an unreadable `.md` exits 2 with `cannot read: <path>`. A directory named `x.md` is
  not readable as a file, and needs no permission change.

It must pass before the change and after it.

## Done when

- The missing-root refusal, the unreadable refusal and the late-`OSError` report each exist once in
  `devpro/dicing/cli.py`, and `run` is still one branch per verb.
- The test above exists and passes.
- `just test` passes.

## Verification

- `just test`
