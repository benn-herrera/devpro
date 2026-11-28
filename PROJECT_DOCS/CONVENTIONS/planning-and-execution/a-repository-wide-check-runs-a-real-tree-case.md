# A repository-wide check runs a real-tree case

A repository-wide check's own case set includes one run over the real tree it polices; a fixture-only
case leaves the check unexercised on its inputs. A check that passes against fixtures alone proves
the fixtures, not the check over the trees it will actually read.

A case that hands the check the repository it ships in — the checkout's `PROJECT_DOCS` or `devpro/`
tree — is a test, and its fixture cases say only what the fixtures hold. Where the check runs its
real-tree case itself, on every run of the recipe that carries it, and that run is a counted test
surface, the check's own run is the case: `check-wheel` compares the whole wheel's non-`.py` set
against the real repository tree on every wheel build (`check-wheel.sh:47-49`), and the wheel build is
the `wheel` test surface — the pytest that re-derived that comparison as a test-side pin is retired.
No test plants files in the regular source tree: a probe lives in the scratch space or a temp
directory, never beside the shipped sources.

Which trees the case reads is the check's to state, and a check whose own sides read different trees is
stated side by side. `check-wheel` holds the wheel's package data to the index — `git ls-files
--cached --others --exclude-standard` — while an install run from a checkout stages `devpro/` from the
filesystem. The two agree on every path `.gitignore` covers only where the walk drops it by its own rule:
`__pycache__` is out of staging as bytecode, and the index never lists it. Every other path is on both
sides or on neither — an untracked stray the index does not ignore is counted by both — so the check's
own run holds that over this checkout's `devpro/` tree: a gitignored stray excluded by both, any other
stray counted by both.
