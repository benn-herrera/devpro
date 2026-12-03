# Plan: the capture only appends

Design: [ACTIVE_DESIGN.md](ACTIVE_DESIGN.md). Each package cites the entries it implements by
their heading's anchor, and the package that implements a SPEC or ARCHITECTURE entry applies each
`**As it stands:**`/`**Becomes:**` pair verbatim. Each relative link in a Becomes is rebased from the
repository root, where the design sits, to the target leaf's directory. The design holds 16 pairs:
`just dev-check-design-deltas-applied` read `pairs: 16, landed: 0, pending: 16` while this plan was
drafted. The
plan's delta application is done when that run reports `landed: 16, pending: 0`. P5 is the package
whose done-line runs it.

**No test is added to the suite.** This binds every package, as
[the design's test entry](ACTIVE_DESIGN.md#no-test-is-added-to-the-suite) states it. No package adds
a test file, adds a test to an existing file, or rewrites a test to pin the changed behavior. Each
package's done-line includes `git diff --stat -- tests/ devtools/tests/` and
`git status --porcelain -- tests/ devtools/tests/`, and both must print nothing. Each code package
names the one-off probes its executor writes and runs under `.devpro-temp/`, and states what each
probe must show. Probes are never committed. No test pins any behavior this plan changes:
`git grep -n -i -E 'tokens|spend|transcript|SCHEMA_VERSION|profiler' -- tests devtools/tests`
answered nothing at `6e7e8421`, and `tests/profiler/test_profiler.py` holds one `assert True`.

**Run order.**

- **Group A runs concurrently:** P1, P3, P4, P5 and P6. Their files are disjoint:
  - P1 edits `devpro/profiler/pages/` and `devpro/profiler/view.html`, and adds one function to
    `devpro/profiler/values.py`;
  - P3 edits `devpro/harnesses/resources/opencode/profiler.ts`;
  - P4 edits `devpro/definitions/skills/profiler.py`;
  - P5 edits seven `PROJECT_DOCS/` leaves;
  - P6 edits `devpro/doccheck/ticketedit.py`.
- **P2 runs after P1 lands.** P2 and P1 share `devpro/profiler/values.py`. P2 deletes the
  `capture.py` functions that `pages/session.py` imports until P1 removes the import. P2 also
  retires the earliest-`at` stamp selection (`values.earliest_stamp`) that P1's probe replaces. P2
  may run while P3, P4, P5 or P6 is still running.
- **PR1 runs once P1 through P6 have landed**, then the burndown.
- **Concurrent commits.** Each package commits only its own paths and `ACTIVE_PLAN_STATUS.md`
  (`git commit -- <paths> ACTIVE_PLAN_STATUS.md`), and never commits the shared index whole.
- **Each done-line checks its own paths alone.** That way one package's half-done edit cannot fail
  another's run. The Python packages run `just format-python <their paths>`: black, isort and flake8
  over the named files alone. P3 runs `just _lint-typescript`, the shipped TypeScript program's
  check; no other package runs a recipe that installs `node_modules/` (`_js-deps`). P5 runs
  `just dev-check-links`. No done-line runs `just lint` or `just test`. Those are whole-tree runs, and
  the checkpoint gate makes them once, after the last code package lands.
- **The documents lead the code inside Group A.** Until P1, P2, P3 and P6 land, P5's applied leaves
  describe code those packages have not yet changed. This breakage is P5's, and P1, P2, P3 and P6
  resolve it.

**Gates.** The checkpoint gate is the one CONVENTIONS binds
([the gates](PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md#the-gates)): `just test`,
then `just lint`, then `just sweep-python`. The landing rule there governs the final gate run.

**Every package below:**

- **Verification is proportionate.** Reading the edited file is the default. The probes are the
  package's evidence, and they run once their package's edits stand. The done-line runs once, at the
  package's end.
- **The probe projects.** A probe stages its own project directory under `.devpro-temp/<id>-probe/`
  with an empty `.git/` directory inside it, so that `values.project_dir` resolves to it and not to
  this repository (`values.py`, `git_root`). A probe runs Python on the venv's interpreter,
  `.venv/bin/python -I`, with `PYTHONPATH` set to the repository root and `CLAUDE_PROJECT_DIR` set to
  the probe project. It runs TypeScript with `bun`.
- **A failing test** on behavior the package does not state it changes is reported, never edited
  to pass.
- **No agent edits the status table.** Scratch goes under `.devpro-temp/` only.
- **Removal is deletion.** Every site that serves a removed concern goes, its comments and
  docstrings included. A site survives only where the executor shows it serves something else.
- **Line numbers are at `6e7e8421`.** An earlier package may have moved them; the cited name is the
  locator.
- **Coder dispatches** go to `devpro:python-coder` for P1, P2, P4 and P6, and to
  `devpro:typescript-coder` for P3. P5's dispatch goes to `devpro:prompt-engineer`, whose seat the
  project documents are.
- **Every dispatch** opens its brief with `devpro-dispatch: <ID>`, sets `run_in_background: true`,
  and opens its description with `[<ID>] `.

**Measured costs.** None are measured for this draft: the run logs under `.devpro-temp/` record no
durations. Each executor reports the figure beside each run.

| Run | Cost |
| --- | --- |
| `just dev-check-design-deltas-applied`, `just dev-check-links`, `just dev-check-plan` | under 1s each (observed while drafting) |
| `just format-python <paths>`, `just _lint-typescript`, `just render`, `just render-diff` | unmeasured |
| the checkpoint gate: `just test`, `just lint`, `just sweep-python` | unmeasured |

## P1 The readers render without tokens, take the stamp in file order, and name SessionStart's model

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [Serving](ACTIVE_DESIGN.md#serving), the reader side of both pairs: the models a session's records
  name, and the stamp read from the store's first record in file order that carries either field;
- [The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp), the reader rule in
  its second pair, and the schema-6 pair's "no reader checks a record's `v`";
- [Wiring](ACTIVE_DESIGN.md#wiring), its reader half: no reader opens a transcript, and no token
  count is computed or shown.

It applies no pair; P5 applies them.

Scope:

- **`devpro/profiler/values.py`**: add one function that returns a session's stamp from the first
  record in list order carrying `plan` or `directives`. It returns that record's two fields, each
  omitted where the record omits it or holds `null`, and `{}` where no record carries either.
  `earliest_stamp` (:178-192) stays: `capture.py` still calls it, and P2 deletes it.
- **`devpro/profiler/pages/index.py`**: `_feed_entry` (:58) reads the stamp through the new function,
  and the `earliest_stamp` import (:6) goes. The module docstring's "the models its calls recorded"
  (:14) becomes "the models its records name".
- **`devpro/profiler/pages/session.py`**:
  - `session_data` (:601) reads the stamp through the new function. The `earliest_stamp` import
    (:54) goes, and the docstring's mention of it (:585) names the new function.
  - Deleted: the `..capture` import of `fill_context_tokens`, `spent_tokens` and
    `transcript_files` (:20); `_context_spend` (:525-540); the `spend` member of `TreeOptions`
    (:460) and `format_line`'s `spend` parameter, with its `spent_cells` (:490-497); the `new`,
    `cached` and `out` entries of `COLUMNS` (:421-423); `render_tree`'s `"spend"` (:551).
  - In `session_data`: the `fill_context_tokens` call (:593), the `spend` local (:600), the
    contexts' `"spent"` key (:614), the calls' `"ctxTokens"` key (:626), and the docstring's token
    sentence (:580-581).
- **`devpro/profiler/pages/presentation.py`**:
  - `models_in` (:160-168) also takes the `model` of a record whose `event` is `"SessionStart"`. An
    opencode idle record's `model` stays unread, as now. Its docstring says so.
  - In `LEGEND` (:42-44), two sentences go: "Next to the top of a context's bar are the tokens it
    spent over all its model calls, each of which sends the whole history again: new input, input
    read from the prompt cache (far cheaper), and output." and "Hover for the exact numbers."
- **`devpro/profiler/view.html`**, delete:
  - the `.spent` styling (:23);
  - the three token column widths in `.row, .thead`'s `grid-template-columns` (:29), leaving
    `8ch 7ch 66px minmax(0, 1fr)`;
  - `SEQ_SPENT_ROW` (:61) and the row height it selects (:221-222);
  - `spentTip` and `spentOf` (:77-80), and the helpers `tok`, `count` and `modelCalls` (:70-76),
    each one the deletions leave unused;
  - the bar's spent title and figures (:284-293);
  - the table header's three `new`, `cached` and `out` spans (:412), the compaction row's three
    matching empty spans (:416), and the call row's `spent` local (:423) and its three figure or
    placeholder spans (:431);
  - the call detail's `ctxTokens` line (:438).
- **The model per context.** `session_data` builds the session's models and each context's models
  from the calls alone (:608, :614). Make them carry the `SessionStart` records' models too. A
  `SessionStart` record has no `agent_id`, so its context is `main`.

Facts:

- `git grep -n -E 'fill_context_tokens|spent_tokens|transcript_files' -- devpro` answers
  `capture.py` and `pages/session.py:20, 535, 537, 581, 593` alone.
- `git grep -n -w earliest_stamp -- devpro` answers `capture.py:46, 490, 502`,
  `pages/index.py:6, 58`, `pages/session.py:54, 585, 601` and `values.py:178`.
- `git grep -n -w models_in -- devpro` answers `pages/index.py:7, 62`, `pages/presentation.py:160`
  and `pages/session.py:71, 608, 614`.
- The readers keep file order. `read.read_trace` (`read.py:30-40`) appends records in line order and
  skips a line that does not parse. `joined_session` (`read.py:77-103`) rebuilds the list in the same
  order.
- No reader checks `v`: `git grep -n -E '\["v"\]|get\("v"\)' -- devpro` answers nothing.

Probes:

- **`.devpro-temp/p1_probe.py`** stages `.devpro-temp/p1-probe/` with two stores under
  `.devpro-temp/p1-probe/.devpro-temp/.profiler-claude/`. It never writes to this repository's own
  stores. It reads the stores through `read.read_sessions`, `pages.index.traces_feed` and
  `pages.session.session_data`. With the probe project as its working directory, it runs
  `python -m devpro profiler tree --verbose`, then `python -m devpro profiler tree --format html`
  for `s6`.
  - `s6.jsonl` (schema 6) holds, in file order:
    1. a `PostToolUse` call record with no stamp;
    2. a `SessionStart` record with `model` `"m-start"`, `plan` `"Plan A"` and `directives`
       `"d-a"`, its `at` later than record 4's;
    3. one line that is not JSON;
    4. a `SessionStart` record with `source` `"compact"`, `model` `"m-compact"`, `plan`
       `"Plan B"` and `directives` `"d-b"`, its `at` the earliest in the file;
    5. a `PostToolUse` call record with no `model`.
  - `s5.jsonl` (schema 5) is a store as the current capture writes it: every record stamped, with
    `context_tokens`, `child_spend` and `spend` values.
  - The probe must show:
    - the feed entry for `s6` has `plan` `"Plan A"` and `directives` `"d-a"`, chosen in file order
      though record 4's `at` is earlier;
    - the entry's `models` are `["m-start", "m-compact"]`;
    - `session_data` for `s6` has the same `plan` and `directives`, the `main` context's `models`
      include `"m-start"`, no context carries a `spent` key, and no call carries a `ctxTokens` key;
    - the `s6` records number four, the non-JSON line skipped;
    - the tree's header line holds no `new`, `cached` or `out` column, and no line shows a token
      figure;
    - the `tree --format html` page for `s6` holds none of `spent`, `ctxTokens`, ` tok` or
      `new</span>`;
    - `s5` renders through the feed, the page data and the tree with no exception and no token
      figure.

Done-line:

- the probe above, showing each item;
- `just format-python devpro/profiler/values.py devpro/profiler/pages` (unmeasured);
- `git diff --stat -- tests/ devtools/tests/` and `git status --porcelain -- tests/ devtools/tests/`,
  both printing nothing.

## P2 The claude capture only appends: SessionStart stamps and names the model

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [Wiring](ACTIVE_DESIGN.md#wiring): one append per record, no read of the store, and no transcript
  opened;
- [The opencode capture](ACTIVE_DESIGN.md#the-opencode-capture), its *The model* pair's claude half:
  the `SessionStart` payload's `model` on that record, and none on a call record;
- [The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp), the claude
  writer: every `SessionStart` record is stamped, and no other record is. The schema-6 pair's field
  removals and `SCHEMA_VERSION` 6 also land here.

It applies no pair; P5 applies them.

**Precondition:** P1 has landed, and its probe showed the file-order stamp rule and the
`SessionStart` model read. This package's step 2 retires `earliest_stamp`, the mechanism P1's rule
replaced. Before step 2, `git grep -n -w earliest_stamp -- devpro` must answer `capture.py` and
`values.py` alone.

Scope, in two steps that run in this order:

- **Step 1: the replacements.** In `devpro/profiler/capture.py`:
  - `build_event_record` (:426-461) puts the payload's `model` on a `SessionStart` record where the
    payload carries a string one, and on no other event record.
  - `capture` (:530-554) stamps a record only when its event is `SessionStart`. It takes
    `directives.read_stamp(directory)`, writes `write_manifest` for it, and merges the fields into
    that record, each left out where absent, as now. Every other record carries neither key.
  - The append stays one `write()` of one line on the file opened with `"a"` (:546-547).
  - Then run probe A.
- **Step 2: the removals, after probe A shows step 1 working.**
  - In `devpro/profiler/capture.py`, delete:
    - `usage_by_tool_use`, `subagent_transcript`, `tool_use_facts`, `_assistant_message`,
      `_model_of`, `transcript_files`, `fill_context_tokens`, `spent_tokens` and `spent_by_child`
      (:137-301);
    - `stored_stamp` and `session_stamp` (:480-527);
    - in `build_record` (:370-405): `spent`, `child_spend`, `tokens`, the `**tool_use_facts(payload)`
      spread, and the "spend" comment (:380);
    - in `build_event_record`: `context_tokens`, `transcript`, and the `SubagentStop` branch's
      transcript read and `spend` (:450-452, :457);
    - the imports these leave unused.
  - In `devpro/profiler/values.py`:
    - `SCHEMA_VERSION` (:18) becomes 6;
    - delete `TRANSCRIPT_TAIL_BYTES` (:44), `STAMP_READ_RECORDS` and its comment (:52-57),
      `earliest_stamp` (:178-192) and `_without_jsonl` (:195-198).
  - In `devpro/profiler/directives.py`'s module docstring (:5-6), "Read on a capture's first record
    of a session (`read_stamp`), and on the opencode capture's `execute` hook — the same set" becomes
    "Read when a capture stamps a session-start record (`read_stamp`) — claude's on each
    `SessionStart`, and, in the plugin's TypeScript, the opencode capture's on a session's first
    record — the same set". The rest of the sentence stands.
  - `capture`'s comment at :548, "The verb refuses a child no store records, so the note follows
    the record's append.", goes. P6 deletes that refusal.
  - Then run probe B.

Facts:

- The hooks reference states: "Only `SessionStart` hooks can receive a `model` field, and Claude
  Code doesn't always include it." Its `source` values are `startup`, `resume`, `clear`, `compact`
  and `fork` (<https://code.claude.com/docs/en/hooks>, read while drafting). Read it again before
  wiring, by
  [A hook contract is read, not assumed](PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/a-hook-contract-is-read-not-assumed.md#a-hook-contract-is-read-not-assumed).
- Reference searches at `6e7e8421`, each `git grep -n -w <name> -- . ':!rendered' ':!ACTIVE_DESIGN.md'`:
  - `tool_use_facts`, `usage_by_tool_use`, `subagent_transcript`, `_assistant_message`, `_model_of`,
    `spent_by_child`, `stored_stamp`, `session_stamp`: `capture.py` alone.
  - `transcript_files`, `fill_context_tokens`, `spent_tokens`: `capture.py` and
    `pages/session.py`. P1 removes the `pages/session.py` sites.
  - `TRANSCRIPT_TAIL_BYTES`, `_without_jsonl`: `capture.py` and `values.py`.
  - `STAMP_READ_RECORDS`: `capture.py`, `values.py`, and a comment in `profiler.ts:528`, which P3
    deletes.
  - `earliest_stamp`: after P1, `capture.py` and `values.py` alone.
  - `SCHEMA_VERSION`: `values.py:18`, `capture.py:31, 384, 432`; `profiler.ts`'s own constant is P3's.

Probes:

- **Probe A, `.devpro-temp/p2_probe_a.py`,** stages `.devpro-temp/p2-probe/` holding an
  `ACTIVE_PLAN.md` whose first heading is `# Probe plan` and one `AGENTS.md`. It feeds
  `capture.capture("claude", <payload>)`, with each payload's `cwd` set to the probe project, these
  payloads in order:
  1. `SessionStart`, `source` `startup`, `model` `"m-1"`;
  2. `PostToolUse` for a `Bash` call;
  3. `SessionStart`, `source` `compact`, with no `model`.

  The store's lines must show:
  - line 1 carries `model` `"m-1"`, `plan` `"Probe plan"` and a `directives` digest;
  - line 2 carries neither `plan` nor `directives`;
  - line 3 carries `plan` and `directives` and no `model`;
  - `.devpro-temp/.profiler-directives/<digest>.json` exists in the probe project.

  Then the probe reads its own store through `read.read_sessions` and `pages.index.traces_feed`.
  The session's feed entry must show `plan` `"Probe plan"` and `models` `["m-1"]`.
- **Probe B, `.devpro-temp/p2_probe_b.py`,** after step 2, in the same probe project, for session
  `s-torn`, an id distinct from probe A's. It first writes `s-torn`'s store as `{"torn` with no
  newline. Then it feeds a `SessionStart`, a `PostToolUse` for an `Agent` call
  whose `tool_response` names an `agentId` and a `totalTokens`, and a `SubagentStop` whose
  `agent_transcript_path` names a file that does not exist. The store's lines must show:
  - the fragment stays as written, and the `SessionStart` record is appended onto it;
  - `read.read_trace` yields the two later records alone;
  - every record has `v` 6;
  - no record carries `context_tokens`, `tokens`, `child_spend`, `spend` or `transcript`;
  - the call record carries no `model`, `plan` or `directives`.

  `git grep -n -E 'transcript_path|agent_transcript_path|read_text\(file' -- devpro/profiler/capture.py`
  must answer nothing.

Done-line:

- probes A and B, showing each item;
- `just format-python devpro/profiler/capture.py devpro/profiler/values.py devpro/profiler/directives.py`
  (unmeasured);
- `git diff --stat -- tests/ devtools/tests/` and `git status --porcelain -- tests/ devtools/tests/`,
  both printing nothing.

## P3 The opencode capture only appends, and a stat marks the session's first record

Lifetime: shipped. Rating: expert.

Implements, from the design:

- [The opencode capture](ACTIVE_DESIGN.md#the-opencode-capture): the stat rule, no torn-tail
  repair, and "every key of its shape" except `plan` and `directives` after the first record;
- [Wiring](ACTIVE_DESIGN.md#wiring): one append per record and no read of the store;
- [The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp), the opencode
  writer and the schema-6 field removals.

It applies no pair; P5 applies them.

Scope, all in `devpro/harnesses/resources/opencode/profiler.ts`, in two steps that run in this order:

- **Step 1: the replacement.**
  - Before `append` (:898-904) writes a record, a stat of the session's store decides whether the
    record is the session's first: the store is absent, or its size is 0.
  - Only that record takes the stamp: `readStamp(root)` and `writeManifest`, as `sessionStamp` does
    on its fresh path (:821-837). Its `plan` and `directives` keys are written, `null` where absent.
  - Every other record has neither key, not even as `null`. `callRecord` (:386-430) and
    `eventRecord` (:443-466) stop taking a `Stamp`, and `append` adds the fields to the first record.
    The two call sites that pass one change with them: `recordFinished` (:918) and `reconcile`
    (:1048). `CallRecord`'s `plan` and `directives` fields (:381-382) leave the type, so a call
    record without them type-checks.
  - Then run probe A.
- **Step 2: the removals, after probe A shows step 1 working.** Delete:
  - `dropTornTail` and `TORN_TAIL_BYTES` (:862-895), and `append`'s call to it (:902);
  - `storeStamp` (:641-677), `STORE_HEAD_RECORDS` and `STORE_HEAD_BYTES` with their comment
    (:525-530), `stampOf` (:498), `sessionStamp` (:813-837) and `UNSTAMPED` (:839-840);
  - `child_spend`, `tokens` and `context_tokens` from `CallRecord` (:374-376) and `callRecord`
    (:415-417);
  - `context_tokens` and `transcript` from `eventRecord` (:458-459) and from its comment (:440);
  - the `node:fs` imports left unused (`renameSync`, `truncateSync`, `readSync`, `fstatSync`,
    `openSync` and `closeSync`, each where unused);
  - the header comment's repair clause (:17-20), the stamp section's comment (:492-497), and the
    record-shape comments that state every record carries the stamp (:356-357);
  - the clause "the verb validates the child by it" in the `execute.after` comment (:965). P6
    deletes that validation.

  `SCHEMA_VERSION` (:81) becomes 6. Then run probe B.

Facts:

- The capture registers four hooks and no session-start hook. `git grep -n -E 'ctx\.(tool|session)\.hook\(' -- devpro/harnesses/resources/opencode/profiler.ts`
  answers `execute.before`, `execute.after`, `model.request` and `experimental.idle`.
- The reader already skips a line that does not parse (`devpro/profiler/read.py:30-40`). Deleting
  `dropTornTail` therefore retires a mechanism whose job, the record lines staying readable, is
  already done by the reader.
- `git grep -n -E 'dropTornTail|TORN_TAIL_BYTES|storeStamp|STORE_HEAD_|stampOf|UNSTAMPED|sessionStamp' -- . ':!rendered'`
  answers `profiler.ts`, plus `values.py`'s `STAMP_READ_RECORDS` comment, which names
  `STORE_HEAD_BYTES` and which P2 deletes.

Probes:

- **The driver.** The probes drive the shipped module through a stand-in host. The pattern is the
  deleted scenario at `git show cfacc9d1^:tests/profiler/capture-scenario.ts` and its stub
  `git show cfacc9d1^:tests/opencode_plugin_stub.ts`, written fresh under `.devpro-temp/` and never
  restored to `tests/`. The stand-in host:
  - registers a `@opencode/plugin` stub with `Bun.plugin`;
  - imports `profiler.ts` dynamically;
  - calls `default.setup` with a context whose `location.project.directory` is
    `.devpro-temp/p3-probe/` and whose `tool.hook` and `session.hook` keep the callbacks;
  - fires the callbacks.
- **Probe A, `.devpro-temp/p3_probe_a.ts`,** fires `execute.before` and `execute.after` twice for
  session `ses_a`, then `experimental.idle` with an empty `background`. The `ses_a` store's lines
  must show:
  - line 1 holds the `plan` and `directives` keys;
  - lines 2 and 3 hold neither key;
  - every other key of the record's shape is present.
- **Probe B, `.devpro-temp/p3_probe_b.ts`,** after step 2. It stages a fresh project,
  `.devpro-temp/p3-probe-b/`, as the context's project directory; it does not reuse probe A's
  stores. It runs probe A's sequence for `ses_a`, then writes `{"torn` with no newline as the whole
  store of `ses_b` and fires two calls for `ses_b`. It must show:
  - every `ses_a` line has `v` 6, and none carries `child_spend`, `tokens`, `context_tokens` or
    `transcript`;
  - the `ses_b` store still begins with the fragment, its first record appended onto it;
  - no `*.torn-*` file stands in the store directory;
  - the `ses_b` record appended onto the fragment carries no `plan` or `directives`, because the
    stat found bytes;
  - `devpro/profiler/read.py`'s `read_trace`, run on the `ses_b` store, yields the second record
    alone.

Done-line:

- probes A and B, showing each item;
- `just _lint-typescript` (unmeasured), which checks the shipped TypeScript program, `profiler.ts`
  among it, against the host's declarations;
- `git diff --stat -- tests/ devtools/tests/` and `git status --porcelain -- tests/ devtools/tests/`,
  both printing nothing.

## P4 The profiler skill reports contexts by duration alone

Lifetime: shipped. Rating: mechanical.

Implements, from the design: [the Wiring code entry](ACTIVE_DESIGN.md#wiring-1).

Scope: **`devpro/definitions/skills/profiler.py`**, the Answer section.

- The bullet at :68 reads "for a claude session, the three most expensive contexts by duration with
  their tokens, read from". Delete " with their tokens", and keep the rest of the bullet as it
  stands.
- Delete the bullet at :72, "an opencode session records no token counts, so say so where those
  columns are blank;".

Facts: `git grep -n -i -E 'token|blank' -- devpro/definitions/skills/profiler.py` answers :68 and
:72 alone.

Probes: none. The rendered skill is the observable, and `just render` produces it.

Done-line:

- `just render` (unmeasured), then `just render-diff` (unmeasured). The pair for the profiler
  skill's `SKILL.md` must show the two edits and no other change to that file. Do not run
  `just retake-reference`.
- `just format-python devpro/definitions/skills/profiler.py` (unmeasured);
- `git diff --stat -- tests/ devtools/tests/` and `git status --porcelain -- tests/ devtools/tests/`,
  both printing nothing.

## P5 The contract documents take the design's pairs

Lifetime: persistent. Rating: mechanical.

Implements, from the design, every pair, 16 in all:

- [Shipped files](ACTIVE_DESIGN.md#shipped-files), three pairs, in
  `PROJECT_DOCS/SPEC/deployed-surfaces/shipped-files.md`;
- [edit-plan-ticket](ACTIVE_DESIGN.md#edit-plan-ticket), two pairs, in
  `PROJECT_DOCS/SPEC/dicing-and-checks/edit-plan-ticket.md`;
- [The dispatch note write](ACTIVE_DESIGN.md#the-dispatch-note-write), one pair, in
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`;
- [Wiring](ACTIVE_DESIGN.md#wiring), one pair, in
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md`;
- [The opencode capture](ACTIVE_DESIGN.md#the-opencode-capture), three pairs, in
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-opencode-capture.md`;
- [Serving](ACTIVE_DESIGN.md#serving), two pairs, in
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md`;
- [The operational-context stamp](ACTIVE_DESIGN.md#the-operational-context-stamp), four pairs, in
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md`.

Scope: those five ARCHITECTURE leaves and the two SPEC leaves.

- Each Becomes is applied verbatim. Its links are rebased from the repository root to the leaf's
  directory, in the `../../../PROJECT_DOCS/...` form the leaves already use.
- Two section headings change: the opencode leaf's `## The line's limits and the torn line` and
  `## Tokens and the model`. No link targets either anchor:
  `git grep -n -E 'torn-line|tokens-and-the-model' -- PROJECT_DOCS` answers nothing.

The applied leaves describe code that P1, P2, P3 and P6 land, as Run order states.

Done-line:

- `just dev-check-design-deltas-applied` reports `pairs: 16, landed: 16, pending: 0` (under 1s);
- `just dev-check-links` (under 1s);
- the doc-set search
  ([A delta application ends by searching the doc set](PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-delta-application-ends-by-searching-the-doc-set.md#a-delta-application-ends-by-searching-the-doc-set)):
  `git grep -n -i -E 'torn|truncat|rename.*aside|context tokens|token count|transcript|once per session|every record|no such dispatch|stores record' -- PROJECT_DOCS`,
  each hit read. A stale statement is reported, not edited.
- `git diff --stat -- tests/ devtools/tests/` and `git status --porcelain -- tests/ devtools/tests/`,
  both printing nothing.

## P6 The dispatch note write reads no store

Lifetime: shipped. Rating: mechanical.

Implements, from the design: the code side of [edit-plan-ticket](ACTIVE_DESIGN.md#edit-plan-ticket)
and [The dispatch note write](ACTIVE_DESIGN.md#the-dispatch-note-write). It applies no pair; P5
applies them.

The `--add-agent-id` check is deleted outright, as the two entries above state.

Scope: **`devpro/doccheck/ticketedit.py`** alone.

- Delete `_refuse_unknown_dispatch` (:284-290), `_dispatch_ids` (:293-296), the call to it in `run`
  (:130-131), and the `read_sessions` import (:21).
- Delete `run`'s docstring clause that refuses an identifier the stores do not record (:110-111).

Facts, from reference searches at `6e7e8421`:

- `git grep -n -w _refuse_unknown_dispatch` and `git grep -n -w _dispatch_ids` answer `ticketedit.py`
  alone.
- `git grep -n -w read_sessions -- . ':!rendered' ':!ACTIVE_*'` answers:
  - `devpro/dashboard/server.py:59, 233`;
  - `devpro/doccheck/ticketedit.py:21, 288`;
  - `devpro/profiler/pages/index.py:5, 24`;
  - `devpro/profiler/pages/session.py:33, 780`;
  - `devpro/profiler/read.py:136, 251, 307, 378`.

  Every caller outside `ticketedit.py` serves the profiler pages, and keeps it.
- `git grep -n 'no such dispatch'` answers `ticketedit.py:290` and the SPEC row P5 removes.
- The claude capture already writes its note through `apply_edit` (`capture.py:344-355`), which
  calls no store read. Only the verb's `run` path, which the opencode capture invokes, reads the
  stores.

Probes:

- **`.devpro-temp/p6_probe.py`** stages `.devpro-temp/p6-probe/` with no capture store at all. Its
  `ACTIVE_PLAN_STATUS.md` holds a `## Status` heading, the header row
  `| Package | State | Rating | Lifetime | Dispatch | Notes |`, its delimiter row, and a row `X1`. With the probe
  project as its working directory, it runs
  `python -m devpro edit-plan-ticket X1 --add-agent-id=a123`. It must show:
  - exit 0;
  - `X1`'s Dispatch cell reads `a123`;
  - no `.devpro-temp/.profiler-*` directory exists in the probe project, before or after the run.

Done-line:

- the probe above, showing each item;
- `just format-python devpro/doccheck/ticketedit.py` (unmeasured);
- `git diff --stat -- tests/ devtools/tests/` and `git status --porcelain -- tests/ devtools/tests/`,
  both printing nothing.

## PR1 Post-plan review

Lifetime: persistent. Rating: expert.

The post-plan review of this plan's changes, under the `development` skill's post-plan review
reference. The reviewers are the post-plan reviewers for the domains changed:

- `devpro:python-coder`: the capture, readers and pages in `devpro/profiler/`, `edit-plan-ticket`'s
  `devpro/doccheck/ticketedit.py`, and the skill text;
- `devpro:typescript-coder`: `profiler.ts`;
- `devpro:architect`: the append-only boundary between writers and readers, and the project
  documents' claims about the code;
- `devpro:prompt-engineer`: the applied leaves and the profiler skill's text, which are
  model-facing.

**Dispatchable once P1 through P6 have landed.** The review's `git diff` base is `6e7e8421`. Each
reviewer's dispatch carries `devpro-dispatch: PR1` and a description opening `[PR1] `. The review
lands in the commit that adds `ACTIVE_PLAN_REVIEW.md`.

Done-line: `just dev-check-links` (under 1s); `just dev-check-plan` (under 1s).

## Post-plan burndown

### PB1 Post-plan burndown: draft the items

Drafted from `ACTIVE_PLAN_REVIEW.md` once the post-plan review lands.
