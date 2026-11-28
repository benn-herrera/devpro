# The record reads true: the documents' citations and the board's running set

From the accepted design `ACTIVE_DESIGN.md`: the ARCHITECTURE leaves' test-file citations reach the
tests that hold the cases today, the opencode capture reconciles the children the host has ended,
the board's agents column reads the closes that stand, and the reader derives one card per
dispatch. The owner's two skill-text fixes (the design's `## Drafts`) ride the plan as P5.

## Status

| Package | State | Rating | Lifetime | Done-line |
| --- | --- | --- | --- | --- |
| P1 | landed: `c7090990` | mechanical | persistent | `just dev-check-design-deltas-applied`, `just dev-check-links` |
| P2 | landed: `063128fd` | expert | shipped | `just test profiler`, `just test kanban`, `just lint`, `just dev-check-design-deltas-applied`, `just dev-check-links` |
| P5 | landed: `4ba60bcb` | mechanical | shipped | `just test render`, `just lint`, `just dev-check-links` |
| P3 | in progress: three review seats running (coder ses_ddc02b9e1ffeVzMBXe6BDA7QiZ, architect ses_ddc02b30fffe60g51WL7C2Rcf0, prompt-engineer ses_ddc02a935ffd02EKnCUI5aQ1i9), synthesis into `ACTIVE_PLAN_REVIEW.md` after | expert | persistent | `just dev-check-links` |
| P4 | dispatchable: the body holds the placeholder until the review lands | expert | persistent | `just dev-check-plan` |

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
  that appears re-runs this search; the internal `hues`/`ended` key question is the third owner
  decision below, not a settled signature change.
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

The owner's two language fixes (the design's `## Drafts`), resolved into one package: source edits
in the generator, the generated artifacts regenerated, one commit. Lifetime shipped — the skill
text reaches devpro's users; rating mechanical — every edit is the substitution stated.

Scope, in files and symbols:

- `devpro/definitions/skills/development.py` line 824 — the source of
  `references/release.md:22-23`: "persistent work is re-rated when its plan is taken into the
  release" — the lifetime transition, colliding with the Rating term. Becomes: "persistent work's
  lifetime is set to shipped when its plan is taken into the release".
- `devpro/definitions/skills/development.py` lines 152-153 — the source of the *Design* section's
  deltas-applied sentence: "the from-text is gone where the becomes-text does not contain it" —
  the design form names the pair's halves `**As it stands:**` / `**Becomes:**`. Becomes: "the
  as-it-stands text is gone where the becomes text does not contain it". The design side of the
  drafts' second fix needs no edit: the generated `references/design.md:20` prints
  `**As it stands:**` and `**Becomes:**` today, verified — the assertion holds there before P5
  runs, and P5 changes only the two spans this scope names.
- The record's holds of the two coinages —
  `PROJECT_DOCS/ARCHITECTURE/the-package-lifetime-scale.md:16` ("re-rated") and
  `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md` lines 3-4
  and 10 ("from-text"/"becomes-text") — are the fourth owner decision below, not P5's scope: no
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
  is the fourth owner decision's — the plan does not make it.
- `grep -rn "re-rated" devpro/definitions .opencode/plugins/devpro` → three hits, all the coinage:
  `devpro/definitions/skills/development.py:824`, the installed wheel's copy of the same line
  (`.opencode/plugins/devpro/tools/devpro/definitions/skills/development.py:824`), and
  `.opencode/plugins/devpro/skills/development/references/release.md:22`. Plain `grep` reads the
  installed tree because `git grep` cannot: `.opencode/` is gitignored (`.gitignore:27`) and
  `--untracked` does not search ignored files — the greps below are plain `grep` for that reason,
  over the generator and the generated tree, the record's leaves being the owner decision's.
- `grep -rn -e from-text -e becomes-text devpro/definitions .opencode/plugins/devpro` → the
  generator's line 152-153, its installed wheel-copy, and `SKILL.md:109-110` — and no hit in the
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
`devpro/definitions/` maps to), `just lint`, `just dev-check-links` (the record edit's leaf, if the
fourth owner decision adopts it). The greps above are the wording observation; this paragraph and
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

- **The live probe.** The active map's surface is running-only at the pin (`SessionActive =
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
- **The parentID/agent/model adoption.** Adopting the host's `session.list()`'s `parentID`, `agent`
  and `model` fields is out of this plan's scope, as recommended at design time. Decision: whether
  the owner adds a `ROADMAP.md` ticket for it at approval. Consequence: either answer changes no
  plan text — a yes files the ticket outside this plan. Recommended: yes, ticketed separately.
- **The internal hue and ended keys.** The design's Code entry keys the collapse on the harness and
  the child id; it leaves the internal `hues` map and `_ended` set keyed by the bare child id, as
  they are today — so a claude `a1` beside an opencode `a1` (the claude case at
  `tests/profiler/test_stores.py:35` uses exactly `a1`) shares one hue rank and one ended
  membership across the two stores. Decision: whether P2's `read.py` scope also moves those two
  internal keys to `(harness, id)` pairs, as the episode maps the design's clause points at are
  keyed. Consequence: a yes widens P2's `read.py` scope beyond the design's Code entry's literal
  statement, to be added to the design as an entry before the dispatch; a no leaves the keys and
  the collision as the design leaves them. Recommended: no — the collision is today's form, rare,
  and the card's identifier the leaf states stays bare either way.
- **The record's coinages.** The project documents hold both old terms where the drafts' fixes
  only cover the skill text: `PROJECT_DOCS/ARCHITECTURE/the-package-lifetime-scale.md:16` ("a
  persistent package taken into a release is re-rated shipped before the hardening plan runs") and
  `PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md` lines 3-4
  and 10 ("the from-text is gone…", "each pair's from-text"). No design entry carries either leaf.
  The owner chooses between two reachable outcomes: (a) the drafts read at their letter — the fixes
  stop at the generated skill text, the record keeps both coinages, and amending them runs through
  design entries the owner routes to `devpro-architect`, a design amendment being no plan's to make
  in an executor's commit; (b) the drafts' condition read as the word's one root — both record
  passages change in P5's commit, P5's scope grows by the two substitutions (the lifetime-scale
  line becomes "a persistent package taken into a release has its lifetime set to shipped before
  the hardening plan runs"; the delta-application leaf's "from-text"/"becomes-text" become the
  as-it-stands/becomes halves), and P5's greps run over the record's two leaves too. Consequence:
  (a) leaves P5's scope, done-line and greps as stated; (b) adds the two substitutions to P5's
  commit, extends the done-line's link check coverage already named, and the greps' paths gain the
  two leaves. Recommended: (a) — the letter of the drafts names the generator and the generated
  text only, and the record's holds are a design amendment's to route.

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
process's *Post-plan review* section requires: while its body holds the placeholder, its done-line
cell is the plan-form check the placeholder's landing passes, and the items it drafts are packages
under this section, each with its own heading, row, rating and one-commit close.

### P4 Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
