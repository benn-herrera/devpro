# [the started-store guard](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-opencode-capture)

**As it stands:**

```text
The started-store guard holds in the resolver as in
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie,
for only children whose stores hold records are resolvable
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

**Becomes:**

```text
The started-store guard holds in the resolver as in
the capture: a child acknowledged but not yet started stands in the candidate set and is no zombie
while it may still be starting, a store's first record being seconds to minutes behind the launch.
The guard's protection ends there, not at the store: a child acknowledged whose store holds no
record once the dispatch record's `at` — the launch moment the call's return stamps — stands more
than five minutes behind the tick's `now()`, is the
resolver's zombie like any other — the spawn that never ran writes no record for any close to ride
on, and without the discovery its card stands on the board forever. The resolver's candidates are
the scan's stores and, beside them, the dispatch records the stores hold, each `Agent` call
record's `child_agent_id` naming a child: a
child the dispatch records name and no store file holds enters the pass through the records, and
its discovery is the resolver's usual `post-hoc` record, written into the store that child's id
names, creating it
([the agents column](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md#the-agents-column)).
```

