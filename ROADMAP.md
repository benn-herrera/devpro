# ROADMAP – devpro

Future intent only. Not part of the contract doc set; not handed to coding dispatches.
A finished item leaves nothing. Do not mark it as done and let it persist. Just remove it.

## Bugs

### Agents column does not populate for claude code sessions

Claude code plugin needs to match opencode for driving the dashboard's agent list.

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

### Dashboard doc state indicator

When roadmap, design, or plan are not kanban compliant an indication should show on the kanban
board or in the nav area - maybe an 'errors' top level nav

### An introduction to the process

The development skill's references serve an agent mid-process; a person arriving cold asks what
the dealio is, how to use it, and why it is shaped as it is, and no leaf answers them. Add
`references/introduction.md` to the development skill: what the process is for, the route through
its references, and the why its Purpose lines only hint at — the process encodes the occasions
(the periodic review's count, the seats, the burndown) while the discipline that acts on them
stays human: the willingness to spend a dispatch proving one's own work wrong, and the restraint
to fix what that proves before the next feature. The skill definition's `## Route` table
(`devpro/definitions/skills/development.py`) gains the row at its top — the newcomer is routed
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

### Agents list cards: remove 'devpro-' prefix

Doesn't add any info and just takes up space.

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

### Split the profiler page renderer

`devpro/profiler/pages.py` (1458 lines) carries three concerns with independent change-drivers —
the index page, the session page, and the shared presentation/hue logic. Split it along those seams
into a small pages package. The same pass considers `devpro/definitions/skills/development.py`
(982 lines), the repository's highest-churn file, whose own `##`-section structure is the seam —
with the constraint that the skill stays one text in one voice, and no clause gains a second home.
Take up only after the agent-tracking plan lands: its packages touch both files.

### Split the dashboard server test file

`tests/dashboard/test_server.py` (1757 lines) mixes board-payload, profiler-feed and
server-mechanics tests in one file: any change runs unrelated assertions under the test surface
map, and co-dispatched packages collide in it. Split it along the feature seams of the server it
tests, and at the split delete the form-pins and duplicate coverage large test files accrete. Take
up only after the agent-tracking plan lands: its packages touch this file and
`tests/dashboard/test_board_panel.py`.

### The renderer drops a whole table for one unfilled optional reference in any cell

`devpro/render.py`'s paragraph-drop scan treats a markdown table as one paragraph: an
`optional_ref` that fills to `""` in any single cell — for an install whose components omit the
referenced definition — drops the entire table, so the development skill's Terms table (carrying
the check verbs' row the `(*Terms*)` pointers rely on) silently vanishes from such an install.
The fix is a table-row granule for the drop scan: a row with an unfilled reference drops alone.
Found by B4's landing (`5af111e4`), where the plan's second reference in the cell was rejected
for exactly this interaction.

### The deltas-applied check reports one aggregate, never the unlanded pairs

`devpro/doccheck/plancheck.py`'s deltas-applied summary prints `pairs/landed/pending/drifted/
conflicting/problems` with no per-pair naming, so a done-line that must attribute an unlanded pair
to its package cannot be written against the run's output — the parked tracking plan's P6 had to
name bare counts. The fix: when `pending` or `drifted` is nonzero, list each such pair's target
and state on the report's detail lines (the machinery already computes them).

### The development skill's body spells a roadmap term outside its constant

`devpro/definitions/skills/development.py:145` spells `roadmap's` as a literal inside a `body=`
string; the terms rule requires each term spelled through its constant, and
`test_development_bodies_spell_each_term_through_its_constant` misses it because the offending
line sits in a form the test does not scan. Fix the spelling and widen the test to the forms the
rule covers. Found by P1's report (`76a88e9d`).

### The capture reaches into ticketedit's private exceptions

`devpro/profiler/capture.py`'s `write_dispatch_note` imports `_Refused` and `_Unreadable` from
`devpro/doccheck/ticketedit.py` to name a refused or unreadable edit's reason on stderr. A caller
outside `ticketedit` needs a public error type for those failures — one `ticketedit` exposes, with
the reason as its message — so the capture catches that rather than the module's internals.

### A claude dispatch whose session ends mid-run stays on the board

A claude dispatch's run is closed only by events its parent session fires. A parent session that
exits or is killed while the dispatch runs fires none of them, so the dispatch reads as running
indefinitely. The capture needs a signal that the parent session has ended, or the board a rule for
a dispatch whose parent session has ended.

### The claude hook event list has three homes

The profiler's claude hook events are listed in `devpro/harnesses/claude.py` (`_PROFILER_EVENTS`),
`devpro/profiler/values.py`, and `tests/install/conftest.py`. One list, read by the other two
sites, keeps a hook event added at one site from going unregistered or unread at another.

## Testing

### The test suite's runtime is profiled and budgeted

The suite doubled in two days — roughly 50 seconds to 112 — on modest test growth, so the cost is
per-test, not count: the prime suspect is process-spawn-per-case (the resolver and capture cases
each spawn the contract runner through bun), beside fixture-heavy setup and render-per-test
patterns. The work: a repeatable per-file and per-test duration report through a just target
(`pytest --durations` or the surface's equivalent), the slow spots named and fixed where the fix
is structural, and a runtime budget the surfaces enforce so the next doubling is caught when it
happens rather than when someone notices. Rides with the format-boundary decoupling ticket — its
bun-native, fixture-based tests reclaim part of the spawn overhead, and both reshuffle what runs
when.

### The test surfaces decouple at the format boundary, and the TypeScript tests run under bun

The TypeScript side of the profiler (the resources under `devpro/harnesses/resources/opencode/`,
the contract runner) is driven through Python: pytest shells out to bun
(`tests/profiler/conftest.py:202`), so the TS format-writer is only ever verified inside a Python
test run, and a Python-only change re-executes the TS-driven tests. Both languages have native test
runners available at dev time — bun is already a dev dependency — and there is no reason for the
TS tests to ride pytest. The decoupling follows the format boundary the two sides already honor:
the TS side writes a record format and also reads it (the resolver's scan, the close-set and
candidate reads), and the Python side reads the same format. All three consumers share the same
fixture — one fixture set the TS writer's tests assert what it writes, the TS reader's tests
assert what it reads, and the Python reader's tests assert what they read — the same files under
every reader, so no side can drift from the others without a test failing. The contract-runner
integration shrinks to the explicit interaction points.
`devpro/harnesses/` joins `TEST_SURFACE_MAP` (it matches no row today, so `test-changed` on a
TS-resource change selects nothing), and the profiler's done-lines stop reaching for surfaces that
re-run the other language's tests.

### Find separate tests that can be joined

Frequently there are groups of test that can be consolidated from multiple runs of identical or near
identical calls to one test with multiple checks in it that provides identical coverage for reduced
overhead

### Find tests duplicating expensive setup

This is what pytest group fixtures are for

### The opencode capture's host-shape read is verified by live dispatch alone

`devpro/harnesses/resources/opencode/profiler.ts` reads a dispatch's child session from the result's
top-level `sessionID` — the one home the capture's floor reports — and the code's own comment calls
the read observed,
shipped behavior: the host's published declarations are narrower than what its runtime reports.
Since the capture's stand-in runner was retired (`f1c226a`), that observation has been the read's
only evidence, and nothing holds it. `tests/profiler_contract_runner.ts` drives the record
construction over the shape, but its shape is an input it authors: it pins what the capture
builds from a given result and says nothing about what the host reports, so a release that moves the
read's location, or drops it, leaves the capture failing live with the runner green.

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
