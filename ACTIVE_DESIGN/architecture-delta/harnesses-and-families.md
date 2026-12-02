# [Harnesses and families](../../PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md)

**As it stands:**

```
operator's own instructions file (Placeholders); the eight
harness-specific paragraphs, typed `OptionalHarnessText` — `recipe_rule`, `kbase_project_rule`
(supplied under mage alone, whose server is started `--project-dir-required`), `reload_rule`
(supplied under claude alone: the sentence a claude install prints and the `guide` skill's
installation reference carries), `tools_reload_rule` (supplied under claude alone: the sentence the
`kbase` skill entry file and installation reference carry),
`side_by_side_rule` (supplied under opencode alone, in its own
paragraph of that reference), `agents_path` (supplied under claude alone: the sentence the
`development` skill's body carries naming the plugin's agents directory, `.claude/skills/devpro/agents/`
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one),
`cold_read_rule` (supplied under every harness: claude and opencode share
`harness.COLD_READ_SCRIPT_RULE`, which runs `cold-read.sh`, opencode adding that the script is not yet
reliable there, and mage, whose copy of the script refuses to run, says to start the reader by
hand) and `read_before_edit_rule` (supplied under opencode and mage, which share
`harness.READ_BEFORE_EDIT_PARAGRAPH`, the *Parallel Execution* paragraph before the section's list
that a file is read before it is edited; claude, whose edit tools refuse to edit a file the session
has not read, supplies none);
```

**Becomes:**

```
operator's own instructions file (Placeholders); the nine
harness-specific paragraphs, typed `OptionalHarnessText` — `recipe_rule`, `kbase_project_rule`
(supplied under mage alone, whose server is started `--project-dir-required`), `reload_rule`
(supplied under claude alone: the sentence a claude install prints and the `guide` skill's
installation reference carries), `tools_reload_rule` (supplied under claude alone: the sentence the
`kbase` skill entry file and installation reference carry),
`side_by_side_rule` (supplied under opencode alone, in its own
paragraph of that reference), `agents_path` (supplied under claude alone: the sentence the
`development` skill's body carries naming the plugin's agents directory, `.claude/skills/devpro/agents/`
under a project install and `~/.claude/skills/devpro/agents/` for a user-level one),
`cold_read_rule` (supplied under every harness: claude and opencode share
`harness.COLD_READ_SCRIPT_RULE`, which runs `cold-read.sh`, opencode adding that the script is not yet
reliable there, and mage, whose copy of the script refuses to run, says to start the reader by
hand), `read_before_edit_rule` (supplied under opencode and mage, which share
`harness.READ_BEFORE_EDIT_PARAGRAPH`, the *Parallel Execution* paragraph before the section's list
that a file is read before it is edited; claude, whose edit tools refuse to edit a file the session
has not read, supplies none) and `dispatch_form_rule` (supplied under every harness, each module's
own `_DISPATCH_FORM_RULE`: claude's states the claude dispatch form — a header line on every
dispatched brief, `run_in_background: true`, a description opening with the target in brackets,
and no header line on a follow-up — and opencode's and mage's that a follow-up resuming a dispatch
to work under a package, the whole active design or the whole active plan opens with the header
line);
```
