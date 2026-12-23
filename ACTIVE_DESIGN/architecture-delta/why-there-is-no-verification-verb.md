# [Why There Is No Verification Verb](../../PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md)

**As it stands:**

```
(`rendered/<slug>/devpro/`), an install of the devpro set with the kbase component on, with itself
as project root, so beside the definitions it holds the kb-tools package, the harness's
MCP entry and the runner include lines — the devpro line always, the kb line with the component
on (none in the mage slot, a harness-directory plugin), and it
```

**Becomes:**

```
(`rendered/<slug>/devpro/`), an install of the devpro set with the kbase component on wherever
the harness carries it — every harness whose MCP tool prefix is not empty, a0lite's being the one
that is empty — with itself as project root, so beside the definitions it holds, with the component on,
the kb-tools package and the harness's MCP entry, and the runner include lines — the devpro line
always, the kb line with the component on (none in the mage slot, a harness-directory plugin), and
it
```

**As it stands:**

```
Those four reference slots
(`reference-claude`,
`reference-mage`, `reference-opencode`, and `reference-gemma`, the gemma-4 family, which fills the
anchors) are the baseline,
```

**Becomes:**

```
The reference slots — one per harness, `reference-<harness>`, and `reference-gemma`, the gemma-4
family, which fills the anchors — are the baseline,
```

**As it stands:**

```
The plugin manifest (claude and
mage), every slot's agents-file begin marker and every opencode slot's `registry.json` carry
`__version__`.
```

**Becomes:**

```
The plugin manifest (claude and
mage), every slot's agents-file begin marker, every opencode slot's `registry.json` and every a0lite
slot's `plugin.json` carry `__version__`.
```
