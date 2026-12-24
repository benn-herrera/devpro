"""guide: the skill where a session starts or continues work with devpro — a route to the development
process, the board, the installed set and the project's own design, and the two references it
routes to: installing, which carries everything about the installed set, and using, which walks the
development process from the user's side and reads, from the project's files, where a returning
user's work stands.
"""

from devpro import clauses
from devpro.definition import Definition, SkillFile
from devpro.vocabulary import Kind

DEFINITIONS = (
    Definition(
        name="guide",
        kind=Kind.SKILL,
        description=(
            "Use when the user wants to start a design, learn how the development process runs or where "
            "their work stands, see the "
            "project's board, or install, update, inspect or change the agent, command and skill definitions "
            "the `devpro` installer put here — the installed devpro version, a user-level install and the "
            "agents file included — or when a file carrying the devpro project's generated banner seems to "
            "need a change; NOT for a change to the project's own code."
        ),
        body=f"""Never edit a file carrying the devpro project's generated banner, or anything in the plugin's
install directory, or the devpro Python package the project installed. The next install
overwrites the one and the next update the other, leaving no diff to show the edit was there.
Where one seems to need a change, `references/installing.md`, *Customizing the set*, says where the
change goes.

## Route

| the starting place | served by | read |
| --- | --- | --- |
| starting a design | the `{clauses.ref(name="development")}` skill's *Design* | — |
| how the development process runs, or where the user's work stands | this skill | `references/using.md` |
| showing the project's board | the `{clauses.ref(name="docdicer")}` skill's `dashboard` | — |
| what a session did: its profile, trace, call tree, or how long its skills and agents took | the `{clauses.ref(name="profiler")}` skill | — |
| installing, updating, inspecting or changing the installed set | this skill | `references/installing.md` |
| the project's own design: what it does, how it is built, its house rules | the project's contract documents | its SPEC.md, ARCHITECTURE.md and CONVENTIONS.md, or their trees |

Read a reference only when its row is reached.""",
        files=(
            SkillFile(
                path="references/installing.md",
                body=f"""How the `devpro` installer puts the {clauses.PLUGIN_NAME} plugin into a project or a user's
harness setup — under claude (Claude Code), opencode, mage or a0lite — and how the installed set is updated,
inspected and changed. `devpro install --help` gives each flag's grammar. Below, `<repository>` is the devpro repository, {clauses.REPOSITORY_URL}, and
`v<version>` a release tag.

## Running devpro

Install devpro with Homebrew, from the `benn-herrera/tap` tap: `brew install benn-herrera/tap/devpro`.
On a machine without Homebrew, install devpro by hand, from a release tag:

- with pipx: `pipx install "git+<repository>@v<version>"`, then `pipx ensurepath` and a new shell;
- into a venv: `python3 -m venv <dir>`, then `<dir>/bin/pip install "git+<repository>@v<version>"`.

Every later `devpro` command runs as the `devpro` of that install: `devpro` on `PATH` for Homebrew
and pipx, `<dir>/bin/devpro` for a venv.

`devpro install TARGET` installs into the existing directory TARGET, with `--harness=claude`,
`opencode`, `mage` or `a0lite` where TARGET does not settle the harness. Every project install of a
nested plugin runs from the project root: `devpro install .`. `--components=kbase` turns the optional kbase
component on: the knowledge-base skill, its kb-tools package and the `kbase` MCP server. Every later
`devpro install` for this project, a preview or an update, takes the target and flags it already
installs with.

## Requirements

- `just` 1.33.0 or later, where the project's runner is a justfile: the `devpro` include line
  every project install of a nested plugin writes is an `import?`, which earlier `just` rejects,
  and so is the `kb` include line an install with the kbase component also writes, which rides
  the same 1.33.0 floor. No install checks the version.
- For the `{clauses.ref(name="profiler")}` skill's recording, a claude, opencode or a0lite project
  install, and nothing beyond what that install delivers; an a0lite install has nothing to
  initialize, and records the session from its start: each tool call, each skill the `/skill`
  command loads, each compaction and each dispatch. Under any other
  harness nothing records a session; the skill and the installation's wrapper still ship.

Installing or upgrading kbase itself, the program the `kbase` MCP server runs, is the
`{clauses.optional_ref(name="kbase")}` skill's: follow its `references/installing.md`.

## Mage

With devpro installed by any route *Running devpro* gives, the target under mage is Mage's skills
directory, made first where absent: `mkdir -p ~/Mage/Skills`, then
`devpro install ~/Mage/Skills --harness=mage`, which writes `~/Mage/Skills/{clauses.PLUGIN_NAME}/`.
After installing with the kbase component on, restart Mage, so it starts the `kbase` MCP server;
restart it again after installing or upgrading kbase.

## a0lite

a0lite takes a project install only: `devpro install <project> --harness=a0lite` writes the plugin to
the project's `.a0lite/plugins/devpro/{clauses.PLUGIN_NAME}/`.

{clauses.RELOAD_RULE_A0LITE}

An a0lite install is refused, with nothing written, where its target is the home directory or its
harness directory is `~/.a0lite` or inside it, and where it turns the kbase component on: a0lite has
no MCP client. A session
dispatches an agent with the plugin's `dispatch` tool, which starts it as a child a0lite process, as the `{clauses.ref(name="development")}` skill's
*Dispatch* gives it. A skill loads with `/skill <name>`, `<name>` the skill's name as a0lite's skill listing shows it, or by the model running `$A0LITE skill <name>` from its shell. A skill loaded either way is restated after each compaction, so it stays in force; one the model reads from its file falls out of force at the next compaction.

## Updating

Upgrade the installed devpro the way it was installed: `brew upgrade devpro` for Homebrew; for a
venv, `<dir>/bin/pip install "git+<repository>@v<version>"` with the next release's version, into
the same venv; for pipx, `pipx install --force "git+<repository>@v<version>"` likewise. Then preview
with `devpro install … --dry-run` and rerun the same `devpro install`, each with the target and flags
it already installs with. This holds under every harness, mage included.

Where a project's `.devpro-temp/` holds a profiler store from before the `.profiler-*` rename —
`claude-profiler/` or `opencode-profiler/` — the install renames it in place and prints
`renamed <old> → <new>`; where the new name already stands it leaves the old store alone and says so,
never merging the two, and merging or deleting it is the operator's.

## Inspecting

`devpro --version` prints the version of the devpro that installs. `devpro install … --dry-run`, with
the project's target and flags, shows whether the installed set differs from what that version
writes: it lists the paths it would create, change and remove, or reports the harness directory up
to date, and writes nothing.

## Global setup

A user-level install renders the set into a harness's user directory:
`devpro install ~ --harness=claude` writes `~/.claude/skills/<plugin>/`, and `--harness=opencode`
writes `~/.config/opencode/plugins/<plugin>/`. It installs the definitions and the devpro tools
package, with no development scripts package, no kb-tools package and no include line; under opencode
it also copies the plugin entry, while under claude it copies no claude resource. It also keeps the agents-file block current in the global agents file (*The agents
file*, below).

While a user-level install stands, a project install of the same plugin under that harness is
refused (Install refusals, below). Superseding a project's installation with the user-level one
means `devpro uninstall <project>` first (*Uninstalling*, below).

## Uninstalling

`devpro uninstall TARGET` removes every devpro installation it finds at TARGET, one per harness, at
project or user level: `devpro uninstall .` from a project root, `devpro uninstall ~` for the
user-level ones. `--harness=NAME` narrows it to that harness's installation, and `--subdir` is as for
the install. `--dry-run` lists what it would remove and change, and writes nothing. Where nothing is
installed it says so and changes nothing.

Each installation loses its plugin directory, whole, whatever is in it, save under mage the agents
file the install writes there and its backup. From the
agents file its install writes (*The agents file*, below) only the devpro block goes, marker lines
included; every other byte of that file stays. Where project installs of a nested plugin under more than one
harness share the project's `AGENTS.md`, the block stays while another harness's installation
stands. The rest an install wrote stays too: the `CLAUDE.md` redirect, the include lines
and a runner file an install created, `.devpro-temp/`, earlier backups, and the hook entries
`profiler init` wrote.

Run it as the `devpro` that *Running devpro* installs, never the installation's own copy of devpro,
which it removes.

## The agents file

The operator's working rules reach a session as one marked block in an agents file; where that file
is follows.

- Every project install of a nested plugin keeps the block in the project's `AGENTS.md`, created
  where absent. A user-level install keeps it in the global agents file (`~/.claude/CLAUDE.md`,
  `~/.config/opencode/AGENTS.md`).
- Under claude, with the block in the project, the project's `CLAUDE.md` is the one-line
  `@AGENTS.md` redirect, created where absent.
- Under mage the block is in the plugin directory's `CLAUDE.md`, which the install writes.

An install replaces only the block between its marker lines and keeps every other byte of the file.
An edit inside the block is lost; a write that changes the file keeps one rolling `backup.<name>`
beside it.

## Customizing the set

Rules the project wants its agents to follow go in its CONVENTIONS.md, or in its agents file outside
the block's marker lines: the agents read both, and no install changes either. A lasting change to
the definitions themselves goes through a copy of the devpro repository, since devpro merges nothing
local into the set it generates: vendor the repository as a copy the user's organization hosts,
edit the definitions there and install from it, owning that copy from then on; or fork it and open a
pull request.

## Rendering for another model family or category map

`--family` renders the set for another model family, and the map the devpro settings file supplies sets
the model each category is tuned for; `--config-file` names that file where it is not the default one.
`devpro install --help` gives `--family`'s grammar. A changed family or settings file changes the
rendered files, so that install proceeds where the set was otherwise up to date.

- What a rendering pins by default: a claude install pins its family's members; an opencode or mage
  install pins none — under opencode the definitions carry no model, under mage they carry
  `model: inherit` — unless the devpro settings file carries a model map or agent pins for the
  harness. An a0lite install pins none and takes none: its definitions carry no model, and under
  a0lite every category map member and every agent pin, `primary` and `step-down` alike, other than
  `inherit` is refused.
- The devpro settings file: `~/.config/devpro/devpro.toml`, or the file `--config-file` names. It is
  TOML, with each harness given a table named after it. `[<harness>]` holds that harness's settings:
  its `install` value — `always`, `detect` or `never` — settles whether an install into a target
  installs for it: `always` whatever the target holds, `detect` (the default) where the target holds
  that harness's own harness directory, `never` not at all. Any of a harness's three tables existing
  names it, and one install then installs for every harness the file names; `--harness` installs for
  that one harness alone. `[<harness>.model-map]` holds the harness's model map, one
  `"<glob>" = "<model>"` entry each: the `<model>` is assigned to every category the glob matches,
  later entries overwriting earlier ones. `[<harness>.agent-pins]` holds its agent pins, applied over
  the model map at each agent, one entry each: the glob is matched against agent names as their
  definitions declare them, without the plugin's namespace (`"*-coder"` matches every coder), and the
  last entry matching an agent replaces every earlier one whole. `"<glob>" = "<model>"` sets the
  model the agent renders with; `"<glob>" = {{ primary = "<model>", step-down = "<model>" }}` names
  either or both, `step-down` being the model the agent's text names for its mechanical work. A slot
  the agent's entry leaves empty is never filled from an earlier entry: the model it renders with
  falls back to its category's member, the step-down to its discipline's mechanical member, whether
  the category map comes from the model-map table, the harness's default or the family. An entry
  whose glob matches no agent is refused.

## Cold reads

Under a harness whose install runs it, the `{clauses.ref(name="development")}` skill's
cold-read script needs `DEVPRO_COLD_READ_DIR`, which the operator sets: an existing directory outside the project, with no instruction file
(`CLAUDE.md`, `AGENTS.md` or another a harness loads) at or above it, the operator's own `~/.claude/`
excepted.

## Install refusals

An install or uninstall that refuses writes nothing and names each path at fault. An uninstall's
refusal stops its run at that harness; the harnesses it already uninstalled stay uninstalled.

- A file at a path the install writes carries no devpro generated banner, or, for a harness resource,
  no devpro installed marker — a file the project wrote, or one a devpro release before 0.17.0 wrote:
  move or remove it, then install again.
- A directory at a path the install writes a file to: move or remove it, then install again.
- A claude or opencode project install where a user-level install of the plugin is present for that
  harness (`~/.claude/skills/<plugin>/`, `~/.config/opencode/plugins/<plugin>/`): remove the
  user-level plugin with `devpro uninstall ~ --harness=<harness>`, or work from it alone.
- A project `CLAUDE.md` holds anything but the one-line `@AGENTS.md` redirect: move its content into
  `AGENTS.md` and make `CLAUDE.md` the redirect.
- An agents file holds marker lines other than one begin line followed by one end line: leave one
  ordered pair around the block, or delete the stray lines.
- An install directory that is a symlink: remove the link, then run again.
- An uninstall run from the installation's own copy of devpro: run the `devpro` that *Running devpro*
  installs.
- A component given as a positional: the first positional is the target, so a lone
  `devpro install kbase` is refused where no directory `kbase` exists, and a second positional is
  refused. Name the component as `--components=NAME`.
- A component naming a definition that does not exist refuses every render: a defect in that devpro
  release, to report on `<repository>`'s issues.

## Agents missing or doubled

Under Claude Code, and under no other harness:

{clauses.RELOAD_RULE_CLAUDE}

Under Claude Code, agents still missing after a restart or a plugin reload mean the plugin did not
load. By cause:

- The session started away from the project root, or before Claude Code's trust dialog was
  accepted: restart it at the project root and accept the dialog.
- Managed settings stop plugins loading from a skills directory: the administrator can allow it;
  no install changes it.
- The `kbase` MCP server the kbase component installs is unapproved: approve it when Claude Code
  asks.
- Any other load error: `/plugin`'s Errors tab names it.

Under claude, a user-level plugin shadows the plugin of the same name in a project installed before
it: the user-level one loads, and the project's tuning, version and `kbase` server do not. A
user-level install reports that it takes precedence. Remove the user-level plugin with
`devpro uninstall ~ --harness=claude`, or work from it alone with `devpro uninstall <project>`.

{clauses.SIDE_BY_SIDE_RULE}""",
            ),
            SkillFile(
                path="references/using.md",
                body=f"""The development process from the user's side: at each step, what the user decides, what they
tell the session, what appears in the project, and what comes next. Explain the process to the user
from this page. It states the session's rules only as the user meets them, and each step names where
its rule lives: an italic section name is a section of the `{clauses.ref(name="development")}`
skill's SKILL.md, a `references/` page in parentheses is one of that skill's pages, and *the agents
file* is the block of working rules devpro installs (`references/installing.md` here, *The agents
file*, says which file holds it). The quoted words below are examples: any plain words that name
the act serve.

## The user's go

The agents file, *Acting on the user's words*, *Responding to the user* and *Task management*.

- The session changes no file, dispatches no agent and makes no commit until the user's current
  message holds words that authorize that act: a quotable go. Each reply that acts quotes those
  words and names the act.
- Words authorize the act they name. "Start a design for a CSV export" starts a design; "yes"
  approves what the session's question proposed and nothing beside it. A preference, agreement
  with the session's analysis, or an "if we…" is not a go; where none is given, the session sets
  out what is ready and waits.
- A message holding any question is read-only: the session answers it and changes nothing, even
  mid-plan. Ask a request as a statement, not "could you…?"; to ask and keep a run going in one
  message, add the go: "Why P3 before P2? Carry on either way."
- One go covers one act, and an act that spans many turns, such as running an approved plan, stays
  covered to its end: the session keeps quoting the words that started it.
- Replies run to about 200 words unless the user asks for detail. While agents work in the
  background, the session keeps answering the user.

## Getting started

Installing devpro, and agents missing after an install, are `references/installing.md` here. Then,
by what the project already has:

- **Nothing yet.** Say "Start a new project with the development process"
  (`references/new-project.md`). The session asks what the project produces, whether it needs code,
  and the constraints that settle its language and platform; it proposes a breakdown of the project
  into pieces for the user to correct. Then the project documents, each accepted by the user before
  the next is started: THESIS.md written with the user, SPEC.md and ARCHITECTURE.md drafted by a
  technical-writer agent with the user, CONVENTIONS.md last. Then a runner file (a justfile by
  default) where the project needs one, and the terms below. Appearing: THESIS.md, SPEC.md,
  ARCHITECTURE.md, CONVENTIONS.md, and the runner file where there is one.
- **Process written somewhere** — CONTRIBUTING, README, AGENTS.md, a wiki. Say "Adopt the
  development process here" (`references/adopting.md`). The session lists each process statement
  it finds as a duplicate, a value, a refinement, a contradiction or the project's own, with a count
  per class, and proposes where each goes; nothing moves without the user's go. Where the project's
  rules contradict *Dispatch*, *Acceptance* or *Gates and checkpoints*, it says the process does not
  fit the project. Appearing: CONVENTIONS.md, with the project's local rules and the terms below.
- **Code but no process written.** Say "Set up the development process"
  (`references/project-setup.md`): the terms below.
- **Alongside any case above: no SPEC.md or ARCHITECTURE.md.** Say "Write the project documents"
  (`references/project-documents.md`, *Writing the first set*). The session first lists each
  concept and the one term for it, for the user to accept; then each document, cold-read and
  accepted before the next.

The terms (*Terms*): the session asks for one when a rule first needs it and the project has not
set it, and records the answer as a line in CONVENTIONS.md. The one every project meets is the
checkpoint gate, the runner targets run before each commit of finished work: answer "just test",
and CONVENTIONS.md gets `checkpoint gate: just test`. An unanswered one is written as
`TODO: checkpoint gate:`, and the session asks again when it next needs it.

The user may also set the step-down model (default `{clauses.STEP_DOWN_MODEL}` — both disciplines'
mechanical members, from the family, or the devpro settings file's entries in force).

The plan size limit (default {clauses.PLAN_SIZE_LIMIT_DEFAULT}) and `periodic review interval`
(default {clauses.PERIODIC_REVIEW_INTERVAL_DEFAULT}), the number of landed plans between periodic
reviews, are set the same way. The development skill says how the lands are counted: its
`references/periodic-review.md` reads the count from the landing commits' messages.

## A request becomes a design

*Design*; `references/design.md`.

- **The user** states the change and asks for a design: "I want users to export the orders list as
  CSV. Start a design."
- **Appearing:** `ACTIVE_DESIGN.md` at the root, or the `ACTIVE_DESIGN/` tree that replaces it where
  the design is longer than the plan size limit. While in progress it holds a `## Drafts` section:
  the requirements, decisions, constraints and open questions, one `###` ticket each. The session
  asks the user the open questions; each answer is the user's decision.
- **When no question is open** the session puts it in final form, checks it with `check-design`,
  has its tests reviewed, where any `**TEST:**` part is not none, by the coder for each language
  those parts add, change or delete tests in, then has it reviewed by a prompt engineer, and
  offers it. The final form: a title; a few sentences of
  intent; a fixed line saying that summary is lossy and the entries are authoritative; then
  `## SPEC delta`, `## ARCHITECTURE delta` and `## Code delta`, those it needs, in that order. A
  SPEC or ARCHITECTURE entry names the document leaf or section it changes and holds the exact
  passage and its replacement, the whole of a new text, or a removal; it changes only that
  document. Every code change is a Code delta entry, which names the leaf or section the code
  must keep true and holds two parts: `**CODE:**`, the code change, and `**TEST:**`, the design
  of the tests that show it — for each test, what it shows, how, and the wrong code it catches —
  or none.
- **The user decides:** accept it, or say what to change. Accepting is the user's word that these
  entries are the change the work makes to SPEC.md, ARCHITECTURE.md and the code and its tests: they reach the
  documents as written. Say "I accept the design. Write the plan." A change to CONVENTIONS.md or
  THESIS.md is not in a design; the plan carries it.
- **Next:** the plan. The design stays at the root until the plan lands.

## The plan

*Plans*, *Plan status*, *Dispatchability*.

- **Appearing:** `ACTIVE_PLAN.md`: a title; `Release: <version>` on the next line where the plan
  serves a release; then each package under a heading opening with its ID (`P1`). Each package
  states its scope in files and its done-line: the runner targets whose passing run shows it done.
  A plan with shipped work ends in the post-plan review package, then the `## Post-plan burndown`
  section holding its drafting ticket. A plan longer
  than the plan size limit may be the `ACTIVE_PLAN/` tree read from its `entry-point.md`; the plan
  under way is that tree or the document `ACTIVE_PLAN.md`. Beside it, the status document
  `ACTIVE_PLAN_STATUS.md`: the status table, one row per package, with `Package`, `State`, `Rating`,
  `Lifetime`, `Dispatch` and `Notes` columns, which the session writes through the
  `edit-plan-ticket` verb.
- **Lifetime**, stated per package: **shipped**, reaches a user — the whole process (the default);
  **persistent**, tracked in the repository and reaching no user (tests, the project documents,
  ROADMAP.md, CI, configuration) — its done-line and the checkpoint gate, no post-plan review;
  **transient**, in the scratch directory only and never committed.
- **Before it is offered**, every package has been reviewed for usability and revised, the plan
  passes `check-plan`, and anything that needs the user has been asked. Questions belong here.
- **The user decides:** approve it, or say what to change. Say "The plan is approved. Run it." An
  approved plan runs to completion: the session does not come back with a question planning could
  have asked.

## Running the plan

*Dispatch*, *Acceptance*, *Gates and checkpoints*, *Commits and pull requests*.

- **What the user sees:** before each dispatch the session states the agent count and model; a
  package rated `mechanical` runs on the step-down model, an `expert` one on the agent's own, under
  every harness but a0lite; under a0lite devpro names no step-down model, and a dispatch runs on the
  model a0lite's saved settings name, or on one the user names for that dispatch. The
  agent's report is checked against the diff, the checkpoint gate runs, and the session commits the
  package with its Status row set to `landed`. A State cell reads `drafted`, then
  `dispatchable`, then `in progress`, then `landed`; a row with no state word is an error, not a
  drafted package. Each commit message and
  pull-request description carries a paragraph opening `ai assisted by [devpro]`, and no co-author
  trailer.
- **When the session asks the user anything**, it is one of:
  - a go for a dispatch that would raise the count of `concurrent dispatches` past the cap the
    development skill states (*Dispatch*). It names the count; answer with the count: "Go, 3 agents."
  - an escalation: a choice where two readings lead to materially different work and nothing written
    settles it. It states what it checked — the contract documents, the plan and design, the agents'
    definitions, the commit history. Answer with the decision.
  - a term the work needs that the project has not set (*Getting started*).
- **A decision that changes the requirements**, an escalation's answer or the user's own, is entered
  in the design — `ACTIVE_DESIGN.md`, or a leaf of its tree where it is diced — as an entry recording
  it and checked again, and may add a package to the plan; only the changed text is reviewed. Say it
  with its go: "Exports include refunds too. Update the design and the plan."
- **Setting the work aside** (*Plans*): "Set this work aside as orders-export." Every `ACTIVE_*` file
  or diced tree moves into `ROADMAP_DESIGNS/` as `<topic>_DESIGN.md` or `<topic>_DESIGN/`,
  `<topic>_PLAN.md` and so on, and the plan drops its `Release:` line; the root is free for other
  work, and landed packages stay committed. It returns under its `ACTIVE_` names once no `ACTIVE_*`
  file or diced tree is at the root: "Bring back orders-export." Dropped for good, it is abandoned
  and leaves `ROADMAP_DESIGNS/`.

## The post-plan review, the burndown section and landing

*Post-plan review*, *Plans*; `references/post-plan-review.md`.

- **Part of the approved plan.** After the last work package the session runs the review and the
  burndown section under the same approval; no new go is needed. A plan with no shipped package has neither.
- **The review:** one reviewer agent per domain the plan changed: the coder for each changed
  language, an architect where structure changed, a technical writer where READMEs or guides
  changed, a prompt engineer where model-facing text or the project documents changed. They are
  given the project documents and the design, not the plan. Appearing: `ACTIVE_PLAN_REVIEW.md`,
  their findings, committed with the review's row `landed`.
- **The burndown section:** a `## Post-plan burndown` section holding its drafting ticket; the session
  dispatches the architect to draft the burndown items from `ACTIVE_PLAN_REVIEW.md` into the section — one package per root-cause
  group, each with its own row and rating — has the items reviewed as
  `references/post-plan-review.md` states, and runs them like any
  package.
  Every finding that cites a written rule is
  fixed, whatever its severity; one that needs a choice nothing written settles comes to the user.
- **The user** may read `ACTIVE_PLAN_REVIEW.md` and answers what comes to them; nothing else.
- **Landing:** one commit deletes `ACTIVE_PLAN.md` and `ACTIVE_PLAN_STATUS.md` (or replaces them
  with the next plan's), the design (`ACTIVE_DESIGN.md` or its tree) and `ACTIVE_PLAN_REVIEW.md`;
  its message says it lands a plan.
  **Next:** a new request or a roadmap ticket, or the periodic review where it is due.

## Lighter process

*Skipping a step*.

- **Only the user drops a step.** "Skip the design; go straight to a plan." "Make this plan
  persistent." "Transient: don't commit it." "Just make the fix, no plan."
- **The session may propose one**: going straight to the plan where the design is small and already
  settled in the conversation, or a lighter lifetime where the code's warrants it. The proposal names
  each step dropped and what is lost; it takes effect only when the user adopts it: "Yes, straight
  to the plan."
- **A skip the user directs unprompted** gets one piece of advice, at the decision, naming what is
  lost. The user's answer stands for that work.
- **Where it shows:** a plan's lifetime, or a line where a dropped section would be. Straight to a
  plan leaves `ACTIVE_PLAN.md` with no `ACTIVE_DESIGN.md`.
- **No plan** leaves no `ACTIVE_*` file: the session makes the change the user's words name. A go
  covers only the act it names (the agents file, *Acting on the user's words*), so "Just make the
  fix, no plan." is no go for a commit; the session commits the change on words that name the
  commit: "Commit it."
- A one-line fix still gets the whole process unless the user drops steps; short of no plan, the
  lightest path is straight to a persistent plan.

## The roadmap

*Roadmap tickets*, *Plans*.

- `ROADMAP.md` is work intended and not yet taken up: `##` categories holding `###` tickets. "Add a
  roadmap ticket under Exports: PDF export." The session checks it with `check-roadmap` after each
  edit.
- `ROADMAP_DESIGNS/` holds work set aside, as `<topic>_DESIGN.md` or `<topic>_DESIGN/`,
  `<topic>_PLAN.md` and so on, and names no release.
- Work leaves the roadmap when it becomes the active design or plan, when other work accomplishes it,
  or when it is abandoned, superseded work included. "Start a design from the PDF export ticket."

## A release

`references/release.md`.

- **What it is:** a sequence of ordinary plans under one owner, the user, then a hardening plan that
  delivers it.
- **The user decides** the version; what goes in, listed ahead in `ROADMAP.md` or not; each plan
  that joins, which carries `Release: <version>` on the line after its title ("This plan is for
  release 1.2."); and when free development ends, by activating the hardening plan, whose title
  opens `Release hardening` ("Start release hardening for 1.2."). The session never activates it.
- **In a release plan** every package is shipped. A feature left out goes into `ROADMAP.md`, its
  design work into `ROADMAP_DESIGNS/`.
- **Once hardening starts**, new work goes to `ROADMAP.md` only. Each fix changes only its defect,
  and its report and commit message say what else it can affect; the user judges from those whether
  hardening is converging. A livable issue needing more is deferred to `ROADMAP.md` and named in the
  hardening plan's status. Its post-plan review adds an audit of the project's user-facing commands
  and flows, which feeds the next design.
- **Tagging:** after the hardening plan's drafting ticket lands, on a commit the checkpoint gate passed on;
  any change after that, a version bump included, runs the gate again. Name the act to have the
  session make it.

## The periodic review

*Periodic review*; `references/periodic-review.md`; `references/project-documents.md`, *Full
review*. Where the post-plan review
above follows one plan, this one looks at what many plans have left behind.

- **Due** when two conditions are met together: the periodic review interval's count of plans
  (this page's *Getting started*) has landed since the last periodic review, counted from the
  landing commits' messages, and the second condition the `development` skill's *Periodic review*
  states. A review the user directs over accumulated work is this same review.
- **What it holds up:** until both conditions hold, other plans run. A request can still be
  designed; its plan waits.
- **What it holds:** the full review of the project documents, skipped where none changed
  substantively: each changed document read whole against the documents above it and the code. By
  default eight seats staff it, two of each of four kinds — an architect, a prompt engineer, a
  technical writer and the project's coder: a conformance seat, which judges to that kind's own
  review criteria and owns no pair, and a consistency seat, which owns that kind's pair of texts.
  Each seat judges only what changed since the review last ran and reopens nothing settled; the
  skill's `references/periodic-review.md` gives each pair's question and its two documents. The seat kinds are
  fixed, where the post-plan review's reviewers follow the domains its plan changed. The user
  accepts the term list first where the review revises the set, and decides each contradiction and
  each piece pushed past its THESIS.md "it is not".
- **Then** its findings go in `ACTIVE_PLAN_REVIEW.md`, one ID per defect however many seats
  reported it, and its burndown items cite that ID and group them by root cause rather than one item
  per finding. The session brings a plan and never a design — the review produces findings, not
  a contract change — so it goes straight to a plan (*Lighter process*), which the user approves
  as any other; its landing commit says it lands a periodic review.

## The board

The `{clauses.ref(name="docdicer")}` skill routes the board: a live board of the project's roadmap,
design and plan, the dashboard's board panel, beside its profiler view of the session records.


## Where work stands

For a returning user, read the root and say what is next and what to say:

- **No `ACTIVE_*` file or diced tree:** nothing under way. Next: a request, a `ROADMAP.md` ticket or
  work in `ROADMAP_DESIGNS/`, unless the periodic review is due (`git log`: plans landed since the
  last periodic review).
- **`ACTIVE_DESIGN.md` with `## Drafts`:** a design in progress; its open questions wait on the user.
- **`ACTIVE_DESIGN.md` in final form, no `ACTIVE_PLAN.md`:** offered for acceptance, or accepted
  and the plan not yet written.
- **`ACTIVE_PLAN.md`:** a plan under way; where it stands is its status document's to say.
- **`ACTIVE_PLAN_STATUS.md`:** the plan's status table. Nothing past `dispatchable`, and no package commit in
  `git log`: awaiting approval, or approved and not started. A row `in progress`: the run is under
  way. Work packages `landed` and the review's row not: the review is next. `ACTIVE_PLAN_REVIEW.md`
  present: the burndown section is next or under way. Every row `landed`: the landing commit is next.
- **`ACTIVE_PLAN.md` with no `ACTIVE_DESIGN.md`:** a plan that went straight to the plan.
- **A `Release:` line:** the plan serves that release; a title opening `Release hardening`: the
  release is hardening, and its tag follows the drafting ticket.
- **An `ACTIVE_PLAN/` or `ACTIVE_DESIGN/` directory:** the same, split into files; read its
  `entry-point.md`.

## Worked example

A project with code, SPEC.md and ARCHITECTURE.md, and no written process, devpro just installed,
`{clauses.PROJECT_TEMP_DIR}/` created.

1. "Set up the development process." The session asks for the checkpoint gate. "just test."
   CONVENTIONS.md appears with `checkpoint gate: just test`.
2. "I want users to export the orders list as CSV. Start a design." `ACTIVE_DESIGN.md` appears with
   `## Drafts` tickets; the session asks which columns and which orders. "Order id, date and total;
   every order the user can see."
3. The session puts the design in final form: a `## SPEC delta` entry adding the export to
   SPEC.md's orders section, a `## ARCHITECTURE delta` entry describing the export code, and a
   `## Code delta` entry held to that orders section, whose `**CODE:**` part writes the export and
   whose `**TEST:**` part designs one integration test: export a user's orders, and check the file
   holds the order id, date and total of every order that user can see. The coder for the app's
   language reviews the test, then a prompt engineer reviews the design, and the session offers
   it. "I accept the design. Write the plan."
4. `ACTIVE_PLAN.md` and its `ACTIVE_PLAN_STATUS.md` appear: P1 applies the SPEC and ARCHITECTURE
   entries, P2 implements the Code delta entry, writing the export and the test its `**TEST:**`
   part designs, P3 the
   post-plan review, and a `## Post-plan burndown` section holding its drafting ticket P4.
   "The plan is approved. Run it."
5. The session names one agent and its model for P1, checks the result, runs `just test`, and
   commits P1 with its row `landed`; then P2. Mid-P2 it asks: "Dates in UTC or the user's time
   zone? SPEC.md and the design say neither." "UTC." The answer is entered in the design. "How far
   along are we?" gets an answer and nothing else; "Carry on." resumes.
6. P3: the coder for the app's language, an architect and a prompt engineer review, and
   `ACTIVE_PLAN_REVIEW.md` is committed; the drafting ticket drafts its items, each fixing its
   findings and committed in its own right.
7. The landing commit lands the plan (*The post-plan review, the burndown section and landing*,
   above). SPEC.md and ARCHITECTURE.md hold the accepted entries, the code has the
   export, and the root is ready for the next request.""",
            ),
        ),
    ),
)
