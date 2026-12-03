# The capture only appends

Operators who run Claude Code or opencode with the devpro profiler get a capture whose cost per
tool call stays flat however long the session runs: a capture hook appends each record and reads
nothing of the store, the dispatch note it writes included, opens no transcript and mends no torn line, and a session's
operational-context stamp is written at each session start — claude's every `SessionStart`,
opencode's first record — and read from the first record in the store's file order that carries
one. The
profiler's text tree and pages render from the stores' records alone: no token count is recorded or
shown, and a claude session names the model its start reported, a dispatched child's model and a
mid-session model switch going unrecorded. The store's format changes permanently with it; a reader
written before the change is owed no reading of a store written after it.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The
summary text is not to be consistency checked. The design is authoritative.

## SPEC delta

### [Shipped files](PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md)

**As it stands:**

```
and the `profiler` skill, which renders a session's recorded activity — its skill, agent and tool calls
with timings and token costs — as text, as a self-contained HTML page, or served over HTTP: the
```

**Becomes:**

```
and the `profiler` skill, which renders a session's recorded activity — its skill, agent and tool calls
with timings — as text, as a self-contained HTML page, or served over HTTP: the
```

**As it stands:**

```
holding no child session records at all. Every session's records carry its operational context,
taken once at its start: the plan it worked under and a digest of the directives in force. The index
```

**Becomes:**

```
holding no child session records at all. Every session's store carries its operational context,
taken when the session starts: the plan it worked under and a digest of the directives in force;
where the store holds several, the session's is the first it holds. The index
```

**As it stands:**

```
A call's record names the model that made it where its harness states it: the index names the models a session's
calls recorded, and a session's page names them for the session, for each context and for each
call, showing none where no record names one.
```

**Becomes:**

```
A session's records name its models where its harness states them. Under opencode each call names
the model that made it. Under claude the session's start names the model the session started on,
where claude states one, and a claude call names none; two models go unrecorded — a dispatched
claude agent's, since it has no start of its own, and one switched to mid-session. The index names
the models a session's records name, and a session's page names them for the session, for each
context and for each call, showing none where no record names one.
```

### [edit-plan-ticket](PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md)

**As it stands:**

```
- `--add-agent-id=<id>`: where the row's `Dispatch` cell already carries `<id>`, the cell is
  unchanged; where it does not, the id is appended, the cell's ids separated by single spaces. An
  identifier no record of the activity capture's stores records is refused. A row's Dispatch cell
  is written by the verb and by no session's hand.
```

**Becomes:**

```
- `--add-agent-id=<id>`: where the row's `Dispatch` cell already carries `<id>`, the cell is
  unchanged; where it does not, the id is appended, the cell's ids separated by single spaces. The
  verb reads none of the activity capture's stores, so an id is appended whether or not any record
  names it. A row's Dispatch cell is written by the verb and by no session's hand.
```

**As it stands:**

```
| `<word>` is neither rating word | stderr | `not a rating: <word>` | 1 |
| `<id>` names no dispatch the stores record | stderr | `no such dispatch: <id>` | 1 |
| an option writes a column the status table has none of | stderr | `the status table has no <Column> column: the row holds no such cell` | 1 |
```

**Becomes:**

```
| `<word>` is neither rating word | stderr | `not a rating: <word>` | 1 |
| an option writes a column the status table has none of | stderr | `the status table has no <Column> column: the row holds no such cell` | 1 |
```

## ARCHITECTURE delta

### [The dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

**As it stands:**

```
the line names `design`, `plan` or `no-doc-or-ticket`, nothing is written to the table. The verb judges the target: a target no row holds is its refusal. A failure —
```

**Becomes:**

```
the line names `design`, `plan` or `no-doc-or-ticket`, nothing is written to the table. The note
write reads no store, under either capture: the capture writing it has just appended a record
naming the child, so nothing checks that the stores record the child. The verb judges the target:
a target no row holds is its refusal. A failure —
```

### [Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md)

**As it stands:**

```
and gitignores (a mage or user-level install prepares neither; The scratch directory, Renders and
copies). The
wrapper's `capture` and `report` subcommands
```

**Becomes:**

```
and gitignores (a mage or user-level install prepares neither; The scratch directory, Renders and
copies). A capture hook runs on every tool call of every session and every dispatched agent, so its
cost is paid at the harness's busiest rate and must not grow with the session. A capture hook only
appends: claude's and opencode's alike write each record as one `write()` on the store opened for
append, and read nothing of the store — no head, no tail, no repair — and none opens a transcript.
The readers only read: they parse a store line by line and skip a line that does not parse, so a
write a killed process left torn costs that line, and a record appended onto it, and nothing more.
No hook mends a store, since a repair that rewrites earlier writes from inside the writer mixes the
writer's concern with the reader's. No reader opens a transcript either: `tree` and the profiler's
pages render from the stores' records alone, so no token count — a context's spend, a dispatched
child's, or a call's `context_tokens` — is recorded, computed or shown. The
wrapper's `capture` and `report` subcommands
```

### [The opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md)

**As it stands:**

```
Beside the hooks' payloads the capture reads the two facts the stamp records — the plan's title and
the directives state ([The operational-context stamp](the-operational-context-stamp.md)) — and the
digest's manifest is written under `.devpro-temp/.profiler-directives/`, which is not a store and
no reader of the stores reads as one.
```

**Becomes:**

```
On a session's first record, and on no later one, the capture reads beside the hooks' payloads the
two facts the stamp records — the plan's title and the directives state
([The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md#the-operational-context-stamp))
— and writes the digest's manifest under `.devpro-temp/.profiler-directives/`, which is not a store
and no reader of the stores reads as one. The capture registers no session-start hook — its hooks
are `execute.before`, `execute.after`, `model.request` and `experimental.idle` — so it knows a
record is the session's first by a stat of the store before the append: the record appended to a
store that does not exist or holds no byte is the session's first. The stat reads no content, and
the append reads nothing of the store. A record carries every key of its shape, `null` where
the hook supplies no value, with one exception: a record appended to a store the stat finds holding
bytes drops the `plan` and `directives` keys, neither of them written even as `null`.
```

**As it stands:**

```
## The line's limits and the torn line

One line holds one record, and the limits that keep it so are `devpro/profiler/values.py`'s:
`NAME_LIMIT`, `ARGS_LIMIT` and `RESULT_LIMIT` clip a field's text as the Python capture clips it, and
`LINE_LIMIT` bounds the written line in bytes, `name` and `session` clipped at the root before
`result` and `args` gives way. A line a killed process left torn would fuse the next record onto it,
so an append finds the last newline in the file's tail and truncates to it, renaming the whole store
aside where the file holds no newline at all. The Python capture has no such repair: it appends as it
stands, and its reader skips the torn line.
```

**Becomes:**

```
## The line's limits

One line holds one record, and the limits that keep it so are `devpro/profiler/values.py`'s:
`NAME_LIMIT`, `ARGS_LIMIT` and `RESULT_LIMIT` clip a field's text as the Python capture clips it, and
`LINE_LIMIT` bounds the written line in bytes, `name` and `session` clipped at the root before
`result` and `args` gives way. The capture appends each line as one write and mends nothing it finds
in the store, as the Python capture does
([Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)): a line a killed process left
torn, and a record appended onto it, are lines the reader skips.
```

**As it stands:**

```
## Tokens and the model

An opencode record carries no token counts, so the tree's token columns are blank for
its sessions; claude's counts and each claude call's `model` come from its own transcripts under
`~/.claude/projects/`, which is claude's data, not a source the install configures — the model is
that of the assistant message holding the call's tool use, the entry the capture reads the call's
context tokens from, and is recorded at capture alone. A non-dispatch record's `model` names the
```

**Becomes:**

```
## The model

No record carries a token count, opencode's or claude's, and no capture or reader opens claude's
transcripts ([Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring)). A claude
session's model is the `model` its `SessionStart` payload names, kept on that event record where
Claude Code sends one — the one claude hook payload that carries a model — so a claude call record
names no model. Two limits are accepted: a dispatched claude agent, which gets no `SessionStart` of
its own, has no model recorded, and a model switched to mid-session is not recorded, a switch
firing no `SessionStart`. A non-dispatch opencode record's `model` names the
```

### [Serving](PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md)

**As it stands:**

```
session id, the models its calls recorded, record count, the count of the dispatched agents it
```

**Becomes:**

```
session id, the models its records name, record count, the count of the dispatched agents it
```

**As it stands:**

```
The page names the models its calls recorded: the session's in
its header line, each context's in its lifeline's header where that header holds it alone, and each
call's in its detail — a context or a call showing none where it recorded none, and a count where a
context recorded several —
and the header line names beside the session's models the plan's title and the directives digest,
where the records carry them and nothing where they do not.
```

**Becomes:**

```
The page names the models its records name — an opencode call's own, and a claude session's from
its `SessionStart` records
([the opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-model)):
the session's in its header line, each context's in its lifeline's header where that header holds
it alone, and each call's in its detail — a context or a call showing none where it recorded none,
and a count where a context recorded several —
and the header line names beside the session's models the plan's title and the directives digest,
where the store's first record in file order carrying either holds them, and nothing where no
record carries either.
```

### [The operational-context stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md)

**As it stands:**

```
Every record a capture writes carries the session's operational context, so the render can answer
what happened under what plan and which directives — the before-and-after comparison an agent or
skill tuning is judged by. The stamp is two fields on the record, `plan` and `directives`, taken
once per session: `plan` the active plan's title, the first level-1 heading of the project's
```

**Becomes:**

```
A session's store carries the session's operational context, so the render can answer what
happened under what plan and which directives — the before-and-after comparison an agent or skill
tuning is judged by. The stamp is two fields on a session-start record, `plan` and `directives`, taken
at each session start: `plan` the active plan's title, the first level-1 heading of the project's
```

**As it stands:**

```
set whatever stands at the session's start, so the digest fingerprints state and not install history. A
```

**Becomes:**

```
set whatever stands when the stamp is taken, so the digest fingerprints state and not install history. A
```

**As it stands:**

```
The stamp is taken once, and copied wholesale: where the session's store already holds a stamped
record, the stamp is that record's — the record whose `at` is earliest — taken whole, both fields as it
states them, and copied onto the record being written, so a field the record lacks is never filled in
later and a plan that arrives mid-session reaches no later record. A store holding records and no
stamped record was written before the stamp, and is a legacy store: it stays unstamped, its later
records carrying the absent rendering above and never a fresh stamp taken beside the records it
already holds. Only a store holding no record yet takes the project's state fresh. A digest's per-file
digests stand in `.devpro-temp/.profiler-directives/<digest>.json`, written on every path — on a fresh
stamp from the files as they stand, and on a copied one from the files as they stand then, where no
manifest for the store's digest stands — so a digest's file list is recoverable and two digests'
difference is answerable, and such a manifest may postdate the digest it is keyed by, its per-file
digests naming files that have moved since. The directory is not a store, and no reader of the stores
reads it as one. A store's stamp is read within a bounded window at the store's beginning, where its
earliest records sit: the first stamped record the window holds governs, and a window ended with no
stamped record in it is a store written before the stamp, never one to stamp fresh beside its records —
so the read costs no full parse of the store on any path that writes a record. The session's start
binds no field of its own: the store's earliest `at` is the session's start, and the stamp gives it no
second home.
```

**Becomes:**

```
The stamp is computed and written at each session start, on a session-start record: under claude a
`SessionStart` record, and under opencode, whose capture has no session-start event, the record
whose append a stat finds the store absent or empty for
([the opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-capture-and-the-hook-surface)).
The capture writing a session-start record takes the project's state, and writes both fields on
that record. No capture reads the store's content to learn whether its record is one. Under claude
every `SessionStart` record carries a stamp — startup, resume and compaction alike — taken whatever
the store holds, so a store may hold several.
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
```

**As it stands:**

```
The records are schema 5: `SCHEMA_VERSION` in `devpro/profiler/values.py` and the opencode
capture's own constant move together, and the tests pinning the schema and the record fields —
`tests/profiler/test_capture.py`'s among them — move with them, the pinned expectation moving with
its requirement. The stamp rides the page data both carriers render, read off the records at the
same render that reads everything else: `tree --format html`'s page and the dashboard's session
```

**Becomes:**

```
The records are schema 6: `SCHEMA_VERSION` in `devpro/profiler/values.py` and the opencode
capture's own constant move together. Schema 6 drops `child_spend`, `spend`, `tokens`, `context_tokens` and `transcript`
from every record, `plan` and `directives` from every record but a session-start one, and `model`
from a claude call record ([Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md#wiring);
[the opencode capture](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md#the-model)).
The readers take the stamp from the first record in file order carrying either field and carry no reading of
the form in which every record holds a copy of the stamp. No reader checks a record's `v`: a schema-5 store shows whatever the
schema-6 readers read from it, with no compatibility code and no refusal. A reader written before
the change is owed no reading of a store written after it: nothing makes it fail, and where it does
fail, no compatibility path answers that. The
stamp rides the page data both carriers render, read off that first stamped record at
the same render that reads everything else: `tree --format html`'s page and the dashboard's session
```

## Code delta

### [Wiring](PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md)

A fix. The `profiler` skill's text, in `devpro/definitions/skills/profiler.py`'s Answer section,
tells the model to report each of a claude session's three most expensive contexts "with their
tokens", and to say an opencode session's token columns are blank. Under Wiring as this design
makes it, no token count is recorded, computed or shown, so the skill asks for a figure the tree no
longer draws. Both instructions go: the contexts are reported by duration alone, and the opencode
line is removed. The leaf stays as the ARCHITECTURE delta above makes it.

### No test is added to the suite

The work this design drives adds no test to the repository's test suite: no new test file, no new
test in an existing file, and no existing test rewritten to pin the changed behavior. To confirm the
change works as it is made, the executing agent writes one-off tests and probes under
`.devpro-temp/`, runs them, and leaves them untracked.
