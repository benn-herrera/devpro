# [Installed tree](../../PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md)

**CODE:** The hook registration's ownership marker, `no readable script at`, has one literal in
claude's harness module. The reminder command's report puts the marker into `hooks/hooks.json`, and
the report is built from `_REGISTRATION_MARKER`. The registration's bytes do not change.

- `devpro/harnesses/claude.py`:
  - `_REGISTRATION_MARKER = "no readable script at"` moves up to sit directly after
    `_REGISTRATION`. Its value does not change. The comment above it becomes:

    ```
    # The registration's ownership marker. The reminder command's report below carries it, and so puts it in
    # the registration.
    ```

  - The comment opening "The hook command." follows `_REGISTRATION_MARKER` and becomes:

    ```
    # The hook command. Claude Code gives a plugin's hook processes the plugin's root, and runs a command
    # with no `args` through a shell, so the path is quoted. The command runs the script only where it
    # stands readable; otherwise its report, which names the script and carries the marker, goes to stderr
    # and it exits 1, which Claude Code reports without blocking. The interpreter it names is found on
    # PATH, never at an absolute path: the file registering it is often committed and shared across
    # machines.
    ```

  - `_MISSING_REMINDER_REPORT` becomes `f"state-table reminder: {_REGISTRATION_MARKER} $s"`. Its
    value is unchanged: `"state-table reminder: no readable script at $s"`.
  - The old comment "The registration's marker: the phrase the reminder command's report writes for
    a script it cannot open." and the old `_REGISTRATION_MARKER` line go from their place among the
    profiler constants.
  - Unchanged: `_hook_command` and its docstring, `_PLUGIN_REMINDER_COMMAND`, `HARNESS`'s
    `hook_registration=` line, and `devpro/identity.py`'s `HARNESS_OWNERSHIP_MARKERS`.
- `git grep -n -F 'no readable script at' -- devpro/harnesses/claude.py` returns two lines,
  `_MISSING_REMINDER_REPORT`'s and `_REGISTRATION_MARKER`'s. After the change it returns
  `_REGISTRATION_MARKER`'s line alone.
- Rendered result: none. A claude project install's `hooks/hooks.json` is byte-identical.

**TEST:**

- Changes `test_claude_project_install_registers_the_hook_scripts_it_ships` in
  `tests/install/test_install.py`. It gains one assertion: the text of the shared install's
  `.claude/skills/devpro/hooks/hooks.json` contains `no readable script at`, written in the test as
  that literal.
  - Behavior: SPEC.md, Deployed Surfaces, Installed tree. `hooks/hooks.json` is a harness-rendered
    file, and its ownership marker `no readable script at` states its origin.
  - Tier: integration. The install verb as shipped writes the file, and the test reads it.
  - Oracle: the marker SPEC.md's Installed tree names, as its literal. The oracle is not the
    profile's `hook_registration.marker`, which moves with the second wrong implementation below. It
    is not the file's membership of the directives digest either: `directives.is_installed` counts
    a file in when it holds any entry of `identity.HARNESS_OWNERSHIP_MARKERS`, and every hook entry
    holds one of them, `"command": "`, so the digest lists the file with or without the marker.
  - Setup: the `shared_install` fixture, which the test already reads. Nothing is faked. The
    assertion reads one file the test already reads, nothing measurable.
  - It fails on:
    - the reminder's report reworded without the phrase, which today's code allows, since the
      report is a literal of its own;
    - `_REGISTRATION_MARKER` changed and the report built from it, so the file no longer carries the
      marker SPEC.md names.
- It passes on today's code, whose report literal holds the phrase. No existing test becomes
  obsolete.
