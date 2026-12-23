# ROADMAP – devpro

Future intent only. Not part of the contract doc set; not handed to coding dispatches.
A finished item leaves nothing. Do not mark it as done and let it persist. Just remove it.

## Bugs

### `check-design` resolves links inside quoted passages

Fenced text is verbatim: dicing neither rewrites nor checks a link inside it
(`PROJECT_DOCS/SPEC/dicing-and-checks/link-rewriting/index.md`). `check-design` breaks this. It
resolves each relative link in an entry's `**As it stands:**` or `**Becomes:**` passage from the
directory of the design file holding the entry, so dicing a design moves an entry and changes what
its quoted text matches. The fix: a passage is matched as written against the target as written.
The resolving path in `devpro/doccheck/plancheck.py` and the tests pinning it are deleted. The
*delta claims* paragraph of `PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md` and the
development skill's *Design* sentence that relative links are written relative to the entry's
file and rebased on each move (`devpro/definitions/skills/development/skill.py`) are rewritten to
say quoted text carries the target's links as the target spells them.

## Features

### Antigravity TUI harness support

Add the ability to install as a plugin to Google's antigravity under `.agents/`

### Codex CLI harness support

Add the ability to install as a codex plugin. Feasible with gaps
([research](ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md)): delegation to named agents is built in,
with a fixed model per agent. An agent cannot be denied editing or web search, so read-only seats
are unenforced; whether reviewers stay read-only is to be tried first. `AGENTS.md` has no `@`
imports and a 32 KiB cap; agents, skills, hooks and MCP live in separate places, MCP in a shared
`config.toml`; agent bodies are TOML strings; one provider per session, Responses API only.

### Full session capture under a0lite

An a0lite session's activity capture records its dispatches alone, so its profile page has no
tool-call rows, turn ends, compactions or session model, and a dispatched child's page is not joined
under its dispatch row. The claude and opencode captures record all of these. a0lite's extensible
functions cover them: `extensions.tools.finish` and `invoke` per tool call, `extensions.agent.turn`,
`extensions.compact.compact`, and `extensions.llm.current` for the provider and model. a0lite has no
skill tool, so a skill row is a terminal command reading a `SKILL.md`. Joining a child's page needs
the dispatch id to be the child's chat id, which means launching the child with a0lite's
`--chat=<id>`; whether `--chat` creates a chat it does not find is unverified.

### Active designs are drafted and reviewed in place

An active design is drafted directly to `ACTIVE_DESIGN.md` (or its diced tree) and reviewed
there: the design's links are written for their permanent path, no rebasing pass exists, and the
reviewer reads the file the owner accepts. Routing a would-be active design through scratch —
even around a root conflict the session could sequence instead, such as parking a finished plan
before the design lands — makes a second copy of a reviewed artifact and a rebase step that can
only drift. It also hides the work: the board reads the document set at the project root, so a
design sitting under `.devpro-temp/` shows nowhere on the dashboard while it is the work under
way. The parking conflict is sequenced by the session, not suffered by the design.

### Pi+Mage Harness Support

Mage offers TUI support via integration with Pi. Make the installed process work with that integration.

### Auto-reload kbase skill after compaction

When kbase skill is installed (and maybe when a kb-root is present?) auto-load the kbase skill
after a compaction.

ideally: we could tell which of development and/or kbase skills were active at the time the compaction
started and then automatically reload it/them.

### An introduction to the process

The development skill's references serve an agent mid-process; a person arriving cold asks what
the dealio is, how to use it, and why it is shaped as it is, and no leaf answers them. Add
`references/introduction.md` to the development skill: what the process is for, the route through
its references, and the why its Purpose lines only hint at — the process encodes the occasions
(the periodic review's count, the seats, the burndown) while the discipline that acts on them
stays human: the willingness to spend a dispatch proving one's own work wrong, and the restraint
to fix what that proves before the next feature. The skill definition's `## Route` table
(`devpro/definitions/skills/development/skill.py`) gains the row at its top — the newcomer is routed
before any other row is reached — joining the references the table lists.

### Change-case analysis process

A skill, or an addition to the `development` skill, that performs change-case analysis in the SAAM
tradition: enumerate plausible future changes to a system, trace each through the design to every
module and contract it touches, and judge the architecture by how far those changes spread. 

Uses:

- periodic re-review of a long-lived project
- evaluation of a brownfield project
- evaluation of a large new architecture. 

Performed by people, the method consumed senior engineering attention and found little where those
engineers had already designed against the failures it detects. Agents make it cheaper to run, and
their designs produce those failures: an agent tends to build each piece as the typical form of
something it resembles, then extend it toward a full implementation of that thing, which the project
does not want, and the weaknesses of the aggregate are the ones change-case analysis exposes.

The process may still be heavy, and it asks for speculation about future change, which agents
do poorly; partially implementing a change case, so the trace runs through code that exists rather than
predicted code, is one possible workaround. Brownfield evaluation overlaps the legacy project comprehension
skill item above, which this would serve rather than absorb. Separate skill or `development` addition
is undecided.

### Legacy project comprehension skill

How a session enters a brownfield project with known and unknown issues, builds familiarity with
it, and begins repair work. The target case is projects whose debt accumulated through ungoverned
agentic development. It follows the development-process skill and should not assume that skill's
workflow is already in place.

## Maintenance

### The coding agents restate their languages and platforms

An agent definition does two jobs: it focuses the model's attention on a body of knowledge the
model already has, and it establishes common operating patterns. It does not make an expert out of
rules standing in for training. The language coders and platform experts carry text describing what
their language or platform is and how to use its APIs; models already know it, so that text spends
tokens and attention on what the model brings anyway and draws it away from the task.

Keep a separate agent per language and platform for its identity — the line naming the domain,
which does the focusing, and the description the harness routes by. Give them one shared body:
the engineering ethos and operating patterns they already share. Beside it, each agent carries only
a short list of house rules where the project's preference departs from what a model writes
unprompted, such as errors propagated with `?` rather than `.unwrap()` in Rust. The few lines that
state a principle rather than knowledge — the platform experts' lower mocking threshold, the
platform's own logger as the logging default, a seat's scope line — become general statements in
the shared body. Research and analysis seats such as `ml-engineer` and `applied-mathematician` are
out of scope.

### Durable text carries history, and stop-and-report triggers are scattered

Two consolidations from [Principle candidates](ROADMAP_DESIGNS/PROCESS_NOPES_TO_PRINCIPLES.md)
that change no rule's wording:

- **History in durable text is found by a check.** Definitions and the contract documents carry no
  commit hashes, review or package IDs, or history words such as "previously" (PC1's searchable
  half). A check flags them; it is tuned so a plan's own package headings and other legitimate IDs
  pass.
- **The stop-and-report triggers are one list.** The coder definitions' scattered triggers — an
  unvetted network API, retiring a mechanism before its replacement works, a machine guarantee
  with no tool behind it, a commercial or copyleft dependency, scope expansion, halves that share a
  call graph, a directive that collides with an invariant — sit under one sentence: proceeding
  would commit what nobody gave you the authority to commit. Each trigger keeps its wording (PC6).

### A coder may kill background jobs by `$(jobs -p)`, which is empty under zsh

The coder definitions' "**Nothing you start outlives your work.**" names no way to kill what was
started. `kill $(jobs -p)`, the usual bash idiom, kills nothing under zsh: the substitution runs in a
subshell whose job table is empty, and the kill reports no error. The paragraph gains one clause:
kill by the PIDs recorded at spawn (`$!`), never by `$(jobs -p)`.

### (STICKY) Periodic load-bearing-ness pruning pass

A pass over definition clauses, across model generations: apply strip-first-observe-patch
(`devpro/family.py`, its module docstring) on a cadence, using behavioral probe sets as the
instrument. Byte-level instruments exist today — `just render-diff` between two render slots, and
the render-property assertions in `tests/test_devpro.py` (ARCHITECTURE.md, Why There Is No
Verification Verb); behavioral ones do not yet.

### The TypeScript compiler rides unpinned

`just lint`'s type check runs `bunx tsc`, which takes the latest compiler at run time, so a compiler
release can change what the check reports with no change here. A pin in the root `package.json`,
beside `@opencode/plugin`, would hold it.

currently vetoed because bun gets updated and if we break under a new bun that is a finding.
mind may change about this later.

### The cold-read script is unreliable under opencode

`devpro/development-tools/cold-read.sh` runs each read in a fresh directory, and in a directory
where opencode's background service has never run a session, models a provider plugin discovers
(`opencode-models-discovery`) are reported "Model unavailable", even after `opencode models` runs
there; the run fails or falls back to opencode's free models. Whether the composed agent file's
`"*": deny` blocks every tool is therefore unconfirmed by a live run.

## Testing

### The opencode capture's host-shape read is verified by live dispatch alone

`devpro/harnesses/resources/opencode/profiler.ts` reads a dispatch's child session from the result's
top-level `sessionID` — the one home the capture's floor reports — and the code's own comment calls
the read observed,
shipped behavior: the host's published declarations are narrower than what its runtime reports.
Since the capture's stand-in runner was retired (`f1c226a`), that observation has been the read's
only evidence, and nothing holds it. `tests/profiler/opencode-capture.test.ts` drives the record
construction over the shape, but its shape is an input it authors: it pins what the capture
builds from a given result and says nothing about what the host reports, so a release that moves the
read's location, or drops it, leaves the capture failing live with the test green.

The ticket is the live evidence, restored as a recurring understanding rather than a one-time record:
an opencode dispatch on each covered release that fires a subagent call, the child's id observed in
the result the hook receives, and the observation dated and recorded where the harness-profiler
leaf's account of the capture cites it. That the top level is still where the current releases report
it, and that the floor still earns itself there, is what the dispatch answers.

### test-changed reads every uncommitted path, so co-dispatched packages run each other's surfaces

`just test-changed` selects the surfaces to run from *all* uncommitted paths in the tree, so when
co-dispatched packages share a working tree, each package's run pays the others' surfaces too — a
package's "only its own changes" coverage holds only serially. Observed 2026-11-27 alongside the
planted-probe race it compounded. The design's seam rows narrow what each path selects, not whose
paths are read, so the granularity change leaves this open. The fix's shape is the invocation
contract: the target reads the paths the caller names, falling back to all uncommitted paths for
a solo run. Take it up when the concurrent cost actually hurts — the same maintenance rule the
owner set for the surface map governs here.

USER NOTE: this means we have to run serially or allow use of worktrees. worktrees introduce
           re-integration overhead and risk, which has been iffy in the past.
           give it another try, though. models and harnesses have improved and parallelism
           has been a prime improvement target.
