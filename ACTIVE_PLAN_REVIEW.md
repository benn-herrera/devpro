# Post-plan review — U1 to U3

Reviewed: `aed97b2a` (U1), `356cdbb4` (U2), `09a0701a` (U3). Reviewers: `devpro:python-coder`,
`devpro:architect`, `devpro:prompt-engineer`. No reviewer found a code defect: the install has one
path for agents-file writes, no removed name survives outside `just tag`'s own refusal, and the
rewritten test fails on the pre-change code and passes now.

## Findings

### R1 — The removed verb's DIR still bounds a redirect in three texts

`PROJECT_DOCS/SPEC/agents-file.md:64-66` ("within the named directory"),
`devpro/definitions/skills/guide.py:193` ("or to a file outside the directory named") and
`devpro/install/agents_file.py:10` ("followed one hop, within DIR") name the removed
`install-agents-file DIR` argument. The code bounds a redirect by the directory that holds the
agents file (`agents_file.py:117-134`, message "…outside {directory}"); after
`devpro install ~ --harness=claude` that is `~/.claude`, not the target `~`. A model reading the
guide checks the wrong directory and calls a real refusal spurious. Fix: "outside the directory that
holds it" in each, the SPEC sentence restated to the same meaning. (architect W1, prompt-engineer,
python-coder F2; verified)

### R2 — The CONVENTIONS adopt step does not connect to the edit it follows

`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/agents-file-changes-explicitly.md` says to
edit `harness_agents_file.py`, commit, then adopt with "a user-level install of the installed
devpro". An installed release renders its own block, not the commit just made. This repository
installs itself from its own built wheel through `just agents`
(`PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md`), which keeps the block current
in the global agents file where that file holds a marker line. The leaf also says the install
"replaces only the agents-file block", but a user-level install also replaces the user-level plugin
directory. Fix: adopt through `just agents` once the global file holds the block; a first adoption
is a user-level install run from the built package; state that it also installs the user-level
plugin. (architect W3, prompt-engineer 5; verified)

### R3 — Stale docstrings after the change

- `devpro/install/install.py:21-22`: the module docstring says only a harness-directory install
  below its project root gets an agents file; a user-level install does too.
- `devpro/install/install.py`, `_installs_agents_file`'s docstring tail "judged as both are
  spelled" applies only to the second clause.

(python-coder F1, architect N1 and N3; verified)

### R4 — ARCHITECTURE leaves miscount and misdescribe the agents-file module

- `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md:184-189` says `agents_file.py` runs its own preflight
  and imports `install_target.py` and `preflight.py`; it now imports only `install_base.py` among
  the install modules.
- `PROJECT_DOCS/ARCHITECTURE/agents-file.md:25` says "three places"; the code has two call sites, and
  the new user-level paragraph sits apart from the text it extends.

(architect W2 and N4, prompt-engineer 7; verified)

### R5 — `user_dir_harnesses` keeps a list shape only the removed inference needed

`user_dir_harnesses` returns a list of harnesses; its one remaining caller asks whether one harness's
user directory is the given one. (architect N2; verified)

### R6 — Acceptance does not ask for the observed failure

The development skill's *Acceptance* names "which done-line items and audit classes it checked"; it
does not name the failure observation the new *Dispatchability* bullet requires, so acceptance can
pass a package whose red run never happened. Fix: add the required failures observed to what an
acceptance claim names. (prompt-engineer 4; inferred)

### R7 — Guide wording on order and the project's copy

The guide's "puts the block in the global agents file first" reads as an instruction to run it
first, and the guide does not say a project's copy stays until that project's next install removes
it. (prompt-engineer 6; inferred)

### R8 — Restatements

SPEC `agents-file.md:77-78` restates `package-and-command.md`'s rule, which the design made its one
home; the guide's "takes `--dry-run`" restates *Inspecting*. (prompt-engineer 8; verified)

## Dismissed

- The brief's verification discipline in the development skill ("The done-line's battery runs once,
  at the package's end"; a test runs only where correctness is in doubt) was raised as conflicting
  with the new bullet. It governs re-running existing suites, not a package's check for new
  behavior, and does not conflict; the design leaves it unedited. (prompt-engineer 3)
