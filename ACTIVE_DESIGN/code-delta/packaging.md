# [Packaging](../../PROJECT_DOCS/ARCHITECTURE/packaging.md)

Refactor, in `devpro/doccheck/ticketedit.py`. The leaf has `doccheck/cli.py` import each verb's
implementation where it dispatches it, so registering the verbs imports none; that stays true.

`ticketedit.py` imports `EDIT_PLAN_TICKET` from `.cli` at module scope while `cli.run` imports
`ticketedit.run` inside the function: an import cycle, against CONVENTIONS.md, A module split runs
one way, which a function-level import does not excuse. `ticketedit.py` reads the constant only in
`run`'s no-project-root message. `run` is reached only through `cli.run`, under
`args.verb == EDIT_PLAN_TICKET`, and `devpro/cli.py`'s subparsers set `dest="verb"`, so the message
takes the verb's name from `args.verb`, and the `from .cli import EDIT_PLAN_TICKET` line goes. No
module of verb constants is added, and no comment goes at either import site.

The message stays `no project root: run devpro edit-plan-ticket inside a project` (SPEC.md, Dicing
and Checks, edit-plan-ticket). `cli.py`'s per-verb imports, and `devpro/cli.py`'s import of `VERBS`
from `devpro.doccheck.cli`, stay as they are.

