# [Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```
(below), under mage as under claude and opencode.
```

**Becomes:**

```
(below), under every harness alike.
```

**As it stands:**

```
where it sits under no harness directory named
  `.claude` or `.opencode`, so under mage and in this repository's source tree.
```

**Becomes:**

```
where it sits under no harness directory named
  `.claude` or `.opencode`, so under every other harness and in this repository's source tree.
```

**As it stands:**

```
A **harness resource** is a file a harness ships, such as a guardrail script, opencode's plugin
entry or the plan-state reminder script,
```

**Becomes:**

```
A **harness resource** is a file a harness ships, such as a guardrail script, opencode's or
a0lite's plugin entry or the plan-state reminder script,
```

**As it stands:**

```
with the `kbase` server alone, `registry.json` under opencode, and under claude the guardrail
registration `hooks/hooks.json` (below)
```

**Becomes:**

```
with the `kbase` server alone, `registry.json` under opencode, `plugin.json` under a0lite — a0lite's
own manifest: its `name` `devpro/<plugin>`, a title, a description and the version —, and under
claude the guardrail registration `hooks/hooks.json` (below)
```

**As it stands:**

```
`<install-dir>/hooks/state-table-reminder.sh` (mage ships none):
```

**Becomes:**

```
`<install-dir>/hooks/state-table-reminder.sh`; a0lite's at `<install-dir>/extensions/devpro.py`, its
plugin entry (mage ships none):
```

**As it stands:**

```
A harness shipping none copies nothing, which
is not an error.
```

**Becomes:**

```
A harness shipping none copies nothing, which
is not an error.

a0lite loads the plugin folder once the user trusts the project folder, at a0lite's start or
`/reload`: it lists the plugin's skills and imports the plugin entry, which uses nothing but a0lite
and Python's standard library and runs no devpro command. The plugin's agents are not a0lite skills
and are not listed. A session dispatches one by starting a child a0lite process from its terminal,
`$A0LITE --session= --config='{"devpro":{"agent":"<plugin>-<name>"}}' message --wait "<brief>"`,
the outer JSON object also holding, beside `"devpro"`, `"provider":"<provider>","model":"<model id>"` where the dispatch
chooses the child's model. In that child the plugin entry adds the named agent's body — its rendered file with
the frontmatter dropped (SPEC.md, Bodies usable without frontmatter) — to the system prompt. A name
the plugin holds no agent for fails the child before its model is asked anything, naming the agent,
so a mistyped name never runs as a plain session; a session started without the `devpro` setting
gets no agent text. The child's answer is the command's output, and a dispatch takes no follow-up
message: further work is a new dispatch. Where a0lite compacts a conversation in which the session
read the `development` skill's entry file, that file's text joins what takes the conversation's
place, so the skill stays in force after the compaction.
```

**As it stands:**

```
read the `development` skill's entry file, that file's text joins what takes the conversation's
place, so the skill stays in force after the compaction.
```

**Becomes:**

```
read the `development` skill's entry file, that file's text joins what takes the conversation's
place, so the skill stays in force after the compaction. a0lite's one tool is its terminal, which
every agent it runs is given, so under a0lite an agent's tool list is not enforced: an agent the
other harnesses restrict to reading can write there.
```

**As it stands:**

```
hook, and a mage install ships none of them.
```

**Becomes:**

```
hook, and an install under any other harness ships none of them; under a0lite, where the
installation's wrapper stands, the `profiler` skill says an a0lite session is not recorded.
```

