#!/usr/bin/env bash
# `test`'s body. PYTHONPATH is the repository root, here and in the tests: `devpro` and
# `devtools` are top-level packages under it, and the tests import `devpro` from that root the
# same way `sweep-python` runs `devtools.dupe_sweep`. Nothing an install writes is importable — the
# installed tree holds runner snippets, not a python package.
#
# `surface` is always positional parameter $1 (the justfile sets positional-arguments); the pytest
# arguments follow it from $2, and are forwarded as the separate words `just` received them as, so
# `-k "a and b"` stays one argument. A path argument (not starting with `-`, and an existing path
# or containing `::`) narrows the run: pytest gets the paths and flags but not the surface
# directory. A flag alone does not narrow: pytest gets the directory plus the flags. A path outside
# the surface's directory is refused. The word after a flag that takes a separate value (`-k expr`)
# is that value, never a path.
#
# The `docs` surface is the markdown link check (`just check-links` with its default roots), the
# `wheel` surface is `just check-wheel`, and the `bun` surface is the profiler's TypeScript tests
# under `bun test`; none is pytest, so none takes pytest arguments.
# The `cold-read` surface is pytest with the `cold_read` marker as its default `-m`, the `slow`
# surface its `slow` marker; the other pytest surfaces default to `-m "not cold_read and not slow"`
# when the caller passes no `-m`, because the cold-read suite's subprocess cases cost about a fifth
# of the full run and are a rare, manual surface, and the `slow` cases — tests that earn their cost
# but not their place in the default run, under `tests` and `devtools/tests` — would otherwise add
# their share to every surface that runs their directory. A caller's own `-m` wins over either default.
# The full run (no surface) runs the `bun` surface, the link check and the wheel check after pytest,
# and fails when any of them fails. It shows
# check-wheel's last line only, its full output on failure, so the pytest result stays near the end
# of the log. The full run's whole wall time, from this script's start through check-wheel, has a
# limit in whole seconds; a run over it fails, naming both. Only an edit to the limit changes it.
set -euo pipefail
full_run_limit_seconds=63
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
: "${VENV_PYTHON:?VENV_PYTHON is empty or unset — run this script through its justfile recipe}"
: "${JUST:?JUST is empty or unset — run this script through its justfile recipe}"
: "${JUSTFILE:?JUSTFILE is empty or unset — run this script through its justfile recipe}"
# Every surface's temporary directories — pytest's `tmp_path` root, `tempfile`'s, bun's `tmpdir()` —
# go under the project's scratch, never the system's.
export TMPDIR="${PROJECT_ROOT}/.devpro-temp/tmp"
mkdir -p "${TMPDIR}"

surface="${1}"
# A surface is a name, never a flag: `just` binds a leading flag to the surface parameter, so a
# caller reaching this check with `-k` meant to pass a flag and needs the explicit empty surface.
full_run=0
case "${surface}" in
    "") dirs=(tests devtools/tests); full_run=1 ;;
    devpro) dirs=(tests) ;;
    profiler) dirs=(tests/profiler tests/dashboard/test_profiler_view.py) ;;
    kanban) dirs=(tests/dicing/test_board.py tests/dashboard/test_board_panel.py tests/dashboard/test_board_payload.py) ;;
    render) dirs=(tests/render tests/test_clause_groups.py tests/test_cross_references.py devtools/tests/test_render_diff.py devtools/tests/test_clause_join_sites.py) ;;
    dupe_sweep) dirs=(devtools/tests) ;;
    cold-read) dirs=(tests) ;;
    slow) dirs=(tests devtools/tests) ;;
    docs)
        if [[ "$#" -gt 1 ]]; then
            printf '%s\n' "error: test surface 'docs' is the link check and takes no pytest arguments" >&2
            exit 1
        fi
        exec "${JUST}" --justfile "${JUSTFILE}" check-links
        ;;
    wheel)
        if [[ "$#" -gt 1 ]]; then
            printf '%s\n' "error: test surface 'wheel' is the wheel check and takes no pytest arguments" >&2
            exit 1
        fi
        exec "${JUST}" --justfile "${JUSTFILE}" check-wheel
        ;;
    bun)
        if [[ "$#" -gt 1 ]]; then
            printf '%s\n' "error: test surface 'bun' is the profiler's bun tests and takes no pytest arguments" >&2
            exit 1
        fi
        cd "${PROJECT_ROOT}"
        exec bun test tests/profiler
        ;;
    *)
        printf '%s\n' "error: unknown test surface '${surface}' — valid values: devpro, profiler, kanban, render, dupe_sweep, cold-read, slow, docs, wheel, bun; a leading flag binds here instead — pass it with an explicit empty surface: just test \"\" ${surface}" >&2
        exit 1
        ;;
esac
root="${PROJECT_ROOT}"
has_path=0
skip_next=0
caller_m=0
for arg in "${@:2}"; do
    if [[ "${skip_next}" -eq 1 ]]; then
        skip_next=0
        continue
    fi
    case "${arg}" in
        -m) caller_m=1; skip_next=1; continue ;;
        -k|-p|-o|-c|-n|--deselect|--ignore|--ignore-glob|--maxfail|--tb|--durations) skip_next=1; continue ;;
        -*) continue ;;
    esac
    [[ -e "${arg}" || "${arg}" == *::* ]] || continue
    has_path=1
    rel="${arg#"${root}"/}"
    rel="${rel#./}"
    rel="${rel%%::*}"
    under=0
    for dir in "${dirs[@]}"; do
        if [[ "${rel}" == "${dir}" || "${rel}" == "${dir}/"* ]]; then
            under=1
        fi
    done
    if [[ "${under}" -eq 0 ]]; then
        printf "error: test path '%s' is outside surface '%s' (directory: %s)\n" \
            "${arg}" "${surface}" "${dirs[*]}" >&2
        exit 1
    fi
done
if [[ "${has_path}" -eq 1 ]]; then
    targets=()
else
    targets=("${dirs[@]}")
fi
# A surface's default `-m`: the cold-read surface runs its marker, every other pytest surface
# excludes it, and a caller's own `-m` (counted in the argument loop) wins over both.
marker=()
if [[ "${caller_m}" -eq 0 ]]; then
    case "${surface}" in
        cold-read) marker=(-m cold_read) ;;
        slow) marker=(-m slow) ;;
        *) marker=(-m "not cold_read and not slow") ;;
    esac
fi
status=0
PYTHONPATH="${root}" "${VENV_PYTHON}" -m pytest ${targets[@]+"${targets[@]}"} ${marker[@]+"${marker[@]}"} "${@:2}" || status=$?
if [[ "${full_run}" -eq 1 ]]; then
    (cd "${root}" && bun test tests/profiler) || status=1
    "${JUST}" --justfile "${JUSTFILE}" check-links || status=1
    wheel_out=""
    if wheel_out="$("${JUST}" --justfile "${JUSTFILE}" check-wheel 2>&1)"; then
        printf '%s\n' "${wheel_out}" | tail -n 1
    else
        printf '%s\n' "${wheel_out}" >&2
        status=1
    fi
    if [[ "${SECONDS}" -gt "${full_run_limit_seconds}" ]]; then
        printf 'error: the full test run took %ss, over its limit of %ss\n' \
            "${SECONDS}" "${full_run_limit_seconds}" >&2
        status=1
    fi
fi
exit "${status}"
