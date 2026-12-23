# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**CODE:** `devpro/harnesses/a0lite.py`'s `_DISPATCH_LAUNCH_RULE` becomes the bullet:

> An agent is dispatched with the `dispatch` tool, whose description gives its arguments and its
> result. A dispatch takes no follow-up message: further work is a new dispatch whose brief carries
> what it needs.

The tool's own description (a0lite entry) is the one statement of its arguments and result; the
bullet points at it, and the header line's form stays the dispatch-form rule's.

Its `tools` map spells `Tool.AGENT` as `("dispatch",)`. The module's docstring and the
`dispatch_launch_rule` field's comment in `devpro/harness.py` say the bullet is supplied under a
harness whose dispatch is a tool devpro's plugin entry gives it.

**TEST:** none. `test_a0lite_entry.py`'s test 1 (a0lite entry) shows that the rendered rule names the
tool the entry registers, the tool's arguments being stated in its description alone. No existing render test pins the old rule's text. The a0lite reference
render is retaken after acceptance (CONVENTIONS, Reference retakes follow acceptance).

