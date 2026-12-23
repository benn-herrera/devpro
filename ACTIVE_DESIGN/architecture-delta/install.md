# [Install](../../PROJECT_DOCS/ARCHITECTURE/install/index.md)

**As it stands:**

```
It departs from a plain copy in four places.
```

**Becomes:**

```
It departs from a plain copy in three places.
```

**As it stands:**

```
Detail is in Renders and copies, Preflight.
- It runs a harness's guardrail script once before registering it, ships the script and registers
  the guardrail's entry only where the run passes, and writes the registration either way (Guardrail
  registration).
```

**Becomes:**

```
Detail is in Renders and copies, Preflight.
```

**As it stands:**

```
- [Guardrail hook](guardrail-hook.md)
- [Guardrail registration](guardrail-registration.md)
```

**Becomes:**

```
- [Hook registration](hook-registration.md)
```

