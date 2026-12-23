# [Install destination](../../PROJECT_DOCS/SPEC/deployed-surfaces/install-destination.md)

**As it stands:**

```
under opencode, the plugin entry and the guardrail resource beside it, both rewritten on every
user-level run, never deleted — so the entry runs the guardrail at user level as it does in a
project. No install-time probe or guardrail registration (Shipped files), no other shipped package
```

**Becomes:**

```
under opencode, the plugin entry, rewritten on every user-level run, never deleted. No hook
registration (Shipped files), no other shipped package
```

