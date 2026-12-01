# S2 The development skill becomes a definition package

Lifetime: shipped. Rating: expert.

Applies these pairs:

- [Rendering](../ACTIVE_DESIGN.md#rendering-1): its one pair.
- [Structural rules](../ACTIVE_DESIGN.md#structural-rules): both pairs.
- [Subsystem Map](../ACTIVE_DESIGN.md#subsystem-map): all three.
- [The package lifetime scale](../ACTIVE_DESIGN.md#the-package-lifetime-scale): its one pair.

After this package lands, the deltas-applied run reports `landed: 34`.

Scope:

- The skill package:
  - `devpro/definitions/skills/development.py` is removed. It becomes
    `devpro/definitions/skills/development/`: `__init__.py`, `skill.py`, and one module per
    reference file. The nine reference files are `new_project.py`, `project_documents.py`,
    `project_setup.py`, `adopting.py`, `release.py`, `design.py`, `intermittent_drives.py`,
    `periodic_review.py` and `post_plan_review.py`.
  - `devpro/definitions/__init__.py`: `discover` and the module docstring.
- The checks:
  - `devpro/render.py`: `generated_text`.
  - `tests/_structure.py`: `definition_paths`, `check_source` and `_folder_kind_violations`.
  - `tests/render/conftest.py`: `_source_definitions`, `_definition_sources`, and the join-site
    key at :401.
  - `tests/render/test_structural_rules.py:294-318`, the term test.
  - `tests/test_clause_groups.py:274,374`.
  - `devtools/clause_join_sites.py`, where it reads definition modules.
  - `tests/profiler/test_runners.py:6`.
- Docs:
  - The four leaves the pairs name.
  - `ROADMAP.md:50`, a path citation.
  - `PROJECT_DOCS/CONVENTIONS/adding-definitions/where-it-goes.md`, carried by the plan: after
    "Definitions that ship together share one group module." add "A skill whose files outgrow one
    module is a definition package instead (ARCHITECTURE.md, Rendering, Structural rules)."

Facts:

- **Discovery cannot take a package today.** `devpro/definitions/__init__.py:46-59` walks with
  `pkgutil.walk_packages` and keeps `not is_pkg` names only, so the package itself is skipped and
  each submodule is imported as a definition module. A submodule without `DEFINITIONS` is refused
  by `definitions_of` (:37-43). The change: a package whose `__init__` defines `DEFINITIONS` is one
  definition source, and its submodules are not walked.
- **The structure walk.** `definition_paths` (`tests/_structure.py:51-55`) globs every `*.py`, so
  it already reaches the package's files. Three changes are needed:
  - `check_source` admits an f-string or `body=` name only when the module itself defines it, and
    must also admit a name imported from a sibling module of the package.
  - `_folder_kind_violations` reads `path.parent.name`. For `development/__init__.py` that is
    `development`, which maps to no kind. It must read the package's folder, `skills`.
  - A reference module holds no `DEFINITIONS`, and that is legal.
- **The prose check.** `_source_definitions` (`tests/render/conftest.py:442-460`) `exec`s one
  file's source with `__name__` set and no package, so relative imports fail. It reads
  `namespace["DEFINITIONS"]`, which a reference module lacks. The change renders the package as
  one definition. In its sentinel render, the `clauses` constants and functions and each module's
  private constants stand as sentinels, and the bodies render as written (Structural rules, second
  pair).
- **The banner.** `devpro/render.py:90-94` `generated_text` builds `<dotted path>.py`. For the
  package that would name a nonexistent `devpro/definitions/skills/development.py`. A package's
  banner names its directory, `devpro/definitions/skills/development/`, so the banner still says
  where the file was rendered from (SPEC Deployed Surfaces, Installed tree).
- **The term test.** `tests/render/test_structural_rules.py:297` parses `development.py` alone and
  scans only `body=` keywords. It now reads every module of the package and scans bodies and
  module-level string constants other than the terms' own (Subsystem Map, third pair).
- **These `development.py` line cites predate P5's edit** to the *Plan status* bullet, which adds
  lines below :270. S2 re-takes every cite below :270 by `grep -n` on the quoted text before acting
  on it.
- **The move.** The terms (`development.py:14-37`) and the `SKILL.md` body (:47-474) go to
  `skill.py`. Each `SkillFile` body (:475-985; the `path=` lines at :476, 516, 690, 708, 739, 790,
  828, 898 and 945) goes to its module unchanged, with `from .skill import` for the terms it uses.
  `__init__.py` builds `DEFINITIONS` from them.
- **Reference search.** `git grep -n "skills/development\|skills\.development\|development\.py" -- ':!PROJECT_DOCS' ':!ACTIVE_DESIGN.md'`
  returns, besides the `skills/development/scripts` install paths (unaffected),
  `tests/profiler/test_runners.py:6`, `tests/render/conftest.py:401`,
  `tests/render/test_structural_rules.py:297,314` and `ROADMAP.md:50`.
- **The render must not move.** Before editing, run `just render`, then `just render-diff`, and
  write that output to `.devpro-temp/S2-render-diff-before.log` as the record of the differences
  already present. After the move, the same two runs show no new
  difference other than the development skill's banner lines.

Tests pinning it:

- `tests/render/test_structural_rules.py:288-318`.
- `tests/render/test_prose.py` (through `tests/render/conftest.py`).
- `tests/test_clause_groups.py`.
- `tests/profiler/test_runners.py`.
- The structural tests' fixtures in `tests/render/`.

Tests added: in `tests/render/test_structural_rules.py`, beside
`test_check_structure_holds_a_definition_module_to_its_folder` (:423), which builds its fixture
under `tmp_path`, a test that writes a definition package at `tmp_path / "skills" / "pkg"`. It
holds `__init__.py`, `skill.py` and `design.py`, and asserts:

- `check_structure` passes `design.py` interpolating a name imported from `skill.py`;
- it passes `__init__.py` declaring `Kind.SKILL`;
- it flags `design.py` when it imports from `__init__.py` instead. The defect it fails on: the walk rejects a sibling-imported name, or admits an import
from outside the package's one-way shape.

Done-line: `just render` then `just render-diff` (0.7s and 0.3s); `just test devpro` (about 120s);
`just test dupe_sweep` (under 1s); `just lint` (2.3s); `just check-wheel` (4.9s);
`just dev-check-design-deltas-applied` (`landed: 34`, under 1s); `just check-links` (under 1s);
`just dev-check-roadmap`.

