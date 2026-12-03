# The code belongs to devpro

The port is a devpro package, `devpro/profiler/`, standard library only,
no dependency: `values.py` the schema, limits, masks and store facts every other module reads,
`capture.py` the hook payload's parsing, masking and record serialization, `gate.py` the dispatch gate, `report.py` the claude bridge, `directives.py` the stamp's
directive walk, digest and manifest, `read.py` the stores' read and the dispatch hierarchy `Depth`
threads to the render, `pages/` the tree and page render, `hooks.py` the committed hook's wiring —
`init` — `stores.py` the stores' rename, and `cli.py` the `profiler` verb's dispatch. In `pages/`, `presentation.py` holds what every
rendering shares (the template marks, the shared stylesheet, the legend, the hues, the moment and
duration formats, the strict fill), `session.py` a session's contexts, its text tree and
its page, and `index.py` the traces feed and the index page. `session.py` and `index.py` import
`presentation.py` and not each other, and the package's `__init__.py` imports none of them. The verb is dispatched
lazily: registering it imports none of these modules, and `cli.py` imports the one whose subcommand
runs. Its subcommands are `capture`, `gate`, `report`, `tree` and `init`; the records are served by
the `dashboard` verb, below.
