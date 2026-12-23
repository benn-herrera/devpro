# [Install destination](../../PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md)

**As it stands:**

```
directory of, matched on the target's trailing path elements (`.claude`, `.opencode`,
`.config/opencode`, and `Mage/Skills` for mage);
```

**Becomes:**

```
directory of, matched on the target's trailing path elements (`.claude`, `.opencode`,
`.config/opencode`, `.a0lite`, and `Mage/Skills` for mage);
```

**As it stands:**

```
The project harness directory is `.claude/` by default, `.opencode/` for `opencode`, and `devpro/`
for mage, so a `Mage/Skills` target gives `<target>/devpro`.
```

**Becomes:**

```
The project harness directory is `.claude/` by default, `.opencode/` for `opencode`, `.a0lite/` for
`a0lite`, and `devpro/` for mage, so a `Mage/Skills` target gives `<target>/devpro`. a0lite has no
user-level install: an a0lite install whose target is the user's home directory, or whose harness
directory is `~/.a0lite`, a0lite's own home, or lies inside it, is refused with nothing written. An
install whose target is the home directory never detects a0lite, and the settings-file loop passes
over it there (below).
```

**As it stands:**

```
| opencode | `<harness-dir>/plugins/<plugin>/` |
| mage | `<harness-dir>` itself |
```

**Becomes:**

```
| opencode | `<harness-dir>/plugins/<plugin>/` |
| mage | `<harness-dir>` itself |
| a0lite | `<harness-dir>/plugins/devpro/<plugin>/` |
```

**As it stands:**

```
Under
opencode the install product is one plugin directory, and its definitions register as
`<plugin>-<name>`. Under a0lite the install product is one plugin folder, laid out as a0lite's
`plugins/<author>/<repo>/` with `devpro` as the author; its skills are listed as `<plugin>-<name>`,
and its agents are dispatched by that name (Shipped files). a0lite imports a plugin as
`plugins.<author>.<repo>`, so a plugin whose name is not a lowercase Python identifier — letters,
digits and `_`, not opening with a digit — is refused under a0lite with nothing written. The install directory may be absent and is created once every check has passed.
```

**Becomes:**

```
Under
opencode the install product is one plugin directory, and its definitions register as
`<plugin>-<name>`. Under a0lite the install product is one plugin folder, laid out as a0lite's
`plugins/<author>/<repo>/` with `devpro` as the author; its skills are listed as `<plugin>-<name>`,
and its agents are dispatched by that name (Shipped files). The install directory may be absent and is created once every check has passed.
```

**As it stands:**

```
A claude install that writes the plugin prints one sentence after it: "If the new agents are not
available after using `devpro install`, `/reload-plugins` rescans the agent list." The installed
`guide` skill says the same.
```

**Becomes:**

```
A claude install that writes the plugin prints one sentence after it: "If the new agents are not
available after using `devpro install`, `/reload-plugins` rescans the agent list." The installed
`guide` skill says the same. An a0lite install that writes the plugin prints one sentence after it,
which the installed `guide` skill also carries: a0lite reads a project's `.a0lite` only once the
user trusts the project folder, and loads the plugin at its next start or `/reload`.
```

**As it stands:**

```
frontmatter under claude and mage, in the registry under opencode: each
```

**Becomes:**

```
frontmatter under every harness but opencode, in the registry under opencode: each
```

**As it stands:**

```
harness that refused, and earlier harnesses' installs stand. Where the target is the home
directory, the loop passes over a0lite, whatever its `install` setting, and says so on stderr:
a0lite takes no user-level install, and the harnesses after it still install.
```

**Becomes:**

```
harness that refused, and earlier harnesses' installs stand. Where the target is the home
directory, or would put a0lite's harness directory at or inside `~/.a0lite`, the loop passes over
a0lite and the harnesses after it still install: a0lite takes no install there. It says so on
stderr, whatever a0lite's `install` setting, except `never`, which passes over a0lite silently as
it does any harness.
```

