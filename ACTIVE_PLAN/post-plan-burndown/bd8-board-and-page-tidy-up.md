# BD8 Board and page tidy-up

Lifetime: shipped. Rating: expert — passing the hue map down is a small design. No design entry.

Covers F2 under owner decision 3, and the F notes.

Scope: `tests/dashboard/test_board_panel.py`, `tests/dashboard/test_server.py`,
`tests/profiler/test_page_data.py`, `devpro/kanban/server.py` (`_card`), `devpro/profiler/read.py`
(`dispatcher_of` and the history reads), `devpro/profiler/pages.py` (`contexts_of`'s parameter and
its callers), `devpro/dashboard/server.py` (its `dispatcher_of` call), `tests/opencode_entry_runner.ts`
(its launch meter) and `tests/test_opencode_entry.py` (any reader of the runner's `notes`).

Facts it acts on:

- Code BD4 obviated (CONVENTIONS "Obviated code is deleted, not parked"). BD4 moved the opencode
  note write into `profiler.ts`, which runs the verb through `execFile`, so nothing calls
  `Bun.spawnSync` any more. `tests/opencode_entry_runner.ts` still wraps it to record launches
  (`grep -n 'spawnSync\|metered\|notes:' tests/opencode_entry_runner.ts` returns `:67`, `:83`,
  `:101`, `:214-216`, `:406-414`, `:458`): its `Bun.spawnSync` declaration, the wrapper, the
  `metered` list, the `notes` output field and the comments describing "the capture's record first,
  then the entry's note". Delete them, and any reader of `notes` in `tests/test_opencode_entry.py`;
  the tests BD4 rewrote assert the row and the log instead.

- F2 and decision 3. `test_the_column_headers_derive_their_dots_from_the_entries_targets`
  (`test_board_panel.py:575`) asserts `board.js` source substrings. Keep its `HEADER_TARGET` mapping
  assertion (`:590`) and delete the rest, including the `headerDots` body match (`:592`). No browser
  test replaces it: the owner's daily use checks the board.
- `_card` (`server.py:271-278`) sets `card["plan_target"] = dispatch.plan_target`, which
  `asdict(dispatch)` already holds, and its docstring says otherwise. Delete the line and correct
  the docstring.
- The duplicate assertion. `test_a_whole_document_dispatch_colors_no_card_s_dot`
  (`test_server.py:504`) re-asserts the agents payload that
  `test_the_payload_carries_each_dispatch_s_plan_target` (`:468`) pins. Delete it there; the
  survivor is `:468`.
- The dispatch history is rebuilt several times per read. `read.py:177-179` computes `dispatch_hues`
  and `_history`, and `dispatcher_of` (`read.py:601`) recomputes `dispatch_hues` at each level
  (`:635`). Compute the map once and pass it in. Reference search `git grep -n 'dispatcher_of(' --
  devpro tests` (ran) returns `devpro/dashboard/server.py:189`, `devpro/profiler/pages.py:858`,
  `devpro/profiler/read.py:601` (the definition), `devpro/profiler/read.py:628` (its recursive call)
  and `tests/profiler/test_page_data.py:180`.
- `pages.py:320`: `dispatch_hues: dict[str, int] | None = None` shadows the imported
  `dispatch_hues`, and its `None` default is silent. Rename it and make it required. Reference
  search `git grep -n 'contexts_of(' -- devpro tests` (ran) returns `devpro/profiler/pages.py:315`
  (the definition), `pages.py:641`, `pages.py:689`, `devpro/profiler/read.py:632` and
  `tests/profiler/test_page_data.py:173`. `devpro/dashboard/server.py:189` and `pages.py:858` pass
  `contexts_of` itself as an argument, so the shape `dispatcher_of` calls it with changes there too.

Tests: no case is added. The refactors keep the tests that pin hue and payload behavior, which run
unchanged.

Done-line: `just test kanban` passes (exit 0); `just test profiler` passes (exit 0).

