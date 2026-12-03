# The operational-context stamp

A session's store carries the session's operational context, so the render can answer what
happened under what plan and which directives — the before-and-after comparison an agent or skill
tuning is judged by. The stamp is two fields on a session-start record, `plan` and `directives`, taken
at each session start: `plan` the active plan's title, the first level-1 heading of the project's
`ACTIVE_PLAN.md`, or of `ACTIVE_PLAN/entry-point.md` where the plan is diced; `directives` a digest
of the directives in force — every file beneath each of the project's harness directories, `.claude/`,
`.opencode/` and `devpro/`, that carries an installed banner or an ownership marker (Installed tree),
walked whole whatever harness the session runs on, together with the project root's `AGENTS.md` — the
set whatever stands when the stamp is taken, so the digest fingerprints state and not install history. A
`CLAUDE.md` beside it that names it is a redirect and carries no directive of its own, and the digest
omits it. The digest is sha256 over the sorted `(path, digest)` pairs, each file's digest sha256 of its
bytes, every path project-relative; the pairs are hashed as compact JSON with the non-ASCII text in
their paths and digests written as UTF-8 bytes, not escaped, so the two captures hash one byte string.
A file link is followed — a symlink is hashed as the file it points at — and a directory link is not
entered, so the walk cannot leave a harness directory or cycle. A field the project
gives the capture nothing for — no active plan, no file carrying a banner or marker — is `null` on a session-start record under either capture, as it is where the stamp step fails, so a
session-start record always carries both fields and governs the reader's choice.

Under claude the session-start record is a `SessionStart` record; under opencode, whose capture has no
session-start event, it is the record whose append a stat finds the store absent or empty for
([the opencode capture](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-capture-and-the-hook-surface)).
No capture reads the store's content to learn whether its record is one. Under claude
every `SessionStart` record carries a stamp — startup, resume and compaction alike — taken whatever
the store holds, so a store may hold several.

The manifest write each capture guards on its own side is one rule's two forms — no digest, no
manifest: the Python capture's writes none where the stamp's per-file digests are empty
(`devpro/profiler/directives.py:133-134`), the plugin's TypeScript's where the stamp's `directives`
is null (`devpro/harnesses/resources/opencode/profiler.ts:715`) — a digest's absence the same `null`
a session-start record carries under either capture.

No other record carries or copies a stamp. A digest's per-file digests stand in
`.devpro-temp/.profiler-directives/<digest>.json`, written with each stamped record from the files
the digest was taken from and with no other record, so a digest's file list is recoverable and two
digests' difference is answerable. The directory is not a store, and no reader of the stores reads
it as one. A reader takes a session's stamp from the first record in the store's file order that
carries `plan` or `directives`, and from no later one: a stamp a resume or compaction wrote, and a
plan or directive changed mid-session, therefore reach no reader where an earlier stamped record
stands, and a claude tool-call record
that an async hook lands before its session's `SessionStart` record leaves the stamp unchanged. A
field that record leaves out, or holds as `null`, is a field the session has no stamp for; a store
with no such record is a session with no stamp. The session's start binds no field of its own: the
store's earliest `at` is the session's start, and the stamp gives it no second home.

The records are schema 6: `SCHEMA_VERSION` in `devpro/profiler/values.py` and the opencode
capture's own constant move together. Schema 6 drops `child_spend`, `spend`, `tokens`, `context_tokens` and `transcript`
from every record, `plan` and `directives` from every record but a session-start one, and `model`
from a claude call record ([Wiring](../../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)).
The readers carry no reading of the form in which every record holds a copy of the stamp. No reader checks a record's `v`: a schema-5 store shows whatever the
schema-6 readers read from it, with no compatibility code and no refusal. A reader written before
the change is owed no reading of a store written after it: nothing makes it fail, and where it does
fail, no compatibility path answers that. The
stamp rides the page data both carriers render, read off that first stamped record at
the same render that reads everything else: `tree --format html`'s page and the dashboard's session
page
name the session's plan and digest alike, so the served page and the rendered one stay the same
page. A session captured before the stamp carries neither field — it renders unstamped, takes no
part in a before-and-after partition, and no association is inferred for it: the sessions are the
only observers of directive state, and a partition the records do not state is not drawn.
