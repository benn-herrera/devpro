# [Renders and copies](../../PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**As it stands:**

```
manifest and `.mcp.json` under claude and mage, `registry.json` under opencode), replaces
```

**Becomes:**

```
manifest and `.mcp.json` under claude and mage, `registry.json` under opencode, `plugin.json` under
a0lite), replaces
```

**As it stands:**

```
Mage's install of the devpro plugin ships the
file too, since `development` ships there, and there it refuses.
```

**Becomes:**

```
Wherever else the devpro plugin installs, it ships the
file too, since `development` ships there, and there it refuses.
```

**As it stands:**

```
**The scratch directory.** A project install of a nested plugin — claude's, or opencode's — prepares
```

**Becomes:**

```
**The scratch directory.** A project install of a nested plugin prepares
```

**As it stands:**

```
Among `install`'s pre-write checks, a project install of a
nested plugin (`_is_project_install_of_a_nested_plugin`) is refused with an `InputError`
```

**Becomes:**

```
Among `install`'s pre-write checks, a project install of a
nested plugin (`_is_project_install_of_a_nested_plugin`) under a harness whose `user_level` holds
is refused with an `InputError`
```

