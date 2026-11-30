# [kanban/index](../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/index.md#kanban)

**As it stands:**

```text
The board reads the files as they are, `ROADMAP.md` in the layout
[check-roadmap](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-roadmap.md#check-roadmap) checks, a plan in the form
[check-plan](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md#check-plan) checks and the active design in the form
[check-design](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md#check-design) checks, and shows a document that holds breaches of its form
all the same.
```

**Becomes:**

```text
The board reads the files as they are, `ROADMAP.md` in the layout
[check-roadmap](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-roadmap.md#check-roadmap) checks, a plan in the form
[check-plan](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-plan.md#check-plan) checks and its status document beside it, and the active design in the form
[check-design](../../../../PROJECT_DOCS/SPEC/dicing-and-checks/check-design.md#check-design) checks, and shows a document that holds breaches of its form
all the same.
```

**As it stands:**

```text
by an edit to the plan, which the board then shows
```

**Becomes:**

```text
by an edit to the plan's status document, which the board then shows
```

