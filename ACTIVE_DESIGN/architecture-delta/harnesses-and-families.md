# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
holds one constant of `harness.py`) and `dispatch_launch_rule` (the `development` skill's bullet
on how a dispatched agent is started, supplied under a harness whose dispatch is a command its
session runs: under a0lite alone, as `devpro/harnesses/a0lite.py`'s `_DISPATCH_LAUNCH_RULE`, the
command line that starts a dispatched agent as a child a0lite process);
the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered
tools list then omits, and a render refuses an agent whose restricted list is left empty; a0lite
spells every `Tool` its terminal reaches as `terminal`, so no agent's list is left empty, and its
frontmatter emitter writes neither a tools line nor a model line), the
```

**Becomes:**

```
holds one constant of `harness.py`) and `dispatch_launch_rule` (the `development` skill's bullet
on how a dispatched agent is started, supplied under a harness whose dispatch is a tool devpro's
plugin entry gives it: under a0lite alone, as `devpro/harnesses/a0lite.py`'s
`_DISPATCH_LAUNCH_RULE`, the bullet naming the `dispatch` tool, whose own description gives its
arguments and result);
the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered
tools list then omits, and a render refuses an agent whose restricted list is left empty; a0lite
spells `Tool.AGENT` as `dispatch`, the plugin entry's tool, and every other `Tool` its terminal
reaches as `terminal`, so no agent's list is left empty, and its
frontmatter emitter writes neither a tools line nor a model line), the
```

