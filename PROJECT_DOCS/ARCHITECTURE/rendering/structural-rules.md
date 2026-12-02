# Structural rules

The substitution-depth, shared-paragraph and prompt rules fix the properties in SPEC.md, Rendering;
clause groups carry its *Kind membership* — every definition of a kind carries the clauses that kind
carries.

- **Substitution depth is one.** A module-level constant of a definition module or `clauses.py` is
  a string literal or an f-string over
  constants in the same module or imported by name from a sibling module of its definition package (below), never a call, save a definition package module's body constant (below); the text module's one tuple of constant names is
  `clauses.VALUE_CONSTANTS`. The only calls in a definition module are
  `Definition(...)` in `DEFINITIONS`, `SkillFile(...)` as a `files=` element, and, inside a `body=`
  or `description=` value or a `SkillFile` body, `clauses.<name>(...)` and `<constant>.format(...)` on a
  string-literal constant, every argument a literal or a constant. A
  `Definition(...)` call takes keyword arguments only. A `clauses.py` function takes at most three keyword-only parameters and returns one string over its
  parameters and constants, with no call. A chain of constants cannot defeat the depth, because
  nothing a call returns can be bound to a constant or passed as an argument: a slot constant is always
  fixed text, and filling a slot constant is the last substitution. Every `SkillFile` body takes the
  `body=` rule, so a supporting file takes shared text from `clauses` as a definition body does and
  cannot carry a call of its own — a `SkillFile` path is a string literal and nothing else.
- **A definition package is one definition.** A **definition package** is a subpackage under
  `skills/` whose `__init__.py` assigns `DEFINITIONS`: one module per file the skill renders, in
  place of the one module that would otherwise hold them all. It is named as its module would be:
  `skill.py` holds the `SKILL.md` body and the constants
  the skill's files share, one module per supporting file holds that file's body and is named for
  it (`design.py` for `references/design.md`), importing by name what it uses from `skill.py` and
  from nothing else in the package, and `__init__.py` imports the others and assembles
  `DEFINITIONS`, so the imports run one way. `development` is the one such package. Every module
  in it holds imports and string constants only, `__init__.py` with its `DEFINITIONS`, under the
  rules above, a `body=` taking a name imported from a sibling module as it takes a constant of
  its own. The body each module holds is the one module-level constant that may name `clauses`: it
  takes the `body=` rule, and stands only as a whole `body=` value, never interpolated or passed.
  Discovery imports the package and tests `DEFINITIONS` on it.
- **A paragraph two rendered definitions share has one source.** A paragraph or list item two
  rendered definitions carry is taken from a constant, never written out. Each file of a skill counts
  as a rendered definition in its own right, so a paragraph a skill entry file and a supporting file
  both carry is held the same way.
- **No shared clause twice in one prompt.**
  - A prompt is one rendered definition taken together with the installed agents file; the agents
    file's own rendered definition is a prompt alone. A command or a skill entry file also takes
    each rendered definition an `@<path>` line in its text names, and follows the `@` lines of each
    such rendered definition that is itself a command or a skill entry file, transitively; a
    skill's supporting file does not load what it names. A line names a rendered definition when
    its path ends in that definition's rendered path.
  - Each shared clause is reached once, counted through the clauses that compose it. A clause passed
    to a text function counts once for each time the function interpolates it.
  - Each paragraph or list item appears once across every rendered definition in the prompt.
  - A `clauses.py` constant carrying a value rather than a clause is not a shared clause;
    `clauses.VALUE_CONSTANTS` declares the set, and a new value constant is added there.
- **Clause groups.** A clause group is the definitions whose own `Definition(...)` call names its
  membership clause: `CODE_PRINCIPLES_CODER` for the coders, `CODE_PRINCIPLES_PLATFORM` for the
  platform experts. A definition carries a clause when its `Definition(...)` call names
  `clauses.<name>`, called or read. A clause reached only inside another constant is not carried.
