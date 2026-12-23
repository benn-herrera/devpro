# [Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**CODE:** The opencode bridge carries the installed banner every harness resource carries.

- `devpro/harnesses/resources/opencode/bridge.ts` gains two lines at its top, before its first
  comment line, in the form its siblings `index.ts` and `profiler.ts` open with:

  ```
  // !INSTALLED! from devpro/harnesses/resources/opencode/bridge.ts — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
  //
  ```

  The rest of the file is unchanged.
- Rendered result: under opencode the installed `bridge.ts` gains those two lines. Under every
  harness the installed tool tree's copy of the file gains them too.

**TEST:**

- New `test_every_harness_resource_carries_its_installed_banner` in
  `tests/install/test_install.py`.
  - Steps: for each harness directory in the package's resource tree,
    `PACKAGE_ROOT / install.HARNESS_RESOURCES_SOURCE`, list the sources
    `install.harness_resource_copies` gives for that harness. Use any root: only the sources are
    read. For each source, assert that one of its first ten lines (the test's own `10`, SPEC.md
    Shipped files' count, not `directives.BANNER_LINES`) matches `identity.INSTALLED_BANNER` and
    names the source's path relative to `PACKAGE_ROOT.parent`.
  - Behavior: SPEC.md, Deployed Surfaces, Shipped files: every harness resource carries an installed
    banner, `!INSTALLED! … devpro`, in its first ten lines as shipped. Installed tree: an installed
    banner names the source file it was copied from.
  - Tier: unit, over the package's resource tree. An install copies each file byte-verbatim (SPEC.md,
    Installed tree), so running one would add run time and nothing to check, and reading the tree
    reaches every harness's resources, where an install reaches one harness's.
  - Oracle: SPEC's banner form and its statement that a banner names its source. The expected path
    is the source's path relative to `PACKAGE_ROOT.parent`, never copied from the file's text.
  - Setup: no install and no fixture. Nothing is faked. It reads the resource files, adding nothing
    measurable to the run.
  - It fails on:
    - today's `bridge.ts`, which carries no banner, so the directives digest leaves an installed
      `bridge.ts` out;
    - a resource whose banner was copied unchanged from a sibling, naming the sibling's path;
    - a banner pushed below line ten, as by a header comment written above it.
- No existing test becomes obsolete or changes.
