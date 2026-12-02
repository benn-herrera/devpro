# B3 The two gates' refusals are held to one text

Lifetime: shipped. Rating: expert. Seat: `devpro:python-coder`. Covers R11.

Scope:

- **The shared text.** `devpro/profiler/gate.py`'s refusal (:70-74) and `profiler.ts`'s
  `dispatchCheck` (:752-766) share two sentences: the `refused: ` lead, and the accepted form
  "`devpro-dispatch: <target>` as the brief's first non-blank line, `<target>` one of <valid>".
  Claude's refusal adds its background and description clauses after that shared text.
- **The leaf.** `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md:39` ("the
  refusal's accepted-form text is the opencode gate's") is restated to that: the shared sentences
  are one text, and claude adds its own clauses.
- **A new one-text test.** It drives both gates over one brief with no header line — the Python
  gate in process, the TypeScript gate through `bun` as `tests/profiler/conftest.py`'s incumbent
  bun runner does — and asserts the shared sentences equal.
  - `PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md`
    names the test, as it names its other one-text tests.

Facts: `git grep -n 'accepted form'` answers `gate.py:71` and `profiler.ts:752`.
`git grep -l 'bun'` over the Python tests answers, among others, `tests/profiler/conftest.py`,
the incumbent pattern for a test that crosses the two languages.

Tests pinning changed behavior: `tests/profiler/test_gate.py`'s refusal cases. Test added: the
one-text case above. Defect: a wording change to one gate's refusal leaves the other's form unchanged,
and the two harnesses teach different forms.

Done-line: `just test profiler` (about 9s); `just test bun` (under 1s); `just lint` (unmeasured);
`just check-links` (under 1s).

