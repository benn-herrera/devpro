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
([AGENT_TRACKING_REFACTOR_PLAN.md](ROADMAP_DESIGNS/AGENT_TRACKING_REFACTOR_PLAN.md)); no package edits any
`ACTIVE_*` file, that pair, or `ROADMAP.md`, and no package creates an `ACTIVE_*` file.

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
| PB1 | dispatchable | expert | persistent | |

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
changed language (Python), `devpro-architect` (structure and the project documents' claims
changed), and `devpro-prompt-engineer` (the definitions' model-facing text and the project
documents changed). Each reviewer writes their own review in `.devpro-temp/`, independently; the
session synthesizes them — reading the reviewers' scratch files — into the review document,
`ACTIVE_PLAN_REVIEW.md` at the repository root, de-duplicating findings and reconciling them into
one account, without waiting for an approval between the last report and the write-up. The link
check covers the repository root's `*.md`, so the review document's own links resolve under this
done-line's run. The review document is never diced; this row is `landed` in the commit that adds
it; the review document is deleted in the commit that lands the plan, not before.

Done-line: `just test docs` prints `links checked: …, broken: 0` and
`documents checked: …, problems: 0` — the run that resolves the review document's own links.

### PB1 Post-plan burndown drafting

Lifetime: persistent.

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.

Done-line: `just dev-check-plan` reports no problem.

## Post-plan burndown

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands. The drafting ticket: a
dispatch to `devpro-architect`, which drafts the section's items from the review document — work
packages under this section, one per root-cause group, each with its own ID, status-table row,
rating and one-commit close — then one `devpro-prompt-engineer` usability review over the drafted
items together, the revision applied, and each item's row set by its state. The main session drafts
the items itself only when the user asks the session itself to. Where the review finds nothing
needing a fix, this ticket lands having drafted no items and the plan ends.

The items move through the states individually, and the plan lands once the last item's row is
`landed`; this ticket stays `landed` throughout.
