# Post-plan review — a0lite dispatch: the launch under *Dispatch*, the agent named by its reference

Reviewers: `devpro:python-coder` (code and tests), `devpro:architect` (structure and the project
documents' claims about the code), `devpro:prompt-engineer` (the rendered `development` skill under
every harness, the a0lite agent files and the project documents). Each read the project documents
and the active design, not the plan, over `git diff 9e37dd59..dab4b003`. Severity: `important` (a
bug the change adds), `pre_existing` (a defect the change did not add), `nit`.

No reviewer found an `important` defect. Under a0lite, *Dispatch* opens with the agents-path
sentence and then the launch item, and *Plan status* keeps the header-line and nested-dispatch
sentences; every a0lite agent file's frontmatter is `name: devpro-<name>` and a description. The
claude, gemma, opencode and mage renders differ only in the installed tool tree's copies of the
edited modules. `Harness` gains one string defaulting to `""` and one renamed flag, and the
frontmatter name is chosen in `render._frontmatter_name` alone; no emitter prefixes a name. All ten
design pairs have landed (`just dev-check-design-deltas-applied`), and `just check-links` is clean.

## G1 — A definition's reference is spelled in two functions

- **`nit`** (python-coder, architect). `devpro/render.py`: `_definition_reference` builds a
  definition's reference as `reference_prefix + name`, and `_references` (line 177) builds every
  reference placeholder's value the same way, separately. The two must agree: the frontmatter names
  and opencode's registry ids come from the first, the body references such as `devpro-architect`
  from the second, and a change to the spelling in one leaves them apart. ARCHITECTURE
  `rendering/kinds.md:23-24`, "from the one reference it computes for a definition", reads as one
  computation. Fix: one function of prefix and name that both build through.

## G2 — The mage and opencode dispatch-form items and the header-line statements around them

- **`pre_existing`** (python-coder). `devpro/harnesses/mage.py:22-24` and
  `devpro/harnesses/opencode.py:29-31` share the sentence "A follow-up message that resumes a
  dispatch to work under a package, the whole active design or the whole active plan opens with the
  header line too; any other brief or follow-up message" byte for byte, and no constant holds it
  (CONVENTIONS *Shared text is one constant*). Fix: one `devpro/harness.py` constant both values are
  built from.
- **`pre_existing`** (architect). SPEC `plan-status-form.md:81-83` states the nested-dispatch rule
  wherever a dispatched brief carries a header line, which includes mage; mage's
  `_DISPATCH_FORM_RULE` leaves out `NESTED_DISPATCH_SENTENCE`, and its "any other brief or follow-up
  message carries none" reads as covering a nested brief. Fix: mage's value gains
  `NESTED_DISPATCH_SENTENCE`, or SPEC is narrowed; `git log` on both sides settles which moved last.
- **`pre_existing`** (prompt-engineer). `devpro/definitions/skills/development/skill.py:280`: the
  dispatch-note bullet scopes its header line to a brief under a package, the whole design or the
  whole plan, then lists `no-doc-or-ticket` among that line's targets, a value that scope never
  reaches; under mage it also reads against mage's "any other brief … carries none". Fix: "where
  `<target>` is that package's ID, or `design` or `plan`"; the harness items that use
  `no-doc-or-ticket` already introduce it.
- **`nit`** (prompt-engineer). `skill.py:384`: "A brief or follow-up message opens with a header
  line only where *Plan status* gives it one" restates what each harness's dispatch-form item
  settles, inside the bullet on who writes the status table. Fix: delete the sentence.

## G3 — The a0lite launch text and the statements describing it

- **`pre_existing`** (prompt-engineer). `devpro/harnesses/a0lite.py:37-39`, rendered `SKILL.md:329-331`:
  the launch item says to write the brief to a file because inline its backticks and `$` would run
  as shell, but under a0lite the file is itself written through the terminal, and an `echo "…"`, an
  unquoted heredoc or `python3 -c "…"` runs the same backticks and expands the same `$`. No a0lite
  text names a quoted write. Suggested fix: the brief is written with a quoted heredoc
  (`cat > <brief file> <<'BRIEF'`). The text is the accepted design's launch text; the reviewer
  suggests a two-model probe before changing it.
- **`nit`** (architect). "where no agent tool of the harness's starts one", the condition
  `dispatch_launch_rule` is described by (`devpro/harness.py:240`, ARCHITECTURE
  `rendering/placeholders.md:36`, `rendering/harnesses-and-families.md:31-32`), reads against
  `devpro/harnesses/a0lite.py:109`, which spells `Tool.AGENT` as `terminal`: under a0lite the
  harness's agent tool is the terminal, and it does start one. Fix: describe the condition by what
  is true, a harness whose dispatch is a command its session runs.
- **`pre_existing`** (prompt-engineer, unverified). SPEC `rendering.md:105-107`: "under a0lite a
  dispatch runs on the session's model, or on one the session chooses for that dispatch". A
  dispatch without model keys reads a0lite's saved settings; a session whose own model came from its
  `--config` keys, such as a dispatched child making a nested dispatch, may then start its child on
  a different model than its own. Fix: settle it from a0lite's source, and state the true behavior.

## G4 — Text this change left inexact

- **`nit`** (architect). `devpro/harness.py:46-47`: `AgentFields`' docstring, rewritten in this
  change, names the frontmatter name and the tool spellings as harness-dependent, and leaves out
  `model` (rendered in the harness's model shape) and `governed` (drawn from the harness's tool
  table). Fix: state what is neutral instead of listing the exceptions, or list all four.
- **`nit`** (python-coder). `tests/install/test_a0lite_entry.py:174`: the comment calls the JSON
  object "The dispatch rule's object"; it is now the launch rule's. Fix: "The launch rule's object".
- **`nit`** (python-coder). `tests/render/test_render.py:519` and `:535` each write the a0lite
  expected-name rule, `f"{NAME}-{…}"` where the slot is a0lite. Fix: compute the expected name's
  prefix once per slot and use it in both loops.

## G5 — Counts and restatements in the project documents

- **`nit`** (prompt-engineer). ARCHITECTURE `rendering/harnesses-and-families.md:4` and `:13`, and
  `rendering/placeholders.md:16` and `:20`, state the sizes of `HarnessText` and `OptionalHarnessText`
  ("seven", "ten"); no check holds them, and this change had to edit both by hand. Fix: drop the
  numerals.
- **`nit`** (prompt-engineer). ARCHITECTURE `rendering/harnesses-and-families.md:103` restates the
  outcome SPEC `deployed-surfaces/installed-tree.md:68-69` states (the name a session reads in an
  agent file is the one its dispatch carries) instead of citing it. Fix: cite SPEC.md, Deployed
  Surfaces, Installed tree.

## Not taken

- **The literal `devpro-architect` in a0lite's launch text** (architect, `pre_existing`, citing
  CONVENTIONS *Cross-references are placeholders*). That rule governs definition text, and tuning
  text; harness text is neither. The example is the accepted design's text, and it names the very
  spelling whose absence made a dispatch fail with the bare agent name.
- **A launcher script for a0lite dispatch** (architect). Relocating the launch text comes before any
  launcher or tool; a launcher is weighed only if the launch errors persist after it.
