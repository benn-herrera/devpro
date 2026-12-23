# [Kinds](../../PROJECT_DOCS/ARCHITECTURE/rendering/kinds.md)

**As it stands:**

```
the harness's agent fields, the model from `category` through the category map; under opencode none, the same values in the registry record
```

**Becomes:**

```
the harness's agent fields, the model from `category` through the category map; under a0lite `name` and `description` alone, the model and tools written nowhere; under opencode none, the same values in the registry record
```

**As it stands:**

```
`name` and `description`, the two fields claude and mage read, between the banner and the closing fence;
```

**Becomes:**

```
`name` and `description`, the two fields every harness but opencode reads, between the banner and the closing fence, `name` the skill's reference (`<plugin>-<name>`) where `Harness.skill_name_is_reference` holds;
```

**As it stands:**

```
`description` required, at most 500 characters as rendered under every harness, the most of one a0lite's skill listing keeps; no `tools`, `category` or `color`;
```

**Becomes:**

```
`description` required; no `tools`, `category` or `color`;
```

**As it stands:**

```
Under claude and mage every rendered definition other than a supporting file opens with frontmatter
```

**Becomes:**

```
Under every harness but opencode every rendered definition other than a supporting file opens with frontmatter
```

**As it stands:**

```
they are deliberately identical under claude and
mage, because both read the same two fields and neither has anything of its own to say about them.
```

**Becomes:**

```
they are deliberately identical under claude and
mage, because both read the same two fields and neither has anything of its own to say about them;
under a0lite, where `Harness.skill_name_is_reference` holds, `name` carries the skill's reference.
```

**As it stands:**

```
A `Definition` refuses at construction any field outside its
kind's contract.
```

**Becomes:**

```
A `Definition` refuses at construction any field outside its
kind's contract. A skill's `description` is also held to at most 500 characters as rendered under
every harness, the most of one a0lite's skill listing keeps: the render tests hold that, not the
constructor, since the rendered length depends on what the harness fills in.
```

