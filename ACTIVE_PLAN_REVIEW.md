# Post-plan review: the capture only appends

Reviewers: `devpro:python-coder`, `devpro:typescript-coder`, `devpro:architect`,
`devpro:prompt-engineer`, each given the design and the project documents, not the plan, over
`git diff 6e7e8421..HEAD`. Their reviews: `.devpro-temp/PR1-python.md`,
`.devpro-temp/PR1-typescript.md`, `.devpro-temp/PR1-architect.md`, `.devpro-temp/pr1-prompt.md`.

What holds, by all four: neither capture reads a store's content, opens a transcript or repairs a
line; opencode's one store access is the declared stat; readers skip an unparseable line and take
the stamp in file order; every design pair landed verbatim; no removed symbol is referenced
anywhere; no stale spend, token, transcript, torn or `no such dispatch` claim survives in the docs.
Missing tests are not findings: the design adds none.

## Findings, by root cause

### R1 — Claude's session-start record omits an empty stamp (critical)

Sources: architect (critical), python (critical, reproduced), prompt-engineer (M1).

`devpro/profiler/capture.py:304-307`: where a project has no plan and no directive files when a
claude `SessionStart` fires, the record carries neither `plan` nor `directives`. The reader takes the
first record carrying either key, so it skips that record and takes a later resume's or compaction's
stamp — reproduced: a plan created between startup and resume reads as the session's. This breaks
SPEC `shipped-files.md` ("the session's is the first it holds") and the stamp leaf's "every
`SessionStart` record carries a stamp" (`the-operational-context-stamp.md:28`). Opencode writes both
keys as `null` on its first record and is not affected, so the two captures disagree.

Fix: every claude session-start record writes both keys, `null` where absent, as opencode's does;
the stamp leaf's sentence says so.

### R2 — A failed stamp step loses the record (warning)

Sources: typescript (W1, reproduced), python (note), architect (note).

The stamp read and manifest write run before the record's write, unguarded, in both captures.
Opencode (`profiler.ts:749-753`): a failure loses the record before the store exists; since "first
record" means the store is absent or empty, every later record takes the same failing path and the
whole session records nothing, silently (the hook swallows the error). Reproduced with a file
standing where `.devpro-temp/.profiler-directives/` should be. Claude: a failure loses the
`SessionStart` record, which is now the only home of the session's model.

Fix: the stamp step is guarded on its own; on failure the record is written without the stamp and
the error goes to the capture's debug log.

### R3 — The plan title is not clipped or masked (note)

Sources: python (note), architect (note).

A session-start record's `plan` is neither clipped nor masked as a record's other names are, so a
start record can exceed `LINE_LIMIT`.

Fix: clip and mask the plan title as other names are.

### R4 — Text the change left untrue or loose (warning / low)

Sources: python (W, notes), typescript (W2, N1, N2), architect (W), prompt-engineer (M2, L1–L6).

- `devpro/doccheck/ticketedit.py:166`: `apply_edit`'s "the caller vouches that it names a dispatch" —
  nothing checks it now; SPEC says the id is appended whether or not any record names it.
- `devpro/profiler/view.html:67`: says a session's models come from its calls.
- `profiler.ts:334-335`, `:410-411`: say every record carries the same keys.
- `profiler.ts`: `writeManifest`'s `pairs.length === 0` branch is unreachable; `type Stamp` sits
  under the call-record comment.
- `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-code-belongs-to-devpro.md:9-10`: names a
  "count format" in `presentation.py`; `format_count` is deleted.
- `the-operational-context-stamp.md`: when the stamp is written is stated at lines 5, 22, 26 and how
  it is read at 34, 48, 53, with wording already drifting between copies — one statement each.
- Profiler skill (`devpro/definitions/skills/profiler.py`): "most expensive … by duration" and the
  description's offer of cost carry token-era wording (L1, L2).
- The claude model rule sits in the opencode leaf (L3); SPEC's `null` condition is narrower than the
  code's (L4); the torn-line rule is restated in the opencode leaf (L5); Wiring carries a rationale
  sentence (L6) — details in `.devpro-temp/pr1-prompt.md`.

### R5 — Two ways of computing a session's models (note)

Source: python (note).

The index and the session page compute a session's models separately and can list them in
different orders.

Fix: one function computes them; both read it.

## Needs the owner

- The profiler skill's Answer limits the contexts line to "for a claude session" (`profiler.py:68`).
  The limit existed because only claude had token counts; with contexts reported by duration, an
  opencode session gets no contexts line. Whether to drop the qualifier is the owner's call; the
  design keeps it.
