# [Opencode entry](../../PROJECT_DOCS/ARCHITECTURE/install/opencode-entry.md)

**CODE:** The opencode plugin entry no longer runs a guardrail, and a user-level install copies the
entry alone.

- `devpro/harnesses/resources/opencode/guardrail.ts` is deleted.
- `devpro/install/install.py`:
  - `GUARDRAIL_RESOURCE` and its docstring are deleted.
  - `_resource_copies`: a user-level install copies the harness's `entry_resource` alone; its
    docstring drops the guardrail resource.
  - `git grep -n -E 'GUARDRAIL_RESOURCE|_resource_copies\(' -- devpro tests devtools` returns
    `devpro/install/install.py:240` (`harness_resource_copies`), `:377`, `:382`, `:388`, `:392` and
    `:558`. After the change `GUARDRAIL_RESOURCE` is in none of them.
- `devpro/harnesses/resources/opencode/index.ts`:
  - `guardrailPath` goes, and so does the `setup` line that imports `guardrail.ts` and awaits its
    `setup`, with the comment above it.
  - The header comment drops "runs the guardrail beside it where one is installed".
  - The comment on the capture's import, which opens "Nor", is reworded to stand alone: a
    user-level install ships no capture, which writes its records into the project's
    `.devpro-temp/`, so the entry runs it only where it stands.
- `devpro/harnesses/resources/opencode/profiler.ts`: the comment above `pluginId` reads "as
  `index.ts` and this file take it" in place of "as `guardrail.ts` and this file take it".
- `git grep -n -i guardrail -- devpro/harnesses/resources/opencode ':!*guardrail.ts'` returns
  `index.ts:6`, `index.ts:47`, `index.ts:166`, `index.ts:168` and `profiler.ts:55`, and nothing
  after the change.

**TEST:**

- New `test_opencode_user_level_install_copies_its_entry_alone` in `tests/install/test_install.py`.
  - Steps: make `<HOME>/.config/opencode`, run `install <HOME> --harness=opencode`, and list the
    files below the package's `harnesses/resources/opencode/` (`PACKAGE_ROOT`). Assert that the
    ones standing at the same relative path in the user-level plugin directory are exactly
    `{opencode.HARNESS.entry_resource}`.
  - Behavior: SPEC.md, Deployed Surfaces, Install destination — under opencode a user-level install
    writes the plugin entry, and the capture `profiler.ts` is not copied; Shipped files — it
    delivers, under opencode, the plugin entry and no other package.
  - Tier: integration, through the install verb as shipped.
  - Oracle: SPEC.md's statement that the entry alone is copied; the candidates read from the
    package's resource tree and the entry's name from the harness profile, neither copied into the
    test.
  - Setup: the autouse `scratch_home` and one user-level install, as
    `test_user_level_install_writes_the_agents_file_beside_the_plugin` runs one for claude. Nothing
    is faked. It cannot use `shared_install`, a claude project install. It adds one install's run
    time.
  - It fails on:
    - today's code, which copies `guardrail.ts` beside the entry — only while `guardrail.ts` ships:
      once it is deleted, a filter still naming `GUARDRAIL_RESOURCE` matches nothing and this test
      passes, and it is the CODE part's reference search that finds that leftover;
    - `_resource_copies` with its user-level filter dropped, which copies `profiler.ts` and
      `bridge.ts` too — no existing test reads an opencode user-level install's copies;
    - a filter that drops the entry along with the guardrail resource.
- The plugin entry's own edit keeps no behavior of the guardrail's for a test to show; `just
  lint`'s type check over the opencode resources covers it.

