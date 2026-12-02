# [kanban](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md)

**As it stands:**

```
Once the server is listening it prints
the page's URL, `http://127.0.0.1:<port>/`, on a line of its own to stdout; the user opens that URL.
```

**Becomes:**

```
Once the server is listening it prints
the page's URL, `http://127.0.0.1:<port>/`, on a line of its own to stdout; the user opens that URL.
It also writes that URL to `.devpro-temp/.dashboard.url` under the project root, where the
sessions' reports of their running work find it
([the agents column](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/the-agents-column.md#the-agents-column)).
A dashboard starting where that file names a server asks that server to stop, copies nothing from
it and ends no process; it binds the port the file names where that port is free and `--port` names
none, and writes the file anew. A server that did not stop serves on, receives no further report,
and is the operator's to end.
```

