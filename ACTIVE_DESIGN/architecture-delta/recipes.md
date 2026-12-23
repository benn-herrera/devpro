# [Recipes](../../PROJECT_DOCS/ARCHITECTURE/recipes.md)

**As it stands:**

```
one home. mypy checks the entry in a pass of its own, its `core` and `extensions` imports read from
the pinned package's own folder, the folder a0lite puts first on its path; the strict pass over
```

**Becomes:**

```
one home. mypy checks the entry in a pass of its own, its `core` and `extensions` imports read from
the pinned package's own folder, the folder a0lite puts first on its path. The entry imports
devpro's `profiler` modules by relative import, which resolves only in a plugin's layout, and mypy
reports an unresolvable relative import as a blocking error no `# type: ignore` silences; so the
pass checks the entry in that layout. The recipe stands up `.devpro-temp/a0lite-lint/plugins/devpro/devpro/`,
holding a symbolic link `extensions` to `devpro/harnesses/resources/a0lite/extensions/` and one
`tools/devpro` to the package `devpro/`, and runs mypy over the linked entry with
`--explicit-package-bases` and that directory's root on `MYPYPATH` beside a0lite's folder, so the
entry is the module `plugins.devpro.devpro.extensions.devpro` and `..tools.devpro.profiler` is the
package's own `profiler`, as a0lite resolves it in an installed plugin. The links are scratch, as
mypy's cache is, and the recipe writes no source; the strict pass over
```
