# [Why There Is No Verification Verb](../../PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md)

**CODE:** `devtools/scripts/_render-slot.sh` reads the rendering harness's `mcp-tool-prefix`
through `devtools/scripts/_harness-value.sh`, as it already reads `agents-file` and
`user-harness-dir`, and passes `--components=kbase` to `install` only where that value is not
empty. The script names no harness: the empty prefix is the one fact `build_render`'s refusal reads
(Harnesses and families entry), so the slot and the refusal cannot part on which harness takes the
component. Its header comment says the component is on where the harness carries it.
`devtools/scripts/retake-reference.sh` takes `reference-a0lite` with `--harness=a0lite` and no
`--config-file`, as `reference-mage` takes none, a0lite's default category spec being `inherit`; its
header names the reference slots without a count. `devtools/scripts/render.sh`'s header and its
`--components` refusal message say the slot renders with the kbase component on where the harness
carries it. `justfile`: the notes above `render` and `retake-reference`, and `retake-reference`'s
`[doc]` string, drop the slot count and state the same condition (CONVENTIONS.md, Recipe notes go above
the recipe).

**TEST:** none. The scripts are maintainer tooling that no test reaches
(`git grep -l -e _render-slot -e retake-reference -- tests` → nothing), and the change is observed
through the recipes themselves: before it, `just render <slug> --harness=a0lite` is refused naming
`a0lite` and `kbase`; after it, the same render exits 0 and its slot holds no `kbase` skill, and a
claude, gemma, opencode and mage render taken before and after it differ by no pair under
`just render-diff`. A script that tests the harness's name instead of the prefix passes that check
too; the code part rules it out, and review reads for it.
