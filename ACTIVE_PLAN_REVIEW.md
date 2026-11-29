# Post-plan review — direct agent model pinning

The change reviewed is `24211035..e652f186` (packages P1–P5), judged against
[ACTIVE_DESIGN.md](ACTIVE_DESIGN.md) and the project documents. Seats: `devpro:python-coder`,
`devpro:architect`, `devpro:prompt-engineer`. No seat reported a Critical finding: the code does what
the design says a consumer gets, and pins are bound at one seat (`devpro/render.py` `seated`), so the
model line, the overlay and the step-down model cannot read different pins. The defects are stale
project-document text outside the design's deltas, one SPEC claim the code cannot meet, model-facing
wording, refusal messages and test gaps.

## R1 — SPEC still calls the category map the one model source

Seats: architect (W1), prompt-engineer (F2). `PROJECT_DOCS/SPEC/rendering.md`, the "Tuning by
category" opening and the leaf's intro: "the effective category map, the one model source on every
harness, resolves it: the category's member is both what the definition is tuned against and the
model it renders with." A pinned agent renders with, and is tuned against, its primary pin
(`devpro/render.py` `agent_fields`, `devpro/context.py` `Render.member`), as the same leaf's pins text
states.

## R2 — SPEC's reachability rule omits the pins

Seats: architect (W2), prompt-engineer (F1). `PROJECT_DOCS/SPEC/rendering.md`: "A family whose
member-scoped tuning text names a member no category reaches — in neither its own category map nor
the effective category map — is refused". `Render.__post_init__` (`devpro/context.py`) also counts
the primary pins as reachable, as ARCHITECTURE `rendering/harnesses-and-families.md` states, and
`tests/render/test_agent_pins.py` pins it.

## R3 — SPEC promises a malformed-pin refusal the read cannot give

Seats: python-coder (W1), architect (W3), prompt-engineer (off-seat line). `PROJECT_DOCS/SPEC/rendering.md`
says an entry whose value is no pin is refused "naming the entry, the agent and the value".
`_agent_pins` (`devpro/context.py`) runs at the settings read, before any glob is matched, and names
the table and the glob only — no value, no agent; `tests/render/test_settings.py`'s refusal test
asserts those two. The architect seat recommends splitting the SPEC sentence so only the match-time
shape refusal names the agent; the python-coder seat adds the value to the read-time message and its
assertion. The two are compatible.

## R4 — Further SPEC text the change left stale

Seats: architect (W4, W5), prompt-engineer (F7, F10, F13).

- `PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md`: an install's render is described as
  built from the `model-map` table only; install also applies the pins (`devpro/install/install.py`
  `install_selected`, `devpro/cli.py` `_tuned`).
- `PROJECT_DOCS/SPEC/guide-and-readme.md`: the list of what the guide covers omits the agent-pins
  table, which `devpro/definitions/skills/guide.py` now describes.
- `PROJECT_DOCS/SPEC/rendering.md`: the unknown-key refusal is described as "naming the model-map
  table it belongs in" — an entry may belong in the agent-pins table (see R8).
- `PROJECT_DOCS/SPEC/rendering.md`: "family and model overlays" — "overlay" is used nowhere else in
  SPEC, whose terms are family-wide and member-scoped tuning text.
- `PROJECT_DOCS/SPEC/rendering.md`: the tuning table's `pins=` and `step-down-pins=` lines name no
  separator; the code comma-joins the entries, as `stock=` does.

## R5 — ARCHITECTURE text the change left stale

Seats: architect (W6), prompt-engineer (F3, F11, F12).

- `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`: `Render.step_down_model` is defined
  without the step-down pin, while the same leaf's pins paragraph and
  `PROJECT_DOCS/ARCHITECTURE/rendering/placeholders.md` each state the pin case — the rule is in
  three places and its definition is the stale one. The definition carries the pin case and the
  others point at it.
- `harnesses-and-families.md`: "The `Render` record … carries the harness, the selection, the family
  and the invocation's category map" — it also carries the agent pins and the seated definition's
  pin, and resolves the model per seated definition.
- `harnesses-and-families.md`: the first item of "The map's suppliers" also describes reading the
  `[<harness>.agent-pins]` table, which supplies no map — two concerns under one item.
- `placeholders.md`: the step-down placeholder is "computed from the `Render`'s category map and
  harness", and its omission condition names "every mechanical member" — both omit the pin.
- `PROJECT_DOCS/ARCHITECTURE/banner.md`: what the tuning table records omits the pins lines.

## R6 — The overwrite rule between pins entries is untested and ambiguous to the guide's reader

Seats: python-coder (W2), architect (W7), prompt-engineer (F6). `_shipped_agent_pins`
(`devpro/context.py`) gives each agent the last entry matching it, whole: a later entry replaces an
earlier one's value for every agent both match, and a slot it leaves empty falls back to the
category map, not to the earlier entry. No test has two entries matching one agent, so removing the
overwrite passes. The guide's "later entries overwriting earlier ones"
(`devpro/definitions/skills/guide.py`) invites a per-slot merge reading.

## R7 — Guide settings text: two referents that do not resolve

Seat: prompt-engineer (F4, F5). In `devpro/definitions/skills/guide.py`'s settings bullet:

- "Either of a harness's tables existing names it" — there are now three tables.
- "A model an entry does not name stays the model map's" — where the file has no model-map table the
  fallback is the family's members or the harness default, not a map.

## R8 — Refusal messages

Seats: prompt-engineer (F7, F8, F9), architect (N3). In `devpro/context.py`:

- The unknown-key refusal in `_settings_values` sends a key found under `[<harness>]` to the
  model-map table only; a misplaced pin belongs in the agent-pins table.
- The no-match refusal in `_shipped_agent_pins` does not name the likeliest cause, a glob written
  with the plugin's namespace (`devpro:python-coder` for `python-coder`).
- The pins refusals name one file two ways: "devpro settings file '{path}'" at the read and
  "--config-file {path}" at match and shape time, the latter even where no `--config-file` was
  given. The model-map supplier string has the same form.

## R9 — Test cleanups

Seats: python-coder (notes 3–5), architect (N1).

- `tests/render/test_families.py`'s
  `test_the_installing_reference_names_the_agent_pins_table_that_overrides_pinning_none` renders the
  page the map-table test beside it already renders, for every harness: its one assertion merges
  there.
- `tests/render/test_settings.py`'s `test_a_quoted_dotted_agent_pins_key_is_refused_naming_the_table`
  repeats the quoted-dotted model-map case through the same path.
- `tests/render/test_agent_pins.py`: an expected value hand-copied from go-coder's category
  (`ctx.model("stem-expert")`) instead of read from its definition; and the inherit-pin test's
  docstring, copied from the unshipped-agent test, names the wrong defect.

## R10 — The CLI's tuning line omits the pins

Seat: architect (N2); also seen by P3's executor. `devpro/cli.py` `_tuned` prints
`tuning: family=… category[…] harness=…` with no pins, so it understates what a pinned render applies.

## R11 — The pin shape refusal does not name the slot

Seat: prompt-engineer (off-seat line, unsettled). `build_render`'s refusal of a pinned value outside
the harness's shape names the agent, the value, the table and the entry, not whether the value was
the `primary` or the `step-down` slot.

## Noted, no fix

- `seated` looks a pin up by name for every kind of definition; only agents are matched and no two
  discovered definitions share a name (architect N4).
- No incumbent glob matcher over definition names exists; the code reuses `fnmatchcase` (architect N5).
