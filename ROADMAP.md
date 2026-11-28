# ROADMAP – devpro

Future intent only. Not part of the contract doc set; not handed to coding dispatches.
A finished item leaves nothing. Do not mark it as done and let it persist. Just remove it.

## Bugs

### Stale `test_devpro*` test-file references across the project documents and ROADMAP

`git grep -n 'test_devpro' -- PROJECT_DOCS ROADMAP.md` names three test files that no longer exist —
`tests/test_devpro.py`, `tests/test_devpro_install.py`, `tests/test_devpro_profiler.py` — at every
site the search returns: `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md:30,34`;
`PROJECT_DOCS/ARCHITECTURE/packaging.md:31`;
`PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md:27,34`;
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md:43` (the
`test_devpro_profiler.py` reference); `PROJECT_DOCS/CONVENTIONS/adding-definitions/clause-paragraphs.md:11`;
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md:6`;
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md:13`
(the `test_devpro_profiler.py` reference); `ROADMAP.md:131` (the Maintenance
"Periodic load-bearing-ness pruning pass" ticket); `ROADMAP.md:187` (the Testing
"double-delivery check" ticket). Each of the three files is absent: `ls
tests/test_devpro.py tests/test_devpro_install.py tests/test_devpro_profiler.py` → all three absent.

Re-point every sentence to the test that now holds the case it names.
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md:6` names
one test — `test_a_filled_value_carrying_a_hole_reaches_the_body_literally`, now
`tests/render/test_families.py:358` — a direct re-point, not a home to search for. For the rest,
`git grep -l 'test_devpro_install' -- tests devpro devtools` → nothing, so no case moved under a new
name to search for.

The `why-there-is-no-verification-verb.md` leaf names six properties its retired file held (lines
30-34); the render-property cases now live in six files under `tests/render/` — `test_frontmatter.py`
(frontmatter, the skill's directory, frontmatter-free extraction), `test_placeholders.py` (placeholder
filling), `test_render_refusals.py` (refusal), `test_families.py` (tuning-text resolution),
`test_prose.py` (the line cap), `test_structural_rules.py` (the structural rules) — and the install
and agents-file cases in `tests/install/` (`test_agents_file.py` among them) and
`tests/test_opencode_entry.py`. The homes exist and the retired name is in none of them (`git grep -l
'test_devpro' -- tests/render tests/install tests/test_opencode_entry.py` → nothing).

### The review's roadmap candidates: a clip() divergence (unfounded), a never-idling read child, and an unchecked contract-runner tsconfig

Three notes from the post-plan review (`ACTIVE_PLAN_REVIEW.md`), filed here rather than closed as findings.

**The `clip()` divergence — settled unfounded by probe, reopenable.** The review's Node probe claimed
`devpro/harnesses/resources/opencode/profiler.ts:118` emitting `limit` code points against
`devpro/profiler/values.py`'s `limit + 1`. There is no `limit + 1` in the source — the review's `limit + 1`
claim was removed by the revision: `values.py:131` reads `text[: max(limit - 1, 0)] + ELLIPSIS`, and the TS
body (`profiler.ts:116-119`) cuts to the same `limit - 1` plus ellipsis. Re-probe at drafting —
`python3 -c "from devpro.profiler.values import clip; print(clip('abcdefghij', 5))"` → `abcd…` (5 code
points), and the same one-liner over the TS `clip` body → `abcd…` (5 code points) — the two agree. Closed:
unfounded at `profiler.ts:116-119` vs `values.py:131`; reopened only if a probe shows a divergence.

**A never-idling read child never enters `_ended()`.** `_ended` (`devpro/profiler/read.py:221-243`) adds ids
only where a closing record stands; a child whose store never holds one keeps its dispatch running indefinitely
— the read's assumption, recorded visible.

**No tsconfig program type-checks `tests/profiler/profiler_contract_runner.ts`.** `tests/tsconfig.json`'s
`"include": ["opencode_entry_runner.ts"]` — `just lint-runner-typescript` reads this file alone, so
`profiler_contract_runner.ts` is type-checked by no program.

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

### Auto-reload kbase skill after compaction

When kbase skill is installed (and maybe when a kb-root is present?) auto-load the kbase skill
after a compaction.

ideally: we could tell which of development and/or kbase skills were active at the time the compaction
started and then automatically reload it/them.

### Direct agent model pinning

Expand the model category map assignment scheme to allow specifying a specific model
to a specific agent. Allow globbing for agent names, e.g. *-coder

add a new config section `[<provider>.agent-pins]` – regardless of where placed it has
higher precedence (is processed after) `[<provider>.model-map]`. unlike the model-map
it does not require exhaustive definition, even in the absence of the model map.
for opencode or other non-vendor harnesses the default model pin is 'unspecified' or 'inherit'
or whatever lets the dispatched agent use the same model as the main session.

### Dashboard doc state indicator

When roadmap, design, or plan are not kanban compliant an indication should show on the kanban
board or in the nav area - maybe an 'errors' top level nav

### Activity dots on the board

- **Column headers for Design and Drafted can also receive dots**
  - When their content (design or plan) is getting dispatched agent attention (review or revision)
  - The dots will appear right justified in the column header cell.
- **Dot coloring** — the dispatch hue the board already uses: one hue per running
  dispatch, the same dot naming the dispatch on its agents-column card and on every package card
  it attends. The hue is the dispatch's place in the running set, not the agent's definition
  `color`.
  - Fully unsaturated colors are to be replaced in the agent color options - they can resemble colors
    for 'disabled element', 'inactive', or look like glyph typos too easily.
  - The dispatch dot's hue on the board is the top color of that agent's data row in the profile view. 
    The palette is already shared (`--c0`…`--c7`), but the derivations differ — the board's hue is
    the dispatch's rank in the running history, the profiler's is per-call context. One derivation carried
    by both surfaces.  
- **The open design question** — the header dots' match rule: what in a running dispatch's note
  or record names whole-document activity (an agent active on a whole design or plan, which
  today appears on no card)
  - ANSWER: for now it is only Drafted and Dispatchable columns
  - Only when the entire ACTIVE_DESIGN or ACTIVE_PLAN is receiving agent attention, which is
  - dispatched prompt engineer review, dispatched architect drafting or revision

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

### The opencode capture's host-shape reads are verified by live dispatch alone

`devpro/harnesses/resources/opencode/profiler.ts` reads a dispatch's child session from three places
in the result — `result.metadata.sessionID` on 2.3.0, `result.output.sessionID` on 2.3.2 and the
result's top-level `sessionID` on 2.4.1 — and the code's own comment calls these reads observed,
shipped behavior: the host's published declarations are narrower than what its runtime reports.
Since the capture's stand-in runner was retired (`f1c226a`), that observation has been the reads'
only evidence, and nothing holds it. `tests/profiler_contract_runner.ts` drives the record
construction over the three shapes, but its shapes are inputs it authors: it pins what the capture
builds from a given result and says nothing about what the host reports, so a release that moves a
read's location, or drops it, leaves the capture failing live with the runner green.

The ticket is the live evidence, restored as a recurring understanding rather than a one-time record:
an opencode dispatch on each covered release that fires a subagent call, the child's id observed in
the result the hook receives, and the observation dated and recorded where the harness-profiler
leaf's account of the capture cites it. Which of the three the current releases still report, and
whether the floor's range still needs all three, is what the dispatch answers.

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
