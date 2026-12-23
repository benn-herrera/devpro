# [The dispatch note write](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

**As it stands:**

```
opencode capture running the verb, the claude capture calling the verb's own edit in-process; where
```

**Becomes:**

```
opencode capture running the verb, the claude and a0lite captures calling the verb's own edit in-process; where
```

**As it stands:**

```
write reads no store, under either capture:
```

**Becomes:**

```
write reads no store, under any capture:
```

**As it stands:**

```
header line names
([the opencode capture](the-opencode-capture.md#the-opencode-capture)).
```

**Becomes:**

```
header line names
([the opencode capture](the-opencode-capture.md#the-opencode-capture)).

Under a0lite the note is written by `profiler dispatch a0lite start` run with `--background`, after
the launch record ([the a0lite capture](the-a0lite-capture.md#the-a0lite-capture)): the dispatch the
`dispatch` tool started with `background` set, the child's id the dispatch id, the target the one
the tool read from the header line. A dispatch the session waited on writes none, even where it runs
on past the tool call. A note the run cannot write is named on its stderr, which the plugin entry
relays to the user.
```

