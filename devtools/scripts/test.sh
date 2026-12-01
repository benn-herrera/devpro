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
# home: a row naming the surface contributes its path when it is a directory (its trailing `/`
# kept, so pytest recurses into it) or a test-named `.py` file, a basename matching `test_*.py` or
# `*_test.py`. pytest collects an explicitly passed `.py` file whatever its name, so anything else
# a row names is no run path: an exact file (`justfile`, `pyproject.toml`, `package.json`,
# `bun.lock`) and a source module (`devpro/clauses.py`, `devtools/render_diff.py`,
# `devtools/clause_join_sites.py`) alike reach pytest in no argument; their rows keep their
# routing, selecting the surface, and pass it nothing.
# `devpro`, `profiler`, `kanban`, `render` and `dupe_sweep` are derived this way, so a change to the
# map moves the surface's run paths with it. A test file pytest runs is mapped to its surface: a
# directory's tests route through its row, and any other test file the tree holds has a row of its
# own, so no change routes elsewhere.
#
# The surface-to-path listing is computed once, by `--list` (see below), which prints it and runs
# nothing; this file, `../tests/test_changed_map.py` and `test-changed.sh` all read that answer
# rather than restating the rules. The listing holds one `<surface> <path...>` line per surface the
# map's rows and this file's explicit cases name, ALL included, a surface with no path on a line of
# its own.
#
# The derivation above runs only where the surface's case arm set no `dirs`: `cold-read` and `slow`
# keep the directories their arms set — a path argument narrows them — and the empty surface's full
# run, `docs`, `wheel` and `bun` stay explicit cases. The `docs` surface is the markdown link check (`just check-links`
# with its default roots), the `wheel` surface is `just check-wheel`, and the `bun` surface is the
# profiler's TypeScript tests under `bun test`; none is pytest, so none takes pytest arguments.
# `bun`'s one directory stays a case rather than a derivation because bun's filter semantics are not
# pytest's: a filter matching no test file changes the run, so the one directory its rows name is
# spelled here, beside those rows.
# All derives `test-changed`'s wildcard: `test-changed.sh` reads the listing's names, ALL dropped,
# for both that wildcard and the surfaces it walks in order.
#
# The empty surface's full run is `just test` with no surface: pytest from `tests` and
# `devtools/tests`, then the `bun` surface, the link check and the wheel check. The `cold-read`
# surface is pytest with the `cold_read` marker as its default `-m`, the `slow`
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
# Set by the case arms that give `dirs` its run paths — the empty surface's full run, `cold-read`
# and `slow` — so the derivation below runs only where a case arm set no `dirs`: those arms'
# directories are the contract for the cases that name them, and a path argument narrows them.
dirs_set=0
# The surfaces the case statement below runs that the map's rows need not name: `cold-read`, `slow`,
# `docs`, `wheel` and `bun`. The listing names them beside the map's own rows, and the unknown-surface
# arm lists them.
explicit_surfaces=(cold-read slow docs wheel bun)
# The listing's surfaces, in their order, each once: every name the map's rows carry, ALL among
# them — a name of its own, never recovered from a path's trailing slash — then every explicit case.
# It is the one answer the listing, the unknown-surface arm and test-changed.sh read.
function listed_surfaces() {
  local prefix names name
  local -a names_seen=()
  while read -r prefix names; do
    [[ -n "${prefix}" ]] || continue
    for name in ${names}; do
      if [[ " ${names_seen[*]:-} " != *" ${name} "* ]]; then
        names_seen+=("${name}")
      fi
    done
  done <<< "${surface_map}"
  for name in "${explicit_surfaces[@]}"; do
    if [[ " ${names_seen[*]:-} " != *" ${name} "* ]]; then
      names_seen+=("${name}")
    fi
  done
  printf '%s\n' "${names_seen[@]}"
}
# Sets `dirs` to the surface's run paths, the listing's words after its name; a path argument
# narrows them. The paths are directories or test files — the listing drops every other row path.
function derived_dirs() {
  local line
  dirs=()
  while read -r line; do
    # The line's first word is its surface; the run paths follow it.
    # shellcheck disable=SC2086 # the listing's words: the surface, then its run paths.
    set -- ${line}
    [[ "${1}" == "${surface}" ]] || continue
    shift
    dirs=("$@")
    break
  done <<< "${listing}"
}
case "${surface}" in
    --list)
        # Prints the surface-to-path listing and runs nothing: `--list` is no surface's name.
        # A second argument is not `--list`'s to take.
        if [[ "$#" -gt 1 ]]; then
            printf '%s\n' "error: --list takes no arguments" >&2
            exit 1
        fi
        surface_map="$("${JUST}" --justfile "${JUSTFILE}" --evaluate TEST_SURFACE_MAP)"
        # `<surface> <path>` pairs, one per row path, then each surface's own line. Two passes:
        # the first gathers every path by surface, the second prints it, so a surface's paths are
        # one line whatever order the map's rows stand in.
        listing=""
        while IFS= read -r row; do
          # shellcheck disable=SC2086 # the row's fields are the point: a path, then its surfaces.
          set -- ${row}
          (( $# > 1 )) || continue
          for name in "${@:2}"; do
            listing+="${name} ${1}"$'\n'
          done
        done <<< "${surface_map}"
        # An exact file is a run path only when its basename is one pytest's default patterns take;
        # a directory's trailing `/` keeps it recursing.
        while IFS= read -r name; do
          surface_paths=()
          while IFS= read -r entry; do
            [[ "${entry}" == "${name} "* ]] || continue
            path="${entry#"${name} "}"
            basename="${path##*/}"
            if [[ "${path}" == */ || "${basename}" == test_*.py || "${basename}" == *_test.py ]]; then
              surface_paths+=("${path}")
            fi
          done <<< "${listing}"
          printf '%s' "${name}"
          (( ${#surface_paths[@]} == 0 )) || printf ' %s' "${surface_paths[@]}"
          printf '\n'
        done < <(listed_surfaces)
        exit 0
        ;;
    "") dirs=(tests devtools/tests); full_run=1; dirs_set=1 ;;
    cold-read) dirs=(tests); dirs_set=1 ;;
    slow) dirs=(tests devtools/tests); dirs_set=1 ;;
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
if [[ "${full_run}" -eq 0 && "${dirs_set}" -eq 0 ]]; then
  surface_map="$("${JUST}" --justfile "${JUSTFILE}" --evaluate TEST_SURFACE_MAP)"
  listing="$(./"${BASH_SOURCE[0]}" --list)"
  derived_dirs
  # The listing names every surface the map's rows and the explicit cases define, a surface with no
  # run path on a line of its own: a name the listing holds is known even where its arguments are
  # empty, and one it does not is unknown.
  known_name=0
  while read -r line; do
    [[ "${line%% *}" == "${surface}" ]] && known_name=1
  done <<< "${listing}"
  if [[ "${known_name}" -eq 0 ]]; then
  known_list=""
  while read -r name; do
    known_list+="${known_list:+, }${name}"
  done < <(printf '%s\n' "${listing}" | cut -d' ' -f1)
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
