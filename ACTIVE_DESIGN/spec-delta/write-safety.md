# [Write Safety](../../PROJECT_DOCS/SPEC/write-safety.md)

**As it stands:**

```
admits, and the harness resources the installing harness ships, the guardrail script's only where
its install-time probe succeeds (Shipped files).
```

**Becomes:**

```
admits, and the harness resources the installing harness ships (Shipped files).
```

**As it stands:**

```
No install writes a harness's own settings or configuration files, at project or user level. A guardrail script joins the copies only where one install-time run of the script succeeds
(Shipped files); where the probe fails, the registration is written without the entry, and no
guardrail script stands in the install directory after the run — the replacement removed the one an
earlier install wrote. The report names the skip and its reason, and no path: the banner read the
old report's name relied on is gone.
```

**Becomes:**

```
No install writes a harness's own settings or configuration files, at project or user level.
```

