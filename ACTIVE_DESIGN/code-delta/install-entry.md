# [Install entry](../../PROJECT_DOCS/ARCHITECTURE/install/install-entry.md)

Refactor, in `devpro/install/install.py`. The leaf has `install` take the project root as spelled and
decide user-level from `user_dir_harnesses` naming the harness; both stay true.

1. **The real harness directory is named once in `install`.** The expression
   `harness_dir if real_harness_dir is None else real_harness_dir` is written in the `user_level` line
   and again in `real_root`. One name serves both.
2. **The project and user-level decisions have one home.** `install` and `preflighted_install` each
   write `_lexical(harness_dir if project_root is None else Path(project_root))` and
   `ctx.harness.name in user_dir_harnesses(...)`. One helper in `install.py` returns both decisions,
   and both functions call it. It takes, as separate arguments, the harness, the harness directory and
   project root the project is judged from, and the harness directory user-level is judged from:
   `install` judges the project on the directories it is given, which are the scratch copy's under the
   preflight, and user-level on the real harness directory, while `preflighted_install` passes the real
   directory for both.

