# [Repo Layout](../../PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```
run as the `profiler` verb's `capture`, `tree` and `init`,
```

**Becomes:**

```
run as the `profiler` verb's `capture`, `gate`, `report`, `tree` and `init`,
```

**As it stands:**

```
these tests assert `profiler.ts` writes them and read them through its readers (the resolver's scan, the close-set and candidate reads), and the Python reader's tests read them too,
```

**Becomes:**

```
these tests assert `profiler.ts` writes them, and the Python reader's tests read them,
```

