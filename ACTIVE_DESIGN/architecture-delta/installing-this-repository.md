# [Installing this repository](../../PROJECT_DOCS/ARCHITECTURE/install/installing-this-repository.md)

**As it stands:**

```
opencode and mage need no category map: their `default_category_spec` values leave every model
unpinned.
```

**Becomes:**

```
opencode, mage and a0lite need no category map: their `default_category_spec` values leave every
model unpinned, and under a0lite a category map member or an agent pin, in either slot, other than
`inherit` is refused (SPEC.md, Rendering).
```
