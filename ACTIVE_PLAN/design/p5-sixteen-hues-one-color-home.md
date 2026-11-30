# P5 Sixteen hues, one color home

Lifetime: shipped. Applies the ARCHITECTURE delta's
[the-agents-column](../../ACTIVE_DESIGN/architecture-delta/the-agents-column.md) entry's palette pair (the
one-home derivation) and [the page template and its
presentation](ACTIVE_DESIGN/architecture-delta/the-page-template-and-its-presentation.md) (1 pair),
and the SPEC delta's [the-agents-column](../../ACTIVE_DESIGN/spec-delta/the-agents-column.md)
entry's color pair (sixteen hues).

Scope: `devpro/profiler/read.py`, `devpro/kanban/assets/board.css`, `devpro/kanban/assets/board.js`,
`devpro/profiler/pages.py`, `devpro/profiler/view.html` (the page template the palette pair's
`--c0…--c15` text governs; without its `PALETTE` and hue mapping the pair cannot hold),
`devpro/dashboard/server.py` and `devpro/profiler/pages.py`'s `Depth` constructions
(`dashboard/server.py:190`, the page handler's; `pages.py:859`) — two sites, both of which must
thread the derivation's one spelling, so editing one and not the other fails the page-template
test — and the definitions color constants the palette's narrowing retires options from (the
search below names them). Tests as below.

Facts it acts on:

- `devpro/profiler/read.py:115`: `DISPATCH_HUES = 8` — the palette the entry widens to sixteen hues
  alternating in value, with the derivation read.py already owns named the one home: read.py:112-114
  already states "the board and the profiler's sequence diagram wear the same palette"; the entry
  adds the pages' dispatch hues to that claim, it does not move the home.
- `devpro/kanban/assets/board.css:10`: "The sequence diagram's palette is the layer's too —
  --c0…--c7" — the CSS carries the hues today; it carries `--c8`…`--c15` after.
- The page template's rule changes in `devpro/profiler/pages.py`: a context a dispatching call opens
  wears the dispatch's color from the derivation, not the page's sequence; the remaining contexts
  keep the sequence hues from 1 up, skipping the root's; hue 0 stays the accent.
- The fully unsaturated of the earlier eight leave the option set the definitions' colors choose
  among: `git grep -ln "hue" -- devpro/definitions` returned nothing (ran), so the chooser is a
  constant table elsewhere in the package — locate it with
  `git grep -n "c0\|--c\|#\h\h\h" -- devpro/profiler devpro/kanban` before editing, and name what
  you found in the report.
- Tests pinning the changed behavior: `tests/dashboard/test_board_panel.py:471-484` (the rank
  arithmetic) and `:535-543` (the pin that `board.js` maps exactly `DISPATCH_HUES` hues) — updating
  them in scope.

Tests: the palette-width and alternation cases fail on an eight-hue palette or on adjacent hues that
fail to hold apart; the page-template case fails on a dispatch-opening context still taking the
sequence hue.

Done-line: `just test profiler` passes (exit 0); `just test kanban` passes (exit 0); `just test
docs` reports `broken: 0` and no orphan; `just dev-check-design-deltas-applied` reports unlanded
exactly P6's pairs.

