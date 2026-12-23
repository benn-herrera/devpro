# [Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```
`/reload`: it lists the plugin's skills and imports the plugin entry, which uses nothing but a0lite
and Python's standard library and runs no devpro command. The plugin's agents are not a0lite skills
and are not listed. A session dispatches one by starting a child a0lite process from its terminal,
`$A0LITE --session= --config='{"devpro":{"agent":"<plugin>-<name>"}}' message --wait "<brief>"`,
the outer JSON object also holding, beside `"devpro"`, `"provider":"<provider>","model":"<model id>"` where the dispatch
chooses the child's model. In that child the plugin entry adds the named agent's body — its rendered file with
```

**Becomes:**

```
`/reload`: it lists the plugin's skills and imports the plugin entry, which needs nothing beyond
a0lite and the installed tree. The plugin's agents are not a0lite skills and are not listed. The
plugin entry gives every a0lite session that loads it a `dispatch` tool, the one way a session
dispatches an agent. The tool takes the agent's reference, `<plugin>-<name>`; the brief; a model,
`<provider>/<model id>`, where the dispatch chooses the child's model; and whether the dispatch runs in the background. It
refuses, telling the model why, a brief whose first line holding a non-whitespace character is not
a header line (Plan Status Form), an agent the plugin holds no single agent file for, and a model
not of that form, and then no child starts. Otherwise it starts the agent as a child a0lite process
in a terminal session of its own, nothing in the brief running as shell. The tool's result is the
child's answer; a dispatch in the background is answered by a message when it ends, as any command
a0lite's terminal runs in the background is; and the result names the terminal session, through
which the session waits on a child still running, reads it or ends it. In
that child the plugin entry adds the named agent's body — its rendered file with
```

**As it stands:**

```
gets no agent text. The child's answer is the command's output, and a dispatch takes no follow-up
message: further work is a new dispatch. Where a0lite compacts a conversation in which the session
```

**Becomes:**

```
gets no agent text. A dispatch takes no follow-up message: further work is a new dispatch. Where
a0lite compacts a conversation in which the session
```

**As it stands:**

```
place, so the skill stays in force after the compaction. a0lite's one tool is its terminal, which
every agent it runs is given, so under a0lite an agent's tool list is not enforced: an agent the
other harnesses restrict to reading can write there.
```

**Becomes:**

```
place, so the skill stays in force after the compaction. a0lite's tools are its terminal and the
plugin's `dispatch` tool, both given every agent it runs, so under a0lite an agent's tool list is
not enforced: an agent the other harnesses restrict to reading can write there.
```

**As it stands:**

```
hook, and an install under any other harness ships none of them; under a0lite, where the
installation's wrapper stands, the `profiler` skill says an a0lite session is not recorded. A page attributes a child session to the session that
```

**Becomes:**

```
hook, and an install under any other harness ships none of them. Under a0lite the plugin entry
records each dispatch its `dispatch` tool starts — its launch and its end, one line each — to the
project's `.devpro-temp/.profiler-a0lite/<session-id>.jsonl`, the dispatching session's id, and
nothing else of the session; a record that cannot be written is named to the user and the dispatch
goes on, and the `profiler` skill says an a0lite session records its dispatches alone. A page
attributes a child session to the session that
```

