"""The activity profiler: records every tool call of a coding agent session and prints the calls as a
tree or a page.

The `profiler` verb's implementation, registered by `devpro.profiler.cli.add_verbs` beside the dicing
verbs. Split by concern: `values` the schema, limits, masks and store facts every other module below
reads, `stores` those stores' rename and the names it moves from, `capture` the hook payload's parsing,
masking and record serialization, and the dispatch records of the a0lite plugin entry, `read` the
stores' read and the dispatch hierarchy, `pages` the tree and page render, `hooks` the committed
hook's wiring — `init` — `report` the claude bridge, which posts a session's running dispatches to
the dashboard, `gate` the claude dispatch gate, which refuses a dispatch out of form, `address` the
dashboard's address file, which the dashboard's server, the claude bridge (`report`) and the a0lite
plugin entry read, and `cli` the verb's dispatch and usage, and the `dispatch` subcommand's parsing.
Standard library only.
"""
