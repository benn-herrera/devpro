# Post-plan review — the guardrail hook is removed

Reviewers: `devpro:python-coder` (code and tests), `devpro:architect` (structure and the project
documents' claims about the code), `devpro:prompt-engineer` (rendered definitions and the project
documents), `devpro:typescript-coder` (the opencode plugin entry), `devpro:tech-writer`
(`README.md`). Each read the project documents and the active design, not the plan, over
`git diff 7935a32e..2d258d4d`. Severity: `important` (a defect the change adds), `pre_existing`,
`nit`.

The change does what the design states. No rendered definition under any harness names a
guardrail, a refused call, the probe, `perl` or an edit-tools rule; claude's `hooks/hooks.json`
holds the dispatch gate, the plan-state reminder and the profiler's entries, written on project
installs only; an upgrade from an install holding `guardrail.pl` removes it; the kbase skill's
entry file states the `.index/` rule on every route. `Harness.hook_registration` is shaped and
filled like the harness's other files, and the project-only condition has one home
(`install.py:511-513`). All 43 design pairs have landed.

## G1 — The hook registration's ownership marker has one carrier

- **`pre_existing`, made fragile by this change** (python-coder, architect). SPEC
  `deployed-surfaces/installed-tree.md` names `no readable script at` as the ownership marker of
  `hooks/hooks.json`, and `devpro/profiler/directives.py:72` reads it. Only the reminder's report text
  (`devpro/harnesses/claude.py:63`) now puts the phrase in the file; the guardrail's report was the
  other carrier. `_REGISTRATION_MARKER` (`claude.py:96`) is a separate literal of the same phrase, and
  no test reads the registration's `marker`. Rewording the reminder's report drops the marker and
  `hooks.json` silently leaves the directives digest. Fix: build the report from
  `_REGISTRATION_MARKER`, and assert in
  `test_claude_project_install_registers_the_hook_scripts_it_ships` that the installed text holds
  the profile's `hook_registration.marker`.
- **`nit`** (python-coder, architect). The comment at `claude.py:57-62` justifies the readable-script
  guard by an interpreter's exit 2, which was `perl`'s; `bash` exits 127 or 126, and the one command
  left is a `PostToolUse` hook that blocks nothing. The guard's present purpose is that its report
  carries the marker. `_hook_command` now has one caller, and its comment still says "each command
  built here". The comment at `claude.py:95` states the report-to-marker link the code does not make.

## G2 — `bridge.ts` carries no `!INSTALLED!` header

- **`important`** (architect). D1 made ARCHITECTURE `banner.md:19` say each harness resource carries
  its own `!INSTALLED!` header, and added `bridge.ts` to SPEC's resource list
  (`deployed-surfaces/shipped-files.md:106`). SPEC requires the header (`installed-tree.md:29-31`,
  `shipped-files.md:109-110`); `devpro/harnesses/resources/opencode/bridge.ts:1-7` has none, so the
  directives digest (`directives.py:46-72`) leaves an installed `bridge.ts` out. The file is the side
  out of date: SPEC's rule predates it (`e9857fcd`, the file `686dad52`). Fix: `bridge.ts` gains the
  header line its sibling resources carry.
- **`pre_existing`** (architect). ARCHITECTURE `recipes.md:61`, edited by D1, lists the type-checked
  files without `bridge.ts`; `tsconfig.json:12` covers every `opencode/*.ts`.

## G3 — What a user-level install delivers is stated in many places, and two of them are false

- **`pre_existing`** (architect). ARCHITECTURE `harness-profiler/the-skill.md:9-11` says a user-level
  install copies no resource and holds only "the committed wrapper or the absence"; under opencode it
  copies the plugin entry, and every install writes `tools/devpro.sh`.
- **`pre_existing`** (architect). ARCHITECTURE `install/install-entry.md:38-40`, edited by D1, never
  says it describes a user-level install, and says that install "skips the packages" where the
  devpro tools package is still written.
- **`pre_existing`** (prompt-engineer, architect). The user-level delivery rule's home is SPEC
  *Install destination*; it is restated in `shipped-files.md` (three times), `plugins.md:53-55`,
  ARCHITECTURE `renders-and-copies.md` (twice), `install-entry.md` and `opencode-entry.md`. This
  change needed a design pair for each copy. Fix: keep the statement in Install destination and cite
  it elsewhere.

## G4 — The reminder sentence's "one home" contradicts CONVENTIONS

- **`pre_existing`** (prompt-engineer, architect). ARCHITECTURE `install/hook-registration.md:19-21`
  says a wording change to the plan-state reminder sentence is the script's alone, and SPEC
  `shipped-files.md:253-254` calls the script the sentence's one home; CONVENTIONS *A sentence two
  resources carry is one text* says opencode's `index.ts` carries the same sentence, and it does
  (`index.ts:98-100`). An agent following ARCHITECTURE changes the claude script and leaves
  opencode's copy. Fix: ARCHITECTURE cites the CONVENTIONS rule; SPEC drops ", which is its one
  home".

## G5 — The opencode plugin entry's capture

- **`pre_existing`** (typescript-coder). `index.ts:167`: `import(profilerPath)` is untyped, so
  `.default.setup(ctx)` is unchecked and a rename of the capture's export or `setup` fails every
  project install at load with `tsc` passing. Fix: a type-only annotation,
  `typeof import("./profiler")`.
- **`pre_existing`** (typescript-coder). Where the capture's import or `setup` rejects, the entry's
  `setup` rejects before the reminder, the transforms and the watcher register; the comment at
  `index.ts:169` and ARCHITECTURE *Opencode entry* say the reminder is registered on every install.
  Catching the failure would leave dispatches ungated, since the dispatch gate is in the capture
  (`profiler.ts:801-809`). Fix: ARCHITECTURE states the disposition the code has — a capture that
  fails to load fails the plugin — and the comment says so.
- **`pre_existing`** (typescript-coder). `index.ts:3-9` and `:165-166` describe the capture as a
  recorder only; on a project install the same load installs the dispatch gate and the bridge.
  `profiler.ts:55-62` gives the entry's reason for reading the plugin id synchronously, which does
  not hold for the capture. Fix: both comments say what is true.

## G6 — Small text and test nits

- **`nit`** (prompt-engineer, architect). D1's deletion at SPEC `write-safety.md:51-52` took the
  blank line, merging two paragraphs. Fix: restore it.
- **`pre_existing`** (architect). `harness_files`' docstring (`devpro/harness.py:285-289`) says it
  covers every file the harness renders and leaves out `hook_registration`.
- **`nit`** (python-coder). `tests/install/test_install.py:341,347` spell `.config/opencode` paths
  that `USER_HARNESS_DIRS` and `USER_PLUGIN_DIRS` hold, and `:346`, `:530` spell
  `PACKAGE_ROOT / "harnesses" / "resources"`, whose home is `install.HARNESS_RESOURCES_SOURCE`.
- **`nit`** (prompt-engineer). `ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md` §4 plans a codex guardrail
  port, and `ROADMAP.md:30` links it as the codex ticket's research;
  `ROADMAP_DESIGNS/PROCESS_NOPES_TO_PRINCIPLES.md:206` lists the edit-tools rule. Fix: one dated line
  in each stating devpro no longer ships them.

## For the user

- **The `.index/` rule reaches only sessions that load the kbase skill** (prompt-engineer). The
  claude guardrail refused an unscoped recursive search of `kb-root/` in every session of a kbase
  install; now a session that never loads kbase, such as a coder running `grep -rn` from the project
  root, has no text placing `.index/` off limits. Where that text lives beyond the kbase skill is not
  settled by the design or the record.

## Not taken

- **`mypy` does not cover `tests/`** (python-coder): the `lint` recipe's scope, unrelated to this
  change.
- **The README's last heading reads "Acknowledgments"** (tech-writer): unrelated to this change.
