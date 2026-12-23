# [The skill](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md)

**As it stands:**

```
Under a0lite the wrapper stands but nothing records a session: the skill says an a0lite session is
not recorded, and stops.
```

**Becomes:**

```
Under a0lite the wrapper stands and the plugin entry records a session's dispatches alone
([the a0lite capture](the-a0lite-capture.md#the-a0lite-capture)): the skill says so, names the store
`.devpro-temp/.profiler-a0lite/`, and serves the trace as under the other harnesses.
```

