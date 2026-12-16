# [Wiring](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md)

**As it stands:**

```
`"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler` (`install_base.WRAPPER`). Eight run
```

**Becomes:**

```
`"${CLAUDE_PLUGIN_ROOT}/tools/devpro.sh" profiler` (`identity.WRAPPER`). Eight run
```
