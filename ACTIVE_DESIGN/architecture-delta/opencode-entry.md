# [Opencode entry](../../PROJECT_DOCS/ARCHITECTURE/install/opencode-entry.md)

**As it stands:**

```
install copies it, with the capture `profiler.ts` and the `bridge.ts` it imports on a project
install (Harness profiler), to the install directory as a harness resource (Renders and copies); a
user-level install copies the entry alone.
```

**Becomes:**

```
install copies it, with the capture `profiler.ts` and the `bridge.ts` it imports on a project
install (Harness profiler), to the install directory as a harness resource (Renders and copies);
the entry is copied on a user-level install too (SPEC.md, Deployed Surfaces, Install destination).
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

**As it stands:**

```
user-level install ships none, and nothing records.
```

**Becomes:**

```
user-level install ships none, and nothing records. A capture that fails to load, or whose `setup`
  rejects, rejects the entry's `setup` before anything else registers or the watcher starts: the
  dispatch gate is the capture's (Harness profiler, The dispatch gate), and an entry that went on
  without it would leave dispatches ungated.
```

**As it stands:**

```
- *Reminder.* Two hooks, registered on every install and gated when they fire, so a project holding
```

**Becomes:**

```
- *Reminder.* Two hooks, registered on every install whose `setup` gets past the capture (above)
  and gated when they fire, so a project holding
```

**As it stands:**

```
text lives in this entry — `devpro/harnesses/resources/opencode/index.ts`, its one home — and
  restates the sentence claude's `state-table-reminder.sh` emits.
```

**Becomes:**

```
text lives in this entry, `devpro/harnesses/resources/opencode/index.ts`, as one text with the
  sentence claude's `state-table-reminder.sh` emits (CONVENTIONS, Code, Definitions and Install, A
  sentence two resources carry is one text).
```
