# [Serving](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md)

Refactor, in `devpro/profiler/pages/session.py`, `devpro/profiler/read.py` (`dispatcher_of`'s
annotation and unpacking) and `devpro/dashboard/server.py` (the page route and its imports). The
leaf's dispatcher's frame — `read.dispatcher_of` reading the dispatching call's agent and hue at
render, with the context hues assigned in `pages.session.contexts_of` — stays true.

1. **`contexts_of` returns the contexts alone.** Today it returns `(contexts, markers)`;
   `read.dispatcher_of` discards the markers and `render_tree` keeps only the compaction markers. The
   marker derivation — the inline-skill markers and the `PreCompact`/`PostCompact` pairing over
   `unique_events` — moves to a function of its own that takes the records, which `session_data` and
   `render_tree` call themselves. The compaction marker's dict, built today once per event branch of
   the pairing loop, is built in one place.
2. **The hue assignment is a named function.** The block under the comment "Color follows history" —
   the `avoided` set, the palette-exhausted fallback and the loop that sets `context["hue"]` — becomes a
   function whose docstring is that comment, and `contexts_of` assigns hues by calling it.
3. **`contexts_of` keeps its parameters,** since `read.dispatcher_of` passes it a dispatcher's records.
   Its return type changes, and `dispatcher_of`'s `contexts_of: Callable[...]` annotation and its
   `contexts, _ = ...` unpacking change with it. `read.py` still imports nothing from `pages/`
   (CONVENTIONS.md, A module split runs one way).
4. **A page's dispatcher and `Depth` are built in one place.** `tree`'s html branch and the dashboard's
   page route — the `devpro/dashboard/server.py` method that calls `profiler_page` — repeat four steps
   over `read_sessions`' list: `dispatches`, `dispatch_hues`,
   `dispatcher_of(..., contexts_of=contexts_of, hues=hues)`, and a `Depth` built from those results and
   `review_fanouts`. One function in `pages/session.py` takes the session id and the sessions and
   returns the dispatcher and the `Depth`, and both sites call it. The dashboard's server stops
   importing `contexts_of`, and drops whichever of `dispatches`, `dispatch_hues`, `review_fanouts` and
   `Depth` it no longer uses. `pages/session.py` keeps handing `read.py` the context derivation as an
   argument.

The page data `session_data` returns, key for key, and the html page are unchanged but for the fix
under Shipped files.

