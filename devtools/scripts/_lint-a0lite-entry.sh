#!/usr/bin/env bash
# `_lint-a0lite-entry`'s body. mypy checks the a0lite plugin entry where a0lite loads it: the
# installed plugin's layout, `plugins/devpro/devpro/` with the entry under `extensions/` and the
# package under `tools/devpro/`, built here from two symbolic links under the scratch directory, so
# the entry's relative imports resolve as they do under the host: outside that layout mypy raises a
# relative import beyond a top-level module as a blocker, which no `# type: ignore` silences. The
# links are recreated on every run; nothing is written outside `.devpro-temp/`.
# MYPYPATH holds the pinned a0lite's own folder, the one a0lite puts first on its path, so the
# entry's `core` and `extensions` imports are read from it. mypy refuses a MYPYPATH folder inside
# site-packages unless site-packages lookup is off, hence `--no-site-packages`.
# `--follow-imports=silent` silences what mypy reports inside a0lite; `--allow-untyped-decorators`
# allows a0lite's decorators, which carry no annotations; `--python-version=3.12` is a0lite's floor.
set -euo pipefail
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
: "${VENV_PYTHON:?VENV_PYTHON is empty or unset — run this script through its justfile recipe}"
cd "${PROJECT_ROOT}"
lint_root=".devpro-temp/a0lite-lint"
plugin_dir="${lint_root}/plugins/devpro/devpro"
mkdir -p "${plugin_dir}/tools"
ln -sfn "${PROJECT_ROOT}/devpro/harnesses/resources/a0lite/extensions" "${plugin_dir}/extensions"
ln -sfn "${PROJECT_ROOT}/devpro" "${plugin_dir}/tools/devpro"
a0lite_dir="$("${VENV_PYTHON}" -c 'import a0lite; print(*a0lite.__path__)')"
MYPYPATH="${lint_root}:${a0lite_dir}" "${VENV_PYTHON}" -m mypy --no-site-packages --follow-imports=silent \
  --allow-untyped-decorators --python-version=3.12 --explicit-package-bases "${plugin_dir}/extensions/devpro.py"
