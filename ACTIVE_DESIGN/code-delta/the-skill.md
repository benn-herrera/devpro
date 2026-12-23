# [The skill](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md)

**CODE:** `devpro/definitions/skills/profiler.py`'s body changes in three sentences:
- "`.devpro-temp/.profiler-claude/` under claude, `.devpro-temp/.profiler-opencode/` under
  opencode." becomes "`.devpro-temp/.profiler-claude/` under claude,
  `.devpro-temp/.profiler-opencode/` under opencode, `.devpro-temp/.profiler-a0lite/` under a0lite."
- "`bash PROFILER tree` reads both stores." becomes "`bash PROFILER tree` reads every store."
- "Under a0lite the file stands but no session is recorded: say so and stop." becomes "Under a0lite
  only the session's dispatches are recorded, each one's launch and end: say so, then serve the
  trace as below."

**TEST:** none. This is a definition text change that no existing test pins; the reference render
is retaken after acceptance.

