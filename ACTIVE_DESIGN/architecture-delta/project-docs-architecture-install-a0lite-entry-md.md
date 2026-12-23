# PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md

```
# a0lite entry

`devpro/harnesses/resources/a0lite/extensions/devpro.py` is a0lite's plugin entry (SPEC.md,
Deployed Surfaces, Shipped files): a harness resource, copied to `<install-dir>/extensions/devpro.py`
as it stands and never rendered, carrying its `!INSTALLED! … devpro` banner as a comment in its
first ten lines. a0lite imports it once per process, at start or `/reload`, once the project folder
is trusted. It keeps a0lite's rules for an extension file: it registers its two hooks at import and
does nothing else there, writes to the user through `core.ui.write` alone, and imports nothing but
a0lite (`core`, `extensions`) and the standard library — no devpro module — and it runs no devpro
verb. It finds the plugin from its own path: the plugin folder is the parent of its `extensions/`
directory, and that folder's name is the plugin's name, the `<plugin>` of every reference the
rendered set spells.

**The agent section.** A hook `@after("extensions.agent.sections")` reads `devpro.agent` from
`core.config.load()`, the process's merged settings, into which a launch's `--config` merges its
JSON object for that process alone. Where the key is absent it adds nothing. Where it holds
`<plugin>-<name>`, the hook reads the one file `<name>.md` below the plugin's `agents/` — searched
recursively, as the agent kind's output path `agents/<folder>/<name>.md` allows — drops its
frontmatter, every line through the second `---` line, and sets `call.result["devpro-agent"]` to the
rest, which a0lite wraps as a `<devpro-agent>` section of the system prompt. A value without the
prefix, or one naming no file or more than one, raises from the hook, naming the value and the
agents directory: a0lite catches no exception a hook raises, so the child's first request fails
before the model is asked anything. a0lite builds the system prompt again on a compaction, so the
section outlives one.

**The skill reload.** A hook `@after("extensions.compact.summary")` runs while the conversation
being compacted is still `extensions.agent.messages`. Where any message but the system message
(`role` `system`), read as its JSON text, names `skills/development/SKILL.md`, it appends that
file's text below the plugin folder, frontmatter dropped, to the summary, after one sentence saying
the `development` skill was in force before the compaction and is restated below. The system
message is not read: its skill listing names every skill's path, so it would match every
compaction. It catches every failure of its own — an unreadable file, a
message of an unexpected shape — names it on stderr through `core.ui.write(..., error=True)` and
returns the summary unchanged, since an exception there would fail the compaction.

**What it does not do.** It registers no tool, no command and no hook on `tools.invoke`: a session
dispatches through its terminal as the `development` skill's dispatch-form bullet gives the command
line, and no guardrail and no capture runs under a0lite. It holds no copy of a definition's text;
the bodies it reads are the rendered files beside it.

**The host as tested.** The entry is tested against the pinned real a0lite the `dev` group carries
(Recipes), never against a stand-in for `core.extensions`; the only stand-in its tests use is the
model provider a0lite calls over HTTP.
```

