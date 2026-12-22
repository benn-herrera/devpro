# Post-plan review — the agents file is the file the install names

Reviewers: `devpro:python-coder` (Python under `devpro/` and `tests/`), `devpro:typescript-coder` (the opencode
capture's `profiler.ts`), `devpro:architect` (install and uninstall structure; the applied SPEC and
ARCHITECTURE passages as claims about the code), `devpro:prompt-engineer` (the rendered guide and the applied
project-document passages). Range reviewed: `44b62857..ffd3f7e4`. `just test` and `just lint` pass there.
Every reviewer finds the removal complete: no follow, confinement or second-hop refusal remains in code,
documents, the guide or tests, and no test pins its absence. The source reviews are
`.devpro-temp/P3b-review-python-coder.md`, `.devpro-temp/P3b-review-typescript-coder.md`,
`.devpro-temp/P3b-review-architect.md` and `.devpro-temp/P3b-review-prompt-engineer.md`.

## R1 — The agents-file paths are learned by running the whole check on the real tree (Warning)

`AgentsFileWrite.paths` (`devpro/install/agents_file.py:131-133`) and `BlockRemoval.paths` (`:237-239`) are
now fixed by the directory and the harness alone: every path is set before the file is read. The preflights
still run the whole check against the real tree only to take `.paths` — `checked_agents_file` at
`devpro/install/install.py:697-699`, `checked_block_removal` at `devpro/install/uninstall.py:119-120` — and
run it again in the scratch copy (`install.py:594`, `uninstall.py:154`). The follow was what made the paths
depend on the file's content. One decision, "which paths does the agents-file write touch", is made by
running a check. `PROJECT_DOCS/ARCHITECTURE/agents-file.md:35-36` and
`PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:134-136` name the paths as those of the
`checked_agents_file` call. Whether running each check once, in the scratch copy, changes which refusal the
operator sees first is to be established.

## R2 — SPEC Agents File keeps a sentence that forbids a write nothing proposes (Note)

`PROJECT_DOCS/SPEC/agents-file.md:24`: "The block never goes into the redirect file an install writes." The
bullets above it name every file the block goes into, and the leaf's redirect-file rule (`:35-37`) already
leaves that file alone when present and refuses it holding anything else. The sentence is the narrowed
counterpart of the removed follow, and a reader may build a guard to enforce it.

## R3 — Residue of the removed `@<path>` form (Note)

- `REDIRECT_PREFIX` (`devpro/identity.py:40-42`) is shared for the directives digest, which no longer imports
  it; `agents_file.py:33` is its one importer, and `REDIRECT_PREFIX + STANDARD_AGENTS_FILE` is built at
  `agents_file.py:114`, `:162` and `:215`. The only redirect left is the exact line `@AGENTS.md`.
- `agents_file.py:165`: `path = destination`, two names for one object for the rest of
  `checked_agents_file`.
- `agents_file.py:249`: `existing = _read(path) or ""` — the absent-file case has already returned, so the
  fallback is unreachable.
- `devpro/harnesses/resources/opencode/profiler.ts:569`: `AGENTS_FILE.split("\\").join("/")` on the literal
  `"AGENTS.md"` cannot change it.

## R4 — No test covers the directives digest's file set (Warning)

No test calls `directive_files` (`devpro/profiler/directives.py:54-56`) or the opencode capture's
`readStamp` (`profiler.ts:567-570`). The ARCHITECTURE leaf *The operational-context stamp* states the digest
covers the project root's `AGENTS.md` whenever it is a file. A `directive_files` that omits `AGENTS.md`, or
includes it only when the block is present, passes every test, and edits to the project's directives then
leave the stamp unchanged. The test that answers it is of present behavior on ordinary content — an
`AGENTS.md` with no block and no `@` line is in the file set, and the digest changes with its bytes — not of
the removed exclusion. Parity between the two captures has no test either; it predates this plan.

## Noted, no change

- The opencode capture sorts paths by UTF-16 code unit and the Python capture by code point, so the two
  digests differ for a path holding a character outside the Basic Multilingual Plane. It predates this plan.
