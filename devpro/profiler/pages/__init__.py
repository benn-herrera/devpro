"""The render: the text tree, the self-contained HTML page, and the index and pages the dashboard's
profiler view serves.

`presentation` holds what every rendering shares, `session` a session's contexts, its text tree and
its page, and `index` the traces feed and the index page. This package imports none of them, so an
import of one module loads no other page module.
"""
