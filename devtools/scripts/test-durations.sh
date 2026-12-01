#!/usr/bin/env bash
# `test-durations`' body. Runs a surface's default run through `just test` (no surface is the full
# run, its link check, wheel check and time limit included) with every pytest phase's duration shown,
# then sums each test's setup, call and teardown and prints the sums by file and by test, slowest
# first, then every test over the 100ms line not marked `slow`. pytest prints a phase to the
# hundredth of a second, so a sum is good to about 15ms. A failing run's output goes to stderr, the
# report still follows, and the run's exit status is the script's.
set -euo pipefail
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
: "${JUST:?JUST is empty or unset — run this script through its justfile recipe}"
: "${JUSTFILE:?JUSTFILE is empty or unset — run this script through its justfile recipe}"

surface="${1}"
scratch="${PROJECT_ROOT}/.devpro-temp"
mkdir -p "${scratch}"
log="$(mktemp "${scratch}/test-durations.XXXXXX")"
trap 'rm -f "${log}"' EXIT

status=0
"${JUST}" --justfile "${JUSTFILE}" test "${surface}" --durations=0 --durations-min=0 \
  > "${log}" 2>&1 < /dev/null || status=$?
if [[ "${status}" -ne 0 ]]; then
  cat "${log}" >&2
fi

# pytest's duration line: `<seconds>s <phase> <node id>`; a node id may hold spaces.
per_test="$(awk '
  match($0, /^[0-9]+\.[0-9]+s +(setup|call|teardown) +/) {
    sum[substr($0, RLENGTH + 1)] += $1
  }
  END { for (id in sum) printf "%.2f\t%s\n", sum[id], id }
' "${log}" | sort -t "$(printf '\t')" -k1,1nr)"

printf '%s\n' "By file, seconds, slowest first:"
printf '%s\n' "${per_test}" | awk -F '\t' '
  NF { file = $2; sub(/::.*/, "", file); sum[file] += $1 }
  END { for (file in sum) printf "%.2f\t%s\n", sum[file], file }
' | sort -t "$(printf '\t')" -k1,1nr
printf '\n%s\n%s\n' "By test, seconds, slowest first:" "${per_test}"
printf '\n%s\n' "Over the 100ms line, not marked slow:"
# test.sh's default -m keeps `slow` tests out of every surface's default run but the `slow`
# surface's, whose tests are all marked, so that surface names none.
if [[ "${surface}" != "slow" ]]; then
  printf '%s\n' "${per_test}" | awk -F '\t' 'NF && $1 > 0.1'
fi
exit "${status}"
