# Direct agent model pinning — plan

It cites its design as [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its 5 SPEC delta
and 4 ARCHITECTURE delta entries are cited by link in each package's *Applies* line below, never
carried; each package that implements an entry applies it to its target verbatim except its
relative links, which are rebased to the destination file — no pair's text carries a relative link,
so none needs rebasing — and `just dev-check-design-deltas-applied` (justfile:424-425) verifies the
application. The design's 2 Code delta entries hold named code sites to their leaves; they have no
pairs to apply, and the packages that land them name the sites and the verification.

The plan gives the devpro settings file a `[<harness>.agent-pins]` table per harness, by which an
operator pins a primary model, a step-down model, or both to a specific agent definition by name,
and unifies the inherit word: `inherit` becomes every harness's one inherit word and opencode's
`default` synonym is retired. This plan is independent of the parked agent-tracking pair
([AGENT_TRACKING_REFACTOR_PLAN.md](ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md)); no package edits
that pair or `ROADMAP.md`, no package creates an `ACTIVE_*` file, and the only `ACTIVE_*` file a
package edits is `ACTIVE_DESIGN.md`, where B1, B3 and B4 amend the pairs whose leaf text they
rewrite.

Run order is linear, P1 through P5 then PR1 then PB1; no concurrency is intended, and every package
shares the build tree. The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)) — `just
test`, then `just lint`, then `just sweep-python` — and it runs once, before the plan's landing
commit, never between edits; the landing rule there governs that final gate run.

## Status

| Package | State | Rating | Lifetime | Dispatch |
|---|---|---|---|---|
| P1 | landed: no dispatch note, the claude capture recorded no record of the run | mechanical | shipped | |
| P2 | landed: no dispatch note, the claude capture recorded no record of the run | expert | shipped | |
| P3 | landed: no dispatch note, the claude capture recorded no record of the run | expert | shipped | |
| P4 | landed: no dispatch note, the claude capture recorded no record of the run | expert | shipped | |
| P5 | landed: no dispatch note, the claude capture recorded no record of the run | expert | shipped | |
| PR1 | landed: no dispatch note, the claude capture recorded no record of the runs | expert | persistent | |
| PB1 | landed: no dispatch note, the claude capture recorded no record of the runs | expert | persistent | |
| B1 | landed: no dispatch note, the claude capture recorded no record of the run | mechanical | shipped | |
| B2 | landed: no dispatch note, the claude capture recorded no record of the run | mechanical | shipped | |
| B3 | landed: no dispatch note, the claude capture recorded no record of the run | expert | persistent | |
| B4 | landed: no dispatch note, the claude capture recorded no record of the run | expert | persistent | |
| B5 | landed: no dispatch note, the claude capture recorded no record of the run | expert | shipped | |
| B6 | landed: no dispatch note, the claude capture recorded no record of the run | mechanical | shipped | |
| B7 | landed: no dispatch note, the claude capture recorded no record of the run | mechanical | persistent | |

## Design

[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Its eleven entry headings are
unique, so each citation below resolves to one entry; the anchors are the project's own
`github_anchor` forms (`devpro/dicing/anchors.py:13`), verified by running it over the eleven
headings in this session.

### P1 One inherit word — the retired word leaves the code

Lifetime: shipped. Applies [Rendering — the inherit
word](ACTIVE_DESIGN.md#rendering--the-inherit-word) (1 pair), [Harnesses and
Families — one inherit word](ACTIVE_DESIGN.md#harnesses-and-families--one-inherit-word)
(3 pairs), and the Code delta entry [Harnesses and Families — code naming the retired
word](ACTIVE_DESIGN.md#harnesses-and-families--code-naming-the-retired-word) (no
pairs; its five named sites and the pinned test it names).

Scope: `devpro/harness.py`, `devpro/harnesses/opencode.py`, `devpro/harnesses/claude.py`,
`devpro/harnesses/mage.py`, `devpro/context.py` (`Render.model`, `_bare_category_spec_expanded`),
`tests/render/test_render_refusals.py`, and the two project-doc changes above.

Facts it acts on:

- The synonym machinery's sites, each read this session (each quote is today's answer, the state the
  entry's application replaces): `devpro/harness.py:188`
  `inherit_synonyms: tuple[str, ...]  # further words emitting inherit_text; model_pattern accepts them`;
  `devpro/harnesses/opencode.py:139` `inherit_synonyms=("default",)`, `:138` `inherit_text=""`,
  `:100` `default_category_spec="default"`, `:133`
  `model_pattern=re.compile(r"^(inherit|default|[^/\s]+/\S+)$")`, `:134-137` the model shape reading
  "or inherit, also spelled default"; `devpro/harnesses/claude.py:189` and
  `devpro/harnesses/mage.py:68` `inherit_synonyms=()`; `devpro/context.py:110`
  `if text == INHERIT_MODEL or text in self.harness.inherit_synonyms:`, `:107-108` the `Render.model`
  docstring reading '"inherit" and the harness's inherit synonyms render harness.inherit_text',
  `:168-169` the `_bare_category_spec_expanded` docstring reading 'so `default` but not
  `default,stem-*=omlx/X`'.
- Behavior is unchanged by the word swap, and applying the one-inherit-word entry carries it:
  opencode's `default_category_spec` becomes `"inherit"` and the synonyms leave the harness record —
  the `inherit_synonyms` field, its `("default",)` and `()` values, and the `Render.model` branch
  that consults them. opencode's spec `default` expands today to `*=default` and renders as
  `inherit_text` `""`; spec `inherit` expands to `*=inherit` and renders the same `""`
  (`devpro/context.py:167-172`, `:330-333`). `inherit` is already in opencode's model pattern.
- Referencing files of the removed field, from `git grep -ln inherit_synonyms` (ran, this session):
  `devpro/context.py`, `devpro/harness.py`, `devpro/harnesses/claude.py`,
  `devpro/harnesses/mage.py`, `devpro/harnesses/opencode.py`,
  `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` (the entry's target, edited by
  the pairs above), and `ROADMAP_DESIGNS/CODEX_HARNESS_RESEARCH.md` — a parked research note
  recording what was observed; no edit.
- Tests pinning the changed behavior, updating in scope with the entry's application:
  `tests/render/test_render_refusals.py:96-102` — `test_model_inherit_and_its_synonyms_render_the_harness_text`
  pins `(OPENCODE, "default", "")` at `:98`, the case the design names; the `default` case is
  removed and the test renamed to the one word. `:40-42`
  `test_opencode_with_no_category_spec_uses_its_default` asserts the map all `"default"`; updated to
  assert `"inherit"` — it fails on a spec still carrying the retired word. `:55-56` pins claude
  refusing a bare `default` as no `<glob>=<model>` entry — claude is unchanged and that pin stands.

Tests: the updated cases above are the ones this package's change moves; no new test — the retired
word's removal is proven by the pins that named it now holding only `inherit`.

Done-line: `just test devpro` passes (exit 0); `just test docs` prints `links checked: …, broken: 0`
and `documents checked: …, problems: 0`;
`just dev-check-design-deltas-applied` reports unlanded exactly the pairs P2, P3 and P4 apply — a
pair those packages' *Applies* lines do not name is a failure.

### P2 The pins table's read and validation

Lifetime: shipped. Applies [Rendering — the settings file's
tables](ACTIVE_DESIGN.md#rendering--the-settings-files-tables) (1 pair). No render
consumes the pins yet; P3 does, and this plan accounts for the gap here.

Scope: `devpro/context.py` (`read_settings` and the harness settings it returns),
`tests/render/test_settings.py`, new tests, and one plan-carried document change below.

Facts it acts on:

- No incumbent exists: `git grep -l 'agent-pins'` and `git grep -l 'agent_pins'` return no file
  (ran, this session) — nothing in the tree reads, writes or validates a pins table today.
- The read and its validation, read this session: `devpro/context.py:25-26`
  `MODEL_MAP_TABLE = "model-map"`; `:199-208` the docstring's shape rules (a top-level key no
  harness's name is refused; a subtable that is no model-map table is refused; a quoted dotted
  top-level key is refused); `:215-226` the unknown-table scan and refusal naming the table and the
  harnesses; `:219-221` the nested-subtable scan refusing every inner table but the model-map;
  `:233-238` the map table's entries read and parsed. The pins table joins the same read: an entry
  value a model string, promoted to `{ primary = <model> }`, or an inline table naming `primary` or
  `step-down` or both — the ARCH delta's read paragraph
  ([the pins apply at the seat](ACTIVE_DESIGN.md#harnesses-and-families--the-pins-apply-at-the-seat))
  states it; the entry is applied at P3, and this package implements its read half from the same
  text.
- Referencing files of the changed settings record, from
  `git grep -ln "HarnessSettings\|read_settings" -- devpro tests devtools` (ran, this session):
  `devpro/cli.py` (imports both; `:158-179` passes the supply through), `devpro/install/install.py`
  (`:55`, `:824-840` reads `install` and `components` values), `tests/render/test_settings.py`.
  A pins field the record carries beside its map touches none of the value readers; the import
  sites stand.
- Plan-carried change, not a design delta: the CONVENTIONS leaf
  [a-top-level-key-is-a-bare-harness-name.md](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-top-level-key-is-a-bare-harness-name.md#a-top-level-key-is-a-bare-harness-name)
  states: "`[<harness>.model-map]` is that harness's nested subtable — its model map." The sibling
  table makes that sentence stale: the leaf names both subtables. This package lands the sibling
  table, so it carries the leaf's edit.
- Tests pinning the changed behavior, updating in scope:
  `tests/render/test_settings.py:136-141` `test_a_settings_file_table_no_harness_names_is_refused`
  and `:189-198` `test_a_quoted_dotted_top_level_key_is_refused_naming_the_table` — both assert
  against the refusal the pair rewords to "one of those two subtables"; updated where their
  assertions no longer hold.
- Confirming what the pair does not touch: it rewords the refusal of a top-level table no harness
  names — the unknown-*subtable* refusal. The unknown-*key* refusal, a non-table key inside
  `[<harness>]` naming the model-map table it belongs in (`devpro/context.py:202-204`,
  `:225-226`), keeps its message, so
  `tests/render/test_settings.py:161-167` `test_a_settings_table_key_that_is_no_setting_is_refused_naming_the_map_table`
  stands as pinned, and a test failing on it is a finding, never edited to pass.

Tests: each added case names the defect it fails on — the positive case first: a well-formed pins
table, one string value and one inline table, parses into the settings record with its promoted
values, and fails on a read that drops or unpromotes them. A pins table that parses and reaches the
settings record is that case's other face: the read that loses it. A string value's promotion, an
inline table naming `primary` or `step-down` or both, a value that is neither, and an unknown key
inside a pins entry each fail on the read accepting them; a quoted `["claude.agent-pins"]`
top-level key fails on a read that takes it for the subtable.

Done-line: `just test devpro` passes (exit 0); `just test docs` prints `links checked: …, broken: 0`
and `documents checked: …, problems: 0`; `just dev-check-design-deltas-applied` reports unlanded
exactly the pairs P3 and P4 apply. The CONVENTIONS edit's observation is read, not run: the leaf
names both subtables.

### P3 The pins apply at the seat

Lifetime: shipped. Applies [Rendering — the agent
pins](ACTIVE_DESIGN.md#rendering--the-agent-pins) (1 pair), [Rendering — the model
shape and its refusals](ACTIVE_DESIGN.md#rendering--the-model-shape-and-its-refusals)
(1 pair), [Harnesses and Families — the pins apply at the
seat](ACTIVE_DESIGN.md#harnesses-and-families--the-pins-apply-at-the-seat) (1 pair),
[Placeholders — the tun placeholder reads the seat's
pins](ACTIVE_DESIGN.md#placeholders--the-tun-placeholder-reads-the-seats-pins) (1
pair), and [Placeholders — the overlay reads the effective
member](ACTIVE_DESIGN.md#placeholders--the-overlay-reads-the-effective-member) (1
pair).

Scope: `devpro/context.py` (`Render` and `build_render`), `devpro/render.py` (`agent_fields`,
`filled_text`), `devpro/cli.py` (`_tuned`, `_supply`, and `_run`'s three `_tuned` calls — `dev-render`,
the single-harness install, the lambda handed `install_selected`), `devpro/install/install.py`
(`install_selected`'s `tuned` parameter, its call and its docstring), tests under `tests/render/` and `tests/install/`, and the three changed leaves:
`PROJECT_DOCS/SPEC/rendering.md`,
`PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`, and
`PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`.

Facts it acts on:

- The seat's model resolution today, read after P2 landed: `devpro/context.py:111` `Render.model`
  reads the category map; `:118` `Render.overlay` reads `category_map[category]`'s member;
  `:129` `step_down_model` reads the discipline's mechanical member; `:90`
  `Render.__post_init__`'s reachability check — its reachable set is the family's members and the
  category map's; the entry adds the pins'. `devpro/render.py:68-82` `agent_fields` fills
  `model=ctx.model(defn.category)` at `:78`; `:155-170` `filled_text` seats the render per
  definition with `dataclasses.replace(ctx, category=defn.category)` at `:166` and fills the
  step-down from the seat at `:170`.
- The settings file's pins reach no render today: P2 reads them into `HarnessSettings.pins`
  (`devpro/context.py:215` `pins: PinsSupply | None`; `PinsSupply` at `:198`), and `build_render`
  (`:375`) takes only `supply: MapSupply | None = None`. `git grep -n "build_render(" -- devpro`
  (ran after P2) returns three lines: `devpro/context.py:375` (the definition),
  `devpro/cli.py:153`, and `devpro/profiler/hooks.py:136`. The cli caller carries the map alone:
  `devpro/cli.py:152-155` `_tuned` passes `supply=`, `:158-161` `_supply` returns `entry.supply`,
  and `_run` calls `_tuned` three times — `:171` for `dev-render`, `:186-191` for the
  `--harness`/no-settings install, and the `:202-204` lambda handing `install_selected` a
  `tuned(harness, supply, components)` callable; `devpro/install/install.py:843` types it
  `Callable[[str, MapSupply | None, str], Render]`, `:895` calls `tuned(name, entry.supply,
  chosen)`, and `:852`'s docstring says the render is "built by `tuned` from its map and its
  component list". `devpro/profiler/hooks.py:136`, in `profiler_skill_text`, calls
  `build_render(harness="claude", components="", family="claude", supply=None)` — the profiler
  skill's text as a claude project install renders it; it reads no settings file, so it has no
  pins to pass, and it stands as is under the pins argument's default; the profiler is outside
  this package's scope. The tests call `build_render` from seven files
  (`git grep -n "build_render(" -- tests devtools`, ran after P2), each standing under the same
  default.
- The pins apply whichever of the three suppliers gave the map
  ([the pins apply at the seat](ACTIVE_DESIGN.md#harnesses-and-families--the-pins-apply-at-the-seat):
  "The pins apply after the category map is resolved — from any of the three suppliers"), so every
  path to `build_render` that reads the settings file — `dev-render`, `install --harness`, and
  `install_selected` — passes the harness's pins, a harness whose entry has pins and no model map
  included: `read_settings` builds that entry with `supply` None and `pins` set
  (`devpro/context.py:262-273`, `supply = None` unless the model-map table is present, then
  `HarnessSettings(install=install, supply=supply, components=components, pins=pins)`).
- The shape check's refusal, `devpro/context.py:401`: "harness '{harness}' does not accept model
  '{text}' at category {category}, supplied by {supplier}" — the pair rewords it to name the
  category or agent, the value, and the settings-file entry, the pin, the harness default, or the
  family that supplied it; a pinned value outside the shape is refused naming the entry, the agent
  and the value.
- The glob's subject is the definition's declared name with no plugin's namespace:
  `devpro/render.py:133-137` `_referents()` keys bare `named.name` values, and
  `agent_fields` fills `name=defn.name` (`:76`); the pins' globs match that name.
- The render's pins field this package lands is `Render.agent_pins`: the render's pins as the
  settings file supplied them, each definition's own pins resolved at its seat. `agent_pins` is the
  name this plan uses for it — P4's test populates it — and its exact shape is the executor's call,
  below the entries' level of detail.
- Referencing sites of the changed record, from `git grep -ln "Render(" -- devpro tests` (ran
  after P2): `devpro/context.py` (`build_render`, `:397`), `devpro/render.py` (`:289`, the
  agents-file render), `tests/install/conftest.py`, `tests/install/test_agents_file.py`,
  `tests/render/conftest.py`, `tests/render/test_families.py`, `tests/render/test_frontmatter.py`,
  `tests/render/test_placeholders.py`, `tests/render/test_prose.py`,
  `tests/render/test_render_refusals.py`, `tests/test_kbase_surface.py`, `tests/test_plugins.py`.
  A pins argument with a default keeps every site standing; any the change breaks is updated in
  scope.
- With no pins table in the settings file, no rendered byte changes: the pins' fall-back is the
  category map's member at every slot. Tests pinning today's behavior —
  `tests/render/test_families.py` (inherit text, `:74-79`; step-down omission,
  `test_the_step_down_paragraph_names_the_mechanical_pair_or_drops_whole`, `:206-228`),
  `tests/install/test_selection.py:101-171` (settings-file members reaching the frontmatter) —
  pass unchanged; one failing is a finding.

Tests: each added case names the defect it fails on — a pin's primary rendered as the model line
fails on a render that ignores the seat's pins; a family overlay reaching a pinned member fails on
an overlay still keyed to the category-mapped member; a step-down pin's text in
`@!tun-step_down_model!@` fails on a seat still reading the mechanical member; an `inherit` pin
rendering the inherit text, and an agent a pin matches that the render does not ship left untouched,
each fail on the read's pins applied wholesale; a pin matching no agent refused naming the glob,
and a pinned value outside the shape refused naming entry, agent and value, each fail on a render
that accepts them; a pinned member accepted by the reachability check fails on the check still
refusing it; a settings file pinning an agent, with no model-map table, rendered through
`dev-render`, installed with `--harness`, and installed through `install_selected`, carries the
pin's model on that agent each way — it fails on a path that hands `build_render` the map alone.

Done-line: `just test devpro` passes (exit 0); `just test docs` prints `links checked: …, broken: 0`
and `documents checked: …, problems: 0`; `just dev-check-design-deltas-applied` reports unlanded
exactly the pair P4 applies.

### P4 The tuning table records the pins

Lifetime: shipped. Applies [Rendering — the tuning table records the
pins](ACTIVE_DESIGN.md#rendering--the-tuning-table-records-the-pins) (1 pair).

Scope: `devpro/render.py` (`tuning_table`), `tests/install/test_tuning_table.py`, new tests.

Facts it acts on:

- The table today, read after P3 landed — `devpro/render.py:102-111`: four `key=value` lines, family,
  category-map, stock (`none` when empty), harness. The pair adds two: `pins=`, the primary pins,
  and `step-down-pins=`, the step-down pins, each line its `name=model` entries in the agents' name
  order, `none` when empty. The per-agent pins the lines record are the shipped agents' — the pins
  the render's agents carry, which P3 put at the seat; the table's source for the whole set is the
  executing agent's call, below SPEC's level of detail.
- The table's one write site: `devpro/install/install.py:67` imports `tuning_table`, `:577`
  `renders = (*renders, (TUNING_TABLE, tuning_table(ctx)))` — the format change is
  `tuning_table`'s alone; the call site stands.
- The pins the lines record come from the render's `agent_pins` field, the field P3 landed; the
  updated and added cases populate it on the `Render` they render with.
- Tests pinning the changed behavior, updating in scope: `tests/install/test_tuning_table.py:43-48`
  pins the table's exact text — updated to the four lines plus the two new ones, `none` where the
  render pins nothing. Test pinning the constraint that stays true:
  `tests/render/test_frontmatter.py:230-233` `test_no_rendered_definition_carries_the_tuning_data` —
  the pins ride the tuning table, one per install, and no rendered definition; it passes unchanged,
  and one failing is a finding.

Tests: the added case names the defect it fails on — a render whose settings file pins agents
failing to record `pins=` and `step-down-pins=` lines naming those agents, and the empty forms
reading `none`, fails on a table that omits them or spells emptiness otherwise.

Done-line: `just test devpro` passes (exit 0); `just test docs` prints `links checked: …, broken: 0`
and `documents checked: …, problems: 0`; `just dev-check-design-deltas-applied` reports every pair
landed.

### P5 The guide skill's settings text

Lifetime: shipped. Applies the Code delta entry [Rendering — the guide skill's settings
text](ACTIVE_DESIGN.md#rendering--the-guide-skills-settings-text) (no pairs; the two
named places, held to the leaf the entry cites).

Scope: `devpro/definitions/skills/guide.py` (the settings bullets only).

Facts it acts on:

- The two places, read this session: `devpro/definitions/skills/guide.py:154-156` — the bullet
  "a claude install pins its family's members; an opencode or mage install pins none … unless the
  devpro settings file carries entries for the harness", which "pins none" makes false where a pins
  table names an agent; and `:157-165` — the bullet naming `[<harness>.model-map]` alone and its
  one `"<glob>" = "<model>"` entry form, which gains `[<harness>.agent-pins]` as the model map's
  sibling, its value forms and its refusal of an entry matching no agent, in the paragraph's own
  voice.
- The rendered guide is model-facing text; the wording is this package's judgment, held to the leaf
  the SPEC delta landed — the agent pins behave exactly as [Rendering — the agent
  pins](ACTIVE_DESIGN.md#rendering--the-agent-pins) states.

Tests: the added case names the defect it fails on — a guide text still telling an opencode or mage
operator that an install pins none fails on a render whose pins table names an agent.

Done-line: `just test render` passes (exit 0); then `just retake-reference` re-takes the four
reference slots from the current generator — the slots hold the pre-change rendered text
(`tuning.md` gained its pins lines at P4, the guide text changes here), and the retake is the
script's stated use after an accepted content change (justfile:146-148); `just render-diff`
afterwards is advisory and gates nothing.

### PR1 Post-plan review

Lifetime: persistent. The reviewers are given the project documents and
[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md), not this plan: the coder for the
changed language (Python), `devpro:architect` (structure and the project documents' claims
changed), and `devpro:prompt-engineer` (the definitions' model-facing text and the project
documents changed). Each reviewer writes their own review in `.devpro-temp/`, independently; the
session synthesizes them — reading the reviewers' scratch files — into the review document,
`ACTIVE_PLAN_REVIEW.md` at the repository root, de-duplicating findings and reconciling them into
one account, without waiting for an approval between the last report and the write-up. The link
check covers the repository root's `*.md`, so the review document's own links resolve under this
done-line's run. The review document is never diced; this row is `landed` in the commit that adds
it; the review document is deleted in the commit that lands the plan, not before.

Done-line: `just test docs` prints `links checked: …, broken: 0` and
`documents checked: …, problems: 0` — the run that resolves the review document's own links.

## Post-plan burndown

The items below, B1–B7, are drafted from `ACTIVE_PLAN_REVIEW.md`; the drafting ticket is PB1.

The items move through the states individually, and the plan lands once the last item's row is
`landed`; the drafting ticket stays `landed` throughout.

### PB1 Post-plan burndown drafting

Lifetime: persistent.

Drafts B1–B7 from `ACTIVE_PLAN_REVIEW.md`, one item per root-cause group, covering R1–R11; each item
names the R-IDs it closes. The ticket's work: a dispatch to `devpro:architect`, which drafts the
items; one `devpro:prompt-engineer` usability review over the drafted items together;
`devpro:architect`'s revision to that review; and each item's Status row set by its state, which the
session sets.

Done-line: `just dev-check-plan` reports no problem.

Run order is B1 through B7, serially, in the shared build tree. Every `file:line` below was read at
HEAD `f14d51ec`, which the working tree's code, tests, project documents and `ACTIVE_DESIGN.md`
match (`git diff HEAD --stat` lists `ACTIVE_PLAN.md` alone). An item run after another that edits
the same file finds its site by the quoted text; the line number is where it stood at that HEAD.
The files more than one item edits, in the order the items reach them:

- `ACTIVE_DESIGN.md`, the Becomes of [Rendering — the agent
  pins](ACTIVE_DESIGN.md#rendering--the-agent-pins): B1, then B3, which starts from B1's amended
  Becomes, not HEAD's.
- `PROJECT_DOCS/SPEC/rendering.md`: B1 (`:63-65`, `:81`), B2 (`:77-78`), then B3 (the rest).
- `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`: B3 (`:101-107`), then B5
  (`:109-110`) — adjacent sentences of one paragraph.
- `devpro/context.py`: B1, B2, then B6.
- `tests/render/test_settings.py`: B1 (`:219`, `:224-236`), B2 (`:159-167`), then B7 (deletes
  `:239-246`).
- `tests/render/test_agent_pins.py`: B1, B5 (a new test), then B7.

Ownership: text under `PROJECT_DOCS/` alone goes to `devpro:prompt-engineer`; code, its strings and
its tests go to `devpro:python-coder`, which also carries the SPEC sentence describing the same
behavior where an item names one. Each item's executor also carries the `ACTIVE_DESIGN.md`
amendment its Scope names.

Not drafted: the model-map supplier string, `devpro/context.py:281`
`supplier = f"--config-file {path}, table '[{name}.{MODEL_MAP_TABLE}]'"`, names the settings file
as `--config-file` whether or not the flag was given — the R8 defect, outside this burndown's scope.
No item edits it, nor the tests that pin it (`tests/render/test_settings.py:99`,
`tests/install/test_selection.py:145`, `tests/install/conftest.py:152`).

Design amendments: [A delta application ends
verified](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md#a-delta-application-ends-verified)
states: "A pair whose target leaf a later change retouches is amended in that change: the Becomes
is re-pointed to the leaf's final wording, the As moved to what stood when the pair was written".
An item whose Scope names an `ACTIVE_DESIGN.md` pair amends it so, and its done-line ends with
`just dev-check-design-deltas-applied` reporting every pair landed. The plan's opening statement
that no package edits any `ACTIVE_*` file holds for P1–PB1; these amendments are the items' one
exception, by that leaf.

### B1 The pins refusals name what the reader needs

Lifetime: shipped. Closes R3, R11, and R8's no-match and supplier-string bullets for the pins.
Executor: `devpro:python-coder`.

Scope: `devpro/context.py` (`_agent_pins` and its docstring, `_shipped_agent_pins`,
`build_render`'s pin shape check and docstring), `PROJECT_DOCS/SPEC/rendering.md` (the pins
paragraph's refusal sentence and the model-shape sentence), `tests/render/test_settings.py`,
`tests/render/test_agent_pins.py`, `tests/install/test_tuning_table.py`, and `ACTIVE_DESIGN.md`:
the Becomes of [Rendering — the agent pins](ACTIVE_DESIGN.md#rendering--the-agent-pins) (its
refusal sentence, `:44-46`) and of [Rendering — the model shape and its
refusals](ACTIVE_DESIGN.md#rendering--the-model-shape-and-its-refusals) (`:89`).

Facts it acts on:

- The read-time refusal names the glob, not the value: `devpro/context.py:384-387`
  `f"{where}: '{glob}' names a value that is no pin — a pin is a model string, or a table naming "`
  `f"{' or '.join(legal)} or both, each a model string"`, with `where` at `:369`
  `where = f"devpro settings file '{path}', table '[{table}]'"`. It runs inside `read_settings`
  (`:288`), before any glob is matched, so it cannot name an agent. One compound condition
  (`:378-383`) covers every malformed value, so the refusal cannot say which case it met.
- The incumbent for naming a malformed settings value: `_settings_values`, `:337-338`
  `f"devpro settings file '{path}', table '[{name}]': '{key}' names a value that is no string — "`
  `f"{key} is a string, and this one is of type {type(value).__name__}"` — the value's type, never
  its repr; `tests/render/test_settings.py:173-175` pin it with `"list"`, `"bool"` and `"int"`. The
  pins refusal follows it.
- The pins' supplier names the file as a flag: `:389`
  `return PinsSupply(pins=tuple(pins), supplier=f"--config-file {path}, table '[{table}]'")`. It
  leads the no-match refusal (`:401`) and the shape refusal (`:455-456`), so both say
  `--config-file` where no flag was given, while the read's own refusals say
  `devpro settings file '{path}'`.
- The no-match refusal, `:401`:
  `f"{supply.supplier}: '{pin.glob}' names no agent — a glob matches agent definition names"`.
- The shape check, `:451-457`, loops `for pinned in (pin.primary, pin.step_down):` and refuses with
  `f"harness '{harness}' does not accept model '{pinned}' at agent '{name}', pinned by "`
  `f"{pins_supplier}, entry '{pin.glob}' — a model for this harness is {shape}"` — no slot. The slot
  names are `PRIMARY_PIN_KEY = "primary"` and `STEP_DOWN_PIN_KEY = "step-down"` (`:30-31`).
- SPEC, `PROJECT_DOCS/SPEC/rendering.md:63-65`: "An entry matching no agent is refused, naming the
  glob; an entry whose value is no model and no such table, or a pinned value outside the harness's
  model shape, is refused, naming the entry, the agent and the value." The model-shape sentence,
  `:80-82`, states the shape refusal for every model, a pinned one included: "a model outside it
  fails rendering before anything is written, naming the category or agent, the value, and the
  settings-file entry, the pin, the harness default, or the family that supplied it". After this
  item, that sentence alone states the shape refusal's contents, and the pins sentence cites it.
- The design carries both sentences as its Becomes text: `ACTIVE_DESIGN.md:44-46` the pins sentence
  as `rendering.md:63-65` has it; `:89` "written, naming the category or agent, the value, and the
  settings-file entry, the pin, the". `just dev-check-design-deltas-applied` prints
  `pairs: 11, landed: 11` today (ran, about 0.2 s).

Edits:

1. `_agent_pins` refuses a value that is no pin with this message, `cause` the first of the cases
   below that holds, checked in this order:

   ```
   f"{where}: '{glob}' names a value that is no pin — a pin is a model string, or a table naming {' or '.join(legal)} or both, each a model string, and {cause}"
   ```

   - the value is not a table (not a `dict`): `f"this one is of type {type(value).__name__}"`;
   - the table is empty: `"this one is an empty table"`;
   - otherwise the table's first key, in its order, that is not in `legal` or holds no string —
     where it is not in `legal`: `f"this one names '{key}'"`; where it holds no string:
     `f"its '{key}' is of type {type(model).__name__}"`.

   Its docstring's "is refused, naming where it sits" becomes "is refused, naming where it sits and
   what makes it no pin: the value's type, the table's emptiness, or the first key naming neither
   slot or holding no string".
2. `_agent_pins` returns `PinsSupply(pins=tuple(pins), supplier=where)`.
3. `_shipped_agent_pins`'s refusal becomes `f"{supply.supplier}: '{pin.glob}' names no agent — a
   glob matches agent definition names as their definitions declare them, without the plugin's
   namespace"`.
4. The shape check iterates `((PRIMARY_PIN_KEY, pin.primary), (STEP_DOWN_PIN_KEY, pin.step_down))`
   and refuses with `f"harness '{harness}' does not accept model '{pinned}' at agent '{name}', slot
   '{slot}', pinned by {pins_supplier}, entry '{pin.glob}' — a model for this harness is {shape}"`;
   `build_render`'s docstring's "refusing with the agent, the value, the pins' supplier and the
   entry" becomes "refusing with the agent, the slot, the value, the pins' supplier and the entry".
5. The SPEC pins sentence quoted above, `rendering.md:63-65`, becomes: "An entry whose value is no
   model and no such table is refused when the file is read, naming the table, the entry and what
   makes it no pin: for a value that is neither a string nor a table, its type; for a table, its
   emptiness, a key naming neither slot, or a slot holding no string. An entry matching no agent is
   refused, naming the glob, and a pinned value outside the harness's model shape is refused as any
   model outside it is (below)."
6. In the model-shape sentence, `rendering.md:81`, "naming the category or agent, the value," becomes
   "naming the category, or the agent and the pin's slot (`primary` or `step-down`), the value,".
7. `ACTIVE_DESIGN.md`: in the Becomes of Rendering — the agent pins, the sentence at `:44-46`
   becomes edit 5's; in the Becomes of Rendering — the model shape and its refusals, the phrase at
   `:89` becomes edit 6's. Each As stands; each Becomes is re-pointed to the leaf's final wording of
   the same span. Line wrapping is free: the check reads each whitespace run as one space.

Tests pinning the changed behavior, updating in scope:

- `tests/render/test_settings.py:219`
  `supplier=f"--config-file {path}, table '[claude.agent-pins]'",` becomes
  `supplier=f"devpro settings file '{path}', table '[claude.agent-pins]'",`.
- `tests/render/test_settings.py:224-236`
  `test_an_agent_pins_entry_that_is_no_pin_is_refused_naming_the_table_and_entry`, parametrized at
  `:226` over `["5", "[]", "{}", '{ primary = "opus", fallback = "haiku" }', "{ primary = 5 }"]`,
  gains a second parameter, `cause`, one per case in that order: `"this one is of type int"`,
  `"this one is of type list"`, `"this one is an empty table"`, `"this one names 'fallback'"`,
  `"its 'primary' is of type int"`. It asserts `cause in message` and is renamed
  `..._naming_the_table_the_entry_and_the_cause`. It fails on a refusal that does not say what makes
  the value no pin, or says it as a Python repr.
- `tests/render/test_agent_pins.py:19` `_SUPPLIER` becomes
  `"devpro settings file '/home/me/.config/devpro/devpro.toml', table '[claude.agent-pins]'"`, the
  form the read now gives; `tests/install/test_tuning_table.py:62`'s supplier argument takes the
  same form, `"devpro settings file 'devpro.toml', table '[claude.agent-pins]'"`. Neither changes
  what its test exercises.
- `tests/render/test_agent_pins.py:101-110` `test_a_pin_matching_no_agent_is_refused_naming_the_glob`
  gains `assert "without the plugin's namespace" in str(caught.value)` — it fails on a refusal
  that does not name the likeliest cause.
- `tests/render/test_agent_pins.py:113-127`
  `test_a_pinned_value_outside_the_shape_is_refused_naming_the_entry_the_agent_and_the_value` gains
  a `slot` parameter, `"primary"` for the primary case and `"step-down"` for the step-down case
  (the ids at `:119`), and asserts `f"slot '{slot}'" in message`; renamed
  `..._the_entry_the_agent_the_slot_and_the_value`. It fails on a refusal that does not name the slot.
- `tests/render/test_agent_pins.py:97` `match="model 'gpt-4' at agent 'python-coder'"` still matches
  the reworded shape refusal, whose slot follows the agent; it stands.

Done-line: `just test devpro` passes (exit 0, about 109 s); `just test docs` prints
`links checked: …, broken: 0` and `documents checked: …, problems: 0` (about 1 s); then
`just dev-check-design-deltas-applied` reports every pair landed, `pairs: 11, landed: 11` (about
0.2 s).

### B2 The unknown-key refusal names both subtables

Lifetime: shipped. Closes R8's unknown-key bullet and R4's unknown-key bullet. Executor:
`devpro:python-coder`.

Scope: `devpro/context.py` (`_settings_values` and its docstring, `read_settings`'s docstring),
`PROJECT_DOCS/SPEC/rendering.md` (the unknown-key clause), `tests/render/test_settings.py`.

Facts it acts on:

- `devpro/context.py:328-332`: the refusal ends `f"harness's settings are {', '.join(legal)}, and
  map entries belong in "` `f"'[{name}.{MODEL_MAP_TABLE}]'"` — a misplaced pin is sent to the
  model-map table.
- `_settings_values`'s docstring, `:322-323`: "and the model-map table the other keys belong in";
  `read_settings`'s docstring, `:246`: "naming the model-map table it belongs in".
- `PROJECT_DOCS/SPEC/rendering.md:77-78`: "a key in a settings table that is no setting of it is
  refused, naming the model-map table it belongs in;". The design pair [Rendering — the settings
  file's tables](ACTIVE_DESIGN.md#rendering--the-settings-files-tables) ends at "the supported
  harnesses;" before this clause, and the Becomes of [Rendering — the model shape and its
  refusals](ACTIVE_DESIGN.md#rendering--the-model-shape-and-its-refusals) begins after it, at `:78`
  "a file that does not", so the edit retouches no pair.

Edits:

1. The refusal's tail becomes `f"harness's settings are {', '.join(legal)}; map entries belong in "`
   `f"'[{name}.{MODEL_MAP_TABLE}]' and agent pins in '[{name}.{AGENT_PINS_TABLE}]'"`.
2. In `_settings_values`'s docstring, "and the model-map table the other keys belong in" becomes
   "and the model-map and agent-pins tables the other keys belong in"; in `read_settings`'s
   docstring, "naming the model-map table it belongs in" becomes "naming the model-map and
   agent-pins tables an entry belongs in".
3. The SPEC clause becomes "a key in a settings table that is no setting of it is refused, naming
   the model-map and agent-pins tables an entry belongs in;".

Tests pinning the changed behavior, updating in scope:

- `tests/render/test_settings.py:159`, in
  `test_a_settings_tables_components_key_is_read_and_its_unknown_keys_name_both_keys` (`:149`),
  asserts `"'[claude.model-map]'" in message`; it gains `and "'[claude.agent-pins]'" in message`.
- `tests/render/test_settings.py:162-167`
  `test_a_settings_table_key_that_is_no_setting_is_refused_naming_the_map_table` gains the same
  assertion and is renamed `..._naming_both_subtables`. It fails on a refusal that sends a
  misplaced pin to the model-map table alone.

Done-line: `just test devpro` passes (exit 0, about 109 s); `just test docs` prints
`links checked: …, broken: 0` and `documents checked: …, problems: 0` (about 1 s).

### B3 SPEC text the pins left stale

Lifetime: persistent. Closes R1, R2 and R4's install-destination, guide, overlay-term and separator
bullets, and the SPEC's half of R6's overwrite reading (B5 carries the guide's). Executor:
`devpro:prompt-engineer`.

Scope: `PROJECT_DOCS/SPEC/rendering.md`,
`PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md` (the per-harness render sentence and
`--harness`'s sentence only), `PROJECT_DOCS/SPEC/guide-and-readme.md` (the settings-file bullet),
and `ACTIVE_DESIGN.md`: the Becomes of [Rendering — the agent
pins](ACTIVE_DESIGN.md#rendering--the-agent-pins) as B1 left it (`:35-36`, `:39`) and of
[Rendering — the tuning table records the
pins](ACTIVE_DESIGN.md#rendering--the-tuning-table-records-the-pins) (`:133-134`).

Each site below states what the code does instead; the wording is the executor's. Where a fix
states what the pins do, it cites the pins paragraph (`rendering.md:51-67`) rather than restating
it — inside `rendering.md` by place, elsewhere as `(SPEC.md, Rendering)`, the form `rendering.md:73`
uses for `(SPEC.md, Install destination)`.

- R1, `rendering.md:11-12`: "Member-scoped tuning text applies only where the definition's category
  resolves to one named member." A pinned agent's member is its primary pin
  (`devpro/context.py:125-129` `Render.member`: "its primary pin where one is set, else its
  category's member").
- R1, `rendering.md:38-40`: "the effective category map, the one model source on every harness,
  resolves it: the category's member is both what the definition is tuned against and the model it
  renders with." A pinned agent renders with and is tuned against its primary pin
  (`devpro/render.py:83` `agent_fields` fills `model=seat.rendered_model(seat.member)`;
  `Render.member` above).
- R1, `rendering.md:30-31`: "Base text may itself carry the step-down model: for an agent, the
  model its own discipline's mechanical category renders with" — an agent's `step-down` pin
  replaces it (`devpro/context.py:148-149`, in `Render.step_down_model`:
  `step_down = None if self.pin is None else self.pin.step_down` / `if step_down is not None:`), as
  `:59-62` states. The edit ends with the sentence ending
  "`stem-mechanical=<model>, comm-mechanical=<model>`." (`:33`); `:34-37`, the Becomes of
  [Rendering — the inherit word](ACTIVE_DESIGN.md#rendering--the-inherit-word), stands.
- R6, `rendering.md:54-55`: "later entries overwriting earlier ones, as the category map's globs
  are" — read for a two-slot value, it allows a per-slot merge. The code replaces whole:
  `devpro/context.py:402` `matched.update((name, pin) for name in names)` keeps the last entry
  matching each agent. The fix states that the last entry matching an agent replaces earlier ones
  whole, a slot it names nothing for falling back to the category map as `:60-62` states, never to
  an earlier entry.
- R2, `rendering.md:93-95`: "A family whose member-scoped tuning text names a member no category
  reaches — in neither its own category map nor the effective category map — is refused". A shipped
  agent's primary pin also reaches its member (`devpro/context.py:101-102`
  `reachable |= {pin.primary for pin in self.agent_pins.values() if pin.primary is not None}`).
- R4, `rendering.md:58`: "family and model overlays reach it" — SPEC's terms are family-wide and
  member-scoped tuning text (`:11-12`).
- R4, `rendering.md:85-87`: the `pins=` and `step-down-pins=` lines name no separator; the code
  comma-joins them (`devpro/render.py:107-108` `",".join(f"{name}={pin.primary}" …)`), as `stock=`.
- R4, `install-destination.md:101-102`: "the render built per harness from that harness's
  `[<harness>.model-map]` table, where the file has one"; and `:107`: "its table's model map still
  applying". The render also takes the harness's agent pins (`devpro/cli.py:151-159` `_tuned`
  passes `pins=None if entry is None else entry.pins`).
- R4, `guide-and-readme.md:49-51`: the settings-file bullet lists "the entries in each harness's
  `[<harness>.model-map]` table"; the guide also describes `[<harness>.agent-pins]`
  (`devpro/definitions/skills/guide.py:166` "`[<harness>.agent-pins]` holds its agent pins").

Amendments: three sites sit inside a landed pair's Becomes — `rendering.md:54-55` and `:58` inside
Rendering — the agent pins' (`ACTIVE_DESIGN.md:35-36` "later entries overwriting earlier ones, as
the category map's globs are"; `:39` "family and model overlays reach it"), and `rendering.md:85-87`
inside Rendering — the tuning table records the pins' (`ACTIVE_DESIGN.md:133-134` "each line its
`name=model` entries in the agents' name order"). For each, the Becomes is re-pointed to the leaf's
final wording of the same span; the As stands. No other site is inside a pair.

Not in scope: `install-destination.md:109-110`'s "either table of it" (B5); `rendering.md:63-65`
and `:81` (B1); `:77-78` (B2); `:34-37`.

Done-line: `just test docs` prints `links checked: …, broken: 0` and
`documents checked: …, problems: 0` (about 1 s); then `just dev-check-design-deltas-applied`
reports every pair landed, `pairs: 11, landed: 11` (about 0.2 s).

### B4 ARCHITECTURE text the pins left stale

Lifetime: persistent. Closes R5. Executor: `devpro:prompt-engineer`.

Scope: `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`,
`PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md`, `PROJECT_DOCS/ARCHITECTURE/banner.md`, and
`ACTIVE_DESIGN.md`: the Becomes of [Harnesses and Families — the pins apply at the
seat](ACTIVE_DESIGN.md#harnesses-and-families--the-pins-apply-at-the-seat) (`:157-175`) and of
[Placeholders — the tun placeholder reads the seat's
pins](ACTIVE_DESIGN.md#placeholders--the-tun-placeholder-reads-the-seats-pins) (`:242-245`).

Each site below states what the code does instead; the wording is the executor's.

- `harnesses-and-families.md:130-135`: "`Render.step_down_model` is the step-down model text: for a
  definition that declares a category, its own discipline's mechanical member's rendered text" — the
  definition omits the step-down pin, which `Render.step_down_model` reads first
  (`devpro/context.py:148-149` `step_down = None if self.pin is None else self.pin.step_down` /
  `if step_down is not None:`). The definition
  gains the pin case, and the restatements in the pins paragraph (`:119-120`, "its
  `step_down_model` the `step-down` pin's rendered text") and in `placeholders.md:47-48` ("the
  seated definition's `step-down` pin where one is set, the discipline's mechanical member's rendered
  text where none is") point at it instead of stating it.
- `harnesses-and-families.md:99-101`: "The `Render` record (`devpro/context.py`) carries the
  harness, the selection, the family and the invocation's category map, and resolves a category to
  its rendered model text" — it also carries the shipped agents' pins and the seated definition's pin
  (`devpro/context.py:89` `agent_pins`, `:91` `pin`), and resolves the model per seated definition.
- `harnesses-and-families.md:104-108`: the first of "The map's suppliers" also describes reading
  `[<harness>.agent-pins]`, which supplies no map. The pins table's read moves to the pins
  paragraph (`:114`).
- `placeholders.md:45-46`: the `tun` value is "computed from the `Render`'s category map and
  harness" — and the seat's pin. `:73`: "`step_down_model` where every mechanical member renders as
  the harness's inherit text" — the value is empty where every side's rendered text is the inherit
  text, a step-down pin's included (`devpro/context.py:154`
  `return "" if text == self.harness.inherit_text else text`).
- `banner.md:16-17`: the tuning table "records the family, the harness, the effective category map
  and the stock list (SPEC.md, Rendering)" — it also records the pins lines (`devpro/render.py:113-114`
  `f"- pins={primary or 'none'}\n"` / `f"- step-down-pins={step_down or 'none'}\n"`). The sentence
  cites SPEC for what the table records instead of listing it.

Amendments: three spans sit inside a landed pair's Becomes — `harnesses-and-families.md:104-108`
and `:119-120` inside the pins-at-the-seat pair's (`ACTIVE_DESIGN.md:157-161`, `:172`), and
`placeholders.md:45-48` inside the tun pair's (`ACTIVE_DESIGN.md:242-245`). Each Becomes is
re-pointed to the leaf's final wording of the same span — `harnesses-and-families.md:104-122` and
`placeholders.md:44-48` (from "A body of any kind may carry"); the As stands.
`harnesses-and-families.md:99-101` and `:130-135`, `placeholders.md:73` and `banner.md` sit in no
pair.

Done-line: `just test docs` prints `links checked: …, broken: 0` and
`documents checked: …, problems: 0` (about 1 s); then `just dev-check-design-deltas-applied`
reports every pair landed, `pairs: 11, landed: 11` (about 0.2 s).

### B5 The settings text counts three tables and states the pins' overwrite

Lifetime: shipped. Closes R6 and R7. Executor: `devpro:python-coder`.

Scope: `devpro/definitions/skills/guide.py` (the settings-file bullet), `devpro/install/install.py`
(`install_selected`'s no-harness report), `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`
(the no-harness report sentence), `tests/render/test_agent_pins.py` (one new test).

Facts it acts on:

- The pins' overwrite is whole-entry: `devpro/context.py:402`
  `matched.update((name, pin) for name in names)` keeps the last entry matching each agent, so a
  later entry's empty slot falls back to the category map, not to an earlier entry's value — a
  primary slot to the agent's category's member (`Render.member`, `:128-129`
  `primary = None if self.pin is None else self.pin.primary` /
  `return primary if primary is not None else self.category_map[cast(Category, self.category)]`), a
  step-down slot to its discipline's mechanical member (`Render.step_down_model`, `:153`
  `text = self.model(cast(Category, f"{self.category.rsplit('-', 1)[0]}-mechanical"))`; SPEC
  `rendering.md:61-62` "a string value's step-down is the discipline's mechanical member").
- No test renders two entries matching one agent: `git grep -n 'AgentPin(glob=' -- tests` returns
  15 lines; the one multi-entry supply a render takes, `tests/install/test_tuning_table.py:59-60`,
  names `python-coder` and `go-coder`, one agent each, and `tests/render/test_settings.py:215-217`
  is a read no render matches.
- `devpro/definitions/skills/guide.py:168-169`: the pins sentence says "later entries overwriting
  earlier ones", the same words `:165-166` use for the model map's per-category assignment — read
  for the pins, it allows a per-slot merge. The SPEC's pins paragraph carried the same words
  (`rendering.md:54-55`); B3, which runs first, states the whole-entry replacement there, and the
  guide's claim below matches it.
- `guide.py:162-163`: "Either of a harness's tables existing names it" — a harness has three tables;
  a file holding only `[claude.agent-pins]` names claude (`tests/render/test_settings.py:201-221`
  reads `settings["claude"]` from such a file).
- `guide.py:171-172`: "A model an entry does not name stays the model map's" — where the file has no
  model-map table, the fallback is the harness default or the family (`devpro/context.py:425-432`:
  `if supply is not None:` / `elif loaded_harness.default_category_spec is not None:` / `else:`
  `category_map, supplier = dict(loaded.categories), …`).
- The same two-table count stands in the install's report, `devpro/install/install.py:865-866`
  `f"nothing installed: '{path}' names no harness — pass --harness=NAME; or add the harness to the "`
  `f"file, either table of it: install = always in [<harness>] installs whatever the target holds, "`,
  and in the SPEC sentence it implements, `install-destination.md:109-110`: "or add the harness to
  the file, either table of it". `tests/install/test_selection.py:300` asserts only
  `"nothing installed" in err and str(settings) in err`, and stands.

The guide's text is model-facing; its wording is the executor's, held to these claims: any of a
harness's three tables names it; the last pins entry matching an agent replaces earlier ones whole,
and a slot it leaves empty is never an earlier entry's; a primary slot left empty falls back to the
category's member, a step-down slot to its discipline's mechanical member, whichever supplier gave
the map. The report and the SPEC sentence say "any table of it" for "either table of it".

Tests: the added case, in `tests/render/test_agent_pins.py`, renders claude through `build_render`
with pins `AgentPin(glob="python-coder", primary="opus", step_down="haiku")` then
`AgentPin(glob="*-coder", primary="sonnet", step_down=None)`, and asserts
`ctx.agent_pins["python-coder"]` is the second entry and python-coder's model line `sonnet`. It
fails on a first-match read (`opus`) and on a per-slot merge (`step_down="haiku"`). The guide and
report wording get no test.

Done-line: `just test devpro` passes (exit 0, about 109 s); `just test dupe_sweep` passes (exit 0;
its time not measured in this seat) — `devpro/definitions/` maps to `render dupe_sweep` in the
justfile's `TEST_SURFACE_MAP` (`justfile:325`), and the `dupe_sweep` surface runs `devtools/tests`
(`devtools/scripts/test.sh:42`), which `just test devpro`'s `tests` (`:38`) does not reach;
`just test docs` prints `links checked: …, broken: 0` and `documents checked: …, problems: 0`
(about 1 s). The guide's
rendered text changes; the reference retake is the session's after acceptance, not this item's.

### B6 The CLI's tuning line names the pins

Lifetime: shipped. Closes R10. Executor: `devpro:python-coder`.

Scope: `devpro/context.py` (a new `pins_spec` beside `map_spec`), `devpro/render.py`
(`tuning_table` and its `devpro.context` import, `:15`
`from devpro.context import DEFAULT_FAMILY, Render, map_spec`), `devpro/cli.py` (`_tuned` and its
`devpro.context` import, `:18-24`), `tests/install/test_selection.py` (one new test).

Facts it acts on:

- `devpro/cli.py:160`
  `print(f"tuning: family={ctx.family.name} category[{map_spec(ctx.category_map)}] harness={ctx.harness.name}")`
  — no pins. `git grep -n "tuning: " -- tests devtools` returns nothing: no test or tool reads the
  line.
- The pins' list form has one site today: `git grep -n 'f"{name}={pin\.' -- devpro` returns
  `devpro/render.py:107` and `:108`, inside `tuning_table`, each `",".join(…)` over
  `ctx.agent_pins` in name order, `none` applied at `:113-114`. The category map's list form is
  `map_spec`, `devpro/context.py:71`, which `cli.py` already imports (`:22`).

Edits:

1. `devpro/context.py`, after `map_spec`: `def pins_spec(agent_pins: Mapping[str, AgentPin]) ->
   tuple[str, str]`, returning the primary and the step-down `name=model` lists, comma-joined in the
   mapping's order, each `none` where empty — the bodies of `render.py:107-108` with the `or 'none'`
   of `:113-114`. `AgentPin` is defined later in the module; annotate with the string `"AgentPin"`,
   as `Render.agent_pins` does at `:89`.
2. `tuning_table` reads `primary, step_down = pins_spec(ctx.agent_pins)` and writes
   `f"- pins={primary}\n"` and `f"- step-down-pins={step_down}\n"`; its output is unchanged.
3. `_tuned` imports `pins_spec`, reads `primary, step_down = pins_spec(ctx.agent_pins)`, and prints
   this, in place of the `:160` line:

   ```
   print(f"tuning: family={ctx.family.name} category[{map_spec(ctx.category_map)}] pins[{primary}] step-down-pins[{step_down}] harness={ctx.harness.name}")
   ```

Tests: the added case, in `tests/install/test_selection.py` beside
`test_an_agent_pin_with_no_model_map_reaches_the_agent_on_every_path` (`:112`), runs
`main(["dev-render", "--out", str(project), "--harness=claude", f"--config-file={settings}"])`, the
call `:120` makes, under `DEVPRO_DEV=1` (`:115` `monkeypatch.setenv("DEVPRO_DEV", "1")`) with
`[claude.agent-pins]` `"python-coder" = { primary = "haiku", step-down = "opus" }`, and asserts
`"pins[python-coder=haiku] step-down-pins[python-coder=opus]"` in `capsys.readouterr().out`. It
fails on a tuning line that omits the pins. `tests/install/test_tuning_table.py` pins
`tuning_table`'s text (`:43-48`, `:53-70`) and passes unchanged; one failing is a finding.

Done-line: `just test devpro` passes (exit 0, about 109 s).

### B7 Test cleanups

Lifetime: persistent. Closes R9. Executor: `devpro:python-coder`.

Scope: `tests/render/test_families.py`, `tests/render/test_settings.py`,
`tests/render/test_agent_pins.py`.

Edits, each read at HEAD:

1. Duplicate coverage. `tests/render/test_families.py:140-147`
   `test_the_installing_reference_names_the_agent_pins_table_that_overrides_pinning_none` renders the
   page `:128-137` `test_the_installing_reference_names_the_settings_file_and_its_map_table` already
   renders, for a subset of its harnesses. Delete it; the survivor gains
   `assert f"[<harness>.{AGENT_PINS_TABLE}]" in text`, its docstring names `AGENT_PINS_TABLE` beside
   `MODEL_MAP_TABLE`, and it is renamed `..._the_settings_file_and_its_tables`.
2. Duplicate coverage. `tests/render/test_settings.py:239-246`
   `test_a_quoted_dotted_agent_pins_key_is_refused_naming_the_table` reaches the same refusal as
   `:191-198` `test_a_quoted_dotted_top_level_key_is_refused_naming_the_table` — `read_settings`
   refuses any top-level key no harness names (`devpro/context.py:259`
   `unknown = [key for key in document if key not in known]`). Delete it; the `:191` test survives.
3. `tests/render/test_agent_pins.py:55`
   `assert agent_fields(_agent("go-coder"), ctx).model == ctx.model("stem-expert")` hand-copies
   go-coder's category. Read it from the definition: `go_coder = _agent("go-coder")`,
   `assert go_coder.category is not None` (narrowing `Category | None`, `devpro/definition.py:68`),
   then `ctx.model(go_coder.category)`.
4. `tests/render/test_agent_pins.py:76-77`: the inherit-pin test's docstring, "Fails on the read's
   pins applied wholesale", is the unshipped-agent test's (`:91`). It becomes "Fails on a render that
   writes `inherit` as a model instead of the harness's inherit text: opencode renders `inherit` as
   no model at all, and a step-down pinned to `inherit` has nothing to step down to, so its paragraph
   drops."

No new test; no assertion is loosened.

Done-line: `just test render` passes (exit 0, about 5 s). Item 3's narrowing is read, not run: no
runner target type-checks `tests/` — `just lint` runs `mypy devpro devtools` (`justfile:230`) — and
`just test render` runs the `assert`.
