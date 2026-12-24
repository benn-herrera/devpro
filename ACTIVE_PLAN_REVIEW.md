# P7 post-plan review

## Scope and synthesis

Reviewed range `9f4c82a5^..74437e4e` (P1–P6): `check-design` matching quoted passages as written;
the profiler reading an a0lite child as a session; the operational-context stamp walking `.a0lite/`;
the a0lite entry recording its session, the `/skill` command and the compaction restatement; the
profiler and guide skill text. Reviewers, each given the project documents and `ACTIVE_DESIGN.md`,
not the plan: `devpro:python-coder`, `devpro:architect`, `devpro:prompt-engineer`,
`devpro:tech-writer`. Findings are merged where two seats found one defect; each names its sources.
The session verified the High findings and A2, C1 and D1 against the tree.

`check-design --deltas-applied` reports 19 of 19 pairs landed. No reviewer found a failing test; the
python seat ran the skill test six times, all passing.

## Findings

### A — Statements left false by the change

**A1 (High). The profiler skill still says a0lite records only dispatches.**
`devpro/definitions/skills/profiler.py:34` (*Locate the profiler*): "Under a0lite only the session's
dispatches are recorded, each one's launch and end: say so, then serve the trace as below." It
contradicts line 85 of the same skill, `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md` and
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-skill.md`; both reference renders carry it. The
design's *The skill* entry replaced only the line-85 sentence. Fix: delete the line-34 sentence (the
trace is served as for any other harness). *Sources: architect C1, prompt-engineer Critical.*

**A2 (Medium). README and its SPEC bullet say only claude and opencode installs ship the profiler.**
`README.md:195`, `:213`, `:216-218`, `:223-224`, required by `PROJECT_DOCS/SPEC/guide-and-readme.md:132-134`
("what a claude or opencode project install records"). This contradicts SPEC Shipped files and
`values.TRACE_HARNESSES`, which include a0lite. Fix: the SPEC bullet names a0lite's records, then the
README follows it. *Source: architect W1.*

**A3 (Medium). The a0lite entry leaf says the session's start "stands first in the store".**
`PROJECT_DOCS/ARCHITECTURE/install/a0lite-entry.md:174`. False when `/skill` runs before the first
turn — the workflow the skills-section sentence invites — since the start is recorded at the first
turn and the load before it. No reader depends on the position. Fix: record the start where the
session begins serving (`@after("extensions.session.serve")`, checked against a0lite 0.20.1), or reword
the leaf to the start's actual point. Related: a `/reload` re-imports the entry and records a second
`SessionStart` (architect N2); whichever fix lands states what a reload records. *Sources: python W3,
architect N1, N2.*

### B — Frontmatter stripping does not match a0lite's

**B1 (Medium).** `_without_frontmatter` (`devpro/harnesses/resources/a0lite/extensions/devpro.py:80-84`)
takes the text after the second `---` line anywhere in the file. a0lite treats a file as having
frontmatter only where it starts with `---` (`a0lite/extensions/skills.py:26`). Now that `/skill`
hands the model any listed skill: a skill with no frontmatter raises `IndexError` naming no skill; a
skill whose body holds two `---` rules loses its head silently. In `restate_loaded_skills` that
`IndexError` is caught by the outer handler, so one bad skill drops every skill's restatement for
that compaction. Fix: strip frontmatter as a0lite reads it (only a leading `---` block); a skill that
fails to read or strip is named and left out alone. *Sources: architect W2, python W2.*

### C — Record-failure reporting

**C1 (Medium). `_capture` does not check the wrapper's exit status.** `_capture`'s docstring says a
failed run names what was not recorded; the code names it only on timeout or `OSError`. A nonzero
exit with empty stderr prints nothing and the record is silently lost; with stderr, its lines print
without saying what was not recorded; a zero exit with stderr text prints as an error. This breaks
SPEC Shipped files' "a record that cannot be written is named to the user". Fix: on nonzero exit,
print `devpro: <what> was not recorded: <wrapper> exited <status>`, with the first stderr line where
there is one; print stderr only then. Add a test case: a wrapper that exits nonzero with empty
stderr names the record. *Source: tech-writer 1.*

**C2 (Note). A recording failure does not say the action itself went through.** After `/skill`, "the
load of foo was not recorded" leaves the user unsure whether the skill loaded. Fix: append
"; the session is unaffected" to the not-recorded lines. *Source: tech-writer 4.*

**C3 (Note). An exception in `record_tool_call` turns a successful tool call into an `Error:` result.**
A recording hook's failure must not change the tool's result. Fix: the hook names its own failure and
leaves the result. *Source: python N2.*

### D — Tests

**D1 (Medium). The skill test's record order can fail intermittently.**
`tests/install/test_a0lite_entry.py:736` asserts the three `terminal` records' `ok` values in order
`[False, True, True]`; each record is written by its own unawaited wrapper process, so nothing orders
them. Passed 6 of 6 on an idle machine. Fix: assert the multiset (`sorted(...) == [False, True,
True]`) and that the failed record's name starts with `cat `. *Sources: python W1; flagged at P5's
acceptance.*

**D2 (Medium). No test catches a restatement that reads tool results.** `restate_loaded_skills` reads
only `user` messages (`devpro.py:160`); one scanning every message passes every test. Fix: the
existing skill run adds a `terminal` call echoing a marker line for an unloaded skill, and asserts
that skill is not restated. *Source: architect W3.*

**D3 (Note).** No test checks a tool-call record's `duration_ms`, or `/skill`'s refusal where two
listed skills share a name; two parametrized test names no longer describe their cases. *Source:
architect N4, N5.*

### E — User-facing and model-facing text

**E1 (Medium). `/skill`'s output and refusal texts.** `load_skill` prints `devpro: <name>`, which
does not say the skill loaded; its refusal reads `'<name>' names no single skill a0lite lists: 0 carry
it`, prints `''` for an empty argument and does not separate an unknown name from a duplicate. Fix:
`devpro: loaded skill <name>`; for none, `no skill named '<name>' is listed`; for several,
`<n> listed skills are named '<name>'; none was loaded`; for an empty argument, `/skill takes a skill
name: /skill <name>`. *Source: tech-writer 2, 3.*

**E2 (Note). The guide's skill-loading sentence.** `devpro/definitions/skills/guide.py` `## a0lite`:
give an example name (`such as devpro-development`), say what "stays in force" means (restated after
each compaction; a skill read from its file falls out of force at the next), and wrap it as its
neighbors are wrapped. The requirements bullet's "nothing to initialize" now says nothing of what
a0lite records; name its records, and reflow the line. *Source: tech-writer 5–8.*

**E3 (Medium). The design reference gives an author nothing to write when a Becomes adds a link.**
`devpro/definitions/skills/development/design.py`: "A passage spells each link as its target does"
covers a link the target already holds; a link a **Becomes:** adds has no spelling in the target yet.
Fix: a passage writes each link relative to its target's directory, not the design file's.
*Source: prompt-engineer Warning.*

**E4 (Note). A CONVENTIONS leaf restates the SPEC matching rule.**
`PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-verified.md`, second
paragraph, restates `check-design`'s as-written matching from SPEC; keep only the project trap (a link
applied keeps the passage's spelling, `#fragment` included). *Source: prompt-engineer Note.*

**E5 (Note). Terms and causes.** "The a0lite capture" names two different things across
`the-a0lite-capture.md` and `the-skill.md`; `profiler.py:85` gives a missing a0lite trace one cause
(failed writes) where an entry that never loaded is another, unverified whether reachable.
*Source: prompt-engineer Notes.*

### F — Other notes, no fix required unless drafted

- `a0lite skill <name>` run outside any session prints success and loads nothing (python N5).
- Records still being written at `/reload` are lost without a message (python N1).
- A tool result over 8 MiB loses its record; the loss is named (python N3).
- An a0lite dispatch row with no recorded `SubagentStop` has no stated end (architect N3).
- `plancheck._pair_state` normalizes each passage twice (python N4, architect N6).

## Strengths

- The marker-driven restatement reads only `user` messages and only registry paths, and holds through
  repeated compactions; the retirement of the old hook was shown before it was removed.
- The child's id reuses a0lite's own `chat.new(id)`, avoiding the `--chat` dead end.
- `check-design`'s simplification deleted a resolution path rather than adding one.
- The TypeScript/Python stamp directories are held together by a test, and both sort before hashing.
- Recording-failure lines name the wrapper path and the OS error.

## Relationships for burndown grouping

- A1, A2, E2, E5: profiler/guide/README statements about what a0lite records — one text pass.
- A3, C1, C2, C3, B1, D1, D2, D3, E1: the a0lite entry and its tests — one code pass in
  `devpro.py` and `test_a0lite_entry.py`, with A3's leaf wording.
- E3, E4: the design reference and the delta-application convention — one model-facing text pass.
- F: notes; draft only where a fix is cheap and stated.
