# [Agents File](../../PROJECT_DOCS/ARCHITECTURE/agents-file.md)

**As it stands:**

```
passes `GLOBAL_SCOPE` for a user harness directory and otherwise the directory's name.
```

**Becomes:**

```
takes the scope from `render.scope_name`, which gives `GLOBAL_SCOPE` for a user harness directory
and otherwise the directory's name; the `render-agents-file` verb, which installs nothing, takes it
from there too.
```

**As it stands:**

```
`devpro/agents_file.py` implements the install SPEC.md specifies. It finds the agents-file block
```

**Becomes:**

```
`devpro/install/agents_file.py` implements the install SPEC.md specifies. It finds the agents-file block
```

**As it stands:**

```
by the stripped ends of the marker lines (`agents_file.BEGIN`, `agents_file.END`, devpro's alone), replaces it with the rendered agents-file block, and
```

**Becomes:**

```
by the stripped ends of the marker lines (`identity.AGENTS_FILE_BEGIN`, `identity.AGENTS_FILE_END`, devpro's alone, which the agents-file definition's marker lines are formatted from), replaces it with the rendered agents-file block, and
```
