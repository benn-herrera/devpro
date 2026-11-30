# BD7 One dispatch color, told apart on every surface

Lifetime: shipped. Rating: expert — choosing the sixteen colors is a design choice. Applies [the
page template and its presentation](ACTIVE_DESIGN/architecture-delta/the-page-template-and-its-presentation.md)
(1 pair), which also removes H5's "earlier eight" history.

Covers owner decision 2, E1–E4, both E notes, F1 and H5's second item. The palette stays at sixteen
hues, alternating in value: SPEC's `the-agents-column.md` keeps "sixteen hues, alternating in value".

Scope: `devpro/kanban/assets/board.css`, `devpro/kanban/assets/board.js` (`headerDots`, and the card
dots), `devpro/kanban/server.py` (`dispatch_colors`), `devpro/profiler/read.py` (`dispatch_notes`),
`devpro/profiler/view.html`, `devpro/profiler/pages.py` (`contexts_of`, `ansi_colors`, `paint`),
`tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`,
`tests/profiler/test_page_data.py`,
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-page-template-and-its-presentation.md`.

Facts it acts on:

- E1. Consecutive dispatches take consecutive indices (`read.dispatch_hues`, `read.py:192`). Dark
  `--c7`/`--c8` are two pinks 12° apart, OKLab ΔE 10.4. Dark `--c11`/`--c13` are ΔE 1.8. The other
  close pairs are dark `--c4`/`--c5`, light `--c4`/`--c5`, `--c0`/`--c1`, `--c3`/`--c11` and dark
  `--c1`/`--c14`. These are the review's measurements (`ACTIVE_PLAN_REVIEW.md`, E1); recompute them
  from `board.css`'s `--c` values in the test below, not from any scratch probe. The comment at `board.css:10-11`, "so adjacent hues hold apart", is false today. Reorder
  each mode's palette so that each index takes a wide hue step from the one before it, the last
  from the first included, and replace the near-duplicates. The palette keeps sixteen hues and
  their value alternation.
- E2. Labels below 4.5:1 today. Light, white text: `--c2` 2.43, `--c14` 2.81, `--c12` 3.69, `--c10`
  4.24, `--c0` 4.09. Dark, `#18181b` text: `--c9` 3.76, `--c3` 4.29, `--c7` 4.40. The comment at
  `view.html:110-111` is false. Bring each hue to at least 4.5:1 against its mode's label color, in
  the same pass as E1.
- E4. `board.js:324-337` `headerDots` sets no `title`. Each dot, header and card, takes its
  dispatch's agent name as its `title`. A header dot reads the name from the agents entry it already
  holds. A card dot has no name today. `read.py:365-372` `dispatch_notes` returns
  `[str(dispatch.hue) for dispatch in running if dispatch.id in named]`, and `server.py:206` stores
  that list as the card's `dispatch_colors`, which `board.js:348-351` iterates as hues. So the card
  payload carries hues only, and `tests/dashboard/test_server.py:465` pins it as
  `[["1"], ["1"], [], []]`. Each entry becomes the dispatch's hue and its agent name. Reference
  search `git grep -n 'dispatch_notes(' -- devpro tests` (ran) returns `server.py:206` and
  `read.py:365`. `dispatch_colors` appears at `board.js:348,351`, `server.py:12,206` and
  `tests/dashboard/test_server.py:432,465,506`.
- E note 1. `pages.contexts_of` (`pages.py:315`) skips only the root's hue, so a page's
  non-dispatch fresh context can take a hue that one of the page's dispatch contexts wears. The pair
  extends the skip to those hues while any hue remains.
- E note 2. `pages.py:68`: `ANSI_COLORS = (36, 33, 35, 32, 34, 31)`, applied at `:614` modulo 6, so
  the terminal tree shows a dispatch in a color other than its hue, and hues 1, 7 and 13 collide.
  SPEC's `the-agents-column.md` requires "the same in every visualization of the dispatch". Render
  each palette hue in its own terminal color, with a 256-color or truecolor escape of the hue's
  value, so that no two hues share one. `ansi_colors` (`pages.py:611`) returns `dict[str, int]`,
  and `paint` (`:502`) takes that type. Reference search
  `git grep -n 'ansi_colors(\|def paint' -- devpro tests` (ran) returns `pages.py:502,611,645` only.
- F1. `tests/dashboard/test_server.py:1044`
  (`test_a_child_pages_fresh_context_skips_the_roots_hue`) no longer reaches the
  `while next_hue == root_hue` skip, and its docstring says hue 1 above an assertion of 3. Give the
  page a non-dispatch fresh context and assert the hue the pair's rule gives it.

Tests:

- E3. Replace `test_the_palette_is_sixteen_hues_alternating_in_value`
  (`test_board_panel.py:555`), which passes today's palette, with a test that keeps the width and
  value-alternation checks and adds: a minimum OKLab ΔE between cyclic neighbors, a minimum ΔE over
  all pairs, and a minimum contrast of 4.5:1 against each mode's label color. Each threshold is a
  named constant, set so that the review's measured pairs above fail it. The test fails on today's
  palette.
- Drop its `sorted(found) == list(range(DISPATCH_HUES))` range check. It duplicates
  `test_the_palette_size_is_held_across_read_and_css`, which survives.
- E note 1, in `tests/profiler/test_page_data.py` beside
  `test_a_dispatching_calls_context_wears_the_dispatchs_color` (`:116`): a page holding a dispatch
  context and a non-dispatch fresh context gives the two different hues. It fails on today's
  root-only skip.
- E note 2, in `tests/profiler/test_page_data.py`: `ansi_colors` over contexts wearing each of the
  sixteen hues gives sixteen distinct terminal colors. It fails on the six-color modulo.
- E4, in `tests/dashboard/test_server.py`: a card's dispatch entry carries the running dispatch's
  agent name beside its hue. It fails on today's hue-only `dispatch_colors`.
  `test_a_running_dispatch_colors_its_packages_dots` (`:430`, its `:465` pin) is updated in scope.
  The `title` attributes that `board.js` sets get no test: under owner decision 3 there is no
  browser target, and the server's payload is the half a test can reach.

Done-line: `just test kanban` passes (exit 0); `just test profiler` passes (exit 0); `just test
docs` reports `broken: 0` and no orphan;
`just dev-check-design-deltas-applied` reports `pairs: 40, landed: 37, pending: 3, drifted: 0,
conflicting: 0, problems: 0`.

