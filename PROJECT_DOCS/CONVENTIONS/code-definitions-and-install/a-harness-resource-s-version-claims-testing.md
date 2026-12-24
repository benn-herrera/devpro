# A harness resource's version claims testing

A version this project's harness resources name states what the resource has been tried with most,
or observed working from: a testing claim, not a compatibility promise. Versions below or above may
work, unverified; a resource's version line says so in one phrase, "your mileage may vary". No other
sentence in it turns the version into a guarantee, least of all for behavior the host owns.

The numeral a resource names is a floor only where its own line records the observation earning it,
and names no version of the moment: the host declarations' version has one home, `package.json`'s pin
(Recipes). The resources' own version numeral has one home too — this leaf — and the code and the docs
that mean it say the capture's floor, naming host shapes, not releases: the child's
session id read from the result's `metadata.sessionID`, then `output.sessionID`, then the top-level
`sessionID`, newest home first. The floor's earning observation and the observations' vintage stand
here: `profiler.ts`'s floor is 2.4.2, and the floor holds on the reads that exist: the host's idle
payload carries the `background` array the capture's idle record stamps; the child's session id is read at the
result's top level, and the resources' observations stand on hosts of the 2.4 line, latest 2.4.2.

a0lite's plugin entry, `extensions/devpro.py`, names no version and claims no floor. The
observations it is written from — the hooks `extensions.agent.sections`,
`extensions.compact.summary`, `extensions.tools.title` and `extensions.chat.end`, which runs at exit
and before `/reload`; `extensions.tools.tool` and its
`Result`; `extensions.terminal.terminal`, `extensions.terminal.shells` and a `Shell`'s `busy`
and `exited()`; `extensions.chat.start`; `extensions.chat.new` and
`extensions.chat.identifier`; `extensions.tools.invoke` and a call's `call._extras`;
`extensions.agent.attach` and `extensions.agent.messages`, and the `user`
role a0lite gives an attachment and a compaction's summary; `extensions.compact.compact`;
`extensions.llm.current`; `extensions.skills.skills` and the `skills` system-prompt section; a skill file's
frontmatter read only where it starts with `---` (`extensions/skills.py`); `extensions.session.server`,
None for a command run outside a session (`core.kernel.run` with no `start`);
`core.commands.command`, and a command run from a session's shell returning its output and exit
status to that shell (`extensions/session.py`'s `receive` and `capture`); the message `extensions.background` gives when
a background command ends; `core.config.load`, `core.ui.write`, and `core.extensions.package`'s
mount of a plugin folder as the package `plugins.<author>.<repo>`; and the `A0LITE` and
`A0LITE_SESSION` variables a session's terminal carries, `A0LITE_SESSION` also set in a0lite's own
process by `extensions.session.serve`, which runs before a session's first input or turn, interactive
or `message`, and returns early where the session already serves; `/reload` re-executing the process
(`extensions/commands.py`'s `restart`); and `A0LITE_SESSION` dropped from that process when the session ends, before
`extensions.chat.end` runs, so a hook there reads the session from state the entry kept — stand on a0lite 0.20.1. The release its
tests and its type check run against is the `dev` group's pin in `pyproject.toml`, that pin's one
home (ARCHITECTURE.md, Recipes).
