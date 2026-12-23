# [Guide and README](../../PROJECT_DOCS/SPEC/guide-and-readme.md)

**As it stands:**

```
- **Installation** covers every harness, including a user-level install:
```

**Becomes:**

```
- **Installation** covers every harness, and a user-level install under each harness that takes
  one:
```

**As it stands:**

```
    which writes `~/Mage/Skills/devpro/`, and, with the kbase component, restarting Mage;
```

**Becomes:**

```
    which writes `~/Mage/Skills/devpro/`, and, with the kbase component, restarting Mage;
  - under a0lite: a project install only, the home directory refused; trusting the project folder
    and starting a0lite again or running `/reload` before the plugin loads; the kbase component
    refused; no guardrail; nothing the profiler records; and that a session dispatches an agent as
    a child a0lite process;
```

**As it stands:**

```
than what delivers it (Shipped files, the activity profiler), and ships nothing under any other
    harness;
```

**Becomes:**

```
than what delivers it (Shipped files, the activity profiler), and records nothing under any other
    harness;
```

**As it stands:**

```
  - what the operator sets up for a cold read: `DEVPRO_COLD_READ_DIR`;
```

**Becomes:**

```
  - under claude and opencode, what the operator sets up for a cold read: `DEVPRO_COLD_READ_DIR`;
```

**As it stands:**

```
    `model: inherit` — unless the devpro settings file carries entries for the harness;
```

**Becomes:**

```
    `model: inherit` — unless the devpro settings file carries entries for the harness; an a0lite
    install pins none and takes none: its definitions carry no model, and a category map member or
    an agent pin, `primary` or `step-down`, other than `inherit` is refused (Rendering);
```

**As it stands:**

```
  - for claude and opencode: the command that installs into the consuming project, the harness
```

**Becomes:**

```
  - for every harness but mage: the command that installs into the consuming project, the harness
```

**As it stands:**

```
the project's scratch directory needing
    none, since it ignores itself;
```

**Becomes:**

```
the project's scratch directory needing
    none, since it ignores itself — and that a0lite takes a project install only, refusing the
    home directory, a harness directory at or inside `~/.a0lite`, and the kbase component;
```

**As it stands:**

```
    harness; then, for the project the development process runs in, the claude or opencode install
    this path gives — the mage install alone installing into no project;
```

**Becomes:**

```
    harness; then, for the project the development process runs in, an install this path gives for
    another harness — the mage install alone installing into no project;
```

**As it stands:**

```
  after a mage install alone, the claude or opencode install into the project first: the guide's
```

**Becomes:**

```
  after a mage install alone, another harness's install into the project first: the guide's
```

**As it stands:**

```
records land in, and the mage and web-session states where nothing records;
```

**Becomes:**

```
records land in, and the states where nothing records: any other harness's install, and a web
  session;
```
