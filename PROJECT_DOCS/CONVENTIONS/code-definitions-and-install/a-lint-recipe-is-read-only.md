# A lint recipe is read-only

Formatting and linting are checked by a `lint` recipe that leaves the source as it found it —
`shellcheck` over the tracked `*.sh` files, `black --check`, `isort --check-only` and `flake8` over
the paths `format-python` takes, and `bunx tsc --noEmit` over the shipped TypeScript resources, which
installs the declarations it reads and emits nothing, with a second `bunx tsc -p devtools/tsconfig.json
--noEmit` over the repository's own dev tool, `devtools/screenshot.ts`, a file checked though it does
not ship, and mypy in its strict mode over `devpro/` and `devtools/`, configured in `pyproject.toml`,
its arguments the gate's paths — `tests/` stays outside them; a checker release changes what the
gate reports only with a change to the group line, the pin being the record as the other tools' are.
Last, a `git grep` for direct `stdout`/`stderr` writes under `devpro/` outside `devpro/log.py` and
`devpro/__init__.py` fails the lint on any match.
`flake8`'s live rule set is the justfile's `FLAKE8_IGNORE` and `FLAKE8_PER_FILE_IGNORES`, its ignore
list and its per-path ignores together the whole of what the check leaves out; a rule added to
either or dropped is that line's change, and nothing else states which codes the lint reports. The checker caches its analysis under the scratch directory and writes no
source.
`format-python` is the rewriting form, run to
fix what `lint` reports. A reviewer changes nothing, so it runs `lint`: `format-python` run in its
place reports success over a tree it just changed.
