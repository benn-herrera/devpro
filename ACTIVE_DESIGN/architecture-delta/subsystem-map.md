# [Subsystem Map](../../PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```
`OptionalHarnessText` hole beside the guide's `reload_rule`: where the harness reloads plugins, it
```

**Becomes:**

```
`OptionalHarnessText` hole: where the harness reloads plugins, it
```

**As it stands:**

```
`references/installing.md` carries everything else about the installed set. That includes three
paragraphs of its own, each dropped where its value is empty:
- the `reload_rule` placeholder (Rendering, Placeholders), which says to run `/reload-plugins`
  when the agents an install wrote are not offered. It is kept under claude alone;
- the `side_by_side_rule` placeholder,
```

**Becomes:**

```
`references/installing.md` carries everything else about the installed set. It carries, under
every harness, the sentence a claude install prints and the one an a0lite install prints, each the
`clauses` constant that harness's `reload_rule` takes (Rendering, Harnesses and families): claude's
under *Agents missing or doubled*, a0lite's in its a0lite section. It also includes two
paragraphs of its own, each dropped where its value is empty:
- the `side_by_side_rule` placeholder,
```
