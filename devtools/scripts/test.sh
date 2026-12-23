#!/usr/bin/env bash
# `test`'s body: pytest, bun, the link check and the wheel check, failing when any of them fails.
# Arguments forward to pytest, which `_pytest.sh` runs.
set -euo pipefail
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
: "${VENV_PYTHON:?VENV_PYTHON is empty or unset — run this script through its justfile recipe}"
: "${JUST:?JUST is empty or unset — run this script through its justfile recipe}"
: "${JUSTFILE:?JUSTFILE is empty or unset — run this script through its justfile recipe}"
: "${TMPDIR:?TMPDIR is empty or unset — run this script through its justfile recipe}"
# bun's `tmpdir()` follows TMPDIR, as pytest's directories do.
mkdir -p "${TMPDIR}"

status=0
"${PROJECT_ROOT}/devtools/scripts/_pytest.sh" "$@" || status=$?
(cd "${PROJECT_ROOT}" && bun test tests) || status=1
"${JUST}" --justfile "${JUSTFILE}" check-links || status=1
# Only check-wheel's last line on success, so the pytest result stays near the end of the log.
if wheel_out="$("${JUST}" --justfile "${JUSTFILE}" check-wheel 2>&1)"; then
  printf '%s\n' "${wheel_out##*$'\n'}"
else
  printf '%s\n' "${wheel_out}" >&2
  status=1
fi
exit "${status}"
