# ACTIVE DESIGN

## Drafts

### Stale `test_devpro*` test-file references across the project documents and ROADMAP

`git grep -n 'test_devpro' -- PROJECT_DOCS ROADMAP.md` names three test files that no longer exist —
`tests/test_devpro.py`, `tests/test_devpro_install.py`, `tests/test_devpro_profiler.py` — at every
site the search returns: `PROJECT_DOCS/ARCHITECTURE/why-there-is-no-verification-verb.md:30,34`;
`PROJECT_DOCS/ARCHITECTURE/packaging.md:31`;
`PROJECT_DOCS/ARCHITECTURE/rendering/structural-rules.md:27,34`;
`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md:43` (the
`test_devpro_profiler.py` reference); `PROJECT_DOCS/CONVENTIONS/adding-definitions/clause-paragraphs.md:11`;
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md:6`;
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-sentence-two-resources-carry-is-one-text.md:13`
(the `test_devpro_profiler.py` reference); `ROADMAP.md:131` (the Maintenance
"Periodic load-bearing-ness pruning pass" ticket); `ROADMAP.md:187` (the Testing
"double-delivery check" ticket). Each of the three files is absent: `ls
tests/test_devpro.py tests/test_devpro_install.py tests/test_devpro_profiler.py` → all three absent.

Re-point every sentence to the test that now holds the case it names.
`PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/composed-text-is-never-rescanned.md:6` names
one test — `test_a_filled_value_carrying_a_hole_reaches_the_body_literally`, now
`tests/render/test_families.py:358` — a direct re-point, not a home to search for. For the rest,
`git grep -l 'test_devpro_install' -- tests devpro devtools` → nothing, so no case moved under a new
name to search for.

The `why-there-is-no-verification-verb.md` leaf names six properties its retired file held (lines
30-34); the render-property cases now live in six files under `tests/render/` — `test_frontmatter.py`
(frontmatter, the skill's directory, frontmatter-free extraction), `test_placeholders.py` (placeholder
filling), `test_render_refusals.py` (refusal), `test_families.py` (tuning-text resolution),
`test_prose.py` (the line cap), `test_structural_rules.py` (the structural rules) — and the install
and agents-file cases in `tests/install/` (`test_agents_file.py` among them) and
`tests/test_opencode_entry.py`. The homes exist and the retired name is in none of them (`git grep -l
'test_devpro' -- tests/render tests/install tests/test_opencode_entry.py` → nothing).

### A follow-up to a dispatched child renders one dispatch as two cards

A follow-up to an already-dispatched child writes a second dispatch acknowledgment naming the same child, and
`running_dispatches` opens one `Dispatch` per acknowledgment with no dedupe by id — the board draws one
dispatch as two identical cards, same name, session, model and hue, the hue keyed by id. Observed live: two
acknowledgments naming one child, drawn as the twin cards. The capture's landed design has a follow-up write
a `resume` record into the child's store instead of a second dispatch record, but stores written before that
producer ran carry double acknowledgments, and the reader reads records alone — so the fix is reader-side:
one dispatch per child id, the acknowledgments collapsed, and the hue rank counting children, not
acknowledgments.

### A child whose store never holds a closing record keeps its dispatch running indefinitely

`_ended` (`devpro/profiler/read.py`) ends a dispatch only where a closing record stands: the child's latest
idle with no background work running, or that idle standing as the store's last record. A child whose store
holds neither — its last record an ordinary tool call, no idle anywhere in it — is never ended, and its card
shows running on the board for a run that is over. Observed live: a coder child's store ending in a `shell`
record with no idle at all, its card stuck running on the agents column. The read reads records alone — no
clock, no liveness probe — so the open question is what ends an un-closed run: a close the capture writes
when the harness reports the child's exit, a documented read-side assumption, or something else a design
settles.
