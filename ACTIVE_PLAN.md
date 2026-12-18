# Active plan — Code navigation: the language server for symbols, grep for text

The agents that navigate code do it with the harness's language server, and grep for text. Where
none serves a language, they check the harness's documentation for whether one can be enabled, say
so if it can, and grep meanwhile. One harness-neutral paragraph states this, identical under every
harness, and names no tool and no setup step. `devpro:architect` and `devpro:security-reviewer`, which navigate code to review it,
carry the same paragraph and are granted the language-server tool where the harness has one. The
development skill's *reference search* term stays the plan's quotable, re-runnable record and says
it is not how references are found. No design precedes this plan.

## Kickoff

**Base.** HEAD `1f1d0d00`. `git status --porcelain -- devpro devtools PROJECT_DOCS justfile`
returned nothing at drafting. Every `file:line` below is HEAD's.

**Tests are stubs.** Each file under `tests/` and `devtools/tests/` holds one `assert True`
(`wc -l tests/*/*.py devtools/tests/*.py` → 2 lines per file). No test or tracked fixture pins
rendered output, so no package has a test to update. `just test` is a smoke check: pytest over the
stubs, bun, `check-links` and `check-wheel` (justfile, the comment above `test`). Rendered output
is verified by `just render` slots compared with `just render-diff`.

**Battery cost.** The previous plan measured `just lint` at 1 s and `just test` at 5 s
(`git show d7241deb^:ACTIVE_PLAN.md`, *Battery cost*). The done-line battery takes
seconds, so it runs once, at the package's end, never between edits.

**Rules for every package.**

- **Pin before you edit.** The `before` render slot is taken on the unchanged tree, before the
  package's first edit. The `after` slot is taken once its edits are done. A slot first taken after
  an edit meets no done-line.
- **Slots.** A package's slots are named `<id>-before-<harness>` and `<id>-after-<harness>`, `<id>`
  the package's ID in lowercase. A claude slot is rendered with `just render <slot>`, an opencode
  slot with `just render <slot> --harness=opencode` and a mage slot with
  `just render <slot> --harness=mage`. The claude slots suffice except where a package names
  others. Never run `just retake-reference`: it is run after
  acceptance, by the session (CONVENTIONS.md, Reference retakes follow acceptance).
- **The status document is not yours.** No package edits `ACTIVE_PLAN_STATUS.md`.
- **Commits.** Each package closes in one commit carrying its work, with a body and the attribution
  line the development skill's *Commits and pull requests* states.

## Harness facts

This was established at drafting.

- **Tools lists.** Every carrier P1 reaches authors `tools=ALL`:
  `git grep -c 'tools=ALL' -- devpro/definitions/agents/{android_app_expert,c_coder,cpp_coder,generalist_coder,go_coder,ios_app_expert,linux_app_expert,linux_kernel_driver_expert,lua_coder,macos_app_expert,python_coder,rust_coder,shell_dsl_coder,typescript_coder,web_app_expert,windows_app_expert}.py | wc -l`
  → `16`. `ALL` emits no tools field on any harness (`devpro/vocabulary.py`, the `Tools`
  docstring), and opencode's registry writes a `permission` map only where an agent's tools are not
  `ALL` (`devpro/harnesses/opencode.py`, `_agent_metadata`). So P1 changes no tools list.
  `devpro:architect` and `devpro:security-reviewer` author restricted lists, which omit the tool
  (P6).

## Order

P1 and P2 share one build (`just lint` and `just test` cover all of `devpro/`), so they run
serially. P6 shares that build and runs after P1, whose `CODE_NAVIGATION` it uses, and after P2.
It lands before P3, so the post-plan review covers it. P7 shares the build too and runs after P6,
before P3. After each of P1, P2, P6 and P7 lands, the session takes `just retake-reference`. P8
and P9, the burndown items P4 drafted, share the build too and run serially, P8 first. P5, the
version bump, runs last, after every burndown item P4 drafts has landed, so the bumped version ships
all of the plan's work.

| ID | Title | Lifetime | Rating | Runs |
| --- | --- | --- | --- | --- |
| P1 | The coder and platform-expert groups ask the language server about symbols | shipped | mechanical | first |
| P2 | The reference search is the record, not the discovery method | shipped | mechanical | after P1 lands |
| P6 | The architect and the security reviewer get the language-server tool and the paragraph | shipped | mechanical | after P2 lands |
| P7 | The prompt engineer reports a gap only with the wrong act it would cause | shipped | mechanical | after P6 lands |
| P3 | Post-plan review of P1, P2, P6 and P7 | persistent | expert | after P7 lands |
| P4 | Post-plan burndown: draft P3's items | persistent | expert | after P3 lands |
| P8 | A restricted tools list that renders empty is refused | shipped | expert | after P4 lands |
| P9 | `Harness.tools` fits on one line | shipped | mechanical | after P8 lands |
| P5 | Patch version bump, 0.19.1 to 0.19.2 | shipped | mechanical | last, after every burndown item P4 drafts lands |

## P1 — The coder and platform-expert groups ask the language server about symbols

**Agent.** `devpro:python-coder`.

**Scope.** `devpro/clauses.py` alone: a new constant `CODE_NAVIGATION`, and the opening of
`CODE_PRINCIPLES_CODER`. No type, signature or test double changes, so there are no referencing
files to list.

**Carriers.** The paragraph reaches the sixteen definitions whose `Definition(...)` call names a
group membership clause, and no other definition: `git grep -l -E
'clauses\.CODE_PRINCIPLES_(CODER|PLATFORM)' -- devpro/definitions` → `android_app_expert.py`,
`c_coder.py`, `cpp_coder.py`, `generalist_coder.py`, `go_coder.py`, `ios_app_expert.py`,
`linux_app_expert.py`, `linux_kernel_driver_expert.py`, `lua_coder.py`, `macos_app_expert.py`,
`python_coder.py`, `rust_coder.py`, `shell_dsl_coder.py`, `typescript_coder.py`,
`web_app_expert.py`, `windows_app_expert.py`. Each takes it through `CODE_PRINCIPLES_CODER`, which
`CODE_PRINCIPLES_PLATFORM` interpolates whole (`devpro/clauses.py:160`). No definition module is
edited.

**Contract documents.** None changes. ARCHITECTURE.md's `rendering/structural-rules.md` (*Clause
groups*) and `subsystem-map.md`, and CONVENTIONS.md's `adding-definitions/group-membership.md`,
describe the membership clause and the groups, and none enumerates the clauses inside it. SPEC.md
states no agent's text. Checked with `git grep -n -e CODE_PRINCIPLES -e 'membership clause' --
PROJECT_DOCS`, whose hits are those three leaves.

**Facts and edits.** Each item gives the command, its answer at `1f1d0d00` and the edit. An answer
shortened with `…` is matched on the text it shows.

1. The shared paragraph.
   - Fact: `grep -n '^PROJECT_DOCUMENTS_PRESENT = ' devpro/clauses.py` →
     `131:PROJECT_DOCUMENTS_PRESENT = """**Project documents**: …`.
   - Edit: after line 131, add a blank line and `CODE_NAVIGATION = """<Text A>"""` on one line, where
     `<Text A>` is Text A below.
2. The membership clause.
   - Fact: `sed -n 136p devpro/clauses.py` → `CODE_PRINCIPLES_CODER = f"""{PROVE_REPLACEMENT_FIRST_CHANGE}`.
   - Edit: the run opens as below, and everything from `{PROVE_REPLACEMENT_FIRST_CHANGE}` on
     stands. The comment above the constant (lines 134–135) stands.

     ```python
     CODE_PRINCIPLES_CODER = f"""{CODE_NAVIGATION}

     {PROVE_REPLACEMENT_FIRST_CHANGE}
     ```

**Text A** — `clauses.CODE_NAVIGATION`, exactly:

```text
**Navigate code with your harness's language server; grep for text.** Where none serves the language, check your harness's documentation for whether one can be enabled, say so if it can, and grep meanwhile.
```

The text names no tool and no setup step, and holds no placeholder. It states no reason for
itself; the reason goes in the commit body (*Commit*, below).

**Verification.**

1. Before the first edit, render `p1-before-claude` (Kickoff, *Slots*).
2. After the edits, render `p1-after-claude`.
3. `just render-diff p1-before-claude p1-after-claude` lists exactly the sixteen carriers' agent
   files under `devpro/skills/devpro/agents/`, and nothing else. Each pair's `diff -u` adds only
   Text A, as one paragraph after the incumbent-search paragraph.
4. Report the `render-diff` output and the slot paths under `rendered/`.

**Done-line.** Run once, at the package's end, each to its log under `.devpro-temp/`:

- `just lint` passes.
- `just test` passes.
- `just sweep-python` runs. Read its list, and report every candidate pair that touches a changed
  file with a verdict: one idea, or not.
- `just spellings` runs. Report any hit in a changed line.

**Commit.** `devpro/clauses.py`. The commit body records why the paragraph exists: agents grep for
symbol questions a language server answers — where a symbol is defined, what references or calls
it, its type, what implements an interface, whether a rename is safe — and a grep for a name misses
calls through an interface, aliases and re-exports, and matches comments and same-named symbols.

## P2 — The reference search is the record, not the discovery method

**Agent.** `devpro:python-coder`.

**Scope.** `devpro/definitions/skills/development/skill.py`: the *reference search* row of
`SKILL_BODY`'s fixed-terms table, its third cell alone. The term's name, `REFERENCE_SEARCH_TERM`,
and its fixed value, `` `git grep -l '<name>'` ``, stay. So does the *Dispatchability* bullet that
cites the term (`:303`).

- Fact: `grep -n 'REFERENCE_SEARCH_TERM} |' devpro/definitions/skills/development/skill.py` →

  ```text
  60:| {REFERENCE_SEARCH_TERM} | `git grep -l '<name>'` | lists every file that references a name |
  ```

- Edit: line 60 becomes:

  ```text
  | {REFERENCE_SEARCH_TERM} | `git grep -l '<name>'` | lists the files containing a name — the record a plan quotes, not how references are found |
  ```

**Verification.** Render `p2-before-claude` before the edit and `p2-after-claude` after it. Then
`just render-diff p2-before-claude p2-after-claude` lists exactly
`devpro/skills/devpro/skills/development/SKILL.md`, and its `diff -u` changes that one table row.
Report the output and the slot paths.

**Done-line.** As P1's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the package's end.

**Commit.** `devpro/definitions/skills/development/skill.py`.

## P6 — The architect and the security reviewer get the language-server tool and the paragraph

**Agent.** `devpro:python-coder`.

**Precondition.** P1 is `landed`: `grep -n '^CODE_NAVIGATION = ' devpro/clauses.py` returns one line.

**Scope.**

- `devpro/vocabulary.py`: `Tool`, and the `Tools` docstring.
- `devpro/harness.py`: the `Harness.tools` field comment and the tools check in `__post_init__`.
- `devpro/harnesses/claude.py`, `devpro/harnesses/opencode.py` and `devpro/harnesses/mage.py`: the
  `tools` table of `HARNESS`.
- `devpro/definitions/agents/architect.py` and `devpro/definitions/agents/security_reviewer.py`:
  `tools=` and `body=`.
- `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`.

**Why the tools check changes.** A harness tools table must today map every `Tool` member to a
non-empty tuple. `devpro/harness.py:232` refuses otherwise:
`if tuple(self.tools) != tuple(Tool) or not all(self.tools.values()):`. opencode and mage have no
equivalent of the new member. Nothing downstream needs the table to be non-empty:

- `devpro/render.py:87` flattens an agent's authored tools through the table. A member mapped to
  `()` contributes nothing, so it is left out of that harness's rendered list.
- `devpro/render.py:88` builds the governed keys, which opencode's registry turns into
  `permission` entries, from the spellings alone. A `()` member adds no key, so opencode's registry
  is unchanged.

The minimal change keeps the totality and ordering check and drops the non-empty one. No test
pins the old rule: `git grep -n -e 'every Tool' -e 'tools table' -- tests devtools PROJECT_DOCS`
returns nothing, and the suite is stubs (Kickoff).

**Referencing files.** `git grep -l -w 'Tool' -- devpro devtools tests` → `devpro/definition.py`,
`devpro/definitions/agents/architect.py`, `devpro/definitions/agents/economic_historian.py`,
`devpro/definitions/agents/literature_scout.py`, `devpro/definitions/agents/prose_architect.py`,
`devpro/definitions/agents/security_reviewer.py`,
`devpro/definitions/agents/theoretical_economist.py`,
`devpro/definitions/harness_agents_file.py`, `devpro/harness.py`, `devpro/harnesses/claude.py`,
`devpro/harnesses/mage.py`, `devpro/harnesses/opencode.py`,
`devpro/harnesses/resources/opencode/profiler.ts`, `devpro/profiler/view.html` and
`devpro/vocabulary.py`. The files outside P6's scope need no change:

- `devpro/definition.py:98` checks that each authored tool `isinstance(tool, Tool)`. A new member
  passes it unchanged.
- `economic_historian.py`, `literature_scout.py`, `prose_architect.py` and
  `theoretical_economist.py` author restricted lists of existing members. Adding a member leaves
  each list valid, and none of these agents navigates code, so none gains `Tool.LSP`.
- `devpro/definitions/harness_agents_file.py:136` and `:150` hold the word "Tool" in prose ("Tool
  commands", "Tool use"), not the type.
- `devpro/harnesses/resources/opencode/profiler.ts:50` and `:159` name the host's `Tool.Error`, and
  `devpro/profiler/view.html:138` holds "Tool calls" in a comment. Neither refers to devpro's `Tool`.

**Where the member goes.** Table order is `Tool` member order (`devpro/vocabulary.py`, the `Tool`
docstring). The rendered `tools:` line follows the definition's authored order instead
(`devpro/render.py:87` iterates `defn.tools`; `devpro/harness.py:52`, `AgentFields.tools`,
"authored order"). `Tool.LSP` goes after `Tool.GLOB`, with the other read-only lookup tools, in
the enum, in each harness table and in both agents' tuples. Under claude the two agents then
render `tools: Bash, Read, Grep, Glob, LSP, Write, Edit, WebSearch, WebFetch`.

**How the agents get the paragraph.** Neither agent is in a clause group. Each `body=` interpolates
`{clauses.CODE_NAVIGATION}` directly, the one constant P1 adds, never a copy (CONVENTIONS.md, Shared
text is one constant). No prompt then carries it twice: each prompt is one agent's definition with
the agents file (ARCHITECTURE.md, Rendering, Structural rules), and the agents file does not carry
it.

**Contract documents.** `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` names "the
tool spellings" among a harness's fields (line 28) and gains how a missing equivalent is spelled.
Its line 84, where mage "holds claude's other assumed values (model pattern, aliases, tool
spellings) as copies it may revise independently", stays true. SPEC.md and CONVENTIONS.md state no
tool vocabulary: `git grep -n -e 'Tool\.' -e 'tool spelling' -- PROJECT_DOCS` hits only
`ARCHITECTURE/rendering/harnesses-and-families.md:28` and `:84`, and `SPEC/rendering.md:27`, which
exempts tool spellings from the shared-clause rule.

**Facts and edits.** Each item gives the command, its answer at `1f1d0d00` and the edit.

1. `devpro/vocabulary.py`.
   - Fact: `grep -n -e 'GLOB = ' -e 'all nine tools' devpro/vocabulary.py` → `36:    GLOB = "glob"`
     and `54:which is not the same as a tuple naming all nine tools."""`.
   - Edit: after line 36, add `    LSP = "lsp"`. On line 54, `all nine tools` becomes
     `every tool`.
2. `devpro/harness.py`.
   - Fact: `grep -n -e 'each non-empty' -e 'all(self.tools.values())' -e 'in Tool order, non-empty' devpro/harness.py`
     → `184:    tools: Mapping[Tool, tuple[str, ...]]  # total over Tool, in Tool order, each non-empty`,
     `232:        if tuple(self.tools) != tuple(Tool) or not all(self.tools.values()):` and
     `233:            raise InputError(f"harness '{self.name}': tools table must name every Tool, in Tool order, non-empty")`.
   - Edit: line 184's comment becomes
     `# total over Tool, in Tool order; () where the harness has no equivalent, which a rendered tools list then omits`.
     Line 232 becomes `        if tuple(self.tools) != tuple(Tool):`. On line 233, `, non-empty")`
     becomes `")`. The docstring's "a tools table not total in Tool order" (lines 215–216) stands.
3. The harness tables.
   - Fact: `grep -n 'Tool.GLOB' devpro/harnesses/claude.py devpro/harnesses/opencode.py devpro/harnesses/mage.py`
     → `claude.py:195:        Tool.GLOB: ("Glob",),`, `opencode.py:131:        Tool.GLOB: ("glob", "list"),`
     and `mage.py:62:        Tool.GLOB: ("Glob",),`.
   - Edit: after `claude.py:195`, add `        Tool.LSP: ("LSP",),`. After `opencode.py:131` and after
     `mage.py:62`, add `        Tool.LSP: (),`.
4. The two agents' tools.
   - Fact: `grep -n 'tools=(' devpro/definitions/agents/architect.py devpro/definitions/agents/security_reviewer.py`
     → `architect.py:17:` and `security_reviewer.py:15:`, each
     `tools=(Tool.BASH, Tool.READ, Tool.GREP, Tool.GLOB, Tool.WRITE, Tool.EDIT, Tool.WEBSEARCH, Tool.WEBFETCH),`.
   - Edit: in both, `Tool.GLOB, Tool.WRITE` becomes `Tool.GLOB, Tool.LSP, Tool.WRITE`.
5. The architect's body.
   - Fact: `sed -n 99,104p devpro/definitions/agents/architect.py` → the
     `{clauses.incumbent_search(` call through its closing `)}` on line 102, a blank line, then
     `104:{clauses.dependency_vetting(artifact="reply you return with the design, plan or project skeleton")}`.
   - Edit: after line 102, add a blank line and `{clauses.CODE_NAVIGATION}`, so the paragraph stands
     between the incumbent search and the dependency vetting.
6. The security reviewer's body.
   - Fact: `sed -n 57,60p devpro/definitions/agents/security_reviewer.py` →
     `This enumeration is the basis for your findings, not part of the output. The Findings section is the`,
     `deliverable; the enumeration is the work that makes it complete.`, a blank line, `## Review Scope`.
   - Edit: after line 58, add a blank line and `{clauses.CODE_NAVIGATION}`, so the paragraph closes
     *Pre-output Reasoning*.
7. `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`.
   - Fact: `sed -n 28p PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` →
     ``the tool spellings, the model shape it accepts, the text `inherit` renders as``.
   - Edit: `the tool spellings,` becomes
     ``the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered tools list then omits),``.
     Rewrap the paragraph.

**Verification.** Take `p6-before-<harness>` for claude, opencode and mage before the first edit,
and `p6-after-<harness>` after the last. Then run `just render-diff p6-before-<harness>
p6-after-<harness>` for each harness:

- claude lists exactly `devpro/skills/devpro/agents/architect.md` and
  `devpro/skills/devpro/agents/security-reviewer.md`. In each, the `tools:` line gains `LSP` after
  `Glob`, and Text A is added at the place items 5 and 6 name.
- opencode lists exactly `devpro/plugins/devpro/agents/architect.md` and
  `devpro/plugins/devpro/agents/security-reviewer.md`, each gaining Text A alone. `registry.json`
  is not listed.
- mage lists exactly `devpro/agents/architect.md` and `devpro/agents/security-reviewer.md`, each
  gaining Text A alone. The `tools:` line is unchanged.

Report the three outputs and the slot paths under `rendered/`.

**Done-line.** As P1's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the package's end.

**Commit.** `devpro/vocabulary.py`, `devpro/harness.py`, `devpro/harnesses/claude.py`,
`devpro/harnesses/opencode.py`, `devpro/harnesses/mage.py`,
`devpro/definitions/agents/architect.py`, `devpro/definitions/agents/security_reviewer.py`,
`PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`.

## P7 — The prompt engineer reports a gap only with the wrong act it would cause

**Agent.** `devpro:python-coder`.

**Scope.** `devpro/definitions/agents/prompt_engineer.py`: the `body=` text of its *Doc review*
section, one added paragraph. No other definition, constant or document changes. The sentence is
this definition's own text, not shared, so it is written in place, not added to `clauses.py`.

**Placement.** *Doc review* opens at `## Doc review` (`:161`). Its opening paragraph states what
every document review asks and that two *Definitions, commands and skills* findings apply to every
document. The new paragraph follows that one, so it sits ahead of every subsection, *Definitions,
commands and skills* (`:227`) included, and governs them all.

- Fact: `grep -n -e '^## Doc review' -e 'derived view\.$' -e '^\*\*Durable model-facing' -e '^### Definitions, commands and skills' devpro/definitions/agents/prompt_engineer.py`
  → `161:## Doc review`, `169:derived view.`, `171:**Durable model-facing artifacts** the agents
  file sends here before first use: the question is what` and
  `227:### Definitions, commands and skills`.
- Edit: after line 169, add a blank line and this paragraph, so it stands between line 169 and the
  *Durable model-facing artifacts* paragraph:

  ```text
  **A gap is a finding only where a capable reader would act on it wrongly — name the wrong act.**
  ```

  Add nothing else: no clause about where a gap that names no wrong act is reported.

**Tests and fixtures.** None pins the body. `git grep -n -l -e 'prompt_engineer' -e 'prompt-engineer'
-- tests devtools` returns nothing, and the suite is stubs (Kickoff).

**Verification.** The text is harness-neutral, so the claude slots suffice. Render `p7-before-claude`
before the edit and `p7-after-claude` after it. Then `just render-diff p7-before-claude
p7-after-claude` lists exactly `devpro/skills/devpro/agents/prompt-engineer.md`, and its `diff -u`
adds only the paragraph above, after the *Doc review* paragraph ending "derived view." Under
opencode and mage the same body renders to `devpro/plugins/devpro/agents/prompt-engineer.md` and
`devpro/agents/prompt-engineer.md`. Report the output and the slot paths.

**Done-line.** As P1's: `just lint`, `just test`, `just sweep-python` and `just spellings`, once
each, at the package's end.

**Commit.** `devpro/definitions/agents/prompt_engineer.py`.

## P3 — Post-plan review of P1, P2, P6 and P7

- **Reviewers.** These are the post-plan reviewers for what P1, P2, P6 and P7 changed
  substantively:
  - `devpro:python-coder`, for P6's change to the harness tools check and the tool vocabulary.
  - `devpro:architect`, for the structure of the tool vocabulary and for the ARCHITECTURE leaf's
    claims about the code.
  - `devpro:prompt-engineer`, for the model-facing text (Text A, its placement in the two agents,
    the reference-search row and P7's *Doc review* paragraph) and the ARCHITECTURE leaf.

  No README or human-facing guide changes, so there is no `devpro:tech-writer` seat. Each reviewer
  gets the project documents, not this plan, and writes their own review under `.devpro-temp/`. The
  session synthesizes the reviews into `ACTIVE_PLAN_REVIEW.md`.
- **Scope.** The changes P1, P2, P6 and P7 landed, judged against the project documents and fitness
  for purpose. It is dispatched once all four are `landed`.
- **Done.**
  - `ACTIVE_PLAN_REVIEW.md` holds the synthesis.
  - `just check-links` passes once the review document is written.
  - `git status --porcelain -- . ':!.devpro-temp'` is taken before the reviewers are dispatched
    and again when they return, and the two outputs match.

## P5 — Patch version bump, 0.19.1 to 0.19.2

**Agent.** `devpro:python-coder`.

**Scope.** `devpro/__init__.py`'s `__version__` line alone. The version has one home there
(CONVENTIONS.md, Version has one home), and the bump is made as `7c9d9a93` made the last one, a
commit whose `devpro/__init__.py` change is that line (`git show --stat 7c9d9a93` →
`devpro/__init__.py | 2 +-`). The plan carries no `Release:` line, so this is not a formal release,
and no tag is cut.

**Precondition.** Every burndown item P4 drafts is `landed`; where P4 drafts none, P3 and P4 are
`landed`.

- Fact: `grep -n '__version__ = ' devpro/__init__.py` → `74:__version__ = "0.19.1"`.
- Edit: run `just bump-version p`, which rewrites that line to `__version__ = "0.19.2"`. Edit the
  file by no other means.

**Verification.** Render `p5-before-claude` before the bump and `p5-after-claude` after it. Then
`just render-diff p5-before-claude p5-after-claude` lists the plugin manifest,
`devpro/skills/devpro/.claude-plugin/plugin.json`, and the agents files carrying the begin marker,
`devpro/AGENTS.md` and `devpro/harness/claude/CLAUDE.md`, and nothing else. Their `diff -u` changes
only the manifest's `version` line and each agents file's begin marker line, as the convention
above states. Report the output and the slot paths.

**Done-line.** `just test` passes, once, at the package's end: its `check-wheel` builds and proves
the wheel at the new version.

**Commit.** `devpro/__init__.py`.

## Post-plan burndown

The items below are drafted from `ACTIVE_PLAN_REVIEW.md`, its findings F1 and F2, one package per
finding. Its *Not carried* items are settled and are not items. Every `file:line` below is
`8f7c2469`'s, and the Kickoff's rules hold for each item.

### P4 — Post-plan burndown: draft P3's items

### P8 — A restricted tools list that renders empty is refused

**Agent.** `devpro:python-coder`.

**Defect.** `ACTIVE_PLAN_REVIEW.md`, F1. `devpro/definition.py:98` refuses only an empty authored
tuple. Since P6, a harness may spell a `Tool` member as `()` (`devpro/harnesses/opencode.py:132`
and `devpro/harnesses/mage.py:63`, `Tool.LSP: (),`). An agent authoring `tools=(Tool.LSP,)` then
gets `tools=()` from `render.agent_fields` (`devpro/render.py:87`) under mage and opencode. Under
mage, `agent_frontmatter` (`devpro/harness.py:323-324`) tests `fields.tools is not None` and writes
`tools: ` with an empty value, which a frontmatter reader takes as the field absent: every tool.
Under opencode the permission map denies every governed key: no tools. No shipped definition
reaches it today.

**Scope.**

- `devpro/render.py`: `agent_fields`, its body and docstring.
- `tests/render/test_render.py`: its stub test replaced by the one test below.
- `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`: the tool-spellings parenthesis.

`agent_fields`'s signature does not change. Its callers take the refusal as raised:
`git grep -n 'agent_fields(' -- devpro devtools tests` → `devpro/render.py:74` (the definition),
`devpro/render.py:124` (`_field_lines`) and `devpro/render.py:262` (`shipped_definitions`), plus
`devpro/definition.py:86` and `:95`, which are `Definition._check_agent_fields`, a different
function. Neither caller catches `InputError`, so the refusal reaches every render and install that
ships the agent. No caller changes.

**Facts and edits.**

1. `agent_fields`.
   - Fact: `sed -n 74,90p devpro/render.py` → the function, whose return builds `AgentFields(...)`
     with `tools=None if tools is ALL else tuple(spelling for tool in tools for spelling in table[tool]),`
     on line 87.
   - Edit: before the `return`, compute that value into a local `spellings`. Where `spellings == ()`,
     raise
     `InputError(f"agent '{defn.name}': no tool it names has an equivalent under harness '{ctx.harness.name}'")`.
     The `AgentFields` call passes `tools=spellings`. The docstring's `tools to spellings (None for
     ALL)` becomes `tools to spellings (None for ALL), refusing a restricted list that spells to
     nothing`.
2. The test.
   - Fact: `cat tests/render/test_render.py` → the stub `def test_placeholder() -> None:` /
     `assert True`.
   - Edit: replace the stub with one test that builds a `Definition` of `Kind.AGENT` (name `probe`,
     a one-line body and description, `category="stem-expert"`, `tools=(Tool.LSP,)`), builds a
     render with `devpro.context.build_render(harness="mage", components="", family="claude")`, and
     asserts that `agent_fields` raises `InputError` matching `r"'probe'.*'mage'"`. It asserts
     nothing else. `build_render` with no `supply` reads no settings file (`devpro/context.py:429-450`:
     the map comes from mage's `default_category_spec`, `*=inherit`), so the test needs no scratch
     `HOME`.
   - The defect it fails on: at `8f7c2469`, `agent_fields` returns `tools=()` for that definition
     under mage, and `agent_frontmatter` writes `tools: ` — no `InputError` is raised.
3. The ARCHITECTURE sentence.
   - Fact: `sed -n 28,29p PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` →
     ``the tool spellings (`()` for a `Tool` member the harness has no equivalent of, which a rendered``
     / `tools list then omits), the model shape it accepts, the text `inherit` renders as`.
   - Edit: `which a rendered tools list then omits)` becomes
     `which a rendered tools list then omits, and a render refuses an agent whose restricted list is
     left empty)`. Rewrap the paragraph.

**Verification.** Take `p8-before-<harness>` for claude, opencode and mage before the first edit,
and `p8-after-<harness>` after the last. `just render-diff p8-before-<harness> p8-after-<harness>`
lists no file for each harness: no shipped definition reaches the refusal. Report the three outputs
and the slot paths under `rendered/`.

**Done-line.** Run once, at the package's end, each to its log under `.devpro-temp/`:

- `just lint` passes.
- `just test` passes, the new test included.
- `just sweep-python` runs. Report every candidate pair that touches a changed file with a verdict:
  one idea, or not.
- `just spellings` runs. Report any hit in a changed line.

**Commit.** `devpro/render.py`, `tests/render/test_render.py`,
`PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`.

### P9 — `Harness.tools` fits on one line

**Agent.** `devpro:python-coder`.

**Precondition.** P8 is `landed`.

**Defect.** `ACTIVE_PLAN_REVIEW.md`, F2. P6 lengthened the trailing comment on `Harness.tools`, and
the formatter broke the annotation over three lines, the comment detached from its field.

**Scope.** `devpro/harness.py`, the `Harness.tools` field's comment alone. No type, signature or
test changes, so there are no referencing files to list.

- Fact: `grep -n -A2 '    tools: Mapping\[' devpro/harness.py` →
  `184:    tools: Mapping[`, `185-        Tool, tuple[str, ...]` and
  `186-    ]  # total over Tool, in Tool order; () where the harness has no equivalent, which a rendered tools list then omits`.
- Edit: lines 184–186 become one line:

  ```python
      tools: Mapping[Tool, tuple[str, ...]]  # total over Tool, in Tool order; () where the harness has no equivalent
  ```

  It is 115 characters, under `black`'s 120 (`justfile`, `lint`, `--line-length=120`). What a
  rendered list does with `()` stays in the ARCHITECTURE leaf P8 edits.

**Verification.** None renders: the change is a comment.

**Done-line.** Run once, at the package's end: `just lint` passes, and `just spellings` reports no
hit in the changed line.

**Commit.** `devpro/harness.py`.
