# PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md

**CODE:** The entry, `devpro/harnesses/resources/a0lite/extensions/devpro.py`, as that leaf states:
the agent-section hook and the compaction hook, standard library and a0lite imports only, its
`!INSTALLED! … devpro` banner a comment in its first ten lines. `pyproject.toml`'s `dev` group gains
`a0lite==0.19.0`.

**A malformed setting.** The agent-section hook raises the `LookupError` naming `devpro.agent`
where the config's `devpro` value is present but not an object — a string, `null` — as it does for
a value naming no agent, never an `AttributeError` from reading it. An absent `devpro` key still
adds nothing.

**TEST:**

- New module `tests/install/test_a0lite_entry.py`, integration against the pinned real a0lite: a
  module-scoped fixture installs the plugin into a scratch project with `devpro install <project>
  --harness=a0lite`, and runs every a0lite command with `A0LITE_HOME` and `HOME` pointed at scratch
  directories and `A0LITE_SESSION` unset — a0lite's own isolated-run form — after `a0lite trust` in
  the project, each run's `--config` naming the stub as `"provider":"stub","model":"m"` with the
  stub's provider entry. The one stand-in is the model provider: a standard-library HTTP server on
  `127.0.0.1` answering a0lite's chat-completions requests as a provider does, a streamed
  `text/event-stream` of chunks ending `data: [DONE]`, from a reply script each test sets, and
  recording every request body. The provider is a0lite's collaborator across HTTP, faked at that
  wire interface; a real one is networked and nondeterministic. Each a0lite run starts one process,
  about a second each: `a0lite trust` and six runs in the module.
  - `test_a_dispatched_child_runs_with_its_agent_section`: one run of the dispatch form's command
    line as the a0lite `dispatch_form_rule` spells it — `$A0LITE --session= --config='…' message
    --wait "$(cat <brief file>)"` — run through `bash -c` with `A0LITE` naming the pinned `a0lite`
    command and `A0LITE_SESSION` set to an id no session holds, as a session's terminal carries
    its own; the brief, a file in the scratch project's `.devpro-temp/`, opens with a header line
    and holds a quote and a second line; `--config` holds
    `{"devpro":{"agent":"devpro-architect"}}`, `"provider":"stub","model":"m"` and the stub's
    provider entry, the two-key model form the dispatch form gives; it
    exits 0, the recorded request's last user message holds the brief file's text whole, stdout
    holds the scripted answer,
    the recorded request's `model` is `m` and its system message holds the installed
    `agents/architect.md` body, frontmatter dropped, inside `<devpro-agent>`. A second run without
    the `devpro` key records a system message with no `<devpro-agent>`. Behavior: SPEC.md, Deployed
    Surfaces, Shipped files — the child runs with the named agent's body in its system prompt, and a
    session without the setting gets none. Oracle: the installed agent file, read from the install.
    It fails on a hook that never registers, on a `--config` key that does not reach the entry, on
    frontmatter left in the section, on a section added to every session, and on a command line
    that a0lite routes to the session `A0LITE_SESSION` names or that delivers the brief cut short.
  - `test_an_unknown_agent_fails_the_child_naming_it`: `"agent":"devpro-nobody"`; the run exits
    non-zero, its output names `devpro-nobody`, and the stub recorded no request. Behavior: Shipped
    files — a name the plugin holds no agent for fails the child before its model is asked
    anything. It fails on a child that runs as a plain session.
  - `test_compaction_restates_the_development_skill_it_held`, parametrized three ways: `--config`
    sets a0lite's `context.compact` limit to 1, and the stub's script holds four replies: one
    `terminal` tool call, a summary for the compaction request, an answer, and a second summary,
    since at that limit a0lite compacts again after the answer. The assertions read the third
    request (`requests[2]`), the one that follows the first compaction. Where the tool call is
    `cat` of the installed `skills/development/SKILL.md`, its messages hold that file's text,
    frontmatter dropped, after the summary; where it is `echo hi`, they hold none of it; where it
    is that same `cat` with the installed file moved aside for the run and restored after it, the
    run exits 0, its messages hold the summary and none of the skill's text, and stderr names the
    failure. Behavior: Shipped files — the
    `development` skill's text joins what takes a compacted conversation's place where the session
    read it. Oracle: the installed skill file, read before any move. It fails on a hook that appends
    nothing, on one that appends to every compaction, such as one that reads the system message's
    skill listing, and on one whose exception fails the compaction.
- Changes `test_an_unknown_agent_fails_the_child_naming_it`, parametrizing the `devpro` value and
  the name the output must hold: `{"agent":"devpro-nobody"}` naming `devpro-nobody`, as now; `"x"`
  naming `devpro.agent`; and `null` naming `devpro.agent`. Each run exits non-zero and the stub
  records no request. Behavior: ARCHITECTURE.md, Install, a0lite entry — a value naming no agent
  raises from the hook, naming the setting, before the model is asked anything. Oracle: the
  setting's own name. Setup: the module's fixture, two more a0lite runs of about a second each. The
  two new cases fail on a hook that reads `.get` off a value that is not an object, whose
  `AttributeError` names neither the setting nor the value.
- Changes the module's helpers. Its `_without_frontmatter` is deleted, and its two uses read the
  body through `carrier_and_body`, moved from `tests/render/test_render.py` to
  `tests/conftest.py` and imported by both test modules: a copy of the entry's own splitter passes
  on a fence bug the entry and the copy share, where `carrier_and_body` is written independently.
  `A0lite.run`'s `env` parameter, which no caller passes, is deleted with its `env or self.env`.
  No expectation changes.

