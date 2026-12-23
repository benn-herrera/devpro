# [Shipped files](../../PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```
A user-level install delivers the devpro tools package and, under
opencode, the plugin entry — no other package (SPEC.md, Deployed Surfaces, Install destination).
```

**Becomes:**

```
A user-level install delivers only what SPEC.md, Deployed Surfaces, Install destination lists.
```

**As it stands:**

```
A **harness resource** is a file a harness ships, such as a guardrail script, opencode's or
a0lite's plugin entry or the plan-state reminder script, copied as it stands and never rendered.
```

**Becomes:**

```
A **harness resource** is a file a harness ships, such as opencode's or a0lite's plugin entry or
the plan-state reminder script, copied as it stands and never rendered.
```

**As it stands:**

```
claude the guardrail registration `hooks/hooks.json` (below)
```

**Becomes:**

```
claude the hook registration `hooks/hooks.json` (below)
```

**As it stands:**

```
resources into the install directory — a user-level install's copy being opencode's entry — so a
resource lands at the path it holds below the install directory: opencode's at
`<install-dir>/index.ts`, the plugin entry, `<install-dir>/profiler.ts` and
`<install-dir>/bridge.ts`; claude's at `<install-dir>/hooks/state-table-reminder.sh`;
```

**Becomes:**

```
resources into the install directory — at user level, only those Install destination names — so a
resource lands at the path it holds below the install directory: opencode's at
`<install-dir>/index.ts`, the plugin entry, `<install-dir>/profiler.ts` and
`<install-dir>/bridge.ts`; claude's at `<install-dir>/hooks/state-table-reminder.sh`;
```

**As it stands:**

```
in its first ten lines as shipped —
the guardrails' name this repository and forbid edits. A harness shipping none
```

**Becomes:**

```
in its first ten lines as shipped. A harness shipping none
```

**As it stands:**

```
capture is a project install's alone: it copies no claude resource, so no profiler hook and no
`init` under claude, and under opencode it copies its entry and no capture `profiler.ts`.
```

**Becomes:**

```
capture is a project install's alone (Install destination): no profiler hook and no `init` under
claude, and no capture under opencode.
```

**As it stands:**

```
one ungated
`PostToolUse` entry matched on `Agent`
```

**Becomes:**

```
one
`PostToolUse` entry matched on `Agent`
```

**As it stands:**

```
sentence's text lives in the script,
`devpro/harnesses/resources/claude/hooks/state-table-reminder.sh`, which is its one home.
```

**Becomes:**

```
sentence's text lives in the script,
`devpro/harnesses/resources/claude/hooks/state-table-reminder.sh`.
```

**As it stands:**

```
is written on every claude project install,
whatever the probe decides about the guardrail's, so its script runs on every project claude
install.
```

**Becomes:**

```
is written on every claude project install, so its script runs on every project claude
install.
```

**As it stands:**

```
except a change to `guardrail.ts` or
`profiler.ts`, either of which the plugin entry imports when it loads, so a changed one takes effect
at the next opencode start.
```

**Becomes:**

```
except a change to `profiler.ts` or `bridge.ts`, which the plugin entry imports when it loads —
`bridge.ts` through `profiler.ts` — so a change to either takes effect at the next opencode start.
```

**As it stands:**

```
the capture's floor or later. A resource
may be conditional
on the probe: claude's guardrail is
delivered only when one run of the script on the installing machine succeeds within a few seconds,
and is otherwise skipped, with the reason reported and the rest of the install unaffected. The
guardrail catches common mistakes; it is not a security boundary, and does not contain an agent
that sets out to evade it. Both guardrails are to block the same calls but one spelling, which only
the claude guardrail reads: a path word of a shell command that, its surrounding quote stripped,
opens with `$CLAUDE_PROJECT_DIR` or `${CLAUDE_PROJECT_DIR}` followed by `/` or the word's end is
read as the rest of the word under the project root; where that variable is unset or empty, the word
is read literally. File-tool arguments are read literally, and no other variable is read.

Their mutation check blocks shell commands that change a file behind the edit tools, such as
in-place `sed`, `perl` or `ruby` edits, shell redirections, `tee`, `cp` or `mv` onto an existing
file, and inline scripts that write, and allows a redirect, a `tee` destination or a `cp`/`mv`
target in the scratch directory, `.devpro-temp/` under the project root. A relative
destination is judged lexically against the working directory of the call. A heredoc's body is data:
no check reads it, unless the heredoc feeds a script: a shell's (`bash`, `sh`, `zsh`) body is read
by every check, an interpreter's (`python3 -`, `perl`, `ruby`, `node`) only by the inline-script
write check. Its own command line is read like any other. This check blocks with `Blocked: <reason>` and a pointer to the edit tools.

Their `.index/` check is active only where the install directory holds the kbase skill's skill entry
file, which they look for on every call, so an install without the kbase component is never blocked
by it. It blocks a call
that reaches into `<project>/kb-root/.index/`, whose index records kbase's own tools read and
change:
- a shell command with a word naming a path there, existence checks (`stat`, and `test` or `[` with `-e`, `-d` or `-f`) excepted
- a recursive `grep`, `rg`, `find`, `ls -R` or `tree` rooted in `kb-root/` that does not exclude
  `.index`
- a file-tool call whose path lies there: Claude's Read, Write, Edit and NotebookEdit, opencode's
  read, write, edit and patch
- a Grep or Glob rooted in `kb-root/` whose file filter's last segment does not end in `.md`

A path reaches `kb-root/.index/` when it does so through `..` segments, relative to the call's
working directory (for opencode's file-tool calls, the project root). A Glob reaches it when its
`path` together with its pattern's leading literal segments does. This check blocks with `Blocked:
<reason>` alone, without the mutation check's pointer to the edit tools. Where both checks would
block a shell command, the block reported is this check's.

Claude's guardrail runs at session time and needs perl with core `JSON::PP`; an install also
registers it as a `PreToolUse` entry for Bash and the file tools (Read, Write, Edit, NotebookEdit,
Grep, Glob) in the plugin's own `hooks/hooks.json`, written beside the script and holding the guardrail's
entry only where the install-time probe succeeds; no project settings file is written to register it. The entry runs the
script only where it stands readable: where it is missing, a call reports `guardrail hook: no readable script at <path>`
on stderr and proceeds, and is not blocked. A claude guardrail that fails while running, through a
missing module or an error in the script, reports on stderr and does not block the call.
Opencode's guardrail is run by the plugin entry, which imports `guardrail.ts` from the install
directory: the install writes no settings entry for it. A user-level install copies the guardrail
resource beside the entry, and the entry runs it there as it does in a project.
```

**Becomes:**

```
the capture's floor or later.
```

