# !INSTALLED! from devpro/harnesses/resources/a0lite/extensions/devpro.py — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
"""a0lite's entry of the devpro plugin, the folder holding this file's `extensions/`, whose name is the
plugin's.

A process whose config holds `devpro.agent`, `<plugin>-<name>`, runs as that agent: the body of
`agents/**/<name>.md` is the `<devpro-agent>` section of its system prompt. A compaction of a
conversation that read the plugin's `skills/development/SKILL.md` restates that skill below the
summary."""

import json
from pathlib import Path

from core import config, ui
from core.extensions import Call, after
from extensions import agent

PLUGIN = Path(__file__).parent.parent
AGENTS = PLUGIN / "agents"
DEVELOPMENT_SKILL = PLUGIN / "skills" / "development" / "SKILL.md"
RESTATED = "The `development` skill was in force before this compaction and is restated below."


def _without_frontmatter(path: Path) -> str:
    """The file's text after its frontmatter, every line through the second `---` line."""
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    fences = [index for index, line in enumerate(lines) if line.rstrip("\n") == "---"]
    return "".join(lines[fences[1] + 1 :])


@after("extensions.agent.sections")
def add_agent_section(call: Call) -> None:
    """The named agent's body as the `devpro-agent` section. A name the plugin holds no single agent
    file for raises: a0lite catches nothing a hook raises, so the process fails before its model is
    asked anything."""
    settings = config.load().get("devpro", {})
    if not isinstance(settings, dict):
        raise LookupError(f"devpro.agent: the `devpro` setting is {settings!r}, not an object")
    value = settings.get("agent")
    if value is None:
        return
    prefix = f"{PLUGIN.name}-"
    name = value.removeprefix(prefix) if isinstance(value, str) and value.startswith(prefix) else None
    found = [path for path in AGENTS.rglob("*.md") if path.stem == name]
    if len(found) != 1:
        raise LookupError(
            f"devpro.agent '{value}' names {len(found)} agent files below {AGENTS}, not one: it is {prefix}<name>"
        )
    call.result["devpro-agent"] = _without_frontmatter(found[0])


@after("extensions.compact.summary")
def restate_development_skill(call: Call) -> None:
    """The `development` skill's text below the summary, where a message of the conversation being
    compacted names its file. The system prompt is not read: its skill listing names every skill's
    file, read or not."""
    if call.exception:
        return
    reference = DEVELOPMENT_SKILL.relative_to(PLUGIN).as_posix()
    try:
        conversation = [message for message in agent.messages if message.get("role") != "system"]
        if any(reference in json.dumps(message, default=str) for message in conversation):
            call.result += f"\n\n{RESTATED}\n\n{_without_frontmatter(DEVELOPMENT_SKILL)}"
    # Any failure is named and passed over: an exception from this hook fails the compaction.
    except Exception as error:
        ui.write(f"devpro: the development skill was not restated after the compaction: {error}", error=True)
