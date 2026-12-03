# ROADMAP – devpro

Future intent only. Not part of the contract doc set; not handed to coding dispatches.
A finished item leaves nothing. Do not mark it as done and let it persist. Just remove it.

## Bugs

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

### Test-Driven Development

Test design moves into the design, where the user reviews it, instead of being left to the agents
that write the code. Tests written in the same pass as the code are conditioned on that code and
assert what it does: they fail on harmless change, overcatch, and cost run time for little defect
coverage. Stated rules about test quality have not changed this, and the requirement that a
package state what will fail has not either.

The premise: a model follows a rule at a decision point in a procedure, where the rule predicts the
step's output, far better than while generating content, where nearby text and patterns from its
training outweigh a rule stated earlier in context. So rules are applied in a procedure whose
output is a concrete artifact, and generation then works from that artifact, with a tool detecting
what falls outside it. The user's attention goes where the change is small and decisions are
needed — the design and its tests — and is not spent on re-supplying context, reviewing large
diffs, or answering a question already answered.

Decided:
- A design carries test descriptions, one entry per test, each with these fields:
  - **ID**: T1, T2, …
  - **Kind**: added, changed, or removed.
  - **Catches**: the concrete failure — an input or state, and the wrong outcome a user would call
    wrong. For a removal: the failure it no longer needs to catch, and why.
  - **Fails when**: the concrete code defect that turns the test red. An entry that can name only
    the design being reversed, or nothing, is cut.
  - **Does not fail on**: the changes that must leave it passing — rewording a message, reordering
    keys, refactoring internals, adding a field.
  - **Observed at**: the boundary — command output, a file on disk, an HTTP response, the rendered
    DOM or page data; internals only with a stated reason.
  - **Serves**: the SPEC or ARCHITECTURE delta entry it pins.
  - **Where**: the test file it lives in.
- Drafting applies: the fewest tests that catch distinct defects, one per failure mode; no test
  asserting exact prose or mirroring implementation steps; an entry with no failure a user would
  notice is cut.
- A failure a mechanism rules out — a race closed by an atomic file-system operation, say — is an
  entry marked **guaranteed by construction**, naming the mechanism, in place of a test: no test
  can show a race absent, and the entry records the failure as covered.
- The old suite is deleted; `tests/` and `devtools/tests/` hold one placeholder test per category
  directory. The suite is rebuilt from zero: no old test, fixture or runner mechanism seeds it.
- Before any test is designed, a coverage map states what needs coverage: the defects that have
  actually reached use, from the fix commits in the history and failures seen in operation, and the
  SPEC outcomes a user would notice breaking. Each item is then covered by a test at a boundary,
  guaranteed by construction, or accepted as a known gap.
- Drafting starts from the design's entries and the coverage map alone: the failure modes, with
  their Catches and Fails when, are written before any existing test is consulted.
- The burden of proof is on the test: a test whose Fails when no longer names a defect a user
  would notice is removed when a design touches its area, with no argument needed to remove it.
- Test infrastructure — selection, routing, surfaces, fixtures generators — is added only when the
  rebuilt suite shows it needs it. The old suite's infrastructure existed to manage its cost, and
  none of it is carried forward.
- Every test reports its duration, whatever runs it — pytest, bun, a screen capture or a browser
  run — and one report gives every test's time, so where run time goes is always known.
- The test descriptions are a design section of their own, after `## Code delta`; `check-design`
  accepts it.
- The architect proposes the test delta from those fields; the session and the user then go over
  it entry by entry — cutting, merging, sharpening — before the design is offered for acceptance.
- The accepted test delta is a closed list: a coder writes the tests it names and no others, and
  reports a test it thinks is missing instead of writing it.
- A tool enforces the closed list: each test names its entry's ID in a fixed marker, and a check at
  package acceptance refuses an unmarked new or changed test, a marker naming no entry, and an
  entry with no test. `check-design` refuses a SPEC or ARCHITECTURE entry no test entry serves,
  unless the entry is marked as having none.
- Prose restating what makes a good test is removed from the agent definitions: the models already
  know it, and restating it does not change how they write. What remains is the test delta's
  fields, applied where tests are proposed and reviewed, and the coder's closed-list rule. The
  "what will fail" statement requirement is retired.

Scope: the development skill (its Design section and `references/design.md`), the architect and
coder definitions, `check-design`, the new test-marker check, the coverage map, and a duration
report spanning every runner (`test-durations` today reports pytest only). Before the design, inventory the
testing-rule text across `devpro/definitions/`, each passage classed as removed, reshaped into a
test-delta field, or kept.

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

### (STICKY) Periodic load-bearing-ness pruning pass

A pass over definition clauses, across model generations: apply strip-first-observe-patch
(`devpro/family.py`, its module docstring) on a cadence, using behavioral probe sets as the
instrument. Byte-level instruments exist today — `just render-diff` between two render slots, and
the render-property assertions in `tests/test_devpro.py` (ARCHITECTURE.md, Why There Is No
Verification Verb); behavioral ones do not yet.

### Git Flow light: publish the rework history

Move development from squash-style landing to Git Flow light — work branches with granular
history, landed by merge commit, branches public — because the rework record is data: the
catch-rate and escape metrics for the review process read it, and public rework history is part
of the transparency the project exercises. Tonight's losses motivate it: a squashed correction, a
README amend, and a recalled branch left only reflog archaeology where the measurement wants plain
history.

The process consequence: the "one commit closes a package" rule was written for squash landing —
its purpose survives (a package's row names the commit that carries its work; a merge commit can
be that commit), its form changes, and the rule lives in the process skill and the agent
definitions, so the change is a definitions-and-CONVENTIONS amendment, not a habit.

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

### The double-delivery check fills only the claude family under the claude harness

`tests/test_devpro.py` `_prompts` fills with `_CLAUDE_RENDER`, so family overlay text and other
harnesses' text go unchecked. The sentence check the previous ticket adds raises the stakes:
overlay text and other harnesses escape at sentence granularity, where a shared sentence is small
enough to hide inside a paragraph that differs.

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
