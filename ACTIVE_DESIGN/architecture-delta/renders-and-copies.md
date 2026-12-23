# [Renders and copies](../../PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md)

**As it stands:**

```
into the install directory as it stands — bar a
guardrail script whose probe fails (below) — and writes the rendered definitions.
```

**Becomes:**

```
into the install directory as it stands — and writes the rendered definitions.
```

**As it stands:**

```
user-level install's product is the plugin's definitions, the harness-rendered files, the devpro
tools package and, under opencode, the entry, each rewritten by the run that ships it.
```

**Becomes:**

```
user-level install's product is what SPEC.md, Deployed Surfaces, Install destination lists, each
file rewritten by the run that ships it.
```

**As it stands:**

```
A guardrail script is the exception to copying every file: it joins the
copies only when the probe below passes; its registration joins the rendered definitions on every
install, and the tuning table `tuning.md` is written at ROOT's root beside them. An
opencode user-level install's resource copies are the harness's entry (`Harness.entry_resource`,
opencode's `index.ts`) and the guardrail resource beside it: the plugin cannot register without the
entry, and the entry imports the guardrail only where `guardrail.ts` stands beside it — the
guardrail running at user level through the entry, as it does in a project.
```

**Becomes:**

```
A project install's hook registration, where the harness has one (Hook registration), joins the
rendered definitions, and on every install the tuning table `tuning.md` is written at ROOT's root
beside them. An opencode user-level install's one resource copy is the harness's entry
(`Harness.entry_resource`, opencode's `index.ts`): the plugin cannot register without it.
```

