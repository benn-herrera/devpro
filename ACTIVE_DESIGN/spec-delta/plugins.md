# [Plugins](../../PROJECT_DOCS/SPEC/deployed-surfaces/plugins.md)

**As it stands:**

```
- the two optional references to it, in the `guide` skill and the `docdicer` skill;
- the guardrail's `.index/` check, active where the skill's entry file is present.
```

**Becomes:**

```
- the two optional references to it, in the `guide` skill and the `docdicer` skill.
```

**As it stands:**

```
A user-level install delivers the devpro tools package and, under opencode, the
plugin entry and the guardrail resource beside it; beyond those it renders the definitions and the
harness-rendered files and writes no other package (Install destination).
```

**Becomes:**

```
A user-level install delivers the devpro tools package and, under opencode, the
plugin entry; beyond those it renders the definitions and the harness-rendered files and writes no
other package (Install destination).
```

**As it stands:**

```
that for it specifically. Where it does not ship, the skill carries no such statement.
```

**Becomes:**

```
that for it specifically. Where it does not ship, the skill carries no such statement. The `kbase`
skill states that the `.index/` directory kbase keeps in a knowledge base is its tooling's alone: a
session reads and writes nothing under it, and only tests that a path there exists.
```

