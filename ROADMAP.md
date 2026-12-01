# ROADMAP – devpro

Future intent only. Not part of the contract doc set; not handed to coding dispatches.
A finished item leaves nothing. Do not mark it as done and let it persist. Just remove it.

## Bugs

## Features

### The opencode pre-dispatch gate

While the plan under way exists, the opencode capture refuses a subagent dispatch whose brief
carries no `devpro-dispatch:` header line, or whose target names no row of the status table and is
none of `design`, `plan` and `no-doc-or-ticket`; the refusal names what was missing, the accepted
form and the valid targets, so the dispatcher corrects the brief and reissues, and a resuming
follow-up without its line is refused the same way. The gate is the capture's `execute.before`
hook. The semantics, the trigger, the vocabulary and the probes:
[DISPATCH_GATE_DESIGN.md](ROADMAP_DESIGNS/DISPATCH_GATE_DESIGN.md).

Scope: the `execute.before` gate in `devpro/harnesses/resources/opencode/profiler.ts`; the
vocabulary's three literal homes — the `development` skill's dispatch-note bullet
(`devpro/definitions/skills/development/skill.py`), `devpro/profiler/read.py`'s `WHOLE_DOCUMENTS`
and the resource's `WHOLE_DOCUMENTS` literal, the two held to one text by
`tests/profiler/test_dispatch_note.py`; the stderr visibility the design states; the probes the
design names (the before-hook's throw denial and the brief field's visibility at runtime, neither
established in the tree).

### The claude dispatch gate

The same gate behavior on the claude harness: while the plan under way exists, a subagent dispatch
without the `devpro-dispatch:` header line, or with a target outside the vocabulary — the status
table's package IDs, `design`, `plan`, `no-doc-or-ticket` — must not pass silently, and the
dispatcher must learn of the refusal in a form it can act on. The gate's semantics and trigger are
[DISPATCH_GATE_DESIGN.md](ROADMAP_DESIGNS/DISPATCH_GATE_DESIGN.md)'s to state.

The facts the mechanism must reckon with, as the review established them: the capture's
`PreToolUse`/`Agent` entry is synchronous, but its subcommand exits 0 on every path, so nothing is
denied; the event's handling in `devpro/profiler/capture.py` returns before any append and writes
no `PreToolUse` record; and a refusal message through the hook as it stands reaches the user's
permission flow, never the dispatching agent.

### Antigravity TUI harness support

Add the ability to install as a plugin to Google's antigravity under `.agents/`

### Codex CLI harness support

Add the ability to install as a codex plugin. Feasible with gaps
([research](ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md)): delegation to named agents is built in,
with a fixed model per agent. An agent cannot be denied editing or web search, so read-only seats
are unenforced; whether reviewers stay read-only is to be tried first. `AGENTS.md` has no `@`
imports and a 32 KiB cap; agents, skills, hooks and MCP live in separate places, MCP in a shared
`config.toml`; agent bodies are TOML strings; one provider per session, Responses API only.

### Pi+Mage Harness Support

Mage offers TUI support via integration with Pi. Make the installed process work with that integration.

### Test-Driven Development

Instead of letting the agents write their own tests make the test suite design part of the up front process.
This keeps test design more visible and prevents the dreadful pattern of performative test suites currently
plaguing the system.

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
