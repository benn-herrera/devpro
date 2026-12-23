"""The a0lite harness: the set written as one project plugin below the harness directory, at a0lite's
`plugins/<author>/<repo>/`. a0lite's own one tool is the terminal and it has no MCP client; the plugin entry adds
`dispatch`, and the dispatch bullet is supplied because dispatch is a tool that entry gives the harness."""

import json
from collections.abc import Sequence

from devpro import __version__, clauses
from devpro.harness import (
    DISPATCH_HEADER_SENTENCE,
    FOREGROUND_RECIPE_RULE,
    NESTED_DISPATCH_SENTENCE,
    READ_BEFORE_EDIT_PARAGRAPH,
    AgentFields,
    FrontmatterForm,
    Harness,
    HarnessFile,
    ShippedDefinition,
    quoted,
    scratch_rule,
)
from devpro.vocabulary import Tool

_AGENTS_FILE = "AGENTS.md"
# the global config root, whose AGENTS.md a0lite reads for every folder
_USER_HARNESS_DIR = "~/.a0lite/config/.a0lite"

_AGENTS_PATH_RULE = "The plugin's agents files sit in `.a0lite/plugins/devpro/devpro/agents/`."

_COLD_READ_RULE = """Under a0lite no cold read runs: a dispatched reader is an a0lite process started in this
  repository, which loads the project's instruction files, so it cannot read cold. Skip the reads
  this section gives, and where a step calls for a cold read, report the document as not
  cold-read."""

_DISPATCH_FORM_RULE = f"""{DISPATCH_HEADER_SENTENCE}
  {NESTED_DISPATCH_SENTENCE}"""

_DISPATCH_LAUNCH_RULE = """An agent is dispatched with the `dispatch` tool, whose description gives its arguments and its
  result. A dispatch takes no follow-up message: further work is a new dispatch whose brief carries
  what it needs."""


def _agent_frontmatter(fields: AgentFields) -> tuple[str, ...]:
    """The name and the quoted description alone: a0lite reads no tools or model line."""
    return (f"name: {fields.name}", f"description: {quoted(fields.description)}")


def _plugin_json(plugin: str, shipped: Sequence[ShippedDefinition]) -> str:
    """a0lite's plugin manifest: its name `devpro/<plugin>`, a title, a description and the version, with
    `json.dumps`'s default separators, whose space after each colon the marker is a substring of."""
    manifest = {
        "name": f"devpro/{plugin}",
        "title": plugin,
        "description": "Skills and agents from the devpro project",
        "version": __version__,
    }
    return json.dumps(manifest, indent=2) + "\n"


HARNESS = Harness(
    name="a0lite",
    agents_file=_AGENTS_FILE,
    project_harness_dir=".a0lite",
    display_name="a0lite",
    user_harness_dir=_USER_HARNESS_DIR,
    memory_file=f"`{_USER_HARNESS_DIR}/{_AGENTS_FILE}`",
    user_level=False,
    instance_home="~/.a0lite",
    name_is_reference=True,
    plugin_dir="plugins/devpro/{plugin}",
    reference_prefix="{plugin}-",
    entry_resource="",
    mcp_tool_prefix="",
    scratch_rule=scratch_rule(),
    recipe_rule=FOREGROUND_RECIPE_RULE,
    read_before_edit_rule=READ_BEFORE_EDIT_PARAGRAPH,
    reload_rule=clauses.RELOAD_RULE_A0LITE,
    agents_path=_AGENTS_PATH_RULE,
    dispatch_form_rule=_DISPATCH_FORM_RULE,
    dispatch_launch_rule=_DISPATCH_LAUNCH_RULE,
    kbase_project_rule="",
    tools_reload_rule="",
    side_by_side_rule="",
    cold_read_rule=_COLD_READ_RULE,
    default_category_spec="inherit",
    inherit_text="",
    bare_category_spec_is_all=True,
    takes_model_settings=False,
    tools={
        Tool.READ: ("terminal",),
        Tool.GREP: ("terminal",),
        Tool.GLOB: ("terminal",),
        Tool.LSP: (),
        Tool.EDIT: ("terminal",),
        Tool.WRITE: ("terminal",),
        Tool.BASH: ("terminal",),
        Tool.WEBFETCH: ("terminal",),
        Tool.WEBSEARCH: (),
        Tool.AGENT: ("dispatch",),
    },
    definition_form=FrontmatterForm(agent=_agent_frontmatter, document=()),
    rendered_files=(HarnessFile(path="plugin.json", text=_plugin_json, marker='"name": "devpro/{plugin}"'),),
)
