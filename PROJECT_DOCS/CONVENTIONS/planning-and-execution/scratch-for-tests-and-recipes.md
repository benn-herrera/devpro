# Scratch for tests and recipes

Anything that renders or installs in a test or a recipe runs under a scratch `HOME`, or it reads the
operator's devpro settings file: the install's target resolution compares the target with
`Path.home()`, and the CLI reads the default settings file under it. A recipe that runs devpro sets
`HOME` or passes `--config-file` itself.

A test run writes its cache under the scratch directory, not the project root:
`[tool.pytest.ini_options]`'s `cache_dir` sits under `.devpro-temp/`, so `just test` leaves no
`.pytest_cache` at the root.

A test run's temporary directories sit under it too: `just test` and `just test-slow` both point `TMPDIR` at
`.devpro-temp/tmp/`, the justfile's `TEST_TMPDIR`, where `tmp_path`'s root, `tempfile`'s directories and the bun tests' scratch
are made, one directory per run or per call.

A package's scratch under `.devpro-temp/` is the session's to delete when the plan lands. This is a
practice the session keeps, not a control a tool enforces.
