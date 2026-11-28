# The record reads true: the documents' citations and the board's running set

From the accepted design `ACTIVE_DESIGN.md`: the ARCHITECTURE leaves' test-file citations reach the
tests that hold the cases today, the opencode capture reconciles the children the host has ended,
the board's agents column reads the closes that stand, and the reader derives one card per
dispatch. The owner's two skill-text fixes ride the plan as P5, whose scope states them. The
owner's zombie-resolution amendment rides the plan as B4: the board's zombie resolution is a
persisted discovery, the resolver's, and B1's fallback close is superseded by it.

## Status

| Package | State | Rating | Lifetime | Done-line |
| --- | --- | --- | --- | --- |
| P1 | landed: `c7090990` | mechanical | persistent | `just dev-check-design-deltas-applied`, `just dev-check-links` |
| P2 | landed: `063128fd` | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| P5 | landed: `4ba60bcb` | mechanical | shipped | `just test render`, `just lint`, `just dev-check-links` |
| P3 | landed: synthesis in `ACTIVE_PLAN_REVIEW.md` from three seats' reviews | expert | persistent | `just dev-check-links` |
| P4 | landed: B1–B3 drafted from the review, the usability round applied | expert | persistent | `just dev-check-plan` |
| B1 | in progress: dispatch running on its own model; W-4's contingent part dropped per the standing decision (b) | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just dev-check-links` |
| B2 | landed: `bc998d17` | mechanical | persistent | `just dev-check-links` |
| B3 | landed: `da008e09` | mechanical | shipped | `just test render`, `just lint`, `just dev-check-links`, `just dev-check-design-deltas-applied` |
| B4 | landed: `11129f7e` | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just dev-check-design-deltas-applied`, `just dev-check-links` |

### P1 Re-point the test-file citations in the project documents

Applies the design's four ARCHITECTURE re-point entries verbatim —
[why-there-is-no-verification-verb](ACTIVE_DESIGN.md#why-there-is-no-verification-verb),
[packaging](ACTIVE_DESIGN.md#packaging), [structural-rules](ACTIVE_DESIGN.md#structural-rules) (both
pairs) and [the-operational-context-stamp](ACTIVE_DESIGN.md#the-operational-context-stamp) — and
carries the two CONVENTIONS re-points the design deliberately does not (a CONVENTIONS change is no
design delta).

Scope, in files:

- `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md` — the As-text is the paragraph
  at lines 30-52's first two sentences (lines 30-34, from "`tests/test_devpro.py` holds the
  package's properties" through "holds the install and agents-file cases."); the paragraph's
  remaining sentences stand untouched.
- `PROJECT_DOCS/ARCHITECTURE/packaging.md` — the As-text is a passage of line 31, the second line
  of a list item: the replaced text is the passage, the item's framing and indentation stand.
- `PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md` — the As-texts are the sentences at
  lines 27 and 34, each inside its list item.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md` — the As-text is a
  passage of lines 42-44, a list item's continuation line.
- `PROJECT_DOCS/CONVENTIONS/adding-definitions/clause-paragraphs.md` — line 11 names
  `tests/test_devpro.py`; it names
  `tests/render/test_structural_rules.py`'s `test_the_join_sites_are_the_ones_the_corpus_holds`.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`
  — one substitution on line 13: `tests/test_devpro_profiler.py` becomes
  `tests/profiler/test_stamp.py`. Verified by re-reading lines 13-14 after the edit: the sentence
  still reads "`test_the_two_masks_redact_alike` over one sample list".

Facts, each with the command run and its answer:

- `ls tests/test_devpro.py tests/test_devpro_install.py tests/test_devpro_profiler.py` — none of
  the three exists; every citation of them is stale.
- `git grep -n test_the_join_sites_are_the_ones_the_corpus_holds tests/render/test_structural_rules.py`
  → `tests/render/test_structural_rules.py:322`.
- `git grep -n test_the_two_masks_redact_alike tests/profiler/test_stamp.py` →
  `tests/profiler/test_stamp.py:22`.
- `git grep -n test_every_import_is_at_module_level tests/render/test_structural_rules.py` → line
  182; the test's `offenders` list exempts five modules by name — `devpro/cli.py`,
  `devpro/dicing/cli.py`, `devpro/doccheck/cli.py`, `devpro/profiler/cli.py`,
  `devpro/dashboard/cli.py` — which is the "five modules" the packaging entry names.

Mechanical: the four entries apply as their `Becomes` blocks stand, verified by the deltas-applied
verb; the two CONVENTIONS edits are the two home substitutions above and nothing else.

The deltas-applied run reports every pair on the unapplied tree, so P1's run — taken on P2's not
yet applied pairs — fails on exactly two: `the-opencode-capture` (ACTIVE_DESIGN.md:108) and
`the-agents-column` (ACTIVE_DESIGN.md:135), pending until P2 applies them. That failure is the
breakage this package leaves, which P2 resolves; the package's own bar is its four re-point pairs
reading `landed` in the same run plus `just dev-check-links` passing. P2 runs second, and its run
reads all seven pairs `landed`.

### P2 The opencode capture reconciles the host's ended children; the board's close-set; one card per dispatch

Applies [the-opencode-capture](ACTIVE_DESIGN.md#the-opencode-capture) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column) (ARCHITECTURE delta) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column-1) (Code delta). One package: the entries
share `the-agents-column.md`, `devpro/profiler/read.py` and `profiler.ts`, and one commit closes
them together.

Scope, in files and symbols:

- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md` — the entry's As-text is a
  paragraph-suffix: the sentence "A child whose end signal never comes — killed, or still running —
  leaves the record as the acknowledgment wrote it, never marked running." closing the paragraph
  that ends the "Dispatched children" section (lines 59-60). The becomes text is applied in its
  place; its relative links stand as written, already target-relative.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — the entry's As-text is the
  paragraph "A **dispatch** is identified …" (lines 8-20), replaced whole.
- `devpro/harnesses/resources/opencode/profiler.ts` — the `experimental.idle` hook (lines 811-838):
  at each idle, for every child the `background` array names that no `ended` record yet closes, the
  capture reads the host's session status; where the status names the session's loop finished — the
  design's `idle` one — it writes an `ended` record into the store the child's id names, an event
  whose name is `ended` and no tool, its `at` the moment the host's status was read, and drops the
  child from the array it counts. What the capture verifies at write time is the runtime shape of
  the statuses it reaches: where the status it read names `idle`, it writes the record; where the
  read fails or names no `idle`, it writes none. The host's published declarations are the narrower
  surface the file already documents (lines 11-13: the declarations are narrower than what the
  runtime reports) — the facts below quote them; a runtime read they do not carry is the file's
  existing class of read, and the version numeral's one home stays the version-claims leaf.
- `devpro/profiler/read.py` — the close-set read (`_ended`, `child_episodes`, `running_dispatches`)
  and the acknowledgment collapse (`_opened`, `_dispatched`). The collapse is keyed on the harness
  and the child id, as the derivation's existing episode maps are (`_children`, `child_episodes`);
  the earliest acknowledgment's `at` is the opening, ties kept in the read's order; the hue rank
  counting dispatches, not acknowledgments, follows from the collapse — one `Dispatch` per key over
  the list `hues` enumerates. The keys that move with the collapse are the collapse's map's alone:
  `Dispatch.id` stays the bare child id, which the agents-column leaf states as the dispatch's
  identifier and the card's link and the plan-status note reader both read; the internal `hues` and
  `_ended` keys are the owner decision below, untouched by the design's statement. The close-set
  reads: the child's latest empty-background idle, converging to the true end; that idle standing as
  the store's last record; the capture's `ended` records; claude's `SubagentStop`; and, where the
  records close nothing — a store written under no reconciliation, or one no further record reaches
  — the dispatching session's idle whose `background` count is empty. The collapsed dispatch's
  fields, split as the derivation builds them: the fields the acknowledgment supplies — `at`,
  `session`, and `page` where it reads the record's session (the claude branch) — are the earliest
  acknowledgment's; the child-derived fields — `name` from the child's idle's agent type else the
  acknowledgment's `name`, and `model` from the child's latest call naming one — read as they do
  today through `_children` and `child_episodes`; `id` is the child id, the same across the
  acknowledgments the collapse joins.
- Tests pinning the behavior, updating them in scope: `tests/profiler/test_stores.py` (the five
  `running_dispatches` tests, first at lines 35, 56, 102, 167 and the killed-child case's
  precondition at line 103), `tests/profiler/test_capture.py` (the record-schema pins),
  `tests/profiler/profiler_contract_runner.ts` driven by `tests/profiler/test_runners.py` (the
  record construction's TypeScript contract), and
  `tests/dashboard/test_board_panel.py:456` (`test_more_running_dispatches_than_hues_share_a_color_rather_than_shift`).
- The one test that must fail before the fix, named by case:
  `def test_a_child_acknowledged_twice_opens_one_dispatch` in `tests/profiler/test_stores.py`, its
  docstring in the file's `clauses.TEST_PRECONDITION` style naming the defect — a child the capture
  acknowledged twice derives two running cards for one dispatch, identical in name, session, model
  and hue. Store shape, as the file's `test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle`
  builds its opener: one opencode parent store, `project/.devpro-temp/.profiler-opencode/s-parent.jsonl`,
  holding two acknowledgment records of that `opener` shape — `tool: "subagent"`,
  `child_agent_id: "c1"` — at two distinct `at`s, no resume record, no idle record; the child's
  store `c1.jsonl` empty of closers. Assertion pattern as the file's others:
  `[(d.id, d.at) for d in running_dispatches(project)] == [("c1", "<earliest acknowledgment's at>")]`
  — one card, the earliest `at`. It fails on the current derivation, which returns two such cards.

Facts, each with the command run and its answer, or the quoted line:

- `git grep -ln running_dispatches` → `ACTIVE_DESIGN.md`, `devpro/kanban/server.py` (imports
  `Dispatch`, `dispatch_notes` and `running_dispatches` at line 43, calls at line 262),
  `devpro/profiler/read.py`, `tests/dashboard/test_board_panel.py`, `tests/profiler/test_stores.py`.
  No signature change to `Dispatch`'s fields or `running_dispatches`' signature is planned — the
  design's Code entry moves the collapse's key, not the identifier `Dispatch.id` carries — and any
  that appears re-runs this search; the internal `hues`/`ended` key question is the owner decision
  (b) below, not a settled signature change.
- The version claim the reconciliation rides on has one home,
  `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-harness-resource-s-version-claims-testing.md`
  lines 14-15: "`profiler.ts`'s floor is 2.4.2, where the host serves the session status the
  capture's reconciliation reads and the child's session id is read at the result's top level". The
  package adds no second statement of the numeral.
- `just lint` checks `profiler.ts` against the host's published declarations at the version
  `package.json` pins, and mypy runs over `devpro`; the TypeScript contract tests run in the
  profiler surface.
- The session-status surface, as the declarations on disk carry it (versions 2.4.1, what
  `package.json` pins): the capture's plugin input is `@opencode/plugin`'s `Context`
  (`node_modules/@opencode/plugin/dist/promise/plugin.d.ts`), whose `session` is `SessionDomain`
  (`node_modules/@opencode/plugin/dist/promise/session.d.ts:214`) — a `Pick` of `SessionApi` naming
  no `active` member, so the session-status operation is not on the plugin's declared surface. The
  host client's declarations carry it: `session.active` →
  `Promise<{ [id: string]: SessionActive }>` (`node_modules/@opencode/client/dist/promise/client.d.ts:235-237`),
  and `SessionActive = { type: "running" }`
  (`node_modules/@opencode/client/dist/promise/generated/types.d.ts:107-109`). No `SessionStatus`
  type and no `"idle"` member stand in the published declarations at the pin — the design's "the
  `SessionStatus` whose `type` is `idle`" is a runtime shape, the live probe's question. The call
  the capture makes must still pass `just lint`'s `bunx tsc` over the shipped resources: where the
  declared types block the call, the narrowing is the executor's, local to the capture, and editing
  the declarations is out of scope.

### P5 The lifetime transition says shipped; the delta halves name As it stands and Becomes

The owner's two language fixes, resolved into one package: source edits
in the generator, the generated artifacts regenerated, one commit. Lifetime shipped — the skill
text reaches devpro's users; rating mechanical — every edit is the substitution stated.

Scope, in files and symbols:

- `devpro/definitions/skills/development.py` line 824 — the source of
  `references/release.md:22-23`: "persistent work is re-rated when its plan is taken into the
  release" — the lifetime transition, colliding with the Rating term. Becomes: "persistent work's
  lifetime is set to shipped when its plan is taken into the release".
- `devpro/definitions/skills/development.py` lines 152-153 — the source of the *Design* section's
  deltas-applied sentence: "the from-text is gone where the becomes-text does not contain it" —
  the design form names the pair's halves `**As it stands:**` / `**Becomes:**`. The quoted words are
  a locator for the span, quoted as P5 found them and live nowhere: the landed sentence is the
  Becomes text, which the burndown's B3 edits further at line 151. Becomes: "the
  as-it-stands text is gone where the becomes text does not contain it". The design side of the
  drafts' second fix needs no edit: the generated `references/design.md:20` prints
  `**As it stands:**` and `**Becomes:**` today, verified — the assertion holds there before P5
  runs, and P5 changes only the two spans this scope names.
- The record's holds of the two coinages —
  `PROJECT_DOCS/ARCHITECTURE/the-package-lifetime-scale.md:16` ("re-rated") and
  `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md` lines 3-4
  and 10 ("from-text"/"becomes-text") — are decision (d) below, not P5's scope: no
  design entry carries them, and a design amendment is not the executor's or this plan's to make.
- Regeneration: `just agents` after the source edits — it rebuilds the wheel, installs this
  checkout's set, and rewrites the installed skill files and `AGENTS.md`. The installed skill files
  are gitignored (`.gitignore:27`, `.opencode/`) and reach no commit; `AGENTS.md` is tracked and is
  committed in the one commit. `git grep -n "from-text\|re-rated" AGENTS.md` answers nothing —
  neither old phrase stands in it, so the regeneration is expected to change no tracked file; the
  commit carries whatever it does.

Facts, each with the command run and its answer, or the quoted line:

- The plan's locators are the generator's lines, the drafts' being the installed text: the
  deltas-applied sentence stands at `devpro/definitions/skills/development.py:152-153` today, and
  the drafts cite it at the installed `SKILL.md:116-117`, where the sentence no longer stands — it
  stands at `SKILL.md:109-110` (grep answer). The first fix's citation, `release.md:22-23`, matches
  the installed line. The citation drift is the drafts' own to reconcile, and the design amendment
  is decision (d)'s — the plan does not make it.
- `grep -rn "re-rated" devpro/definitions .opencode/plugins/devpro` → three hits, all the coinage:
  `devpro/definitions/skills/development.py:824`, the installed wheel's copy of the same line
  (`.opencode/plugins/devpro/tools/devpro/definitions/skills/development.py:824`), and
  `.opencode/plugins/devpro/skills/development/references/release.md:22`. Plain `grep` reads the
  installed tree because `git grep` cannot: `.opencode/` is gitignored (`.gitignore:27`) and
  `--untracked` does not search ignored files — the greps below are plain `grep` for that reason,
  over the generator and the generated tree, the record's leaves being the owner decision's.
- `grep -rn -e from-text -e becomes-text devpro/definitions .opencode/plugins/devpro` → the
  generator's deltas-applied line (152-153 as P5 found them; the line the burndown's B3 edits), its
  installed wheel-copy, and the installed `SKILL.md:109-110` — the installed line's number shifts
  with each regeneration — and no hit in the
  generated `references/design.md`, whose line 20 prints the pair labels (verified above).
- `grep -rnE "\brates\b|\brated\b" --exclude-dir=__pycache__ devpro/definitions
  .opencode/plugins/devpro/skills/development` → every hit the Rating's but the one lifetime sense:
  `guide.py:340` ("package rated `mechanical`"), `development.py:258` ("rated as *Dispatch* rates
  its dispatch"), `SKILL.md:215` (the same sentence rendered), and the fix's target
  `release.md:22`/`development.py:824`. The common noun "rate" also names request rates
  (`SKILL.md:328`, "rate, concurrency, retry") — the request rate, not the Rating's, outside the
  collision and outside the inflected grep.
- The delta-application verb the sentence describes is code, not text:
  `check-design --deltas-applied` reads the pairs' `**As it stands:**` / `**Becomes:**` labels;
  the skill-text fix changes no verb's behavior, and P1's and P2's done-lines that run it are
  unaffected. This plan quotes no old form of the sentence: no "from-text" and no "re-rated" stands
  in it outside this package's own facts.

Done-when, the drafts' own two criteria as the greps an executor runs once at the package's end:

- `grep -rn "re-rated" devpro/definitions .opencode/plugins/devpro` → nothing — the lifetime
  transition names shipped, and no re-rating coinage survives the skill text or the generator.
- `grep -rn -e from-text -e becomes-text devpro/definitions .opencode/plugins/devpro` → nothing —
  both texts name the pair's halves by the terms the design form prints (`**As it stands:**` /
  `**Becomes:**`), the design side verified above and the skill side the substitution's.

No runner target checks the skill's wording — the render suite pins no sentence of
`references/release.md` or `SKILL.md` — so the Status table's done-line for P5 keeps the closest
real targets, the regression guard the regeneration owes: `just test render` (the surface
`devpro/definitions/` maps to), `just lint`, `just dev-check-links` (the record edit's leaf, if
decision (d) adopts it). The greps above are the wording observation; this paragraph and
they are its one home.

One commit closes the package — the source edits and the regenerated tracked outputs together.

## Scope boundary

Two stale citations found while drafting that no design entry and no brief carries; they are not
this plan's scope, and nothing here edits them:

- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md:6`
  cites `tests/test_devpro.py::test_a_filled_value_carrying_a_hole_reaches_the_body_literally`;
  `git grep -ln test_a_filled_value_carrying_a_hole_reaches_the_body_literally tests devpro`
  answers `tests/render/test_families.py`. Recommended to ride the post-plan review (P3): the
  finding lands in `ACTIVE_PLAN_REVIEW.md` and its fix in a burndown item; a CONVENTIONS citation
  against the code is `devpro-prompt-engineer`'s seat.
- `ROADMAP.md` names `tests/test_devpro.py` in two tickets, each future intent the roadmap's to
  keep current: line 119, in the "### (STICKY) Periodic load-bearing-ness pruning pass" ticket, and
  line 175, in the "### The double-delivery check fills only the claude family under the claude
  harness" ticket. This plan edits neither ticket.

## Owner decisions at approval

Two open items the design left, plus one the review raised, each naming its consequence; none is
silently absorbed:

- **(a) The live probe.** The active map's surface is running-only at the pin (`SessionActive =
  { type: "running" }`, no `idle` verdict), so the design's trigger — "where the status for a child
  is the `idle` one" — cannot fire on it as the declarations print it: the close rule the capture
  must implement is not settled by the surface alone, and the probe settles what the map actually
  reports. The probe observes the active map's behavior for the three cases the close rule must
  distinguish: a child that ended on a `shell` record — absent from the map, or listed with a
  non-running type; a child still running — present, `running`; a child acknowledged but not yet
  started — absent, the not-started ambiguity the close rule must guard, e.g. by requiring the
  child's store to hold records before absence closes it. The recommended reading the probe
  validates: the capture writes the `ended` record where the idle listing names a child the active
  map does not, and the child's store holds records — absence plus a started store ends it; the
  probe is what turns the recommendation into the observed rule. The owner strikes or keeps it at
  approval. The three cases name the store states the close rule must distinguish; a fourth is
  constructible and the probe observes it too: the parent idles again after the capture has already
  written a child's `ended` record — the map's report for that child (absent, or still listed) and
  the capture's not writing a second close, the re-observation the close rule's idempotence needs.
  Decision: whether P2's commit also widens `ROADMAP.md`'s "### The opencode capture's
  host-shape read is verified by live dispatch alone" ticket — its protocol extended to the
  idle-status observation and the cases above, dated as the ticket requires. Consequence: a
  yes changes the plan — it adds `just dev-check-roadmap` to P2's done-line and the ROADMAP edit to
  P2's commit; a no leaves the plan as it stands. Either answer changes P2's close-set
  implementation with the answer: the observed rule the probe gives replaces the recommended
  reading, and the owner decision is where it stands recorded. Recommended: yes, one edit, same
  story — and the recommended reading kept unless the probe contradicts it.
- **(b) The internal hue and ended keys.** The design's Code entry keys the collapse on the harness and
  the child id; it leaves the internal `hues` map and `_ended` set keyed by the bare child id, as
  they are today — so a claude `a1` beside an opencode `a1` (the claude case at
  `tests/profiler/test_stores.py:35` uses exactly `a1`) shares one hue rank and one ended
  membership across the two stores. Decision: whether P2's `read.py` scope also moves those two
  internal keys to `(harness, id)` pairs, as the episode maps the design's clause points at are
  keyed. Consequence: a yes widens P2's `read.py` scope beyond the design's Code entry's literal
  statement, to be added to the design as an entry before the dispatch; a no leaves the keys and
  the collision as the design leaves them. Recommended: no — the collision is today's form, rare,
  and the card's identifier the leaf states stays bare either way. Asked this session: the
  burndown's B1 marks its keyed close-set and its tests contingent on the answer.
- **(c) The parentID/agent/model adoption.** Adopting the host's `session.list()`'s `parentID`, `agent`
  and `model` fields is out of this plan's scope, as recommended at design time. Decision: whether
  the owner adds a `ROADMAP.md` ticket for it at approval. Consequence: either answer changes no
  plan text — a yes files the ticket outside this plan. Recommended: yes, ticketed separately.
- **(d) The record's coinages.** The project documents hold both old terms where the drafts' fixes
  only cover the skill text: `PROJECT_DOCS/ARCHITECTURE/the-package-lifetime-scale.md:16` ("a
  persistent package taken into a release is re-rated shipped before the hardening plan runs") and
  `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md` lines 3-4
  and 10 ("the from-text is gone…", "each pair's from-text"). No design entry carries either leaf.
  The owner chooses between two reachable outcomes: the first — the drafts read at their letter — the
  fixes stop at the generated skill text, the record keeps both coinages, and amending them runs
  through design entries the owner routes to `devpro-architect`, a design amendment being no plan's
  to make in an executor's commit; the second — the drafts' condition read as the word's one root —
  both record passages change in P5's commit, P5's scope grows by the two substitutions (the
  lifetime-scale line becomes "a persistent package taken into a release has its lifetime set to
  shipped before the hardening plan runs"; the delta-application leaf's "from-text"/"becomes-text"
  become the as-it-stands/becomes halves), and P5's greps run over the record's two leaves too.
  Consequence: the first leaves P5's scope, done-line and greps as stated; the second adds the two
  substitutions to P5's commit, extends the done-line's link check coverage already named, and the
  greps' paths gain the two leaves. Recommended: the first — the letter of the drafts names the
  generator and the generated text only, and the record's holds are a design amendment's to route.

### P3 Post-plan review

The plan holds a shipped package (P2), so the post-plan review runs. Reviewers, one per domain the
plan changed substantively: the project's coder agent (the Python and TypeScript changes),
`devpro-architect` (the ARCHITECTURE leaves and the read's structure changed), and
`devpro-prompt-engineer` (the project documents and the capture's model-facing text changed). No
README or human-facing guide changes, so no `devpro-tech-writer` seat. The reviewers are given the
project documents and `ACTIVE_DESIGN.md`, not this plan. Each writes their own review in the
scratch directory, independently; the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`, de
duplicated and reconciled, without waiting for an approval between the last report and the
write-up. The review document is never diced, and is deleted in the commit that lands the plan.

Rating: expert. Lifetime: persistent — the review document is tracked until the plan's landing
commit deletes it. The review document is a top-level `.md` the link check reads, and the package
changes no code — hence the row's done-line.

## Post-plan burndown

The drafting ticket's row stands in the Status table and still moves through the states, as the
process's *Post-plan review* section requires: the items it drafts are packages under this section,
each with its own heading, row, rating and one-commit close, the items move through the states
individually, and the plan lands once the last item's row is `landed`.

The items are drafted from `ACTIVE_PLAN_REVIEW.md`, the synthesis of the three seats' reviews of the
landed commits `c7090990` (P1), `4ba60bcb` (P5) and `063128fd` (P2); B4 is drafted from the design
amendment the owner decided this session, recorded in `ACTIVE_DESIGN.md`'s Code delta. Terms the
section uses: the
leaves are the `PROJECT_DOCS/` files the ARCHITECTURE and CONVENTIONS trees hold; the record is
those documents together; the drafts are the installed skill text the generator renders; the
design's delta pairs are the `the-opencode-capture` and `the-agents-column` entries under
`ACTIVE_DESIGN.md`'s `## ARCHITECTURE delta` — and, since the amendment, its `## Code delta` — the
As-it-stands/Becomes blocks the deltas-applied
verb reads.

The findings group by root cause into three packages: the read's close-set (W-2, W-4) in B1, the
ranking rule's statement (W-3) in B2, and the smaller text corrections (W-5, N-2, M5, N-4) in
B3; C-2 — the fallback close — the design amendment supersedes, and it is B4's, not B1's. They
dispatch in that order — B4, then B1, then B2, then B3 — each committing only its own paths, and
B3's re-wrap of the delta pairs' targets lands last, after B2's sentence. Two findings draft no
package, held for the owner's decisions: C-1 (the capture leaf's trigger sentence) awaits decision
(a), and N-1 (the record's retired coinages) awaits decision (d). Riding that same route are W-1 and
the wording findings M1–M4, whose edits sit inside those two delta pairs' applied text — a word-level
change there drifts the pairs the deltas-applied verb reads (`_pair_state`,
`devpro/doccheck/plancheck.py:212-232`), so they amend together with C-1 or not at all; a
whitespace-only re-wrap does not drift them (`_normalized`, `devpro/doccheck/plancheck.py:192-194`),
which is why N-4 drafts in B3. N-5 (the host's `session.active()` return shape) drafts no package
either: it feeds the ROADMAP ticket decision (a) may widen. One obligation the opening carries
because it governs the section's output: B3's M5 regenerates the installed skill text through
`just agents` — durable model-facing output under the project's subagent-handling rule — so its
replacement sentence gets `devpro-prompt-engineer` review before the regeneration ships; the gate
itself is B3's to name.

N-6's two citations split, both checked on the tree before drafting:

- `the-operational-context-stamp.md:43` holds: `tests/profiler/test_capture.py` pins the schema
  numeral (`record["v"] == 4`, line 46) and a record's field set (`idle_keys`, line 573) — the
  review's "pins no `SCHEMA_VERSION`" read the constant's name, not the pin. No item.
- `packaging.md:31` holds in its two sentences read together — the wiring carve-out the exemption
  tuple does not carry is named by the test's own comment
  (`tests/render/test_structural_rules.py:192-196`) and by the leaf's next sentence
  (`packaging.md:32`). The residual accent — the test exempts the wiring's imports by reading them
  from the module, not by name — is the one clause B3 adds, in the sentence the delta pair's
  passages do not carry.

N-7 drafts no edit: both plan pointers ("the design's `## Drafts`", `ACTIVE_PLAN.md:6` and `:169`)
dropped in the drafting turn, committed `7fc693e4` — the sites resolve, and no edit is owed.

### B4 The zombie resolver: the board's zombie resolution as a persisted discovery

The owner's decision this session, applied as the design's two new Code delta entries —
[the-opencode-capture](ACTIVE_DESIGN.md#the-opencode-capture-1) and
[the-agents-column](ACTIVE_DESIGN.md#the-agents-column-2) — whose pairs supersede the fallback
close's in-memory form: the zombie's end becomes a discovery the resolver persists into the child
stores, and the reader closes on the record. The amendment moves the two ARCHITECTURE delta pairs'
blocks with it — their As-blocks hold the passages as they stand and their Becomes-blocks the
supersession the Code delta pairs carry at their tails — so the leaf text this package applies is
those Becomes-blocks, and one deltas-applied run at the package's end reads all nine pairs `landed`.
A run taken before the package applies them reads the two ARCHITECTURE delta pairs and the two Code
delta pairs `pending` — the breakage this package leaves behind it, as P1's run read its two. B3
landed `da008e09` beside that run: its own edits' pairs read `landed` in it, and the `pending`
lines are the amendment's, B4's to resolve. B1's C-2 scope is
superseded by this package; B1's remaining scope — W-2's join scoping and the W-4 contingent part —
stands. This package dispatches before B1.

SPEC needs no delta, the judgment the design's entry does not carry: the outcome SPEC states — one
card per dispatch of an agent that is working now — is what the discovery restores, and the board's
own statements stand, the derivation reading records and never a measurement and never a poll, the
observation the resolver makes the recording side's, the same read the capture's reconciliation
makes.

Scope, in files and symbols:

- the resolver — a module beside `devpro/profiler/read.py`, its cycle the board server's poll's
  tail: it runs in the poll loop after the read, its cadence the poll's `POLL_SECONDS`
  (`devpro/kanban/server.py:59`) — the self-healing schedule, a missed event caught on the next
  tick, the cadence the bound on a ghost's board life — and a resolver entry point the tests call
  directly. It queries `running_dispatches` for the
  running set as the stores view it, and takes the disjoint — running in the stores, absent from
  the host's active map — as the zombie set. Where the set is non-empty it writes a discovery event
  into each zombie child's store, its `at` the comparison's own moment.
- the host client in the server process — the Python side's read of the host's active map, the same
  operation the opencode client serves as `session.active()`
  (`node_modules/@opencode/client/dist/promise/client.d.ts:235-237`), the surface the capture's
  plugin reads through its context (`devpro/harnesses/resources/opencode/profiler.ts:247-267`).
- the synthetic record type — `event: "discovered"`, an event and no tool beside the real records',
  carrying the record's identifying fields alone: `v` at the capture's `SCHEMA_VERSION`
  (`devpro/profiler/values.py:18`, the numeral's one home), `harness` the store's, `session` the
  child's id, `at` ISO-8601 the comparison's moment — no tool, no model, no agent type, no duration.
  Its `at` an exclusive outer bound on the true termination time, a discovery and not a termination.
- the started-store guard — a child acknowledged but not yet started stands in the running set and
  is not resolvable; the guard is `open()`'s store-presence test (`profiler.ts:949-954`, its comment
  the rule), not the `started` tool-call map (`profiler.ts:708-718`), which holds no child session.
  The resolver's candidates are the reader's running set filtered to children whose stores hold
  records; the child whose store holds only an idle record is started, and the reader's last-record
  rule already closes it, so it stands in no running set the resolver queries — the guard excludes
  the child whose store holds no record at all, the one acknowledged and never started.
- the loop closure in `devpro/profiler/read.py` — the close-set (`_ended`) reads the synthetic type
  as a close member, and `child_episodes` (`read.py:52-86`), which is where the `ENDED` join lives
  (`read.py:77-78`), fills from no discovery event: the synthetic type stands as a close member of
  the close-set without entering the episode map the joins read, and where a store holds both an
  `ended` and a discovery event the earliest is the one the read takes, the read's rule over
  close-set members.
- the pairs' application — the two ARCHITECTURE delta pairs' Becomes-blocks into
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md` and
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`, the deltas-applied verb
  reading all nine pairs `landed` when the package lands.

The tests that must fail before the fix, named by case:

- `test_a_discovery_event_closes_a_dispatch_the_records_close_nothing`
  (`tests/profiler/test_stores.py`, the file's `clauses.TEST_PRECONDITION` style): a child's store
  holding an opener and no closer, plus a discovery record of the synthetic shape the resolver
  writes — `running_dispatches(project) == []`. Fails today: no synthetic type is a close member,
  and the card runs forever.
- Beside it, pinned in the same commit: the guard's test (an acknowledged-not-started child gains
  no discovery event), the resolver's own (a store-held running child absent from a stand-in host's
  active map gains one whose `at` is the comparison's moment; a child the map names gains none),
  the join's scope (`tests/profiler/test_tree.py`: duration, agent type and model still read the
  child's idles where a discovery event stands), the earliest-close case, and the board's
  end-to-end case (`tests/dashboard/test_board_panel.py`): a resolver entry point called directly
  with a stand-in host, then a board-poll iteration — one agents column, a child's store holding an
  opener and no closer, the stand-in host's active map omitting it — the column drawing no card for
  it, the observable the schedule's cadence gives the test without a clock.
- The existing tests the package moves, updated in scope: `tests/profiler/test_stores.py:102`
  (`test_an_opencode_dispatch_whose_child_idled_last_ends_at_that_idle` — its result stands, the
  idle-only child closed by the last-record rule and candidate for no discovery event),
  `tests/profiler/test_stores.py:204`
  (`test_an_opencode_dispatch_ends_at_the_captures_ended_record` — the close the discovery type
  shares, read under the earliest rule), `tests/profiler/test_tree.py` (the dispatch-row tests
  whose episode-map shape the close-set change touches), `tests/profiler/test_capture.py` (`:46`
  the schema numeral, `:573` the record field set the discovery event must fit), and
  `tests/dashboard/test_board_panel.py` (the existing board cases building the column from
  acknowledgment-only stores).

Facts, each with the quoted line or the command run and its answer:

- The board caches no derivation: `_read_stores` (`devpro/kanban/server.py:259-262`) assigns
  `self._agents = running_dispatches(self.root)` on every poll, and the stores are watched as
  directories (`the-agents-column.md:44-47`), so the discovery event's write surfaces within the
  panel's poll — the ghost-free outcome the design's SPEC judgment rests on
  (`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md:3-4`).
- The active-map read's shape question reaches the resolver's client as it reaches the capture's:
  the review's N-5 (`ACTIVE_PLAN_REVIEW.md:85-87`) — the runner models the bare map, and the first
  live run settles it — is the resolver's too, its wrong guess the same cost.
- The pairs' As-blocks match the leaves as they stand: `just dev-check-design` reports the two
  Code delta pairs' and the two ARCHITECTURE delta pairs' froms found; the five remaining
  `from not found` reports are the applied P1 pairs' historical froms, the state P1's section
  documents.
- The relocated As-blocks: the two ARCHITECTURE delta pairs' As-blocks hold the passages as they
  stand since the amendment — the applied P2 text — where they held the pairs' pre-application
  froms when P2 drafted them. The verb's authority is the pair's own form, each pair's As and
  Becomes read against its target (`_pair_state`, `devpro/doccheck/plancheck.py:212-232`), and
  `just dev-check-design` reports those two froms found — the shift is the amendment's, stated here
  so nobody re-litigates it.

Rating: expert — the discovery loop, the synthetic type's semantics and the close-set's earliest
rule are one semantics beside the reader's. Lifetime: shipped. One commit closes the package — the
resolver, the reader's close, the tests and the two leaves' applications together, committing only
its own paths.

### B1 The read's close-set: the join scoped to the child's idles, keyed close-set members

W-2 and W-4 are one root cause: the close-set the P2 code delta built lives inside the episode
map, keyed on the bare child id. C-2's fallback close is superseded by B4 — the zombie resolver's
persisted discovery replaces the fallback's in-memory derivation — and B1's remaining scope is the
join's scope and the keys. What leaves with C-2, named: the fallback-close scope bullet, its test
`test_a_dispatch_whose_records_close_nothing_ends_at_the_dispatchers_empty_idle`, and the fact
naming `the-agents-column.md:22-26` and `the-opencode-capture.md:69-71` — the leaf clauses those
named are replaced by B4's pairs. One package, one commit.

Scope, in files and symbols:

- `devpro/profiler/read.py` —
  - the join scoped to the child's idles (W-2): the `ended` close leaves the episode map the render
    reads — `_dispatched`'s name and `joined_session`'s `agent_type`, `model` and `duration_ms` read
    the child's idles alone, as `the-opencode-capture.md:67` states — while `_ended` reads the
    `ended` records as close-set members of its own.
  - the keyed close-set (W-4), contingent on decision (b) answered yes: `_ended`'s membership and
    `hues`' rank map keyed on the harness with the child id, as the collapse and the episode maps
    are keyed. `Dispatch.id` stays the bare child id — the identifier the-agents-column states, the
    card's link carries and `dispatch_notes` matches.
- Tests pinning the behavior: `tests/profiler/test_stores.py` (the cross-harness
  case), `tests/profiler/test_tree.py` (the join's scope, whose dispatch-row tests are the join's
  surface), `tests/dashboard/test_board_panel.py` (the board's end-to-end case, contingent with the
  keyed close-set: one `serve`, one agents column, an opencode `a1` closed and a claude `a1` open —
  the column draws the claude card alone).

The tests that must fail before the fix, named by case:

- `test_the_join_reads_the_childs_idles_where_an_ended_close_stands`
  (`tests/profiler/test_tree.py`): the child's store holds a call, an idle stamping the agent type
  and model (`_idle_store`, `tests/profiler/conftest.py:229-257`, which emits idle records only),
  and the `ended` record appended the way `tests/profiler/test_stores.py:204-240` writes it, into
  the child's store — no helper writes one today. The dispatch row keeps the idle's agent type,
  model and duration. Fails today: the join reads the `ended` record's nulls and falls back to the
  acknowledgment's.
- Contingent on decision (b) answered yes — the keyed close-set's tests, which pin the fix and fail
  on today's bare-id set:
  - `test_an_ended_close_for_one_harness_ends_no_claude_dispatch_of_the_same_id`
    (`tests/profiler/test_stores.py`): the opencode child `a1`'s store holds an empty-background
    idle — the episode whose key the bare-id set flattens — and no stop closes the claude `a1`.
    Fails today: `_ended` adds the flattened bare `a1` and ends the claude dispatch; an `ended`
    record alone flattens nothing, `child_episodes` keying it `(harness, id)` and `_ended` adding
    the episode's child id bare. After the fix the surviving card is the claude one, asserted by its
    fields — `[(d.id, d.session) for d in running_dispatches(project)] == [("a1", "s-parent")]` —
    the two cards sharing the id `a1`.
  - the board case above: the same two stores through one `serve`, the agents column drawing the
    claude card alone; `just test kanban` holds it.

Facts, each with the quoted line or the command run and its answer:

- `read.py:74-77` joins every `ended` record into `child_episodes`' map, which `joined_session`
  (`read.py:94-107`) and `_dispatched` (`read.py:237-246`) read; for a reconciled child that idled
  before its close, the idle-stamped agent type and model fall back to the acknowledgment's, and the
  duration runs to the status-read moment.
- The flattening: `child_episodes` keys `(harness, id)` (`read.py:69-84`) and `_ended` adds the
  episode's child id bare (`read.py:261-271`), as `hues` keys bare (`read.py:154`); the claude
  fixture dispatches `a1` (`tests/profiler/test_stores.py:35-50`), and the flattening an `ended`
  close rides is the episode's — the opencode `a1`'s empty-background idle is what flattens onto the
  claude id, an `ended` record alone adding nothing bare.
- SPEC's outcome the close-set serves: "one card per dispatch of an agent that is working now"
  (`PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md:4`).
- The board is the derivation's one consumer: `devpro/kanban/server.py:43` imports it, `:262` calls
  it.
- Decision (b) — the internal hue and ended keys — left the keys bare when they were read-only
  histories; the review's W-4 records the premise gone now that `ENDED` closes exist. B1's keyed
  close-set waits on the owner's answer, asked this session: a yes holds the scope bullet, its test
  and the board case in this package; a no drops them from it, B1 lands the join's scope with the
  keys as the decision left them, and the cross-harness collision stands as the
  review records it.

Rating: expert — the join's scope and the keys are one derivation's semantics.
Lifetime: shipped. One commit closes the package — the `read.py` change and its tests together,
committing only its own paths; under decision (b) answered no, the keyed close-set, its test and the
board case drop from the commit.

### B2 The agents column states where the joined acknowledgments rank

The review's W-3, as the coder seat found it: the rank is over dispatches and the design's sentence
holds, but the leaf's ranking paragraph does not state where a collapsed dispatch's joined
acknowledgments rank — and the shift a second acknowledgment's collapse produces is the property the
leaf states, "stable while the dispatch runs" (`the-agents-column.md:31-32`), left unstated. The
leaf's existing sentence already states where the opening ranks ("orders it by the opening record's
`at` — the dispatch's first opening", `the-agents-column.md:29`); what it does not state is the
joined follow-up acknowledgments' rank, and that is the one thing this package writes. No code
change, and no gate: the code ranks from the collapsed opening by construction — `_opened` keeps the
earliest acknowledgment where both `at`s read as moments and the first-read one otherwise
(`read.py:177-186`), and `running_dispatches` ranks the collapsed history (`read.py:152-156`) — so
the drafter's read of those lines stands in the facts below as the fact behind the sentence, not as
a gate the package runs.

Scope, in files:

- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md` — one sentence added to the
  ranking paragraph (lines 28-37, outside the delta pairs' applied text — the `the-agents-column`
  pair's Becomes block ends at line 26): the acknowledgments the collapse joins rank at the opening —
  the earliest acknowledgment where both `at`s read as moments, the first-read one otherwise — and a
  joined acknowledgment opens no rank of its own.

Facts:

- The coder seat's probe (`.devpro-temp/review-coder.md`, finding 2), restated on the running set it
  used: with `c1@:00` and `c2@:01` running, a late second acknowledgment `c1@:02` appended — the
  uncollapsed read gave it a rank slot of its own in the at-order; the collapsed read ranks it at the
  opening, and the sentence states that, so no reader expects the uncollapsed behavior from the
  board.
- `_earlier` (`read.py:182-186`) keeps the first-read acknowledgment where an `at` does not read as a
  moment — a tie, a null, a malformed `at` — which is why the sentence says "where both `at`s read as
  moments" and not "the earliest" alone.

Rating: mechanical. Lifetime: persistent. One commit closes the package — the sentence, committing
only its own path. Done-line: `just dev-check-links` (the sentence sits outside the delta pairs'
text; the deltas-applied verb cannot see it, so it checks nothing here).

### B3 The record's smaller corrections

One package for the text corrections no design pair carries and no owner decision gates: each edit
is the substitution stated, and one commit closes them.

Scope, in files:

- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md:6` —
  the citation `tests/test_devpro.py::test_a_filled_value_carrying_a_hole_reaches_the_body_literally`
  (W-5) names a file the tree no longer holds; it names `tests/render/test_families.py:358`, where
  the test stands. Verified: `command ls tests/test_devpro.py` answers nothing;
  `git grep -n test_a_filled_value_carrying_a_hole_reaches_the_body_literally tests` answers
  `tests/render/test_families.py:358`.
- `devpro/profiler/read.py:66-68` — the episode contract's docstring claims the last-record rule's
  safety as its own ("a closed child writes no second close"); it comes to name `_reopened` as what
  makes the rule safe, as `_ended`'s docstring reads it (N-2). No code change — the resume path is
  pinned (`tests/profiler/test_stores.py:243-296`).
- `devpro/definitions/skills/development.py:149-153` — the deltas-applied sentence names each half
  two ways (M5 and its other half): "each pair's `becomes` block" in the first line, and "the
  as-it-stands text" against "the becomes text" in the second; both halves come named the way the
  design form prints them — the form's home is the skill's *Design* section
  (`development.py:872-873`: "a pair's passage marked `**As it stands:**` and its replacement
  `**Becomes:**`"), and `planform.py:41-42` is the verb's constants, the check's reading of that
  form. The replacement sentence, drafted and reviewed as durable model-facing text, applies
  verbatim over lines 151-153 (the re-wrap to the section's measure included): "The design's delta
  application is verified by the dicing verb `check-design --deltas-applied`, which confirms each
  pair's `**Becomes:**` block occurs in its target with each run of whitespace read as one space,
  and its `**As it stands:**` block is gone where the `**Becomes:**` text does not contain it; the
  application is done when that run reports every pair landed." Then the regeneration, as P5 ran
  it — the installed skill files are gitignored, and the plan carries no coinage the regeneration
  could move (P5's grep verified that).
- `PROJECT_DOCS/ARCHITECTURE/packaging.md:32` — one clause added to the second-exception sentence
  (N-6's packaging half): the test exempts the wiring's imports by reading them from the module
  (`_hook_wiring_imports`), not by name. The sentence pre-dates P1 and sits outside the packaging
  delta pair's passages, so the edit drifts nothing; the pair's own passage, ending "exempts by
  name.", stands untouched.
- The reflowed passages (N-4), judged worth a narrow pass, the figures from the tree. The stamp
  leaf: P1's substitution reflowed `the-operational-context-stamp.md:42-44` from its paragraph's
  90–100-character measure (lines 41-45, before and after P1 alike) into 137 and 156. Packaging: the
  paragraph around `packaging.md:31-32` (lines 24-36) measures 87–99 today apart from the two long
  lines P1's substitution left at 147 and 168; before P1 the same paragraph measured 87–100 apart
  from line 32's 157 — a long line P1 did not create, and the re-wrap brings it under the measure
  with the others. Both passages re-wrap to their file's paragraph measure, each line shorter than
  the 147/168 and 137/156 it replaces. The edit is whitespace-only, which the deltas verb
  cannot see and need not (`_normalized`, `devpro/doccheck/plancheck.py:192-194`), so the
  pairs stay `landed`. The source-line-width leaf's decline does not reach this: it is a document's
  paragraph measure, not source width.
  `why-there-is-no-verification-verb.md` drafts no reflow: its paragraph run-on pre-dates P1
  (verified against `c7090990~1`) and its lines sit in the file's existing measure.

Done-when, the checks an executor runs once at the package's end:

- `git grep -n test_a_filled_value_carrying_a_hole_reaches_the_body_literally PROJECT_DOCS` → the
  re-pointed line only.
- The regenerated deltas-applied sentence read against `development.py:872-873`: each half named the
  way the form prints it.
- The two re-wrapped passages' lines measure within their files' paragraph norms, and the packaging
  sentence names the carve-out's mechanism.
- `just dev-check-design-deltas-applied` still reads every pair `landed`.

Rating: mechanical. Lifetime: shipped — the skill-source edit reaches the install. Done-line:
`just test render` (the surface the regeneration's regression guard reads), `just lint` (the
docstring edit's surface), `just dev-check-links`, `just dev-check-design-deltas-applied`. One
commit closes the package, committing only its own paths.

### P4 Post-plan burndown

The items B1–B3 are drafted above from `ACTIVE_PLAN_REVIEW.md`; B4's scope is the design amendment,
and its Reviewer facts (N-5) are the review's; the section's opening records what
is held out for the owner's decisions, the routes that ride them, N-6's split and N-7's record. The
prompt-engineer usability review over the drafted items ran
(`.devpro-temp/burndown-review-findings.md`), and its revision is applied in this section — per the
process, the revision is not re-reviewed. What remains before the items dispatch: nothing in this
ticket; the items' own states move as their packages run.
