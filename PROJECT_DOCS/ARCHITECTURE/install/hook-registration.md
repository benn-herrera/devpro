# Hook registration

A harness that registers hooks in a file of its own names that file in `Harness.hook_registration`,
a `HarnessFile`: claude's is `hooks/hooks.json`, built by `_hook_registration`
(`devpro/harnesses/claude.py`) from `_registration_hooks`, and every other harness leaves it `None`
— opencode's and a0lite's plugin entries register their hooks within themselves (Opencode entry,
a0lite entry), and mage registers none. The install writes it as a harness-rendered file on a project install alone, beside
the rendered definitions (Renders and copies); a user-level install writes none, so no claude hook
registers there. It is rendered from constant commands, so no settings merge, no project-root path
and no harness-directory quoting is involved, and `--subdir` does not change it. Its marker is
`no readable script at`, the phrase the reminder entry's command writes for a script it cannot
open (below). The marker states the file's origin (SPEC.md, Installed tree), and no install reads
it: the user-level plugin refusal reads only the ownerless `harness_files` (Renders and copies).

The registration holds the profiler's entries (Harness profiler, Wiring) and one plan-state
reminder entry, a `PostToolUse` matched on `Agent`, running
`<install-dir>/hooks/state-table-reminder.sh`, which reads `ACTIVE_PLAN.md` — file or, where the
plan was diced, the `ACTIVE_PLAN/` tree — at the project root and emits a one-sentence
`hookSpecificOutput.additionalContext` reminder. That sentence's text lives in the script,
`devpro/harnesses/resources/claude/hooks/state-table-reminder.sh`, and opencode's `index.ts`
carries the same sentence as one text with it (CONVENTIONS, Code, Definitions and Install, A
sentence two resources carry is one text). The entry fires at the `Agent` call's return — the
subagent's completion where the call ran in the foreground, the dispatch turn where it moved to the
background — and a background subagent's completion injects nothing.

The reminder entry's command is a short `sh` program that `exec`s `bash` on
`${CLAUDE_PLUGIN_ROOT}/hooks/state-table-reminder.sh` only where that is a readable file, and
otherwise writes `state-table reminder: no readable script at <path>` to stderr and exits 1, which
Claude Code reports without blocking. Claude Code gives a plugin's hook processes
`CLAUDE_PLUGIN_ROOT`, so the command names no harness directory and needs no quoting refusal. The
interpreter is `bash` on `PATH`, never an absolute path, because the plugin may be committed or
shared and read on other machines.
