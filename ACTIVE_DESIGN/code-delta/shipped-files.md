# [Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

Fix, in `devpro/profiler/pages/session.py` and `devpro/profiler/read.py`. The leaf has a page link
each Agent row to the child's page; a session is not its own child.

`session_data`'s `childPage` builds its own link — a literal `"/page/"` plus the quoted
`child_agent_id`, wherever the record's harness is opencode — and so links an opencode record whose
`child_agent_id` names its own session (`read.self_naming`) to the page it sits on. `read._child_page`
already derives a call's child-page link through `dispatch_child`, which refuses a self-naming record,
for `child_dispatches`. It becomes public under a name without the underscore, and `session_data`
calls it with `PAGE_PREFIX`; the inline expression and its comment go. A self-naming record then has
no child-page link, as `self_naming`'s docstring rules and `dispatches`, `_dispatched` and
`dispatcher_of` already read it. Every other call's link is unchanged.

