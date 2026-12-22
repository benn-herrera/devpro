#!/usr/bin/env bash
# `_lint-stream-writes`' body. Fails on a direct `stdout`/`stderr` write under `devpro/` outside the
# logging layer (`devpro/log.py`), the Python-version refusal (`devpro/__init__.py`), which runs
# before the layer can load, and `devpro/dicing/textfile.py`, which writes the document `undice`
# prints to stdout: the verb's data, not a line with a level. The search is textual:
# `stdout.write(` or `stderr.write(` with no letter, digit or underscore before it, in tracked and
# untracked files alike. macOS git reads `-E` as POSIX ERE, which has no `\b`, so the boundary is a
# bracket class.
set -euo pipefail
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
cd "${PROJECT_ROOT}"
status=0
git --no-pager grep --untracked -n -E '(^|[^[:alnum:]_])std(out|err)\.write\(' \
  -- ':(glob)devpro/**/*.py' ':!devpro/__init__.py' ':!devpro/log.py' ':!devpro/dicing/textfile.py' || status=$?
case "${status}" in
  1) exit 0 ;;
  0) printf '%s\n' "error: a direct stream write under devpro/ above; log through devpro/log.py" >&2 ;;
  *) printf '%s\n' "error: git grep failed (exit ${status}); the stream-write search did not run" >&2 ;;
esac
exit 1
