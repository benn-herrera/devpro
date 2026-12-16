# [Repo Layout](../../PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

**As it stands:**

```
  components.py         the definition selection: the member lists of the optional components (`kbase`), the required set being every discovered definition no component names, with `ships(name)` (Rendering, Harnesses and families); which definitions ship is SPEC.md, Deployed Surfaces, Plugins (CONVENTIONS.md, Plugin membership has one home)
```

**Becomes:**

```
  components.py         the definition selection: the member lists of the optional components (`kbase`), the required set being every discovered definition no component names, with `ships(name)` (Rendering, Harnesses and families); which definitions ship is SPEC.md, Deployed Surfaces, Plugins (CONVENTIONS.md, Plugin membership has one home)
  identity.py           where the running package and its checkout sit (Packaging), the installed wrapper's path inside the plugin's install directory, and the marks by which devpro recognizes the text it wrote; it imports nothing from the package, so every module and package under `devpro/` may import it
```

**As it stands:**

```
  doccheck/             the workflow documents' validation — `planform.py` the model of the plan, design and roadmap forms, `plancheck.py` the check verbs' implementation, `cli.py` the `check-plan`, `check-design` and `check-roadmap` verbs' argparse and dispatch (Packaging); importable Python
```

**Becomes:**

```
  doccheck/             the workflow documents' validation and the plan-ticket edit — `planform.py` the model of the plan, design and roadmap forms, `plancheck.py` the check verbs' implementation, `ticketedit.py` the `edit-plan-ticket` verb's implementation, `cli.py` the `check-plan`, `check-design`, `check-roadmap` and `edit-plan-ticket` verbs' argparse and dispatch (Packaging); importable Python
```

**As it stands:**

```
`dicing/`, `doccheck/`, `profiler/`, `kanban/` and `dashboard/` import one another one way: none of
them imports a package that imports it. `profiler/` reads `kanban/`'s stylesheet as package data and imports none of `kanban/`'s modules.
```

**Becomes:**

```
The modules and packages directly under `devpro/` import one another one way: none of them imports,
directly or through another, a module or package that imports it. `profiler/` reads `kanban/`'s stylesheet as package data and imports none of `kanban/`'s modules.
```
