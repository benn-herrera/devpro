# PROJECT_DOCS/ARCHITECTURE/install/hook-registration.md

**CODE:** The guardrail goes from the harness profile, claude's harness module, the install and
the claude resources. The file it shared with the other hooks stays, as `Harness.hook_registration`,
written on a project install as the guardrail's registration is today.

- `devpro/harness.py`:
  - `GuardrailHook` is deleted.
  - `Harness.guardrail` is replaced by `hook_registration: HarnessFile | None = None`, placed among
    the fields with defaults. Its comment: the file below ROOT registering the harness's hooks,
    written on a project install; `None` for none.
  - `__post_init__` drops its guardrail check and the docstring's clause on it. Nothing checks the
    new field, as nothing checks a `rendered_files` entry.
  - `bound()` fills `hook_registration`'s marker as it fills each rendered file's, in place of the
    two guardrail registrations; its docstring names the hook registration.
  - The module docstring's "the hooks it registers — the guardrail where it has one" names the file
    registering its hooks instead.
- `devpro/harnesses/claude.py`:
  - Deleted: `_GUARDRAIL_SCRIPT`, `_MISSING_SCRIPT_REPORT`, `_PLUGIN_GUARDRAIL_COMMAND`,
    `_GUARDRAIL_MATCHER`, `_guardrail_registration` and the `GuardrailHook` import.
  - `_registration_hooks` takes no parameter and builds what `with_guardrail=False` builds today;
    its docstring drops the guardrail's entry and its ordering after it.
  - `_reminder_registration` is renamed `_hook_registration`; its docstring says it is the plugin's
    `hooks/hooks.json`, the same for every plugin.
  - `_REGISTRATION_MARKER` stays `"no readable script at"`. Its comment says it is the phrase the
    reminder command's report writes for a script it cannot open; the sentence on a failed probe
    goes.
  - `HARNESS` sets `hook_registration=HarnessFile(path=_REGISTRATION, text=_hook_registration,
    marker=_REGISTRATION_MARKER)` in place of `guardrail=GuardrailHook(...)`.
  - Unchanged: `_hook_command`, the comment opening "The hook command." that explains its
    readable-script guard, `_REMINDER_SCRIPT`, `_MISSING_REMINDER_REPORT`,
    `_PLUGIN_REMINDER_COMMAND`, and the profiler, gate and report entries.
- `devpro/harnesses/opencode.py`, `mage.py` and `a0lite.py`: the `guardrail=None` line goes, with
  opencode's comment above it; each takes the field's `None` default.
- `devpro/install/install.py`:
  - Deleted: `GUARDRAIL_INTERPRETER`, `GUARDRAIL_PROBE_SECONDS` and their comment;
    `_guardrail_probe`; `_guardrail_in_play`; the `GuardrailHook` import; in `install`, `guardrail_skipped`, the probe call, the resource
    filtering on it and the closing `report_left_alone(f"guardrail hook skipped, …")`; and the
    imports only the probe read (`subprocess`, `json`, `clauses`).
  - `install` adds the bound harness's `hook_registration` to `renders` — its path and its
    `harness_file_text`, as the guardrail block added its registration — where the install is not
    user-level and the field is not `None`.
  - Docstrings and comments drop the guardrail: the module docstring (a project install registers
    the harness's hooks in a file of their own under ROOT), `harness_resource_copies`' example
    (`resources/claude/hooks/state-table-reminder.sh` landing at
    `<ROOT>/hooks/state-table-reminder.sh`), the comment listing `install`'s checks, and
    `_install_managed_paths`' docstring, whose one run-only decision left is the re-entry judgment.
- `devpro/identity.py`: the `HARNESS_OWNERSHIP_MARKERS` comment calls `no readable script at` the
  hook registration's marker; the tuple does not change.
- `devpro/harnesses/resources/claude/hooks/guardrail.pl` is deleted.
- Reference search for the removed type: `git grep -n GuardrailHook -- devpro tests devtools`
  returns six lines — `devpro/harness.py:189`, `devpro/harness.py:220`,
  `devpro/harnesses/claude.py:16`, `devpro/harnesses/claude.py:209`,
  `devpro/install/install.py:51`, `devpro/install/install.py:371` — and nothing after the change.
- `git grep -c -i guardrail -- devpro tests devtools justfile README.md` returns, for the files this
  entry changes: `devpro/harness.py:17`, `devpro/harnesses/claude.py:19`,
  `devpro/harnesses/opencode.py:2`, `devpro/harnesses/mage.py:1`, `devpro/harnesses/a0lite.py:1`,
  `devpro/install/install.py:34`, `devpro/identity.py:1`,
  `devpro/harnesses/resources/claude/hooks/guardrail.pl:2`, `tests/install/test_install.py:1`.
  Once this design's other entries apply too, the search returns nothing.
- Rendered result: a claude project install's `hooks/hooks.json` holds what today's install writes
  where the probe fails — no `PreToolUse` group but the dispatch gate's on `Agent` — and its
  `hooks/` holds `state-table-reminder.sh` and no `guardrail.pl`. A user-level install of any
  harness, and an install under opencode, mage or a0lite, writes no registration, as today.

**TEST:**

- New `test_claude_project_install_registers_the_hook_scripts_it_ships` in
  `tests/install/test_install.py`.
  - Steps: read the shared install's `.claude/skills/devpro/hooks/hooks.json` as JSON; collect
    every hook command in it, and every path a command names below `${CLAUDE_PLUGIN_ROOT}/`.
    Assert that each such path is a file in the install directory; that each file in the install
    directory's `hooks/`, `hooks.json` aside, is one of those paths; that the `PreToolUse`
    groups' matchers are exactly `["Agent"]`; and that `hooks/state-table-reminder.sh`, the
    reminder SPEC.md names, is among the named paths.
  - Behavior: SPEC.md, Deployed Surfaces, Shipped files — every claude project install writes
    `hooks/hooks.json`, whose one `PreToolUse` entry is the dispatch gate's, for the `Agent` tool
    alone, and whose entries run the install directory's `tools/devpro.sh` and
    `hooks/state-table-reminder.sh`, claude's one harness resource; ARCHITECTURE.md, Install, Hook
    registration.
  - Tier: integration, through the install verb as shipped.
  - Oracle: those SPEC.md statements — the gate as the one `PreToolUse` entry, and each command
    running a file the install directory holds.
  - Setup: the `shared_install` fixture, a claude project install. Nothing is faked. It reads one
    file and lists one directory, adding nothing measurable to the run.
  - It fails on:
    - today's code, whose `PreToolUse` holds the guardrail's group before the gate's;
    - the registration removed with the guardrail, so no `hooks/hooks.json` is written — no
      existing test reads that file, so this wrong implementation passes every test written today;
    - the guardrail's entry left registered once `guardrail.pl` is deleted, a named path that does
      not stand;
    - `guardrail.pl` left shipped once its entry is gone, a file in `hooks/` no command names;
    - the reminder's entry dropped with its script, as by deleting `resources/claude/hooks/` whole:
      the registration then runs no harness resource.
- Changes `test_a0lite_project_install_writes_its_plugin_folder`: its copied-name assertion, which
  names `guardrail.` and `profiler.ts`, and the `copied` set it reads, are replaced by one that
  reads the tree — no file below another harness's directory under the package's
  `harnesses/resources/` stands at the same relative path in the plugin folder. That is the form the
  opencode user-level test uses, and it needs no edit when a resource is added, removed or renamed;
  with both guardrail resources deleted, the `guardrail.` clause could not fail. Its
  `assert not (plugin_folder / "hooks").exists()` stays.
- `test_user_level_install_writes_the_agents_file_beside_the_plugin` is unchanged. Its
  `assert not (plugin / "hooks").exists()` (`tests/install/test_install.py:309`) already fails the
  wrong implementation this entry's CODE invites: a user-level install that writes the
  registration, whether `install` adds `hook_registration` without its user-level condition or the
  registration moves into `rendered_files`, which every install renders.

