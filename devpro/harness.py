"""The harness dataclass. The instances, one module each, are in `devpro.harnesses`.

A harness is everything rendered output differs on between harnesses: the
directory and file names prose spells, the tool spellings, the model shape it
accepts and the words that render no model at all, whether a category spec's bare
value names the whole map, where a definition's metadata goes — the frontmatter
lines it reads, or the registry it reads them all from — the rule a dispatched
agent follows when running recipes in its shell, the files it renders beside the
definitions, the resource that registers the plugin where one does, the prefix a
definition's name takes where other definition text names it, the path below its
harness directory the set is written into, the hooks it registers — the guardrail
where it has one. It holds no category map, no family and no knowledge of any one
definition. Its emitter only lays out lines; the renderer maps tools to spellings
and computes the governed keys.

The values that vary by plugin are templates over `{plugin}`, filled once by `Harness.bound`; a harness
takes the plugin's name as a string and knows nothing of its members. The manifest every
plugin-form harness renders is here, its name and marker the bound plugin's.
"""

import dataclasses
import json
import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Protocol, cast

from devpro import __version__, clauses
from devpro.errors import InputError
from devpro.identity import WRAPPER
from devpro.vocabulary import IDENTIFIER, HarnessText, Kind, OptionalHarnessText, Tool

KBASE_OWNER = "kbase"
"""The definition the kbase toolchain ships with: the kb-tools package, the runner include line and the
`kbase` MCP entry are delivered where it ships, and nowhere else."""
KBASE_NAME = "kbase"
"""The command every harness's `kbase` MCP entry names: the bare name, resolved from PATH, where the
user's own kbase install puts it."""
KBASE_SERVER = "kbase"
"""The name every harness registers the `kbase` MCP server under, which its `mcp_tool_prefix` spells."""


@dataclass(frozen=True)
class AgentFields:
    """One agent's frontmatter values in the one form every emitter reads: neutral except the frontmatter
    name and the tool spellings, which depend on the harness."""

    name: str
    description: str
    model: str  # rendered model text; "" elides the model line
    color: str | None
    tools: tuple[str, ...] | None  # harness spellings, authored order, lists flattened; None = ALL
    governed: tuple[str, ...]  # the image of Harness.tools in table order, de-duplicated


@dataclass(frozen=True)
class ShippedDefinition:
    """One definition a render ships, in the general form a harness-rendered file reads: its name, the
    reference the render spells it as, and its kind, its output path below the output root, its
    description filled (None for a kind that has none), and its frontmatter values for an agent (None
    otherwise)."""

    name: str
    reference: str  # the harness's reference prefix and the name
    kind: Kind
    path: str
    description: str | None
    agent: AgentFields | None


@dataclass(frozen=True)
class HarnessFile:
    """A file a harness renders into the output root beside the definitions: the path below the root,
    the builder for its whole text from the bound plugin's name and the definitions the render ships, the
    marker a file at that path must hold to be one this repository wrote (a format admitting no comment
    carries its ownership as a value inside it), and the definition it is rendered with, if any."""

    path: str  # harness-relative, e.g. ".claude-plugin/plugin.json"
    text: Callable[[str, Sequence[ShippedDefinition]], str]  # the whole file, final newline included
    marker: str  # the value inside the file that makes it ours; may hold `{plugin}`
    owner: str | None = None  # rendered only where this definition ships; None: wherever the harness renders


def _plugin_json(plugin: str, shipped: Sequence[ShippedDefinition]) -> str:
    """The manifest's whole text: the plugin's name, the version and a description, with
    `json.dumps`'s default separators, whose space after each colon the marker is a substring of."""
    manifest = {
        "name": plugin,
        "version": __version__,
        "description": "Skills, agents, and MCP tools from the devpro project",
    }
    return json.dumps(manifest, indent=2) + "\n"


PLUGIN_MANIFEST = HarnessFile(path=".claude-plugin/plugin.json", text=_plugin_json, marker='"name": "{plugin}"')
"""The manifest every harness that writes its set as a plugin renders beside it."""


@dataclass(frozen=True)
class FrontmatterForm:
    """How a harness that carries each definition's metadata in the definition's own file writes it: the
    field lines between the fences of an agent's, and of a document's."""

    agent: Callable[[AgentFields], tuple[str, ...]]
    document: tuple[str, ...]


# "scratch directory" is the development skill's term for that slot: filled text is not rescanned, so
# this string cannot interpolate the term and must change with it.
COLD_READ_SCRIPT_RULE = (
    "Write a brief holding the question and the documents, pasted in full, into the scratch directory, "
    "and run each reader with this skill's `scripts/cold-read.sh <agent> <brief>`. A subagent of this "
    "session cannot be a cold reader: it shares the session's harness, which loads the project documents "
    "into every session started in the repository, and a reader holding the old text cannot set it aside "
    "when told to. The script runs a new harness session instead, with no tools, from a fresh directory it "
    "creates under the one `DEVPRO_COLD_READ_DIR` names, holding nothing the harness loads as "
    "instructions, and removes it when the run ends: the one working location outside the scratch "
    "directory, and an explicit exception to the agents file's scratch-space rule. Where `DEVPRO_COLD_READ_DIR` is unset, or the directory it names is unsuitable, the "
    "script stops and says why. `DEVPRO_COLD_READ_MODEL`, where set, names the reader's model. Run the "
    "script from this harness's own copy of the skill."
)
"""The development skill's cold-read bullet after its `- `, under each harness whose install runs
`cold-read.sh`."""

FOREGROUND_RECIPE_RULE = """Run recipes in the foreground with the shell tool's timeout set to cover them; a recipe that times out is reported by name, never rerun in the background."""
"""The recipe rule under each harness whose shell tool takes a per-command timeout and can run a command
in the background."""

READ_BEFORE_EDIT_PARAGRAPH = """**Read before touching**: read every file you will edit before making any changes."""
"""The Parallel Execution paragraph before its list, under each harness whose edit tools let a
session edit a file it has not read. A paragraph, not a bullet: an empty fill drops its whole
paragraph, so as a bullet it would stand apart and leave the list loose."""

EDIT_TOOLS_RULE = f"""**Create or change files only with the edit and write tools** — never
  `sed -i`, `perl -i`, a one-off script, a heredoc, or a redirect: a scripted edit hits every match,
  not the one site meant, and shows no diff. Moving or copying a file as it stands is neither.
  Specific exemptions:
  - Writes to scratch space `{clauses.PROJECT_TEMP_DIR}/`
  - File-writing tools — formatter, renderer, build"""
"""The agents file's *Coding* bullet after its `- `, its exemptions with it, under each harness that has
edit and write tools of its own. The marker stays in the agents file, so the placeholder opens the item
an empty fill drops alone."""

DISPATCH_HEADER_SENTENCE = (
    "Every dispatched brief opens with the header line, its target `no-doc-or-ticket` where the brief works "
    "under no package and attends neither the whole active design nor the whole active plan."
)
"""The development skill's dispatch-form sentence on the brief's header line, in the dispatch-form rules
that state it."""

NESTED_DISPATCH_SENTENCE = (
    "A dispatch an agent makes from inside its own dispatched work takes the target its own brief's header line names."
)
"""The development skill's dispatch-form sentence on a dispatch made from dispatched work, in the
dispatch-form rules that state it."""

RESUMED_DISPATCH_SENTENCE = (
    "A follow-up message that resumes a dispatch to work under a package, the whole active design or the whole "
    "active plan opens with the header line too."
)
"""The development skill's dispatch-form sentence on a follow-up that resumes a dispatch, in the
dispatch-form rules that state it."""


def scratch_rule() -> str:
    """The agents file's scratch rule, after its `/tmp` sentence: `clauses.SCRATCH_PARAGRAPH`, the text
    mage's harness passes too."""
    return clauses.SCRATCH_PARAGRAPH


class McpEntryBuilder(Protocol):
    """Builds the `kbase` server entry from the server command, which the entry names as given."""

    def __call__(self, *, command: str) -> dict[str, str | list[str]]: ...


def mcp_json(entry: McpEntryBuilder) -> "HarnessFile":
    """The plugin's own `.mcp.json` at ROOT, rendered whole where `KBASE_OWNER` ships: the `kbase` server
    alone under `mcpServers`, its entry from `entry`. JSON admits no comment, so the marker is the
    command the entry names, with `json.dumps`'s space after the colon."""

    def text(plugin: str, shipped: Sequence[ShippedDefinition]) -> str:
        return json.dumps({"mcpServers": {KBASE_SERVER: entry(command=KBASE_NAME)}}, indent=2) + "\n"

    return HarnessFile(path=".mcp.json", text=text, marker=f'"command": "{KBASE_NAME}"', owner=KBASE_OWNER)


@dataclass(frozen=True)
class GuardrailHook:
    """The guardrail hook a harness ships and registers in a file of its own. `script` is the hook
    script's path under `resources/<harness>/`, which is also its path under ROOT; `registration` is
    the file below ROOT registering it, the one the install takes where the script runs on the
    installing machine, and `registration_without_hook` is that same file where it does not: what the
    file holds without the hook, which the install writes in place of leaving none."""

    script: str
    registration: HarnessFile
    registration_without_hook: HarnessFile


@dataclass(frozen=True)
class Harness:
    """Everything a harness differs on; a new harness fills every field or fails at import."""

    name: str  # "claude", "opencode"; the --harness value
    agents_file: str  # "CLAUDE.md" / "AGENTS.md"
    project_harness_dir: str  # ".claude" / ".opencode"; may hold `{plugin}`
    display_name: str  # "claude code" / "opencode"; the harness's name in prose, lowercase
    user_harness_dir: str  # "~/.claude" / "~/.config/opencode"
    mcp_tool_prefix: str  # this prefix + the tool's own name is its offered name; may hold `{plugin}`
    scratch_rule: str  # the agents file's rule for where scratch goes, after its `/tmp` sentence
    memory_file: str  # the agents file's name for the operator's own instructions file
    recipe_rule: str  # the rule a dispatched agent follows running recipes in its shell; "" where there is none
    kbase_project_rule: str  # how a kbase session locates its project where the server serves many; "" otherwise
    tools: Mapping[Tool, tuple[str, ...]]  # total over Tool, in Tool order; () where the harness has no equivalent
    inherit_text: str  # what a category rendering "inherit" emits
    bare_category_spec_is_all: bool  # a non-empty category spec holding neither `=` nor `,` is *=<value>
    # where each definition's metadata goes: frontmatter in its own file, or one registry file beside them all
    definition_form: FrontmatterForm | HarnessFile
    guardrail: GuardrailHook | None  # the guardrail hook it registers; None where its own file registers itself
    model_pattern: re.Pattern[str] | None = (
        None  # every category's rendered text must fullmatch it; None: takes no model settings
    )
    model_shape: str | None = None  # the pattern in words; the only form a refusal shows; None: takes no model settings
    rendered_files: tuple[HarnessFile, ...] = ()  # files it renders beside the definitions
    default_category_spec: str | None = (
        None  # the category spec used when the settings file supplies none; None: the family's categories
    )
    plugin_parent_dir: str = (
        ""  # a harness-directory plugin's: the trailing path of the directory its plugins sit in; "" otherwise
    )
    reference_prefix: str = ""  # put before a definition's name wherever definition text names it; "" names it bare
    plugin_dir: str = ""  # below the harness directory, where the plugin is written (ROOT); "" for the directory
    entry_resource: str = ""  # the resource that registers the plugin, copied at user level too; "" for none
    user_plugin_shadows: bool = False  # a user-level install's plugin loads in place of a project's of its name
    reload_rule: str = ""  # what to do when an install's agents are not offered; printed after one, "" for none
    tools_reload_rule: str = ""  # what to do when an install's kbase tools are not offered; "" for none
    side_by_side_rule: str = ""  # what a session does where another harness's install also reaches it; "" for none
    agents_path: str = ""  # the development skill's sentence naming the plugin's agents directory; "" for none
    cold_read_rule: str = ""  # the development skill's bullet on how a cold reader is run, after its `- `; "" for none
    read_before_edit_rule: str = ""  # the Parallel Execution paragraph on reading a file before editing it; "" for none
    dispatch_form_rule: str = (
        ""  # the development skill's bullet on the form a dispatched brief and a follow-up take under this harness, after its `- `; "" for none
    )
    dispatch_launch_rule: str = (
        ""  # the development skill's Dispatch bullet on how a dispatched agent is started under a harness whose dispatch is a command its session runs, after its `- `; "" for none
    )
    edit_tools_rule: str = ""  # the agents file's bullet on changing files only with the edit tools; "" for none
    user_level: bool = True  # whether it takes a user-level install; read by `install_target.takes_install_at`
    instance_home: str = ""  # a directory the harness owns that no install of it writes into; "" for none
    name_is_reference: bool = False  # a skill's and an agent's frontmatter `name` is its reference, not its bare name
    takes_model_settings: bool = True  # False: no devpro setting may name a model under this harness

    def __post_init__(self) -> None:
        """Refuse a non-IDENTIFIER name, an empty HarnessText field other than mcp_tool_prefix, a
        harness taking model settings without a model_pattern and a non-empty model_shape, a
        display_name that is not lowercase, an OptionalHarnessText field that is not a string, a tools table not total in
        Tool order, or a guardrail hook lacking a script path, or either of its two registrations'
        path, builder and marker.

        An empty string is refused of the fields a body naming them always renders, since every
        harness supplies each HarnessText. mcp_tool_prefix alone may be empty, for
        a harness with no MCP client: a render naming an MCP tool under it is refused at the fill
        instead. A harness whose takes_model_settings is false has no model shape, so it may leave
        both model fields None. An OptionalHarnessText is a rule a harness imposes or does not, so there "" is a
        value rather than a missing one: it drops the paragraph its placeholder stands in."""
        if re.fullmatch(IDENTIFIER, self.name) is None:
            raise InputError(f"harness '{self.name}': name is not a strict-kebab identifier")
        required = (part for part in HarnessText if part is not HarnessText.MCP_TOOL_PREFIX)
        if not all(self.text(part) for part in required):
            raise InputError(f"harness '{self.name}': an empty string field")
        if self.takes_model_settings and (self.model_pattern is None or not self.model_shape):
            raise InputError(
                f"harness '{self.name}': it takes model settings, so it needs a model_pattern and a model_shape"
            )
        if self.display_name != self.display_name.lower():
            raise InputError(f"harness '{self.name}': display_name is not lowercase")
        for part in OptionalHarnessText:
            if not isinstance(self.text(part), str):
                raise InputError(f"harness '{self.name}': {part.value} must be a string")
        if tuple(self.tools) != tuple(Tool):
            raise InputError(f"harness '{self.name}': tools table must name every Tool, in Tool order")
        guardrail = self.guardrail
        if guardrail is not None and not (
            guardrail.script
            and all(
                file.path and callable(file.text) and file.marker
                for file in (guardrail.registration, guardrail.registration_without_hook)
            )
        ):
            raise InputError(
                f"harness '{self.name}': guardrail hook needs a script path, and for each of its two "
                "registrations a path, builder and marker"
            )

    def bound(self, plugin_name: str) -> "Harness":
        """This harness for the plugin `plugin_name`: every `{plugin}` template — the plugin directory, the
        project harness directory, the reference and MCP tool prefixes, and the marker of each rendered
        file, of the registry and of the guardrail registration — filled with it."""

        def filled(template: str) -> str:
            return template.replace("{plugin}", plugin_name)

        def marked(file: HarnessFile) -> HarnessFile:
            return dataclasses.replace(file, marker=filled(file.marker))

        form = self.definition_form
        guardrail = self.guardrail
        return dataclasses.replace(
            self,
            plugin_dir=filled(self.plugin_dir),
            project_harness_dir=filled(self.project_harness_dir),
            reference_prefix=filled(self.reference_prefix),
            mcp_tool_prefix=filled(self.mcp_tool_prefix),
            rendered_files=tuple(marked(file) for file in self.rendered_files),
            definition_form=marked(form) if isinstance(form, HarnessFile) else form,
            guardrail=(
                None
                if guardrail is None
                else dataclasses.replace(
                    guardrail,
                    registration=marked(guardrail.registration),
                    registration_without_hook=marked(guardrail.registration_without_hook),
                )
            ),
        )

    @property
    def harness_files(self) -> tuple[HarnessFile, ...]:
        """Every file this harness renders beside the definitions: its `rendered_files`, then its registry
        where its definition form is one."""
        registry = (self.definition_form,) if isinstance(self.definition_form, HarnessFile) else ()
        return (*self.rendered_files, *registry)

    @property
    def is_harness_dir_plugin(self) -> bool:
        """Whether this harness's harness directory is itself a plugin: its files sit at its own root, so
        its user harness directory is `.`."""
        return self.user_harness_dir == "."

    @property
    def user_dir(self) -> Path:
        """The user harness directory, `~` read from HOME."""
        return Path(self.user_harness_dir).expanduser()

    @property
    def project_wrapper(self) -> str:
        """The wrapper a project install writes, relative to the project root: `WRAPPER` below ROOT, the
        project harness directory's plugin directory. A bound harness's, every `{plugin}` filled."""
        return PurePosixPath(self.project_harness_dir, self.plugin_dir, WRAPPER).as_posix()

    def text(self, part: HarnessText | OptionalHarnessText) -> str:
        """The value of the string field `part` names; "" where an optional one is supplied nowhere."""
        return cast(str, getattr(self, part.value))


def quoted(value: str) -> str:
    """A frontmatter value in double quotes, as every emitter writes description and color."""
    return f'"{value}"'


def agent_frontmatter(fields: AgentFields) -> tuple[str, ...]:
    """Agent frontmatter with a comma-joined `tools` list: name; description "…"; model if non-empty;
    color "…" if set; `tools: A, B` unless tools is None."""
    lines = [f"name: {fields.name}", f"description: {quoted(fields.description)}"]
    if fields.model:
        lines.append(f"model: {fields.model}")
    if fields.color is not None:
        lines.append(f"color: {quoted(fields.color)}")
    if fields.tools is not None:
        lines.append(f"tools: {', '.join(fields.tools)}")
    return tuple(lines)
