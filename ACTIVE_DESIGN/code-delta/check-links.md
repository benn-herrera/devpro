# [check-links](../../PROJECT_DOCS/SPEC/dicing-and-checks/check-links.md)

Refactor, in `devpro/dicing/cli.py`. The leaf's refusals, and check-tree's, stay as they are.

`run` is a dispatcher, one branch per verb, and keeps that shape. Its `check-links` and `check-tree`
branches carry one sequence twice: refuse a root that fails an existence test through `parser.error`;
refuse unreadable markdown through `_refuse_unreadable`, exit 2; import the check where the verb is
dispatched and map its result to exit 0 or 1; and catch an `OSError` raised after the pre-check,
reporting `cannot read: <file or roots>`, exit 2. The branches differ only in the existence test
(`os.path.exists` against `os.path.isdir`), the refusal wording (`no such root` against
`no such directory`) and the check function.

One helper carries that sequence once, and each check branch passes it its existence test, its
refusal wording and its check function. The check stays imported where its verb is dispatched — the
module docstring's "registering the verbs imports none" holds — so the branch passes the function it
imported, or a callable that imports it. The comment on the `OSError` catch stands once, at the
helper: the pre-check cannot exclude a file going unreadable after it. Exit codes, messages and the
stream each goes to, `run`'s signature, and the `dice` and `undice` branches are unchanged.

