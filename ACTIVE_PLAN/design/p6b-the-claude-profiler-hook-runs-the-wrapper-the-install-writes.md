# P6b The claude profiler hook runs the wrapper the install writes

Lifetime: shipped. No design entry to apply. SPEC and ARCHITECTURE already put the wrapper at the
install directory's `tools/devpro.sh`. The hook command and two ARCHITECTURE leaves are wrong, and
this package corrects them. Rating: mechanical.

Scope: `devpro/harnesses/claude.py` (`INSTALL_WRAPPER` and its comment, `_PROFILER_COMMAND`, the
`_AGENTS_PATH_RULE` comment's reference to `INSTALL_WRAPPER`), `tests/install/conftest.py`
(`_PROFILER_COMMAND`), `tests/install/test_staging.py` (one added case),
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`,
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-install-renders-and-copies.md`,
`devpro/profiler/hooks.py` (the `PROJECT_WRAPPERS` comment, `:42-46`, only). The constants in
`hooks.py` are not edited. Its `INSTALL_WRAPPER` (`:41`, `".claude/skills/devpro/tools/devpro.sh"`)
is relative to the project, not the plugin root, and is correct as it stands.

Facts it acts on:

- The plugin root is `.claude/skills/devpro/`. `command ls .claude/skills/devpro/.claude-plugin/`
  returns `plugin.json`, and `command ls .claude/skills/devpro/tools/` returns `devpro`, `devpro.sh`
  and `runner-snippets`. So `${CLAUDE_PLUGIN_ROOT}` is that directory, and the wrapper is at
  `${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh`.
- The installed hook names a path that does not exist. In `.claude/skills/devpro/hooks/hooks.json`,
  every `matcher "*"` profiler entry has the command
  `"${CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh" profiler capture claude`.
  `command ls .claude/skills/devpro/skills/devpro/tools/devpro.sh` returns `No such file or directory`.
  `grep -c 'CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json`
  returns `6`, one for each of the six profiler events (`claude.py`'s `_PROFILER_EVENTS`), and
  `grep -c 'CLAUDE_PLUGIN_ROOT}/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json` returns `0`.
- The wrapper the install writes is an executable file: `command ls -l
  .claude/skills/devpro/tools/devpro.sh` returns `-rwxrwxr-x@ 1 agent-user  agent-group  801 Nov 29
  21:34 .claude/skills/devpro/tools/devpro.sh`. `devpro/install/install.py:622` writes it with
  `mode=0o777`.
- The wrong path comes from `devpro/harnesses/claude.py:80`, `INSTALL_WRAPPER =
  "skills/devpro/tools/devpro.sh"`. It is used at `:87` in `_PROFILER_COMMAND`. It was introduced by
  commit `6bffe754` (B11), whose message quotes the same command.
- The comment above `:80` (`:76-79`) says that "the claude harness profile's `project_wrapper` is the
  same path". That is false. `devpro/harness.py:298` builds `project_wrapper` as
  `project_harness_dir / plugin_dir / WRAPPER`, which is `.claude/skills/devpro/tools/devpro.sh`.
  `INSTALL_WRAPPER` is that path with its `.claude/` removed, so it is relative to the harness
  directory, while `CLAUDE_PLUGIN_ROOT` is the plugin directory. The comment also says the module is
  "a literal" to keep the profiler's modules off the install's import path. That reason does not
  cover the install's own constant: `devpro/install/install_base.py:34` defines
  `WRAPPER = f"{TOOLS_DIR}/devpro.sh"` (`tools/devpro.sh`, relative to the plugin root), and
  `devpro/harness.py:31` already imports it (`from devpro.install.install_base import WRAPPER`).
  claude.py imports `devpro.harness`, so importing `WRAPPER` adds nothing to its import path. The fix:
  delete `INSTALL_WRAPPER` and its comment, and build `_PROFILER_COMMAND` from `install_base.WRAPPER`.
  The `_AGENTS_PATH_RULE` comment (`:34-38`) cites "`INSTALL_WRAPPER` below" at `:37`. Drop that
  clause with the constant, and keep the comment's own claim.
- `devpro/profiler/hooks.py:44-46` ends its reason with "as `INSTALL_WRAPPER`'s comment says of the
  claude one", which cites the `claude.py:76-79` comment this package deletes. The reason is already
  stated in place, so drop the clause. The sentence becomes: "Literals, not derived:
  `Harness.project_wrapper` renders the same paths, but importing a profile here would put the
  definitions on the capture's import path."
- The record that settles the right path:
  - SPEC `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md:58` ("`tools/devpro.sh`, the
    wrapper") and `:175` ("that install directory's `tools/devpro.sh profiler capture claude`")
  - SPEC `PROJECT_DOCS/SPEC/deployed-surfaces/installed-tree.md:43` ("the installation's wrapper sits
    in the install directory's `tools/`")
  - ARCHITECTURE `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:12` and `:68` (the wrapper
    `tools/devpro.sh`)
- Stale ARCHITECTURE text in scope:
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md:6-7` gives the command as
    `"${CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh" profiler capture claude`
    (`claude.INSTALL_WRAPPER`). It becomes `"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler capture
    claude`, and the citation becomes `install_base.WRAPPER`.
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-install-renders-and-copies.md:6` says "writes the
    wrapper at `skills/devpro/tools/devpro.sh`". That path is relative to the harness directory and
    is the same misreading the code made. Replace the clause "writes the wrapper at
    `skills/devpro/tools/devpro.sh`." with "writes the wrapper at the install directory's
    `tools/devpro.sh`."
  - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/one-path-to-the-capture.md:4-6` is accurate and is
    not edited.
- The reference search: `git grep -n 'INSTALL_WRAPPER\|skills/devpro/tools/devpro.sh\|project_wrapper'`
  (ran) returns these referencing files:
  - `devpro/harnesses/claude.py` (`:37`, `:78-80`, `:87`): in scope.
  - `tests/install/conftest.py:189` (`_PROFILER_COMMAND`, the old string): in scope. Its consumer is
    `tests/install/test_staging.py:35,105`.
  - `wiring.md:6-7` and `the-install-renders-and-copies.md:6`: in scope.
  - `one-path-to-the-capture.md:4-5` (`hooks.INSTALL_WRAPPER`, the project-relative path, correct):
    not edited.
  - `devpro/profiler/hooks.py:45`: the comment clause that cites `claude.py`'s comment. In scope,
    as the hooks.py fact above states.
  - `devpro/profiler/hooks.py:41,48,65`: hooks' own constant, correct, not edited.
  - `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md:41,43`, `devpro/harness.py:295`,
    `devpro/render.py:181`, `devpro/vocabulary.py:124,127`,
    `devpro/harnesses/resources/opencode/index.ts:50`,
    `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-stand-in-models-the-api-s-real-semantics.md:3`,
    `tests/render/test_render_refusals.py:158,163` and `tests/test_opencode_entry.py:574-575`: all of
    these are `project_wrapper`, which is project-relative and correct. Not edited.

  `git grep -ln 'CLAUDE_PLUGIN_ROOT'` (ran) also returns
  `PROJECT_DOCS/ARCHITECTURE/install/guardrail-hook.md` (the guardrail's script path, correct) and
  `ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md`. Neither names the wrapper. Under `devtools`,
  `git grep -n 'tools/devpro.sh' -- devtools` returns nothing.
- The effect: `command ls -la .devpro-temp/.profiler-claude/` returns only `s1.jsonl`, dated Nov 26.
  The live claude session made dozens of tool calls and wrote no record. The hook is `async`, and the
  comment at `claude.py:84-86` says why a missing wrapper blocks nothing, so the failure is silent.
- `.claude/` is untracked (`git check-ignore -v .claude/skills/devpro/hooks/hooks.json` returns
  `.gitignore:26:.claude/`). The reinstall step changes no tracked file, so the closing commit
  carries the source, the tests and the two leaves only.

Tests:

- Order: add the case first. `just test devpro tests/install/test_staging.py` must fail on it,
  naming `<plugin>/skills/devpro/tools/devpro.sh`. Only then apply the fix. (`test.sh` narrows the
  `devpro` surface to a path under `tests`, so this runs the case.)
- `tests/install/conftest.py:189` becomes
  `'"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler capture claude'`. The test that consumes it,
  `test_the_claude_registration_carries_the_profiler_on_every_event_it_captures`, keeps pinning the
  whole entry (`async`, `timeout`).
- The added case in `tests/install/test_staging.py` runs over a real `_definition_install` into
  `tmp_path`. For each of `_PROFILER_EVENTS`, it takes the profiler entry's command from the installed
  `hooks/hooks.json`, replaces `${CLAUDE_PLUGIN_ROOT}` with the installed plugin directory
  (`_claude_plugin(root)`), splits the command shell-wise, and asserts that its first word is an
  executable file in the installed tree.
- The defect the added case fails on: the profiler hook command, resolved against the plugin root,
  names a wrapper path the install does not write. At HEAD it fails on
  `<plugin>/skills/devpro/tools/devpro.sh`. It compares against the files the install wrote, not
  against a string.

Done-line:

- `just test devpro` passes (exit 0). Its `tests` directory holds `tests/install/` and
  `tests/profiler/`, and `devtools/scripts/test.sh` has no `install` surface.
- `just test docs` reports `broken: 0` and no orphan.

Reinstall step, after both runs pass: run `just agents`. Then
`grep -c 'CLAUDE_PLUGIN_ROOT}/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json` returns `6`,
and `grep -c 'CLAUDE_PLUGIN_ROOT}/skills/devpro/tools/devpro.sh' .claude/skills/devpro/hooks/hooks.json`
returns `0`. The report gives both counts. P7's precondition carries the observation of the live
store.

