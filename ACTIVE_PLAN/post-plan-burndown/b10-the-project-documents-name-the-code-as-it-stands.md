# B10 The project documents name the code as it stands

Lifetime: persistent. Rating: expert. Seat: `devpro:prompt-engineer`. Covers R25, except README and
the module map, which is B9's. It runs after B1, B3 and B4, which edit the same leaves.

Scope:

- **`PROJECT_DOCS/ARCHITECTURE/repo-layout.md`'s `profiler/` line (:15)** names `address.py`, the
  dashboard's address file and routes, which the bridge and the dashboard's server both import.
- **The gates get a leaf of their own.** Both gate paragraphs of
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md` move to a new leaf,
  `harness-profiler/the-dispatch-gate.md`, which opens by defining the dispatch gate:
  - the opencode gate's, opening "The gate. Under opencode the gate's trigger is" (:15), with the
    opencode judgment that follows it;
  - the claude gate's, opening "Under claude the gate is a hook entry of its own" (:29-51), as B3
    restated it.

  The note-write leaf keeps the note and links the new leaf where it names the gate. The new leaf
  takes its contents entries in `harness-profiler/index.md` and the ARCHITECTURE entry point
  ([A renamed leaf takes its contents entries](../../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-renamed-leaf-takes-its-contents-entries.md#a-renamed-leaf-takes-its-contents-entries)).
- **`PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md:19-30`.** Three clauses
  paraphrase a harness constant's text. Each is rewritten to name the constant and its role, and to
  cite the constant rather than restate its text:
  - `cold_read_rule`: `harness.COLD_READ_SCRIPT_RULE`, which claude and opencode share, and mage's
    own value;
  - `read_before_edit_rule`: `harness.READ_BEFORE_EDIT_PARAGRAPH`, which opencode and mage share;
  - `dispatch_form_rule`: each harness module's own `_DISPATCH_FORM_RULE`, claude's, opencode's and
    mage's. This resolves the stale clause B4 leaves.

Facts:

- `git grep -n '^The gate\.\|^Under claude the gate' -- PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`
  answers :15 and :29.
- `git grep -n 'address' -- PROJECT_DOCS/ARCHITECTURE/repo-layout.md` answers no `address.py`.
- `git grep -n 'COLD_READ_SCRIPT_RULE\|READ_BEFORE_EDIT_PARAGRAPH\|_DISPATCH_FORM_RULE' -- PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md`
  gives the clauses' current citations.

Tests pinning it: none. Done-line: `just check-links` (under 1s).
