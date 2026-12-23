# [Plugins](../../PROJECT_DOCS/ARCHITECTURE/install/plugins.md)

**As it stands:**

```
one constant, `harness.KBASE_OWNER`, read by the kb-tools row and by every harness's `.mcp.json` and
registry record.
```

**Becomes:**

```
one constant, `harness.KBASE_OWNER`, read by the kb-tools row and by the `.mcp.json` and the
registry record of every harness that renders an MCP entry.
```

**As it stands:**

```
`registry.json` holds the same server as a record (Rendering, Harnesses and families). a0lite
renders no MCP entry: it has no MCP client, and a render turning the kbase component on under it is
refused before anything is written (Rendering, Harnesses and families).
```

**Becomes:**

```
`registry.json` holds the same server as a record (Rendering, Harnesses and families). a0lite
renders no MCP entry: it has no MCP client, and a render turning the kbase component on under it is
refused before anything is written (Rendering, Placeholders).
```

**As it stands:**

```
Under every harness the entry's
command is `KBASE_NAME`,
```

**Becomes:**

```
Under every harness that renders the entry, its
command is `KBASE_NAME`,
```
