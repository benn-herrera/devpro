# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
holds one constant of `harness.py`), `dispatch_launch_rule` (the `development` skill's bullet on how
a dispatched agent is started, supplied under a harness whose dispatch is a command its session
runs: under
a0lite alone, as `devpro/harnesses/a0lite.py`'s `_DISPATCH_LAUNCH_RULE`, the command line that
starts a dispatched agent as a child a0lite process) and `edit_tools_rule` (the agents file's *Coding* bullet that files are
created and changed only with the edit and write tools, its exemptions with it,
`harness.EDIT_TOOLS_RULE`, supplied under every harness with edit and write tools of its own);
```

**Becomes:**

```
holds one constant of `harness.py`) and `dispatch_launch_rule` (the `development` skill's bullet
on how a dispatched agent is started, supplied under a harness whose dispatch is a command its
session runs: under a0lite alone, as `devpro/harnesses/a0lite.py`'s `_DISPATCH_LAUNCH_RULE`, the
command line that starts a dispatched agent as a child a0lite process);
```

**As it stands:**

```
repeat the guide's a0lite section; `guardrail`
(`GuardrailHook` or `None`), the hook script and the registration file beside it that a claude
install writes (Install); `rendered_files`
```

**Becomes:**

```
repeat the guide's a0lite section; `hook_registration`
(`HarnessFile` or `None`), the file registering the harness's hooks that a claude project install
writes (Install, Hook registration); `rendered_files`
```

