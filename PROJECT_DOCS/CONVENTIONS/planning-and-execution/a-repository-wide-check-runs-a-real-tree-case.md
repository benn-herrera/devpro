# A repository-wide check runs a real-tree case

A repository-wide check's own case set includes one run over the real tree it polices; a fixture-only
case leaves the check unexercised on its inputs. A check that passes against fixtures alone proves
the fixtures, not the check over the trees it will actually read.

Where the check runs over the real tree itself, on every run of the recipe that carries it, the
check's own run is the case: `check-wheel` compares the whole wheel's non-`.py` set against the real
repository tree on every wheel build (`check-wheel.sh:48, the in_tree assignment`).
A probe lives in scratch space or a temp directory, never under the checkout's `devpro/` or
`PROJECT_DOCS/` tree.

Which trees the case reads is the check's to state, and a check whose own sides read different trees is
stated side by side. `check-wheel` holds the wheel's package data to the index — `git ls-files
--cached --others --exclude-standard` — while an install run from a checkout stages `devpro/` from the
filesystem. The two agree on every path `.gitignore` covers only where the walk drops it by its own rule:
`__pycache__` is out of staging as bytecode, and the index never lists it. Every other path is on both
sides or on neither — an untracked stray the index does not ignore is counted by both — so the check's
own run holds that over this checkout's `devpro/` tree: a gitignored stray excluded by both, any other
stray counted by both.
