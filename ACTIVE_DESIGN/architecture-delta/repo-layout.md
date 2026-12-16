# [Repo Layout](../../PROJECT_DOCS/ARCHITECTURE/repo-layout.md)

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
The package's modules depend one way: `kanban/` imports `doccheck/` and `dicing/`,
`doccheck/` imports `dicing/`, `profiler/` reads `kanban/`'s stylesheet as package data,
`dashboard/` imports the panels it serves, and none of them depends on a module that depends on it.
```

**Becomes:**

```
The package's modules depend one way: `kanban/` imports `doccheck/` and `dicing/`, and its server
imports `profiler/`'s dashboard address and dispatch hues; `doccheck/` imports `dicing/`;
`profiler/`'s dispatch gate imports `doccheck/`'s plan model, and its capture the plan-ticket edit;
`dashboard/` imports the panels it serves; and none of them imports a module that imports it.
`profiler/` reads `kanban/`'s stylesheet as package data and imports none of `kanban/`'s modules.
```

