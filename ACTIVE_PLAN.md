# Plan: the development skill's concision and term homes

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its SPEC delta's one entry is applied to its target
verbatim except relative links (the pair carries none). Its two Code delta entries have no pairs —
the packages that land them name the sites and the verification. Each package closes in exactly one
commit.

Run order is linear, P1 through P3 then PR1 and PB1; every package shares the build tree. The
parked-design amendment lands in the same commit as the SPEC pair's application (P2), so the parked
design's citations never dangle. The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)); the landing
rule there governs the final gate run.

Edit discipline, every package below: re-read the edited region after each edit — the edit tool can
report success on a corrupted result; on a twice-wrong result, stop and report. A made-for-verification
render goes only into `.devpro-temp/`, never a path that resolves inside the repository root.

Out of scope, everywhere below: the parked plan's status-table rows and parking citations
(`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`, its `## Status` table and its citation lines) are
untouched; no package edits `ROADMAP.md`.

## Status

| Package | State | Rating | Lifetime | Dispatch |
|---|---|---|---|---|
| P1 | landed | expert | shipped | ses_dd729cb5affeISmoYkcxWNUdZG |
| P2 | landed | expert | persistent | ses_dd7240d16ffeGesjuiy09ZCNwz |
| P3 | landed | mechanical | shipped | ses_dd7127206ffe29T65sja6tSeNZ |
| PR1 | landed | expert | persistent | ses_dd7088ac7ffe2lLNoI7snuRZie |
| PB1 | dispatchable | expert | persistent | |

## Design

[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its three entries are cited by link in each package's *Applies*
line below, never carried.

### P1 The skill source's concision and defect edits

Lifetime: shipped. Applies
[the development skill's text](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy--the-development-skills-text) —
the concision edits C1–C2 and C4–C19 (C3 dropped) and the defect edits S2, S3, S4, S6 and S8. S1
lands with P3, S5 with P2; the entry's remaining edits are this package's.

Scope: `devpro/definitions/skills/development.py`, `devpro/clauses.py`. No other file.

Facts it acts on (anchors at HEAD; P1 runs first, so they are current when P1 runs):

- Section anchors in `devpro/definitions/skills/development.py` (986 lines at HEAD):
  `## Terms` :60, `## Design` :119, `## Plans` :172, `## Plan status` :249, `## Dispatchability`
  :306, `## Dispatch` :342, `## Post-plan review` :452, `## Periodic review` :494. Each edit's site
  is the rendered text's; the source maps by the quoted text (the design's rule), the section
  anchors above being the map's first key.
- C1's five stray blank lines between the `## Plans` list's bullets: lines 220, 225, 231, 235, 239
  (`awk 'NR>=174 && NR<=247 && $0=="" {print NR}'` over the file returned exactly those five).
- C19's site is not `development.py`: the Retire bold lead's text has one home,
  `devpro/clauses.py:87` `PROVE_REPLACEMENT_RULE`, interpolated into `development.py:198` and
  `clauses.py:89` `PROVE_REPLACEMENT_FIRST_CHANGE` (`grep -rn PROVE_REPLACEMENT_RULE devpro/definitions
  devpro/clauses.py` returns exactly those; no other interpolator). The rendering consequence fixes
  the rewrite's source form: the constant's value must render as one line, as it does today — the
  renderer never reflows an interpolation — so the rewrite is an implicit-concatenation literal,
  its source lines wrapped at the file's 100 columns and its value holding no newline; the
  100-column wrap is the design's edit, source line width itself being unenforced
  ([Source line width is not enforced](PROJECT_DOCS/CONVENTIONS/planning-and-execution/source-line-width-is-not-enforced.md#source-line-width-is-not-enforced)).
  The tail's fate is the design's C19 as amended: the lead absorbs the middle sentence, which is
  deleted, and "A pure removal, where the job itself goes away, has nothing to prove." stands.
- C8's four sites, each found by its quoted text (HEAD line numbers; their forms differ, so a
  one-line pattern does not map them): the *Design* check-design closer, a two-line parenthetical
  whose `(on its` opener sits at :145 and whose `…skill) and fix` closer at :146; the *Plans* dicing
  bullet :222, carrying `(the `{docdicer}` skill), and dispatches cite its leaves` complete on its
  line; the *Plan status* check-plan closer, the same two-line form, :286-287; the *Roadmap tickets*
  check-roadmap closer :303-304, two-line with its `(the` opener at :303's end. The row replaces
  those four and no others: the two further sites of the same parenthetical stand at
  `devpro/definitions/skills/development.py` :645 and :742 — the `references/project-documents.md`
  body, which lives in this module, no `references/` directory existing in the source tree — and
  are reported in the package's report, not edited; extending the edit there is the session's call.
- C14 and S2 edit the same sentence (`development.py:505-508`): the `plan-count` sentence takes
  C14's new opening and S2's "the plans landed" — composed, not applied as rivals.
- The rendered baseline: the development skill renders at 515 lines after the banner at HEAD —
  a verification render measured 521 lines total, 6 of them frontmatter/banner
  (`.devpro-temp/render-verify/`), against `RENDERED_DEFINITION_LINE_CAP = 500`
  (`tests/render/conftest.py:424`, checked by `tests/render/test_prose.py:61`) — `just test render`
  fails on the cap test at HEAD; the edits bring the render under the cap.

Verification: `just test render` passes (exit 0) — the cap test prints nothing on pass, so the
development skill's rendered line count is read from a direct verification render into
`.devpro-temp/`, the number the run's passing implies being under the cap;
`just lint` passes (exit 0) — `clauses.py` and `development.py` are both in its
paths. A test failing on behavior this change does not state it changes is a finding, never edited
to pass.

Done-line: `just test render` passes (exit 0); `just lint` passes (exit 0).

### P2 The term home: the SPEC pair, the skill's definitions, the parked amendment

Lifetime: persistent — the SPEC leaf and the parked documents are tracked and never reach a user;
the skill-source edit below (S5) is shipped text riding in this package's commit, covered by this
package's render run.

Applies [plan-status-form](ACTIVE_DESIGN.md#plan-status-form) (the one pair, verbatim; no links to
rebase) and
[the development skill's text](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy--the-development-skills-text)'s
S5.

Scope: `PROJECT_DOCS/SPEC/plan-status-form.md`, `devpro/definitions/skills/development.py`,
`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md`,
`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`. No other file.

Facts it acts on:

- The leaf's Terms block is `PROJECT_DOCS/SPEC/plan-status-form.md:24-47` at HEAD; the design's pair
  quotes it verbatim.
- The S5 insertion site: the skill's `## Plan status` section's bulleted list (locate the section by
  heading — P1's edits have moved the line numbers). The two definitions go in as list items, text
  verbatim from the design's S5 block.
- The pair application ends verified
  ([A delta application ends verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)):
  `just dev-check-design-deltas-applied` before the commit.
- The parked design's dangling pair:
  `ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md:51-73` — the `plan-status-form` entry's third
  pair quotes the leaf's `dispatch note` definition bullet as its As-it-stands, the text this
  package's leaf edit deletes. The entry runs :15–:133 and holds seven As-it-stands blocks —
  counted: `grep -n "As it stands"` over the file returns :17, :36, :51, :75, :89, :105, :120 within
  it — so the pair at :51-73 is its third. The amendment, in this package's commit:
  - remove that pair from the `plan-status-form` entry; the entry keeps its other six pairs, their
    As labels at :17, :36, :75, :89, :105, :120;
- The parked design's dangling pair:
  `ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_DESIGN.md:51-73` — its `plan-status-form` entry's third
  pair quotes the leaf's `dispatch note` definition bullet as its As-it-stands, the text this
  package's leaf edit deletes. The amendment, in this package's commit:
  - remove that pair from the `plan-status-form` entry (the entry keeps its other six pairs);
  - add the `## Code delta` section last of the three — the design form's fixed order is
    `## SPEC delta`, `## ARCHITECTURE delta`, `## Code delta`, which `planform.py` enforces —
    holding one entry whose heading links the skill source,
    `### [The development skill's *Plan status* section](../devpro/definitions/skills/development.py)`,
    whose As-it-stands quotes the two definitions verbatim as the S5 insertion of this package leaves
    them (read the landed `development.py` and quote it), and whose Becomes is the removed pair's
    Becomes text verbatim;
  - the deltas-applied check counts a pair whose entry heading carries a link target
    (`devpro/doccheck/plancheck.py:273` `_design_report` over every entry's pairs); the link check
    accepts a relative link to an existing non-`.md` file with no fragment
    (`devpro/dicing/linkcheck.py:84-92`), so the machine check holds at the parked plan's take-up.
- The parked plan's matching touches (`ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md`):
  - the header's entry counts (:6): "Its 8 SPEC delta and 5 ARCHITECTURE delta entries" becomes
    "Its 8 SPEC delta, 1 Code delta and 5 ARCHITECTURE delta entries" — counted against the design's
    entry headings, eight SPEC at :15, :134, :186, :220, :258, :305, :323, :357 and five
    ARCHITECTURE at :374, :408, :423, :482, :510;
  - P4's *Applies*: "(all 7 pairs)" becomes "(all 6 pairs)" — the entry's seven counted pairs less
    the moved one;
  - P6's done-line: "reports every pair landed" becomes the aggregate the check prints, with the
    numbers the amended design holds — `pairs: 24, landed: 23, pending: 1, drifted: 0, conflicting:
    0, problems: 0` — every pair landed but the Code delta pair P9 applies (24 As-it-stands blocks
    counted over the whole design; the moved pair keeps its link target, so it stays counted);
  - P9's *Applies*: "Applies no entry" becomes applying the amended Code delta entry, cited by its
    anchor; P9's done-line gains the deltas-applied run reporting `pairs: 24, landed: 24, pending:
    0, drifted: 0, conflicting: 0, problems: 0`;
  - P9's line-number facts (:333 `development.py:245`, :337 `:356-360`, :341 `:201`) — stale at HEAD
    already and moved by this change's edits — are re-derived against the skill source as this
    package leaves it, each restated as the search command and its answer
    (e.g. `git grep -n "## Plan status" -- devpro/definitions/skills/development.py`) rather than a
    bare line number, so the next reader re-runs rather than trusts.
- The doc-set search the application ends with
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)):
  `git grep -ln "the id the capture records" -- PROJECT_DOCS` returns the leaf and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — the latter's :8 is that leaf's
  own sentence about dispatch identity, still true after the move, no edit; the parked design's quote
  is resolved by this package's amendment in the same commit.

Verification: `just dev-check-design-deltas-applied` reports the SPEC pair landed (pairs: 1,
landed: 1, problems: 0); `just test render` passes (exit 0); `just test docs` reports
`links checked: …, broken: 0` and `documents checked: …, problems: 0`.

Done-line: `just dev-check-design-deltas-applied` reports the pair landed; `just test docs` reports
`broken: 0` and `problems: 0`.

### P3 The network-API defaults: the agents file's bullet and the skill's twin

Lifetime: shipped. Applies
[the agents file's network bullet](ACTIVE_DESIGN.md#devprodefinitionsharness_agents_filepy--the-agents-files-network-bullet)
whole and
[the development skill's text](ACTIVE_DESIGN.md#devprodefinitionsskillsdevelopmentpy--the-development-skills-text)'s
S1. One behavior change, one commit: the skill-side bullet and the agents-file bullet teach the same
defaults, and landing them apart leaves the set contradicting itself between commits.

Scope: `devpro/definitions/harness_agents_file.py`, `devpro/definitions/skills/development.py`
(the S1 bullet only), and `AGENTS.md` regenerated. No other file.

Facts it acts on:

- The agents-file bullet's site: `devpro/definitions/harness_agents_file.py:138-144` — the bullet
  ending "…reports it as a Blocker." (:143). The bullet becomes the design's text; the blocking-event
  sentence is deleted.
- S1's site: `devpro/definitions/skills/development.py:400-402` at HEAD (the Dispatch section's
  network bullet; locate by the quoted text — P1 has moved lines). The bullet becomes the design's
  S1 text.
- The two resulting sentences share their rule but not their bytes — the skill's reads "…in its
  brief; where the API publishes none…", the agents file's "…compliance is mandatory. Where an API
  publishes none…" — so no shared-constant obligation arises
  ([Shared text is one constant](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/shared-text-is-one-constant.md#shared-text-is-one-constant):
  byte for byte); a later wording change to one is the edit that changes both. Named here so the
  post-plan review sees it was considered, not missed.
- `AGENTS.md` at the repository root is the tracked generated output of the agents-file definition:
  the standing render's banner reads `devpro 0.18.1` and the generator's version is 0.18.1
  (`devpro/__init__.py:72`), so a regeneration diffs clean of version drift. The bullet's change is
  applied to `AGENTS.md` in place with the edit tools, and its equivalence to the generator's output
  is verified by rendering fresh into `.devpro-temp/` (`just render-agents-file opencode
  .devpro-temp/<scratch-path>`) and diffing the file's marker block against the fresh block: a fresh
  render never writes into the repository root — `render-agents-file` writes a fresh file (its own
  title, nothing past the closing marker), which would truncate this one. opencode is the harness
  whose agents file is named `AGENTS.md` (`devpro/harnesses/opencode.py:24`).

Verification: `git diff AGENTS.md` shows only the bullet's change; `just test render` passes
(exit 0); `just test docs` reports `broken: 0` and `problems: 0`. A test failing on behavior this
change does not state it changes is a finding, never edited to pass.

Done-line: `just test render` passes (exit 0); `just test docs` reports `broken: 0` and
`problems: 0`.

### PR1 Post-plan review

Lifetime: persistent. The reviewers are given the project documents and
[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), not this plan. The domains the plan changed substantively are
model-facing text — the development skill's and the agents file's rendered text — and the project
documents: the SPEC leaf, the parked design and plan; both domains are `devpro-prompt-engineer`'s,
so the panel is that one seat. The changed Python is text constants only: `just lint` and
`just test render` check it, and no behavior change escapes those two runs — a run that shows
otherwise adds the code seat. The reviewer writes their own review in `.devpro-temp/`,
independently; the session synthesizes it into `ACTIVE_PLAN_REVIEW.md`. The review document is never
diced; this row is `landed` in the commit that adds it; the review document is deleted in the commit
that lands the plan, not before.

Done-line: `just test docs` reports `broken: 0` and `problems: 0`.

### PB1 Post-plan burndown

Lifetime: persistent.

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.

Done-line: `just dev-check-plan` reports no problem.

## Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands. The drafting ticket: the
section's items are drafted from the review document — work packages under this section, one per
root-cause group, each with its own ID, status-table row, rating and one-commit close — then one
`devpro-prompt-engineer` usability review over the drafted items together, the revision applied, and
each item's row set by its state. Where the review finds nothing needing a fix, this ticket lands
having drafted no items and the plan ends.

The items move through the states individually, and the plan lands once the last item's row is
`landed`; this ticket stays `landed` throughout.
