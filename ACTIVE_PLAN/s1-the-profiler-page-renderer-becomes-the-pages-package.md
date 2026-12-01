# S1 The profiler page renderer becomes the `pages/` package

Lifetime: shipped. Rating: expert.

Applies these pairs:

- [The code belongs to devpro](../ACTIVE_DESIGN.md#the-code-belongs-to-devpro): both pairs.
- [The page template and its presentation](../ACTIVE_DESIGN.md#the-page-template-and-its-presentation):
  all three.
- [Serving](../ACTIVE_DESIGN.md#serving): its one pair.
- [Repo Layout](../ACTIVE_DESIGN.md#repo-layout): the first pair only, the dashboard line's
  `devpro/profiler/pages/`. The second pair is T1's and the third is T0's.

After this package lands, the deltas-applied run reports `landed: 28`.

Scope:

- `devpro/profiler/pages.py` is removed. It becomes `devpro/profiler/pages/__init__.py` (a
  docstring, importing no module), `presentation.py`, `session.py` and `index.py`.
- Importers: `devpro/dashboard/server.py:46-47` and its docstring at :5,
  `devpro/dashboard/__init__.py:4`, `devpro/profiler/cli.py:62` and `devpro/profiler/hooks.py:29`.
- Tests: `tests/dashboard/test_server.py:31,933,960`, `tests/profiler/conftest.py:22`,
  `tests/profiler/test_capture.py:14`, `tests/profiler/test_fill.py:7,40,44,85`,
  `tests/profiler/test_page_data.py:11`, `tests/profiler/test_served.py:11` and
  `tests/profiler/test_tree.py:8`.
- The four leaves the pairs name.
- `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-module-split-runs-one-way.md`, whose
  worked instance names `pages.py`; the plan carries this edit: "`pages.py`, which imports it"
  becomes "`pages/session.py`, which imports it".

Facts:

- Reference search: `git grep -n "profiler.pages\|from .pages\|from \.pages" -- devpro tests devtools`
  returns the sites listed in Scope. The monkeypatch targets are the strings
  `"devpro.profiler.pages.read_sessions"` (`test_server.py:933,960`) and
  `"devpro.profiler.pages.INDEX"` (`test_fill.py:40`). They move to the module that reads each name.
- The module map follows the first pair's Becomes:
  - `presentation.py`: `UsageError`, the marks and `strict_fill`, `SHARED_CSS`, `LEGEND`, the
    formats, the hues, `PAGE_PREFIX`, `PROFILER_PATH`, and the band and serve fills both pages use.
  - `session.py`: `contexts_of`, `build_forest`, the text tree and the `tree` verb, `session_data`,
    `render_html`, `session_for` and `page_for`.
  - `index.py`: `traces_feed`, `models_in`, `INDEX` and `index_html`.

  `hooks.py` imports `UsageError` from `presentation.py`, so the capture path loads no page
  renderer.
- Placement rule for every name the map above omits (for example `stamp`, `clock`, `COLUMNS`,
  `DATA_MARK`, `AGENT_PREFIX_LINE`, `subagent_stops`, `with_stop`, `unique_calls`):
  - A name only `session.py`'s code uses goes there, and likewise for `index.py`.
  - A name both use goes to `presentation.py`.
  - A name `pages.py` imports from elsewhere and its importers take from it today (`call_label`,
    which `read.py:482` defines) is not re-exported; its importers import it from its home.
  - A name only a test uses goes with the code it describes. On this rule, `stamp`, `clock` and
    `COLUMNS` (the text tree) and `subagent_stops` go to `session.py`. `AGENT_PREFIX_LINE` fills
    both pages' scripts, so it goes to `presentation.py`.
- `view.html` and `deco.js` stay in `devpro/profiler/`. `session.py` reads them with
  `files("devpro.profiler")`, not `files(__package__)` (`pages.py:140` reads `deco.js` the latter
  way today).
- The import-boundary test `test_importing_the_profiler_hook_wiring_never_reaches_the_renderer`
  (`tests/render/test_structural_rules.py:271`) must still pass.

Tests pinning it: those listed. No behavior changes, and no test is added.

Done-line: `just test devpro` (about 120s; it runs `tests/profiler/` too); `just lint` (2.3s);
`just check-wheel` (package data, 4.9s); `just dev-check-design-deltas-applied` (`landed: 28`,
under 1s); `just check-links` (under 1s).

