# [The skill](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md)

**As it stands:**

```
user-level install renders the skill and copies no resource, so there it is the committed wrapper or
the absence.
```

**Becomes:**

```
user-level install renders the skill too, and writes its own wrapper below the user harness
directory, not at the path the skill names below the repository root, so there it is the committed
wrapper or the absence.
```
