# [Recipes](../../PROJECT_DOCS/ARCHITECTURE/recipes.md)

**As it stands:**

```
`render` and `retake-reference` go through the private `_render-slot.sh`, which calls
`python3 -m devpro install <slot>/devpro --components=kbase` with `--subdir=` once,
```

**Becomes:**

```
`render` and `retake-reference` go through the private `_render-slot.sh`, which calls
`python3 -m devpro install <slot>/devpro` with `--subdir=` once — and with `--components=kbase`
where the harness's `mcp-tool-prefix`, read through `_harness-value.sh`, is not empty, the value
whose emptiness makes a render that turns the component on refuse (Rendering, Harnesses and
families) —
```

**As it stands:**

```
change to the group line: the pin is the record, as the other tools' are.
```

**Becomes:**

```
change to the group line: the pin is the record, as the other tools' are.

The a0lite plugin entry, `devpro/harnesses/resources/a0lite/extensions/devpro.py`, is checked
against its host as published: the `dev` group pins a0lite exactly, `a0lite==0.19.0`, the pin's
one home. mypy checks the entry in a pass of its own, its `core` and `extensions` imports read from
the pinned package's own folder, the folder a0lite puts first on its path; the strict pass over
`devpro/` leaves the harness resources out, as the TypeScript check holds the shipped resources in
a program of their own. The entry's tests run the pinned `a0lite` command. a0lite needs Python
3.12 or later, so a venv below it fails the `dev` group's install, pip naming a0lite's own
requirement; the package's own floor stays where `pyproject.toml` puts it.
```

