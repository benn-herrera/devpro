#!/usr/bin/env bash
# pytest over both test roots, for `test.sh` and `test-slow`. Arguments forward to pytest.
# PYTHONPATH is the repository root: `devpro` and `devtools` are top-level packages under it.
# pytest's `tmp_path` root and `tempfile`'s directories follow TMPDIR.
set -euo pipefail
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
: "${VENV_PYTHON:?VENV_PYTHON is empty or unset — run this script through its justfile recipe}"
: "${TMPDIR:?TMPDIR is empty or unset — run this script through its justfile recipe}"
mkdir -p "${TMPDIR}"
PYTHONPATH="${PROJECT_ROOT}" exec "${VENV_PYTHON}" -m pytest \
  "${PROJECT_ROOT}/tests" "${PROJECT_ROOT}/devtools/tests" "$@"
