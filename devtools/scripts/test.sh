#!/usr/bin/env bash
# `test`'s body. PYTHONPATH is the repository root, here and in the tests: `devpro` and
# `devtools` are top-level packages under it, and the tests import `devpro` from that root the
# same way `sweep-python` runs `devtools.dupe_sweep`. Nothing an install writes is importable — the
# installed tree holds runner snippets, not a python package.
#
# `surface` is always positional parameter $1 (the justfile sets positional-arguments); the pytest
# arguments follow it from $2, and are forwarded as the separate words `just` received them as, so
# `-k "a and b"` stays one argument. A path argument (not starting with `-`, and an existing path
# or containing `::`) narrows the run: pytest gets the paths and flags but not the surface's
# derived paths. A flag alone does not narrow: pytest gets those plus the flags. A path outside the
# surface's derived paths is refused. The word after a flag that takes a separate value (`-k expr`)
# is that value, never a path.
#
# A pytest surface's run paths are derived from the justfile's TEST_SURFACE_MAP, the routing's one
# home: every row naming the surface contributes its path, and pytest runs over them — it collects
# nothing from a source path and runs the tests under every directory among them. A row naming an
# exact file contributes it only when it is a test file pytest can run (`.py`); a row naming a
# directory contributes the directory, its trailing `/` kept so pytest recurses into it. `devpro`,
# `profiler`, `kanban`, `render` and `dupe_sweep` are derived this way, so a change to the map
# moves the surface's run paths with it and the two cannot drift apart.
#
# The empty surface's full run, `cold-read`, `slow`, `docs`, `wheel` and `bun` are not path
# routing and stay explicit cases. The `docs` surface is the markdown link check (`just check-links`
# with its default roots), the `wheel` surface is `just check-wheel`, and the `bun` surface is the
# profiler's TypeScript tests under `bun test`; none is pytest, so none takes pytest arguments.
# `bun`'s one directory stays a case rather than a derivation because bun's filter semantics are not
# pytest's: a filter matching no test file changes the run, so the one directory its rows name is
# spelled here, beside those rows.
# The `cold-read` surface is pytest with the `cold_read` marker as its default `-m`, the `slow`
# surface its `slow` marker; the other pytest surfaces default to `-m "not cold_read and not slow"`
# when the caller passes no `-m`, because the cold-read suite's subprocess cases cost about a fifth
# of the full run and are a rare, manual surface, and the `slow` cases — tests that earn their cost
# but not their place in the default run, under `tests` and `devtools/tests` — would otherwise add
# their share to every surface that runs their directory. A caller's own `-m` wins over either default.
# The full run (no surface) runs the `bun` surface, the link check and the wheel check after pytest,
# and fails when any of them fails. It shows
# check-wheel's last line only, its full output on failure, so the pytest result stays near the end
# of the log.
set -euo pipefail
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
# The surfaces the case statement below runs that the map's rows need not name: `cold-read`, `slow`,
# `docs`, `wheel` and `bun`. The unknown-surface arm lists them beside the map's own rows, and
# `_surfaces()` in devtools/tests/test_changed_map.py reads them there, in this one line's form.
explicit_surfaces=(cold-read slow docs wheel bun)
case "${surface}" in
    "") dirs=(tests devtools/tests); full_run=1 ;;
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
esac
# Sets `dirs` to the surface's derived run paths, which a path argument narrows.
function derived_dirs() {
  local wanted="${1}"
  local prefix names name
  dirs=()
  while read -r prefix names; do
    [[ -n "${prefix}" ]] || continue
    for name in ${names}; do
      [[ "${name}" == "${wanted}" ]] || continue
      if [[ "${prefix}" == */ || -d "${prefix}" || "${prefix}" == *.py ]]; then
        dirs+=("${prefix}")
      fi
      break
    done
  done <<< "${surface_map}"
}
if [[ "${full_run}" -eq 0 ]]; then
  surface_map="$("${JUST}" --justfile "${JUSTFILE}" --evaluate TEST_SURFACE_MAP)"
  derived_dirs "${surface}"
  # A surface the explicit cases above do not name and whose rows name no path pytest can run is
  # unknown: the message lists every surface either defines. A surface whose rows all name exact
  # files pytest cannot run keeps its run — it is known, its arguments are empty.
  if [[ "${#dirs[@]}" -eq 0 ]] && [[ ! " ${explicit_surfaces[*]} " == *" ${surface} "* ]]; then
    known=("${explicit_surfaces[@]}")
    while read -r prefix names; do
      [[ -n "${prefix}" ]] || continue
      for name in ${names}; do
        [[ "${name}" == ALL ]] && continue
        known+=("${name}")
      done
    done <<< "${surface_map}"
    known_list=""
    while read -r name; do
      known_list+="${known_list:+, }${name}"
    done < <(printf '%s\n' "${known[@]}" | sort -u)
    printf '%s\n' "error: unknown test surface '${surface}' — valid values: ${known_list}; a leading flag binds here instead — pass it with an explicit empty surface: just test \"\" ${surface}" >&2
    exit 1
  fi
fi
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
        # A directory row keeps the map's trailing `/`, which is the separator itself: trimming it
        # before the prefix test keeps `${dir}/` from becoming `//`, a separator it never matches.
        if [[ "${rel}" == "${dir}" || "${rel}" == "${dir%/}/"* ]]; then
            under=1
        fi
    done
    if [[ "${under}" -eq 0 ]]; then
        printf "error: test path '%s' is outside surface '%s' (paths: %s)\n" \
            "${arg}" "${surface}" "${dirs[*]-}" >&2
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
fi
exit "${status}"
