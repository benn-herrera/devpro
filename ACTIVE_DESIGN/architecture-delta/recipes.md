# [Recipes](../../PROJECT_DOCS/ARCHITECTURE/recipes.md)

**As it stands:**

```
(`index.ts`, `profiler.ts`) through `bunx tsc --noEmit`
```

**Becomes:**

```
(`devpro/harnesses/resources/opencode/*.ts`, `tsconfig.json`'s `include`) through `bunx tsc --noEmit`
```
