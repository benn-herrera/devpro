# [Plugins](../../PROJECT_DOCS/ARCHITECTURE/install/plugins.md)

**As it stands:**

```
`registry.json` holds the same server as a record (Rendering, Harnesses and families).
```

**Becomes:**

```
`registry.json` holds the same server as a record (Rendering, Harnesses and families). a0lite
renders no MCP entry: it has no MCP client, and a render turning the kbase component on under it is
refused before anything is written (Rendering, Harnesses and families).
```

