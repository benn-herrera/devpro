"""The mage harness: the shared frontmatter emitter and recipe rule from `devpro.harness`, the rest of
claude's vocabulary copied, and the plugin manifest."""

import re

from devpro import clauses
from devpro.harness import (
    EDIT_TOOLS_RULE,
    FOREGROUND_RECIPE_RULE,
    PLUGIN_MANIFEST,
    READ_BEFORE_EDIT_PARAGRAPH,
    FrontmatterForm,
    Harness,
    agent_frontmatter,
    mcp_json,
)
from devpro.vocabulary import Tool

_KBASE_PROJECT_RULE = """This session's kbase server serves many projects, so run the probes above with `.` read as the
project path you have established for kbase's tool calls, not as the directory you are standing in."""

_DISPATCH_FORM_RULE = """- A follow-up message that resumes a dispatch to work under a package, the whole active design or
  the whole active plan opens with the header line too; any other brief or follow-up message
  carries none."""


def _mcp_entry(*, command: str) -> dict[str, str | list[str]]:
    """A `command`/`args` entry. An application harness starts the server outside any one project, so
    `--project-dir-required` makes every tool call name its project with `project-dir` rather than fall
    back to the server's working directory."""
    return {"command": command, "args": ["mcp", "--project-dir-required"]}


HARNESS = Harness(
    name="mage",
    # no redirect to AGENTS.md, used directly. file installed with agent set, not separately.
    agents_file="CLAUDE.md",
    # the install directory under the target: the one name every install takes
    project_harness_dir="devpro",
    display_name="mage",
    # the harness's own directory: CLAUDE.md sits beside .mcp.json, at the plugin's root
    user_harness_dir=".",
    plugin_parent_dir="Mage/Skills",
    # mage namespaces a plugin's agents, commands and skills as Claude Code does
    reference_prefix="{plugin}:",
    mcp_tool_prefix="mcp_kbase_",
    scratch_rule=clauses.SCRATCH_PARAGRAPH,
    memory_file="the mage plugin's `CLAUDE.md` (outside its marker lines)",
    recipe_rule=FOREGROUND_RECIPE_RULE,
    kbase_project_rule=_KBASE_PROJECT_RULE,
    read_before_edit_rule=READ_BEFORE_EDIT_PARAGRAPH,
    dispatch_form_rule=_DISPATCH_FORM_RULE,
    edit_tools_rule=EDIT_TOOLS_RULE,
    # mage's copy of cold-read.sh refuses to run, so the reader is started by hand
    cold_read_rule=(
        "- Write a brief holding the question and the documents, pasted in full, and run each reader by "
        "hand as a new session with no tools and only the brief, started outside the project: a subagent "
        "of this session cannot be a cold reader, since it holds the project documents this session "
        "loaded and cannot set them aside when told to."
    ),
    tools={
        Tool.READ: ("Read",),
        Tool.GREP: ("Grep",),
        Tool.GLOB: ("Glob",),
        Tool.LSP: (),
        Tool.EDIT: ("Edit",),
        Tool.WRITE: ("Write",),
        Tool.BASH: ("Bash",),
        Tool.WEBFETCH: ("WebFetch",),
        Tool.WEBSEARCH: ("WebSearch",),
        Tool.AGENT: ("Agent",),
    },
    model_pattern=re.compile(r"^(fable|opus|sonnet|haiku|inherit|claude-\S+)$"),
    model_shape="a Claude alias (fable, opus, sonnet, haiku), a full model id such as claude-opus-4-1, or inherit",
    inherit_text="inherit",
    bare_category_spec_is_all=False,
    default_category_spec="*=inherit",
    definition_form=FrontmatterForm(agent=agent_frontmatter, document=()),
    guardrail=None,
    rendered_files=(PLUGIN_MANIFEST, mcp_json(_mcp_entry)),
)
