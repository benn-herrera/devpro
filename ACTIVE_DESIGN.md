# The record reads true: the documents' citations and the board's running set

Every test-file citation in the project documents reaches the test that holds the case today — the
ARCHITECTURE leaves here, the CONVENTIONS leaves riding the plan — and the board's agents column
draws one card per running dispatch and stops drawing runs that are over, so the record an owner or
an agent reads, documents or board, states what is verified and what is running as it is.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## ARCHITECTURE delta

### [why-there-is-no-verification-verb](PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md)

**As it stands:**

```
`tests/test_devpro.py` holds the package's properties: each kind's frontmatter against literal
lines, a skill's directory — its two fields and a comment-bannered supporting file — against
literal output, every definition under `agents/` extracting frontmatter-free, placeholder filling
and refusal, tuning-text resolution, the line cap on every rendered definition but a supporting
file, and the structural rules (Rendering). `tests/test_devpro_install.py` holds the install and
agents-file cases.
```

**Becomes:**

```
The package's properties live with the cases that hold them: each kind's frontmatter against literal
lines, a skill's directory — its two fields and a comment-bannered supporting file — against literal
output, and every definition under `agents/` extracting frontmatter-free, in
`tests/render/test_frontmatter.py`; placeholder filling in `tests/render/test_placeholders.py`;
refusal in `tests/render/test_render_refusals.py`; tuning-text resolution in
`tests/render/test_families.py`; the line cap on every rendered definition but a supporting file in
`tests/render/test_prose.py`; and the structural rules (Rendering) in
`tests/render/test_structural_rules.py`. The install and agents-file cases live in `tests/install/`,
`tests/install/test_agents_file.py` among them.
```

### [packaging](PROJECT_DOCS/ARCHITECTURE/packaging.md)

**As it stands:**

```
which are their only function-level imports and the module-level-import house rule's one exception,
the five modules `tests/test_devpro.py` exempts by name.
```

**Becomes:**

```
which are their only function-level imports and the module-level-import house rule's one exception,
the five modules `tests/render/test_structural_rules.py`'s `test_every_import_is_at_module_level`
exempts by name.
```

### [structural-rules](PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md)

**As it stands:**

```
`tests/test_devpro.py` renders every definition twice, once as written and once with each `clauses`
constant, function and private constant standing as a sentinel, and fails on a paragraph or list
item that survives both in two rendered definitions: it was written out rather than taken from a
constant.
```

**Becomes:**

```
`tests/render/test_prose.py` renders every definition twice, once as written and once with each
`clauses` constant, function and private constant standing as a sentinel, and fails on a paragraph
or list item that survives both in two rendered definitions: it was written out rather than taken
from a constant.
```

**As it stands:**

```
`tests/test_devpro.py` runs two checks over every prompt, and fails on either.
```

**Becomes:**

```
`tests/render/test_prose.py` runs two checks over every prompt, and fails on either.
```

### [the-operational-context-stamp](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md)

**As it stands:**

```
and the tests pinning the schema and the record fields — `tests/test_devpro_profiler.py`'s among
them — move with them, the pinned expectation moving with its requirement.
```

**Becomes:**

```
and the tests pinning the schema and the record fields — `tests/profiler/test_capture.py`'s among
them — move with them, the pinned expectation moving with its requirement.
```

### [the-agents-column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

**As it stands:**

```
A dispatch whose closing record is absent is running; one with both is done, until under opencode a
resume record opens its next run.
```

**Becomes:**

```
A dispatch ends at the earliest close after its latest opening's `at` — the acknowledgment's or the
resume's. One whose closing record stands is done at it, until under opencode a resume record opens
its next run. A dispatch whose closing record is absent is running until, under opencode, the
dispatching session's own records hold — after that opening — an idle whose `background` count is
empty: the capture listed no outstanding background work of the session's there, so the run is over
however it ended.
```

## Code delta

### [the-agents-column](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md)

The code opens one `Dispatch` per record naming a `child_agent_id` — `_opened`
(`devpro/profiler/read.py`) appends a dispatch for every acknowledgment and builds the hue rank from
that history — against the leaf's statements that a dispatch is identified by the id the capture
records for the dispatched child and that the ordering reads the dispatch's first opening: a child
the capture acknowledged twice, a follow-up's second acknowledgment standing in a store written
before the resume-record capture, derives two running cards for one dispatch, identical in name,
session, model and hue. The fix collapses a child's acknowledgments to the one dispatch its id
names: keyed on the harness and the child id, as the derivation's existing episode maps are; the
earliest acknowledgment's `at` is the opening, ties kept in the read's order; the collapsed
dispatch's fields are the earliest acknowledgment's; and the hue rank counts dispatches, not
acknowledgments.
