"""The claude harness: the set written as one skills-directory plugin below the harness directory."""

import json
import re
from collections.abc import Sequence

from devpro.harness import (
    COLD_READ_SCRIPT_RULE,
    FOREGROUND_RECIPE_RULE,
    PLUGIN_MANIFEST,
    FrontmatterForm,
    GuardrailHook,
    Harness,
    HarnessFile,
    ShippedDefinition,
    agent_frontmatter,
    mcp_json,
    scratch_rule,
)
from devpro.install.install_base import WRAPPER
from devpro.profiler.values import CAPTURED_EVENTS, GATE_EVENT, GATE_TIMEOUT_S, REPORT_EVENTS
from devpro.vocabulary import Tool

# Claude Code registers a freshly written plugin's components only after a restart or `/reload-plugins`.
# The sentence names the symptom and the remedy alone: the cause is Claude Code's and may change.
_RELOAD_RULE = (
    "If the new agents are not available after using `devpro install`, `/reload-plugins` rescans the agent list."
)

# The kbase MCP server's tools register the same way, so after an install its tools are not offered until
# the plugin's servers are rescanned. Same remedy as _RELOAD_RULE, the kbase tools named instead of the agents.
_TOOLS_RELOAD_RULE = (
    "If the kbase tools are not offered after an install, `/reload-plugins` rescans the plugin's servers."
)

# The development skill's dispatches read the plugin's agent files from this directory, and the claude
# session seat has no other statement of where they live, so the skill's body names it there. A literal:
# the profiler's hook wiring, `devpro/profiler/hooks.py`, stays off the install's import path, so this
# path is not read from it. A user-level install is named by its
# absolute path, not one relative to a location the session is never told.
_AGENTS_PATH_RULE = (
    "The plugin's agents files sit in `.claude/skills/devpro/agents/` in a project install, or "
    "`~/.claude/skills/devpro/agents/` when the set is installed for the user."
)

_DISPATCH_FORM_RULE = """- Under claude every dispatched brief opens with the header line, its target `no-doc-or-ticket`
  where the brief works under no package and attends neither the whole active design nor the whole
  active plan. The dispatching call sets `run_in_background: true`, and its description opens with
  the same target in brackets and a space: `[P2] fix the parser`. A follow-up message carries no
  header line: a dispatch keeps the target it launched with for its life, and work under another
  target is a new dispatch."""


def _mcp_entry(*, command: str) -> dict[str, str | list[str]]:
    """A `command`/`args` entry."""
    return {"command": command, "args": ["mcp"]}


_GUARDRAIL_SCRIPT = "hooks/guardrail.pl"
_REMINDER_SCRIPT = "hooks/state-table-reminder.sh"
_REGISTRATION = "hooks/hooks.json"
# The hook command. Claude Code gives a plugin's hook processes the plugin's root, and runs a command
# with no `args` through a shell, so the path is quoted. Claude Code reads exit 2 as a block, and that
# is an interpreter's status for a script it cannot open, so the command runs the script only where it
# stands and otherwise names it on stderr and exits 1, which Claude Code reports without blocking. The
# interpreter each command built here names is found on PATH, never at an absolute path: the file
# registering it is often committed and shared across machines.
_MISSING_SCRIPT_REPORT = "guardrail hook: no readable script at $s"
_MISSING_REMINDER_REPORT = "state-table reminder: no readable script at $s"


def _hook_command(*, interpreter: str, script: str, report: str) -> str:
    """The command running `interpreter` on `script` under the plugin's root where that is a readable
    file, and otherwise writing `report` to stderr and exiting 1. `report` is shell source, not data:
    the shell expands the path `$s` names in it."""
    return (
        f's="${{CLAUDE_PLUGIN_ROOT}}/{script}"; if [ -f "$s" ] && [ -r "$s" ]; then exec {interpreter} "$s"; fi; '
        f"printf '%s\\n' \"{report}\" >&2; exit 1"
    )


_PLUGIN_GUARDRAIL_COMMAND = _hook_command(interpreter="perl", script=_GUARDRAIL_SCRIPT, report=_MISSING_SCRIPT_REPORT)
# The reminder is bash, as every other script in this repository is, so its command names bash rather
# than the shell the command itself runs under.
_PLUGIN_REMINDER_COMMAND = _hook_command(interpreter="bash", script=_REMINDER_SCRIPT, report=_MISSING_REMINDER_REPORT)

# The activity profiler's capture: one hook payload on stdin, one record appended to the project's
# `.devpro-temp/.profiler-claude/` — claude's own capture, beside the opencode plugin's store. Its
# command names the installed wrapper, resolved from the plugin's root: no launcher stands between the
# hook and it. The capture runs out of band and short on every event it records. Its subcommand exits 0
# on every path, so neither a failed capture nor a missing wrapper blocks the call that fired it.
_PROFILER_COMMAND = f'"${{CLAUDE_PLUGIN_ROOT}}/{WRAPPER}" profiler capture claude'
# The dispatch gate, on the `Agent` call's start and in band: the call waits on it, and its exit 2 refuses
# the dispatch, its stderr reaching the dispatching agent.
_GATE_COMMAND = f'"${{CLAUDE_PLUGIN_ROOT}}/{WRAPPER}" profiler gate claude'
# The claude bridge, on each turn's end: it posts the session's running set to the dashboard. `$PPID` is
# expanded by the shell Claude Code spawns for the command, whose parent is the claude process, and the
# bridge takes the session's pid from that argument alone. It exits 0 on every path, as the capture does.
_REPORT_COMMAND = f'"${{CLAUDE_PLUGIN_ROOT}}/{WRAPPER}" profiler report claude --pid "$PPID"'
_PROFILER_TIMEOUT = 5
# The registration's marker: the phrase both commands' reports write for a script they cannot open.
# The reminder entry outlives a failed probe, so the file is written without the guardrail's report
# in it, and a later install still has to read it as this repository's own.
_REGISTRATION_MARKER = "no readable script at"
_GUARDRAIL_MATCHER = "Bash|Read|Write|Edit|NotebookEdit|Grep|Glob"
# A subagent is dispatched by the `Agent` tool, named that since v2.1.63. Its call has two parent-side
# moments: its return, where Claude Code names a `PostToolUse` hook on `Agent` as the way to inject
# context into the parent session after a subagent returns, and its start, where the dispatch gate's
# synchronous `PreToolUse` entry judges the call before the child begins.
_AGENT_MATCHER = "Agent"


def _hook_entry(*, matcher: str, command: str) -> dict[str, object]:
    """One matcher group: the matcher it fires on and the single command it runs."""
    return {"matcher": matcher, "hooks": [{"type": "command", "command": command}]}


def _profiler_entry(*, command: str) -> dict[str, object]:
    """One profiler matcher group: every firing of its event, the capture run out of band and bounded."""
    return {
        "matcher": "*",
        "hooks": [{"type": "command", "command": command, "async": True, "timeout": _PROFILER_TIMEOUT}],
    }


def _registration_hooks(*, with_guardrail: bool) -> dict[str, list[dict[str, object]]]:
    """The registration's `hooks` object: the guardrail's entry on every Bash and file-tool call
    where `with_guardrail` says the install-time probe leaves it, one plan-state reminder entry
    on every install, at the `Agent` call's return, the profiler's entry on each event it
    captures, the claude bridge's entry after it on each event it reports on, and the dispatch
    gate's synchronous `PreToolUse` entry on `Agent`, run at the call's start, a matcher group of its
    own after the guardrail's.

    That return is when the reminder is read: a foreground `Agent` call blocks its parent and Claude
    Code hands a hook's context to the parent's next request, so the sentence arrives at the
    subagent's completion; a call launched in the background returns at the dispatch turn, which is
    where its sentence arrives. A background subagent's own completion fires no parent-side hook, so
    it injects nothing."""
    hooks: dict[str, list[dict[str, object]]] = {}
    if with_guardrail:
        hooks["PreToolUse"] = [_hook_entry(matcher=_GUARDRAIL_MATCHER, command=_PLUGIN_GUARDRAIL_COMMAND)]
    hooks.setdefault(GATE_EVENT, []).append(
        {
            "matcher": _AGENT_MATCHER,
            "hooks": [{"type": "command", "command": _GATE_COMMAND, "timeout": GATE_TIMEOUT_S}],
        }
    )
    hooks["PostToolUse"] = [_hook_entry(matcher=_AGENT_MATCHER, command=_PLUGIN_REMINDER_COMMAND)]
    for event in CAPTURED_EVENTS:
        hooks.setdefault(event, []).append(_profiler_entry(command=_PROFILER_COMMAND))
    for event in REPORT_EVENTS:
        hooks[event].append(_profiler_entry(command=_REPORT_COMMAND))
    return hooks


def _guardrail_registration(plugin: str, shipped: Sequence[ShippedDefinition]) -> str:
    """The plugin's `hooks/hooks.json` where the install-time probe passes, the same for every plugin."""
    return json.dumps({"hooks": _registration_hooks(with_guardrail=True)}, indent=2) + "\n"


def _reminder_registration(plugin: str, shipped: Sequence[ShippedDefinition]) -> str:
    """The same file where the probe does not pass: the plan-state reminder alone, the guardrail
    neither registered nor shipped."""
    return json.dumps({"hooks": _registration_hooks(with_guardrail=False)}, indent=2) + "\n"


_AGENTS_FILE = "CLAUDE.md"
_PROJECT_HARNESS_DIR = ".claude"
_USER_HARNESS_DIR = "~/.claude"

HARNESS = Harness(
    name="claude",
    agents_file=_AGENTS_FILE,
    project_harness_dir=_PROJECT_HARNESS_DIR,
    display_name="claude code",
    user_harness_dir=_USER_HARNESS_DIR,
    plugin_dir="skills/{plugin}",
    # a plugin's components register only under the plugin's namespace, its MCP tools included
    reference_prefix="{plugin}:",
    mcp_tool_prefix="mcp__plugin_{plugin}_kbase__",
    scratch_rule=scratch_rule(),
    memory_file=f"`{_USER_HARNESS_DIR}/{_AGENTS_FILE}`",
    user_plugin_shadows=True,
    reload_rule=_RELOAD_RULE,
    tools_reload_rule=_TOOLS_RELOAD_RULE,
    agents_path=_AGENTS_PATH_RULE,
    cold_read_rule=COLD_READ_SCRIPT_RULE,
    dispatch_form_rule=_DISPATCH_FORM_RULE,
    recipe_rule=FOREGROUND_RECIPE_RULE,
    kbase_project_rule="",
    tools={
        Tool.READ: ("Read",),
        Tool.GREP: ("Grep",),
        Tool.GLOB: ("Glob",),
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
    definition_form=FrontmatterForm(agent=agent_frontmatter, document=()),
    rendered_files=(PLUGIN_MANIFEST, mcp_json(_mcp_entry)),
    guardrail=GuardrailHook(
        script=_GUARDRAIL_SCRIPT,
        registration=HarnessFile(path=_REGISTRATION, text=_guardrail_registration, marker=_REGISTRATION_MARKER),
        registration_without_hook=HarnessFile(
            path=_REGISTRATION, text=_reminder_registration, marker=_REGISTRATION_MARKER
        ),
    ),
)
