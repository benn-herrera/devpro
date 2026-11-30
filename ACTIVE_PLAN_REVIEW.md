# Agent tracking refactor — post-plan review

Scope: the work from `72ac86ee` to `fd58395d`, judged against the project documents and
`ACTIVE_DESIGN.md`. The reviewers were the Python, TypeScript, web, architect and prompt-engineer
seats. `devpro:tech-writer` was not dispatched: no package in this plan changed a README or a
human-facing guide. The `README.md` commits in the range (`59532a06`, `ea3b0e61`) came from separate
work. Every finding below cites its file and line. A finding marked *verified* was checked against
the code by the dispatching session. Its seats are the reviewers who reported it.

Already in `ROADMAP.md`, not repeated here: `capture.py` importing `ticketedit`'s private
exceptions; the status table's notes moving to a `Notes` column.

## Decisions for the owner

1. **Do session State writes go through the verb?**
   - The development skill has the session edit status-table rows by hand (*Dispatch*).
   - The capture now writes the same file through `edit-plan-ticket` under its lock, and a hand edit
     skips that lock.
   - The verb cannot add a row, so a package added mid-plan gets its row by hand. P6b's row was added
     that way in this plan.
   - Options:
     - route every State change through `edit-plan-ticket --set-state/--note`, and give the verb a way
       to add a row;
     - or cut `--set-state` and `--note` as unused.
   - Seats: architect W5, prompt-engineer F2.
2. **Palette size.**
   - SPEC `kanban/the-agents-column.md` and the design say "sixteen hues", distinct among running
     dispatches.
   - The web seat's measurements suggest sixteen colors that are told apart on a 9 px dot, in both
     modes and clear of `--accent`, may not exist, and that a smaller palette of about 10–12 may be
     needed.
   - Reordering the palette alone fixes the case seen live, two consecutive dispatches in near-identical
     pinks. It does not fix the non-adjacent near-duplicates (E1).
3. **A browser test target.**
   - Nothing runs `board.js`, so the board's dots and header dots are unverified in any browser
     engine.
   - The only test of them pins source text (F2).
   - Options: add a browser target (e.g. Playwright) to the `justfile`, or accept the gap.
   - Seats: web F5 / Blockers, Python W9.
4. **Which status table does `check-plan <plan>` read for a named plan?**
   - SPEC `dicing-and-checks/check-plan.md` defines the status document only for the no-argument case.
   - Proposed statement:
     - the root's `ACTIVE_PLAN_STATUS.md` where the named plan is the active plan, in either form;
     - `<topic>_PLAN_STATUS.md` beside a parked `<topic>_PLAN.md`;
     - otherwise none.
   - This is a SPEC change. Seats: architect W3, Python W7, prompt-engineer F18.
5. **Does every brief carry the header line?**
   - The skill says every dispatched brief opens with `devpro-dispatch: <target>`.
   - A dispatch outside the plan, such as a survey, a cold read or an ad-hoc review, has no legal
     target.
   - Proposed: only a brief dispatched under a package, or attending the whole design or plan, carries
     the line.
   - Seat: prompt-engineer F9.

## A. `edit-plan-ticket` correctness — `devpro/doccheck/ticketedit.py`

- **A1 (Critical, verified). The lock does not serialize overlapping runs.**
  - `_locked` (`:184-199`) `os.remove`s the lockfile on exit. Sequence:
    1. A holds the lock on inode 1, and B blocks on inode 1.
    2. A unlinks the file and releases it, so B holds the unlinked inode 1.
    3. C creates inode 2 and locks it at once.
    4. B and C now both read, modify and replace the status document, and one Dispatch id is lost
       without any message.
  - Three overlapping launches are enough; a review fan-out does it. This breaks SPEC
    `edit-plan-ticket.md`'s "overlapping invocations serialize".
  - Fix that keeps SPEC: after `flock`, compare `os.fstat(fd).st_ino` with `os.stat(lock).st_ino`, and
    retry when they differ or the path is gone. Remove the lockfile on exit only while it is still
    this run's inode.
  - Test that fails today: N ≥ 4 concurrent `--add-agent-id` runs with distinct recorded ids leave all
    N in the cell.
  - Seats: architect C2, Python C1.
- **A2 (Critical, verified). The row rewrite assumes a column order and row shape the reader does not.**
  - `:160` requires `found[0] == package`, so any table whose Package column is not first is
    refused. SPEC says other columns are free.
  - `_row_line` (`:274-284`) re-splits the row with its own `_PIPE` and writes `parts[1 + k]`. That
    assumes a leading `|`, which `planform._cells` (`planform.py:281`) does not require. On a row
    without one, `--set-state` overwrites the Rating cell and exits 0.
  - Fix:
    - locate cells by span using planform's own cell splitter;
    - index them by the header's columns;
    - delete `_PIPE`;
    - one header-to-column function in planform, shared by the verb and `_packages`.
  - Tests: a table with Package not first; a row with no leading pipe.
  - Seats: architect C3, Python C2/W1/W3.
- **A3 (Critical). A diced plan with no status document always refuses.**
  - `apply_edit` (`:145-160`) locks and re-reads only `held`, the plan's `entry-point.md`.
  - A table in a leaf fails `table.path != held` and is refused as "no such package".
  - Fix: lock and rewrite `row.path`, the file the reader says holds the row.
  - Test: a diced plan whose status table is in a leaf.
  - Seat: Python C3.
- **A4 (Warning). `--set-state` on a cell with no state word exits 0 and prints `edited`.**
  - Where: `:256-257`, `:116`.
  - Fix: refuse, and add the refusal to SPEC's exit table.
  - Two refusals the code already makes are also missing from that table: `:229` (no State/Dispatch
    column) and `:279` (row not the table's own).
  - Seats: architect W4, Python W2.
- **A5 (Warning). `ticketedit` imports planform's private `_STATE`, `_opening_word` and
  `_status_table` (`:24-36`).**
  - Fix: a public planform surface for the table's file, rows, cell spans and the state-cell split.
    This pairs with A2.
  - Seat: Python W4.
- **Notes:**
  - `apply_edit` reads the table twice and matches rows by line number; do one read inside the lock
    (architect N3).
  - The Dispatch-cell id splitter (`:267`) differs from the board's `_NOTE_TOKENS`
    (`profiler/read.py:375`); use one (architect N4).
  - `Edit` takes three same-typed fields positionally; make it `kw_only` (Python W11).
  - A write failure is reported as `cannot read` (Python N8).
  - The verb name and the stream setup are duplicated in `cli.py` and `ticketedit.py` (Python N5).
  - `_edit` and `_word` are one-use wrappers (Python N6).
  - A needless quoted annotation at `:210` (Python N7).
  - `read_plan`'s `... or headings` fallback can never find a table (`planform.py:445`; architect N6,
    Python N4).
- **Tests to cut:**
  - `test_the_set_state_spelling_writes_the_form_word`;
  - `test_the_parsed_verb_takes_its_package_and_options` (Python W10).

## B. The opencode note write — `devpro/harnesses/resources/opencode/index.ts`

- **B1 (Critical, verified). Notes are missed silently for prose results and `task` calls.**
  - `writeNote` takes the child id only from `result.sessionID` (`:163-167`).
  - The capture also accepts the `(sessionID: ses_…)` prose of a background result
    (`profiler.ts:258-266`); ARCHITECTURE says that shape was observed live.
  - The hook returns unless `call.tool === "subagent"` (`:286`), while the capture records both
    `task` and `subagent`.
  - Either way the record carries `child_agent_id`, no note is written, and nothing goes to stderr.
  - ARCHITECTURE `harness-profiler/the-opencode-capture.md` says the capture invokes the verb, for
    `subagent` or `task`, after the record is appended. The code does otherwise.
  - Seats: TypeScript 1, architect C1.
- **B2 (Warning). The write sits in the entry, not the capture.**
  - A second `execute.after` registration in `index.ts` re-parses the brief and re-reads the child
    id.
  - Consequences:
    - the record standing before the note rests on the host calling registrations in order, which no
      declaration states;
    - the header pattern, the whole-document words (`:167`, unpinned against `read.WHOLE_DOCUMENTS`)
      and the child-id read each exist twice, and the id read has already drifted (B1);
    - without `profiler.ts` installed, the write can never succeed.
  - Fix, which also closes B1 by construction:
    - move the write into `profiler.ts`'s `execute.after`, right after the record's append and the
      resume append, fed the record's own `child_agent_id` and `plan_target`;
    - delete `writeNote`, `headerTarget`, `index.ts`'s `DISPATCH_HEADER`, `Call`, `isRecord`, the
      wrapper constants and the `homedir` import;
    - pin `profiler.ts`'s whole-document words to `read.py`'s.
  - Test that fails today: a prose-only result whose brief names a package writes `ses_x` into the
    row.
  - Seats: TypeScript 2/4, architect C1.
- **B3 (Warning). The verb runs through a cast-typed `Bun.spawnSync`, blocking opencode's main
  thread for up to 10 s.**
  - Where: `:141-151`, `:173-189`.
  - Fix: promisified `node:child_process` `execFile`, awaited, typed by `@types/node`.
  - Seats: TypeScript 3, architect W1.
- **B4 (Warning). The wrapper path is rebuilt by hand.**
  - `:55-56` hard-code `.opencode/plugins/devpro/…` and `~/.config/opencode/plugins/devpro/…`,
    ignoring the registry's plugin id and `here`.
  - Fix: `join(here, "tools", "devpro.sh")`. First confirm that a user-level opencode install writes
    that file.
  - Seats: TypeScript 5, architect W2.
- **B5 (Warning). No test of a refused note.** Add a dispatch naming an absent package, and assert
  the log line, the standing record and the unchanged plan (`tests/test_opencode_entry.py`;
  TypeScript 7).
- **B6 (Warning). Two comments in shipped resources link to a project document.**
  `index.ts:124-125` and `profiler.ts:683-684` link to `PROJECT_DOCS/SPEC/plan-status-form.md`, which
  does not exist in a consumer project. State the fact instead (TypeScript 8).
- **Notes:**
  - `Call` carries dead fields, and `if (!call.completed)` cannot fire (TypeScript 9).
  - `:126-127` names the wrong pin test (TypeScript 10).
  - The docstring at `tests/test_opencode_entry.py:476` claims a case the test lacks (TypeScript 12).

## C. The opencode resolver — `profiler.ts`

- **C1 (Warning). Every store is read and parsed every 30 s tick, unchanged or not.**
  - Where: `:766-776`.
  - Cost: it grows with the project's history and runs on the host's main thread.
  - Fix: a per-file cache of `{child_agent_id, at}` keyed by the digest the loop already computes.
  - Seat: TypeScript 6.
- **Note:** the pass calls `ctx.session.list` even with nothing to decide, and `entries` is assigned
  twice (`:757-761`, `:783`; TypeScript 11).

## D. Header target and the capture — `devpro/profiler/read.py`, `capture.py`

- **D1 (Warning). The package-ID shape is defined twice, and only the claude harness applies the
  narrower one.**
  - `read._PACKAGE_ID` (`:152`) requires a leading letter.
  - planform's package ID is any text without spaces.
  - So the claude capture drops a header naming `1` or `#3` silently, while opencode passes it to
    the verb.
  - Fix: drop `_PACKAGE_ID`, and let the verb's `no such package` refusal judge, with its stderr line.
  - Seat: Python W5.
- **D2 (Warning). `_plan_targets` lets the last record win.**
  - Where: `:306-318`.
  - A resume whose brief has no header resets the target, so a `design` or `plan` header dot vanishes
    mid-run.
  - Fix: keep the first non-null target per child, and correct the docstring.
  - Test: a `design`-targeted launch followed by a target-less resume.
  - Seat: Python W6.
- **D3 (Warning). A malformed header degrades silently to unjoined.**
  - The header is hand-typed text that a parser consumes.
  - Fix: the capture names on stderr a first line opening `devpro-dispatch` that does not parse, or
    whose target no row holds.
  - Seat: prompt-engineer F9.
- **Notes:**
  - The capture's module-scope `ticketedit` import is what the structural rules require
    (`test_every_import_is_at_module_level`), so architect N5's "import inside the function" is
    settled against.
  - Architect N5's other half stands: each note write reads every store in `_refuse_unknown_dispatch`,
    although the capture has just appended the record that check looks for. The Python seat measured
    `read_sessions` at 0.15 s over 21 MB, inside the 5 s hook timeout.
  - The two one-text header tests become one test over the surviving sources after B2
    (`test_claude_dispatch_note.py:116`, `test_dispatch_note.py:363-378`; Python N10, architect N2,
    TypeScript).
  - `plan_target`'s docstring sentence about the verb's subcommand states nothing checkable
    (`read.py:143`; Python N9).

## E. The dispatch palette — `devpro/kanban/assets/board.css`, `devpro/profiler/view.html`

- **E1 (Critical). Neighboring palette indices are not told apart, and some pairs are near-identical.**
  - Consecutive dispatches take consecutive indices (`read.dispatch_hues`, `rank % 16 + 1`).
  - Dark-mode `--c7`/`--c8` are two pinks 12° apart (OKLab ΔE 10.4); the live board showed them.
  - Dark `--c11`/`--c13` are the same tan (ΔE 1.8). Other close pairs: dark `--c4`/`--c5`, light
    `--c4`/`--c5`, `--c0`/`--c1`, `--c3`/`--c11`, dark `--c1`/`--c14`.
  - `board.css:10`'s "adjacent hues hold apart" is false.
  - Fix:
    - reorder so each index takes a large hue step from the last, wrapping;
    - replace the near-duplicates;
    - size the palette per Decision 2.
  - Evidence: `.devpro-temp/PR1-palette-probe.py` and its output.
  - Seat: web F1.
- **E2 (Critical). Profiler header labels fall below 4.5:1 text contrast.**
  - Light, white text on `--c2`: 2.43. On `--c14`: 2.81. On `--c12`: 3.69. On `--c10`: 4.24. On
    `--c0`: 4.09.
  - Dark, `#18181b` text on `--c9`: 3.76. On `--c3`: 4.29. On `--c7`: 4.40.
  - The comment at `view.html:110-111` is false.
  - Fix: in the same pass as E1, bring each hue clear of 4.5:1 against its mode's label color.
  - Seat: web F2.
- **E3 (Warning). The palette test checks a stand-in.**
  - `test_the_palette_is_sixteen_hues_alternating_in_value` (`tests/dashboard/test_board_panel.py:555`)
    checks value alternation and saturation, and passes the palette in E1.
  - Fix: a minimum OKLab ΔE between cyclic neighbors, a minimum ΔE over all pairs, and a minimum
    contrast against each mode's label color.
  - Seat: web F4.
- **E4 (Warning). Header dots are told apart by color alone.**
  - `headerDots` (`board.js:325-336`) gives no title.
  - Fix: `dot.title` set to the dispatch's name. The card dots would need names in the payload.
  - Seat: web F3.
- **Notes:**
  - `pages.contexts_of` skips only the root's hue, so a non-dispatch fresh context can take a hue a
    dispatch context on the same page wears (Python N11; design-level).
  - The terminal tree maps hues onto six ANSI colors, so a dispatch's color differs there and hues 1,
    7 and 13 collide (`pages.py:68,614`; web, seen).

## F. Board, server and page tidy-up

- **F1 (Warning). A test fresh context no longer reaches the root-hue skip.**
  - `test_a_child_pages_fresh_context_skips_the_roots_hue` (`tests/dashboard/test_server.py:1044`)
    no longer reaches the `while next_hue == root_hue` skip, and its docstring says hue 1 above an
    assertion of 3.
  - Fix: give the page a non-dispatch fresh context and assert its hue (Python W8).
- **F2 (Warning). A form pin of `board.js`.**
  - `test_the_column_headers_derive_their_dots_from_the_entries_targets`
    (`tests/dashboard/test_board_panel.py:575`) asserts source substrings.
  - Fix: keep the `HEADER_TARGET` mapping assertion and delete the rest; see Decision 3.
  - Seats: Python W9, web F5.
- **Notes:**
  - `_card` (`devpro/kanban/server.py:277`) sets `plan_target`, which `asdict` already includes, and
    its docstring says otherwise (Python N1, web F7).
  - Duplicate server assertions: the agents assertion in
    `test_a_whole_document_dispatch_colors_no_card_s_dot` (`:504`) and the range check in the palette
    test (web F6, Python N10).
  - The dispatch history is rebuilt several times per read, and `dispatcher_of` recomputes
    `dispatch_hues` at each level (`read.py:177-179`, `:635`); pass the map in (Python N2,
    architect N1).
  - `pages.py:320`'s parameter `dispatch_hues` shadows the imported function and has a silent `None`
    default (Python N3).

## G. Development skill and guide text — `devpro/definitions/skills/development.py`, `guide.py`

- **G1 (contradiction).**
  - *Dispatch* sets State "at the dispatch's return", while its own *Purpose* is reading the board
    mid-run.
  - Fix: set State in the same turn as the dispatch. Per Decision 1, that goes through the verb.
  - Seat: prompt-engineer F3.
- **G2 (lifecycle gap).**
  - No text names who creates `ACTIVE_PLAN_STATUS.md`, and nothing deletes it at landing.
  - A leftover file is read as the next plan's status table.
  - Fix: the *Plans* landing bullet covers the status document; *Dispatch* names its creator; the
    guide's *Landing* bullet adds it.
  - Seat: prompt-engineer F4.
- **G3 (the status document as a term).**
  - It has no fixed-term row and no `STATUS_DOCUMENT_TERM` constant, and it is written literally at
    three sites.
  - This makes ARCHITECTURE `subsystem-map.md`'s "every term is one constant" false.
  - The table's in-plan fallback sentence in *Plan status* reads as permission; it is reader
    behavior, which SPEC already states.
  - Seats: architect W6, prompt-engineer F6/F7.
- **G4 (route too late).**
  - The *Route* row sends a session to `references/post-plan-review.md` only at plan end.
  - The architect needs it when drafting the plan, for the drafting ticket's mandated body.
  - `agents/architect.md` *Seats* cites stub sections.
  - Fix: trigger the row at plan writing too, and cite the references from the architect's seats.
  - Seat: prompt-engineer F5.
- **G5 (smaller text items):**
  - the Dispatch cell's writer is stated three times, and "by hand" is undefined (F8);
  - "the asymmetry" has lost its referent (F10);
  - the mid-run `check-design` re-run sits in the pre-acceptance bullet (F11);
  - the set-aside bullet's "it names" is ambiguous, and the diced-design citation rule was lost (F12);
  - the periodic trigger is stated twice, differently (F13);
  - `references/post-plan-review.md` runs in reverse execution order (F15);
  - the guide's `using.md` has stale section pointers and lists the status document inside the plan
    (F14).

## H. Project documents

- **H1 (dangling reference).**
  - SPEC `plan-status-form.md` never states the header line's syntax (`devpro-dispatch: <target>`)
    or its targets.
  - SPEC `kanban/the-agents-column.md` and ARCHITECTURE `the-opencode-capture.md` cite it for both.
  - Fix: add the form to plan-status-form.md.
  - Seat: prompt-engineer F1.
- **H2. ARCHITECTURE `the-opencode-capture.md` misdescribes the opencode write (B1/B2).** It is
  corrected with B2's move, or to the code as it stands.
- **H3. ARCHITECTURE has two "The dispatch note write" headings.**
  - One is in `the-opencode-capture.md`, the other is the leaf `the-dispatch-note-write.md`.
  - The leaf coins "composing session", carries dated framing ("existing", "today", the probe
    clause), and restates SPEC's rule.
  - Seat: prompt-engineer F16.
- **H4. SPEC kanban restates the dot rules three times.**
  - The card and header dot eligibility is stated across `columns-and-cards.md` and
    `the-agents-column.md`.
  - Fix: make the agents column its one home, and write the `design` → Design, `plan` → Drafted
    mapping once.
  - Seat: prompt-engineer F17.
- **H5 (smaller items, prompt-engineer F18/F19):**
  - `plan-status-form.md` uses "status document" before defining it;
  - `the-page-template-and-its-presentation.md` carries history ("earlier eight");
  - `edit-plan-ticket.md` is filed under *Deployed Surfaces*, not beside the other verbs;
  - `subsystem-map.md` and `development.py`'s docstring hand-count the skill's files, with no check
    holding them.
