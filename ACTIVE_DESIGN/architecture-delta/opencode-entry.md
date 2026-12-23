# [Opencode entry](../../PROJECT_DOCS/ARCHITECTURE/install/opencode-entry.md)

**As it stands:**

```
install copies it, with `guardrail.ts` and, on a project install, the capture `profiler.ts` (Harness
profiler), to the install directory as a harness resource (Renders
and copies); a user-level install copies the entry and the guardrail resource beside it.
```

**Becomes:**

```
install copies it, with the capture `profiler.ts` and the `bridge.ts` it imports on a project
install (Harness profiler), to the install directory as a harness resource (Renders and copies); a
user-level install copies the entry alone.
```

**As it stands:**

```
Every module of the plugin reads it that way, the entry and each module it
  awaits (`guardrail.ts`, `profiler.ts`), so a module carries no id of its own.
```

**Becomes:**

```
Every module of the plugin reads it that way, the entry and the module it
  awaits (`profiler.ts`), so a module carries no id of its own.
```

**As it stands:**

```
- *Guardrail first.* Where `guardrail.ts` stands beside it, `setup` awaits that module's `setup`
  before registering anything or starting the watcher, so a failed guardrail leaves no watcher
  running. A user-level install copies `guardrail.ts` beside the entry, and the entry runs it there as
  it does in a project.
- *The capture.* Where `profiler.ts` stands beside it, `setup` awaits that module's `setup` the same
  way, which registers the activity capture's four hooks (Harness profiler),
```

**Becomes:**

```
- *The capture.* Where `profiler.ts` stands beside it, `setup` awaits that module's `setup` before
  registering anything or starting the watcher. That `setup` registers the activity capture's four
  hooks (Harness profiler),
```

