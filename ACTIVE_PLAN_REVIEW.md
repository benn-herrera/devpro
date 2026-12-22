# Post-plan review — project-scoped agents file, `uninstall`, undice to stdout

Reviewers: `devpro:python-coder` (Python under `devpro/` and `tests/`), `devpro:architect` (install and
uninstall structure; the applied SPEC and ARCHITECTURE passages as claims about the code),
`devpro:prompt-engineer` (the rendered guide and docdicer skill, the applied project-document passages,
the B1 to B3 corrections). Range reviewed: `4b417e22..0ba59021`. `just test` and `just lint` pass at
`0ba59021`.

Findings are grouped by root cause. Each names its evidence; the source reviews are
`.devpro-temp/P5-review-python-coder.md`, `.devpro-temp/P5-review-architect.md` and
`.devpro-temp/P5-review-prompt-engineer.md`.

## R1 — The uninstall judges a shared block's standing trees at TARGET, not at the block's project (Critical)

`devpro/install/uninstall.py:80-90` resolves every harness from TARGET and counts as standing only the
trees found there. `uninstall <project>/.claude` resolves opencode to `<project>/.claude/.opencode`
(`devpro/install/install_target.py:165-169`), so the real tree at `<project>/.opencode` is never seen and
the project's shared `AGENTS.md` block is stripped while that tree stands. `--subdir` reaches the same
branch (`install_target.py:160-161`). SPEC `deployed-surfaces/uninstall.md:25-27` ("A block that an
installed tree of another harness, left standing after the run, keeps in the same file … stays with that
tree") and ARCHITECTURE `install/uninstall.md:26-28` state the intended behavior; the code misses it. No
test covers it: every uninstall test targets `<copy>`, `<scratch_home>` or `<skills>`. A test running
`uninstall <copy>/.claude` beside an opencode tree fails on the current code.

## R2 — The no-marker branch of `checked_block_removal` follows a redirect unconfined (Warning)

`devpro/install/agents_file.py:257-265` and `:290-292`: where the agents file holds no marker line, the
redirect is followed through `_followed_leniently` without the outside-the-directory and one-hop checks
`_followed` makes. A project `AGENTS.md` reading `@/abs/path/AGENTS.md` whose target holds no marker
makes `uninstall` and `uninstall --dry-run` exit 1 with `fatal: ValueError: … is not in the subpath of …`
at `devpro/install/uninstall.py:113` (python-coder probe, `.devpro-temp/P5-python-probe.sh`); a relative
`@../x` becomes a managed `../…` path. This contradicts ARCHITECTURE `agents-file.md:40-41` and SPEC
Uninstall's "a redirect there followed as an install follows it". No uninstall test puts a redirect in the
agents file, so a removal that never follows `@notes.md` also passes every test.

## R3 — The uninstall's inherited refusals speak the install's words (Warning)

Under `devpro uninstall`, `_refuse_symlinked_install_directory` (`devpro/install/install.py:397-405`)
prints "install refuses '<root>' … remove the link, then re-install", and `require_existing_target`
(`devpro/install/install_target.py:84`) calls TARGET an "install target". An operator uninstalling is told
to re-install. `run_preflighted` already takes the verb for its header; these two do not.

## R4 — The install–uninstall seam: private imports and repeated decisions (Warning)

- `devpro/install/uninstall.py:18-26` imports six underscore-private names from `install.py`
  (`_every_entry_below`, `_installs_agents_file`, `_is_our_harness_file`,
  `_is_project_install_of_a_nested_plugin`, `_refuse_symlinked_install_directory`, `_replaced`). The
  design's Code delta said they are "made public or moved where both modules import them";
  `install_base.py`'s stated job is holding what the install modules share.
- Which agents file an install writes is decided in three places: `install.py:569-573`,
  `install.py:676-681`, `uninstall.py:46-57`.
- Whether a plugin is installed in a directory is decided twice: `uninstall.py:63-69`,
  `install.py:467-471`.
- `uninstall.py:64` recomputes what `_install_directory` (`:43`) computes.
- ARCHITECTURE `install/uninstall.md` says the uninstall resolves only the harness `--harness` names; the
  code resolves every harness and filters after. Whichever the R1 fix leaves true, the leaf states it.
- The subsystem map's imports sentence for `uninstall.py` omits `devpro/preflight.py`.

## R5 — Uninstall behavior with no test (Note)

`uninstall --subdir` is tested only through its refusal (`tests/install/test_install.py:189`,
`UNINSTALL_REFUSAL_CASES`): resolving with `subdir=None` at `uninstall.py:81` reports "not installed",
exits 0, and passes every test.

## R6 — Project documents and guide text state removed mechanisms as absent, or cite them (Warning)

The standard: a removed mechanism leaves no statement that it is absent, and text never bans behavior
nothing in the code or documents suggests.

- Dangling references: `PROJECT_DOCS/ARCHITECTURE/recipes.md:13` and
  `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md:20` cite "(Agents File, Placement)", a
  section the design deleted; the second also says "because the render's scratch home holds no global
  block". `check-links` does not read prose section references.
- `PROJECT_DOCS/SPEC/agents-file.md`: "A user-level install leaves a project's copy in place, and that
  project's next install is refused…" — Install destination already states the refusal.
- `devpro/definitions/skills/guide.py`, *Global setup*: "A project installed before the user-level install
  keeps its plugin and its `AGENTS.md` block."
- `PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md` (c83f51af): "what sits beside it in `Mage/Skills/` …
  stays as it is" and "It is outside the install directory, so no install writes or removes it."; and
  (1e26a9cd's neighbor) "— the retired docdicer set's is such a line —".
- `PROJECT_DOCS/ARCHITECTURE/agents-file.md`: "…so no conflict arises." — "conflict" no longer refers to
  anything.

## R7 — Guide and SPEC text that misstates or omits current behavior (Warning)

- `guide.py`, *Uninstalling*: the plugin directory goes "whole, whatever is in it", then "Under mage that
  agents file sits in the plugin directory, and it stays there." Two statements about one directory.
- `guide.py`, *Agents missing or doubled*, the claude shadowing paragraph ends "Remove the user-level
  plugin, or work from it alone." — the refusal bullet now gives the remedy as
  `devpro uninstall ~ --harness=claude`.
- `guide.py`, the `references/using.md` body states the landing commit deleting the `ACTIVE_*` files
  twice (around `:410` and `:544`).
- `PROJECT_DOCS/SPEC/deployed-surfaces/uninstall.md` omits two refusals the uninstall inherits: a target
  inside the package source, and the redirect refusals.
- `PROJECT_DOCS/SPEC/guide-and-readme.md`, the mage bullet, requires the guide to cover the legacy
  `~/Mage/Skills/kbase/` directory, "so it is removed once"; no install removes it (Plugins) and the guide
  does not cover it. Which side changes is the user's decision.

## R8 — Repo Layout's `tests/` entry is a second view of the file tree (Note)

`PROJECT_DOCS/ARCHITECTURE/repo-layout.md`'s `tests/` entry (0ba59021) lists files one by one; it matches
the tree today, and no check holds it to the tree.

## Noted, no change

- The stream-write lint exempts all of `devpro/dicing/textfile.py` for `write_stdout`
  (`devtools/scripts/_lint-stream-writes.sh:14`); the file is small, and a module of its own is warranted
  only if it grows.
- Under mage the uninstall logs `removed everything below <dir> but its agents file` where the design
  gave `removed <install-dir>`; the line states what happened.

## Outside this plan

- No tool checks prose section references such as "(Agents File, Placement)"; the delta application's
  doc-set search leaves that to a model. A `check-links` or `check-tree` mode would carry it.
