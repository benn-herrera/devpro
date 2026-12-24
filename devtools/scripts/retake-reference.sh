#!/usr/bin/env bash
# `retake-reference`'s body: re-takes the reference slots from the current generator, each with
# its fixed flags.
set -euo pipefail
: "${PROJECT_ROOT:?PROJECT_ROOT is empty or unset — run this script through its justfile recipe}"
: "${GEN:?GEN is empty or unset — run this script through its justfile recipe}"
: "${RENDERED_DIR:?RENDERED_DIR is empty or unset — run this script through its justfile recipe}"

slot="${PROJECT_ROOT}/devtools/scripts/_render-slot.sh"
maps="${PROJECT_ROOT}/devtools/reference-maps"
"${slot}" reference-claude
"${slot}" reference-opencode --harness=opencode --config-file="${maps}/opencode.toml"
"${slot}" reference-gemma --family=gemma-4 --config-file="${maps}/claude.toml"
"${slot}" reference-mage --harness=mage
"${slot}" reference-a0lite --harness=a0lite
