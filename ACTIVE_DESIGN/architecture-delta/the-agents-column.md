# [The agents column](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**As it stands:**

```
bridges report — a bridge is one per harness, the hook-run command the claude bridge is and the
in-process hook module the opencode bridge is, each posting one session's running set (*The claude
bridge*, below, and *The opencode bridge*) — and from nothing else: the panel reads no store, runs
```

**Becomes:**

```
bridges report — a bridge is one per harness, the hook-run command the claude bridge is, the
in-process hook module the opencode bridge is and the plugin entry's own reports the a0lite bridge
is, each posting one session's running set (*The claude bridge*, below, *The opencode bridge* and
*The a0lite bridge*) — and from nothing else: the panel reads no store, runs
```

**As it stands:**

```
bridges post to (`SNAPSHOT_PATH`) have one home in Python — `devpro/profiler/address.py`, which the
dashboard's server and the claude bridge both import and which loads neither the server nor the
board; the opencode bridge states the same three beside its own, each naming the other.
```

**Becomes:**

```
bridges post to (`SNAPSHOT_PATH`) have one home in Python — `devpro/profiler/address.py`, which the
dashboard's server, the claude bridge and the a0lite bridge import and which loads neither the
server nor the board. Its `post_agent_state(root, body)` is the Python bridges' one read of the
address file, refusal of a URL not of the loopback form, and post: the claude and a0lite bridges
both call it, and it raises an `OSError` naming the reason, `FileNotFoundError` where the address
file does not stand. The opencode bridge states the same three beside its own, each naming the other.
```

**As it stands:**

```
`devpro/profiler/address.py`, which the dashboard's server and the claude bridge both import — and
```

**Becomes:**

```
`devpro/profiler/address.py` — and
```

**As it stands:**

```
**The pages.** The profiler's pages read none of this: a page marks no dispatch running and reads
```

**Becomes:**

```
**The a0lite bridge.** The a0lite plugin entry ([a0lite entry](../install/a0lite-entry.md#a0lite-entry))
reports from its own `dispatch` tool, and from no hook. It holds the session's running set in
process: the dispatches the tool started whose child still runs, each with its `id`, the dispatch id
the tool generated; its `name`, the agent's bare name, the plugin's prefix dropped; its `model`, the
`<provider>/<model id>` the call named, absent where it named none; and its `target`, the one the
brief's header line names. After each launch and each end it posts that set as one agent state,
stamped `taken_at` as the body is built. `source` is the harness `a0lite`, the session's id as
`A0LITE_SESSION` holds it in a0lite's own process, set when the session starts serving, before its
first turn (`extensions/session.py`'s `serve`), and `os.getpid()`, a0lite's own process, so the panel's
dead-pid sweep drops the session's state when a0lite exits. `project` is the root
`values.project_dir` resolves from the working directory. It posts through
`address.post_agent_state` in a worker thread (`asyncio.to_thread`), so a0lite's event loop never
waits on the post. Where the address file does not stand it posts nothing and names nothing: a
dashboard not running is the common case, and the session's screen is the user's. A refused address
and an unanswered or refused post are named through `core.ui.write(..., error=True)` and dropped,
never retried or queued. It reads no store or transcript.

**The pages.** The profiler's pages read none of this: a page marks no dispatch running and reads
```

