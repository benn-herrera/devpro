# The agents file is the file the install names

An install and an uninstall act on the agents file the install names — the project's `AGENTS.md`,
the global agents file, or mage's `CLAUDE.md` in the plugin's directory — whatever it holds. The one
redirect devpro keeps is the `CLAUDE.md` redirect file `@AGENTS.md` it writes for claude in a
project. The profiler's directives digest covers the project's `AGENTS.md` whenever it stands.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**As it stands:**

```
refuses with nothing written a file with any other marker lines than one ordered pair. A
destination whose only content is one `@<path>` import is a redirect followed one hop, within the
directory that holds the destination, and never rewritten itself; a longer chain, or a redirect
target outside that directory, is refused with nothing written.
```

**Becomes:**

```
refuses with nothing written a file with any other marker lines than one ordered pair.
```

**As it stands:**

```
  The block never goes into a redirect file.
```

**Becomes:**

```
  The block never goes into the redirect file an install writes.
```

### [Uninstall](PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md)

**As it stands:**

```
  directory itself — save, where they sit inside the install directory (mage), the agents file the
  install writes there, the file a redirect there names, and its rolling backup, which stay, with the
  directories that hold them;
```

**Becomes:**

```
  directory itself — save, where they sit inside the install directory (mage), the agents file the
  install writes there and its rolling backup, which stay, with the directories that hold them;
```

**As it stands:**

```
  install, and under mage the `CLAUDE.md` in the plugin's directory, a redirect there followed as an
  install follows it. Only the block goes, its marker lines included: every other byte of the file
```

**Becomes:**

```
  install, and under mage the `CLAUDE.md` in the plugin's directory. Only the block goes, its marker
  lines included: every other byte of the file
```

**As it stands:**

```
directory is a symlink; where the agents file's marker lines are not one ordered pair, or a redirect
there is one Agents File refuses; and where it runs from the
```

**Becomes:**

```
directory is a symlink; where the agents file's marker lines are not one ordered pair; and where it
runs from the
```

## ARCHITECTURE delta

### [Agents File](PROJECT_DOCS/ARCHITECTURE/agents-file.md)

**As it stands:**

```
**Removal.** `checked_block_removal` plans the removal of the block from an agents file, a redirect
there followed one hop as `_followed` follows it: nothing where the file is absent or holds no marker
line, the `marker_span` refusal where its marker lines are not one ordered pair, and otherwise the
```

**Becomes:**

```
**Removal.** `checked_block_removal` plans the removal of the block from an agents file: nothing
where the file is absent or holds no marker line, the `marker_span` refusal where its marker lines
are not one ordered pair, and otherwise the
```

### [The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md)

**As it stands:**

```
set whatever stands when the stamp is taken, so the digest fingerprints state and not install history. A
`CLAUDE.md` beside it that names it is a redirect and carries no directive of its own, and the digest
omits it. The digest is sha256 over the sorted `(path, digest)` pairs, each file's digest sha256 of its
```

**Becomes:**

```
set whatever stands when the stamp is taken, so the digest fingerprints state and not install history.
The digest is sha256 over the sorted `(path, digest)` pairs, each file's digest sha256 of its
```

**As it stands:**

```
(`devpro/profiler/directives.py:133-134`), the plugin's TypeScript's where the stamp's `directives`
is null (`devpro/harnesses/resources/opencode/profiler.ts:715`) — a digest's absence the same `null`
```

**Becomes:**

```
(`write_manifest` in `devpro/profiler/directives.py`), the plugin's TypeScript's where the stamp's
`directives` is null (`writeManifest` in `devpro/harnesses/resources/opencode/profiler.ts`) — a
digest's absence the same `null`
```

## Code delta

### [Agents File](PROJECT_DOCS/SPEC/agents-file.md)

**CODE:** A removal: the code that follows a one-line `@<path>` agents file to the file it names
is deleted, so the install writes the agents file the install names, as the leaf now states.

- `devpro/install/agents_file.py`:
  - `_followed`, `_redirect_target` and `_refuse_second_hop` are deleted, and with them
    `import os`, whose one use is `_redirect_target`.
  - `checked_agents_file` reads the destination itself (`_read`) and writes the block there.
  - Its refusal "`<destination>` redirects to `<native>`, which may hold only the redirect" is
    deleted.
  - `_redirect` returns the path any `@<path>` file names. It is
    replaced by a predicate for the one supported redirect file: whether a text's only non-blank
    line, stripped, is `@AGENTS.md`. The predicate accepts exactly the texts
    `_redirect(native_text) == STANDARD_AGENTS_FILE` accepts today. The native-file check keeps its
    refusal and its message, and the native file is still written only where it is absent.
  - `AgentsFileWrite` loses its `destination` field, and `path` is the destination. `paths` is
    `path`, `backup`, and `native` where one is set.
  - `write_agents_file` loses its `via` suffix ("redirect … followed") on both log lines.
  - The module docstring loses its sentence "A destination whose only content is `@<path>` is
    followed one hop, within the directory that holds it." The `agents_file_destination` docstring
    loses "before any redirect there is followed".
- `devpro/install/install.py` changes nowhere.
- `devpro/__init__.py`: in the layout line for `agents_file.py`, "the marker span, redirects, and
  the rolling backup" becomes "the marker span, the redirect file, and the rolling backup".
- `devpro/definitions/skills/guide.py`, *Install refusals*: the bullet "An agents file is a
  redirect to another redirect, or to a file outside the directory that holds it: merge them into
  one file by hand." is deleted. The bullet about a project `CLAUDE.md` that holds anything but the
  one-line `@AGENTS.md` redirect stays.

**TEST:**

- Changed: `test_install_and_uninstall_refusals_write_nothing` (`tests/install/test_install.py`)
  gains a case. `REFUSAL_CASES` gains `hand-written-claude-md`, which runs under `install` only and
  is not added to `UNINSTALL_REFUSAL_CASES`.
  - Behavior: SPEC Agents File, "A file of that other name holding anything else is refused with
    nothing written."
  - Tier: integration, through the `install` verb.
  - Setup: a project holding `.claude/` and a `CLAUDE.md` holding `"@notes.md\n"`, a one-line
    import naming a file other than `AGENTS.md`, built by a case function like the existing ones. The install runs for real under the test's own `scratch_home`.
    Nothing is faked. The case reuses the test's fixture and adds one refused install run.
  - Oracle: the SPEC sentence. The case expects exit 2, one error naming the `CLAUDE.md` path, and
    the project and home snapshots unchanged.
  - Fails on: an implementation that deletes the native-file check along with `_redirect`, under
    which the install succeeds and leaves that `CLAUDE.md` in place beside a fresh `AGENTS.md`;
    and on a predicate that accepts any `@<path>`, which passes `@notes.md` as the redirect file.
- Unchanged, and covering the rest of the redirect file's rules:
  - `test_project_agents_file_holds_one_block_read_through_a_redirect` covers "created when
    absent".
  - `test_rerun_is_up_to_date_and_touches_nothing` reinstalls over the shared install's
    `@AGENTS.md`, so it covers "left alone when already present". It fails on a predicate too
    strict to accept the written `@AGENTS.md\n`.
- Obsolete: none. No install test writes an `@<path>` agents file. The search
  `git grep -n -E "[\"']@[A-Za-z./]" -- tests` returns only the two uninstall tests under the
  Uninstall entry below and the `@AGENTS.md` assertion in
  `test_project_agents_file_holds_one_block_read_through_a_redirect`.

### [Uninstall](PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md)

**CODE:** A removal: the code that follows and confines a redirect at the agents file is deleted,
so the uninstall removes the block from the agents file the install names, as the leaf now states.

- `devpro/install/agents_file.py`:
  - `_followed_leniently` is deleted.
  - `checked_block_removal` takes the agents file alone. It loses the `directory` keyword. It reads the file with `_lenient_text`. Where the file holds no
    marker line, it leaves the file as it is. Otherwise it reads the file with `_read` and removes
    the `marker_span`, as it does now.
  - `BlockRemoval` loses its `destination` field, and `paths` is `path` and `backup`. Its docstring
    loses "the destination it was reached through". The `checked_block_removal` docstring loses "a
    redirect there followed within `directory` as an install follows it".
- `devpro/install/uninstall.py`:
  - Both calls pass the file alone: `checked_block_removal(destination)` in
    `uninstall_for_harness`, and
    `checked_block_removal(scratch_directory / destination.relative_to(directory))` in
    `_uninstalled`.
  - `_agents_file` still returns the file and its directory. The directory picks the managed base
    and maps the file into the scratch copy. Its docstring loses "before any redirect there is
    followed".
  - `_uninstalled`'s keep set, `removal.paths` inside the install directory, now names the agents
    file and its backup: under mage, `CLAUDE.md` and `backup.CLAUDE.md`.
- `devpro/definitions/skills/guide.py`, *Uninstalling*: "save under mage the agents file the
  install writes there, the file a redirect there names, and that file's backup." becomes "save
  under mage the agents file the install writes there and its backup."

**TEST:**

- Deleted: `test_uninstall_refuses_an_agents_file_redirect_outside_the_project`, both its
  `absolute` and `relative` cases. It pins the refusal of a redirect target outside the project,
  and that refusal is removed.
- Deleted: `test_uninstall_removes_the_block_through_a_redirect`, which pins the removed follow.
- No new test. The remaining behavior keeps its coverage:
  - `test_mage_uninstall_keeps_the_agents_file_inside_the_plugin` asserts that the plugin
    directory holds exactly `CLAUDE.md` and `backup.CLAUDE.md` afterward. It fails on a keep set
    that drops either file.
  - `test_project_uninstall_removes_the_plugin_and_the_block` covers removal of the block from the
    agents file itself.
  - `test_uninstall_refuses_a_malformed_agents_file_and_removes_nothing` covers the remaining
    refusal.

### [The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md)

**CODE:** A fix. The leaf puts "the project root's `AGENTS.md`" in the directives digest. Both
captures leave out an `AGENTS.md` whose only non-blank line is `@<path>`. That exclusion rests on
the follow: `is_redirect`'s docstring reads it "as `devpro.install.agents_file` writes and follows
one". With the change, the digest covers the project root's `AGENTS.md` wherever it is a file, on
both captures.

- `devpro/profiler/directives.py`:
  - `is_redirect` and its use in `directive_files` are deleted, along with the `REDIRECT_PREFIX`
    import.
  - The comment above `AGENTS_FILE` changes "whenever it stands and is no redirect" to "whenever
    it stands".
  - The `directive_files` docstring loses its last sentence, which begins "An `AGENTS.md` that is a
    redirect".
- `devpro/harnesses/resources/opencode/profiler.ts`:
  - `REDIRECT_PREFIX`, `isRedirect` and the comments above each are deleted.
  - The `AGENTS.md` pair is pushed whenever the file reads, so the two captures still hash one byte
    string.
- `devpro/identity.py`: the comment above `REDIRECT_PREFIX` loses its clause about the directives
  digest.

**TEST:** none. No existing test is expected to break: no test reads the digest's file set. The
search `git grep -n -i -E "agents|directive|stamp" -- tests/profiler` returns nothing.
