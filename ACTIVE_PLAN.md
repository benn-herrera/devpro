# Active plan — the December 2026 periodic review

A review over work accumulated across the plans landed since the last periodic review, directed
by the user. It has no design: it delivers findings, not a contract delta, and the findings are
synthesized into `ACTIVE_PLAN_REVIEW.md` for the user to go over before any fix is planned.

## Aperture

- **Range**: `bde40ff6..HEAD` — everything since the last periodic review's plan landed
  (`git log --oneline bde40ff6..HEAD`; `git diff --stat bde40ff6..HEAD`: 980 files changed,
  8360 insertions, 35111 deletions).
- **What it covers** (each fact carries its command): the agents-column plan landed
  (`git log --oneline --grep 'agents-column plan' -1` → `5d69a252`), the test suite was reset
  (`git log --oneline --grep 'Reset the test suite' -1` → `cfacc9d1`) and the placeholder suite
  restored (`743ff709`, `6e7e8421`), the capture-only-appends plan landed
  (`git log --oneline --grep 'Land the capture-only-appends plan' -1` → `55716c38`), and the
  dispatch gate changed (`0e278a7d`).

## Review rules

- **Panel**: the default of eight — two seats each for `devpro-architect`,
  `devpro-prompt-engineer`, `devpro-tech-writer` and `devpro-python-coder` (the project's code is
  Python; ARCHITECTURE.md, Repo Layout). Each kind has one consistency seat, owning the pair
  `references/periodic-review.md` assigns, and one conformance seat, judging to its own criteria
  and owning no pair.
- Each seat judges only what changed since `bde40ff6` and reopens nothing settled.
- **The absence of a tracked test suite is a non-fault.** The owner reset the suite deliberately
  (`cfacc9d1`) and revisits test suites as their own tasking. No finding may name the missing
  suite, a missing test, or coverage lost with it; defects in the code and documents stand on
  their own.
- **Probes are scratch-only.** Any verification a seat runs is a throwaway probe under
  `.devpro-temp/` (CONVENTIONS.md, Planning and Execution, Scratch for tests and recipes); no
  tracked test is written. A probe a seat keeps is named in its findings and the session deletes
  it when the review lands.
- **Seats modify nothing they review.** Findings return in the dispatch's reply; the session
  synthesizes them into `ACTIVE_PLAN_REVIEW.md`, one ID and one entry per defect naming every
  seat that reported them. No dispatched seat writes the status table.

## Packages

### R1 — architect consistency: SPEC.md against ARCHITECTURE.md

- **Seat**: `devpro-architect`, consistency seat. It owns the SPEC.md ↔ ARCHITECTURE.md pair and
  reads both documents whole (`PROJECT_DOCS/SPEC/`, `PROJECT_DOCS/ARCHITECTURE/`).
- **Scope**: departures of ARCHITECTURE.md from SPEC.md, over the aperture above. A finding names
  the claim, the file and line on both sides, and the smallest fix. The changed leaves it reads
  first are the ones the aperture touched (`git diff --name-only bde40ff6..HEAD -- PROJECT_DOCS`:
  22 SPEC leaves, 32 ARCHITECTURE leaves, 13 of them harness-profiler).
- **Lifetime**: persistent — the seat edits nothing; its findings land in
  `ACTIVE_PLAN_REVIEW.md`.
- **Rating**: expert.
- **Done**: the findings reply returns and the seat leaves no tree change
  (`git status --porcelain` carries nothing it wrote). No runner target applies: a review that
  writes nothing changes nothing to check.

### R2 — architect conformance: the contract documents by its own criteria

- **Seat**: `devpro-architect`, conformance seat. It owns no pair and reports the departures from
  THESIS.md, SPEC.md, ARCHITECTURE.md and CONVENTIONS.md its own review criteria
  (its definition, Review Dimensions) surface over the aperture.
- **Scope**: the code and documents the aperture touched, judged by its criteria — excess
  complexity, DRY violations, machine guarantees, separation of concerns, project-document claims
  against the code. `git diff --name-only bde40ff6..HEAD` enumerates the surface.
- **Lifetime**: persistent — findings only, into `ACTIVE_PLAN_REVIEW.md`.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R3 — prompt-engineer consistency: THESIS.md against SPEC.md

- **Seat**: `devpro-prompt-engineer`, consistency seat. It owns the THESIS.md ↔ SPEC.md pair and
  reads both documents whole (`PROJECT_DOCS/entry-point.md`, `PROJECT_DOCS/SPEC/entry-point.md`).
- **Scope**: departures of SPEC.md from THESIS.md over the aperture. A finding names the claim,
  both sites, and the smallest fix. The aperture touched 22 SPEC leaves
  (`git diff --name-only bde40ff6..HEAD -- PROJECT_DOCS/SPEC`), among them
  `dicing-and-checks/kanban/the-agents-column.md`.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R4 — prompt-engineer conformance: the documents by its own criteria

- **Seat**: `devpro-prompt-engineer`, conformance seat. It owns no pair and reviews the
  model-facing texts the aperture touched by its definition's Discipline criteria — dangling
  references, contradictions, machine guarantees in prose, emphasis economy, owner intent.
- **Scope**: the model-facing texts changed since `bde40ff6`: the 22 agent-definition modules and
  the development skill's leaves (`git diff --name-only bde40ff6..HEAD -- devpro/definitions`),
  and the PROJECT_DOCS leaves the aperture touched. Links it opens by hand where `check-links`
  cannot.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R5 — tech-writer consistency: SPEC.md's coverage of README.md and the guides

- **Seat**: `devpro-tech-writer`, consistency seat. It owns the pair: SPEC.md's coverage of
  `README.md` and the human-facing guides against those texts.
- **Scope**: `README.md` and the human-facing guides against SPEC.md, over the aperture. The
  changed guides it reads first: the README and the human-facing files
  `git diff --name-only bde40ff6..HEAD -- README.md docs/` names.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R6 — tech-writer conformance: the human-facing texts by its own criteria

- **Seat**: `devpro-tech-writer`, conformance seat. It owns no pair and reviews the human-facing
  texts by its own criteria — variance against the code, mixed audiences, code examples, the
  README structure conventions.
- **Scope**: `README.md` and the human-facing guides the aperture touched, judged against the
  code they describe (`git diff --name-only bde40ff6..HEAD -- README.md docs/ devtools/`).
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R7 — coder consistency: ARCHITECTURE.md against the code, CONVENTIONS.md against the repository

- **Seat**: `devpro-python-coder`, consistency seat. It owns two pairs: ARCHITECTURE.md against
  the code, and each CONVENTIONS.md rule against how the repository behaves.
- **Scope**: the code the aperture touched against the ARCHITECTURE leaves that describe it
  (`git diff --name-only bde40ff6..HEAD -- devpro/ devtools/ tests/`; the harness-profiler
  leaves changed with it), and every CONVENTIONS.md rule the repository's current behavior could
  contradict.
- **The owner's question**: the agents column and the agents-to-cards dot association are
  verified still functional after the capture-only-appends rework. The seat runs a throwaway
  probe under `.devpro-temp/`: a scratch project root, a dashboard board panel started from it,
  a snapshot of the shape ARCHITECTURE.md's *The agents column* states posted to
  `POST /api/snapshot` (a live pid, agents targeting a package ID, `design` and `plan`), and the
  board's served state read back — the agent's card in the agents column, its hue stable across
  polls, a dot in its color on the card of the package its target names (`dispatch_colors`), and
  header dots for the `design` and `plan` targets. Evidence is the probe's path and what it
  returned.
- **Lifetime**: persistent — findings only; the probe is scratch and deleted when the review
  lands.
- **Rating**: expert.
- **Done**: findings returned, probe named, no tracked test written, no tree change outside
  `.devpro-temp/` (`git status --porcelain -- . ':!.devpro-temp'` carries nothing it wrote). No
  runner target applies: the seat writes nothing the targets check.

### R8 — coder conformance: the code by its own criteria

- **Seat**: `devpro-python-coder`, conformance seat. It owns no pair and reviews the changed code
  by its own criteria — type hints, error handling, stdlib-first, the testing clause's current
  shape, boundary checks.
- **Scope**: the Python the aperture touched: `devpro/`, `devtools/`, `tests/`
  (`git diff --name-only bde40ff6..HEAD -- devpro/ devtools/ tests/`).
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: as R1 — findings returned, no tree change, no runner target.

### R9 — draft the review's plan from the findings

- **Seat**: `devpro-architect`, plan drafting. From the synthesized findings in
  `ACTIVE_PLAN_REVIEW.md`, the burndown packages are drafted into this plan, grouped by root
  cause, each citing the finding IDs it fixes.
- **Scope**: `ACTIVE_PLAN_REVIEW.md`, this plan's package list. Not dispatched until the user
  has gone over the findings.
- **Lifetime**: persistent — the drafted packages are tracked work.
- **Rating**: expert.
- **Done**: the drafted packages are in this plan and `just dev-check-plan` passes over it.

The draft below is R9's product: packages R10–R16 fix the review's twenty-six taken findings,
grouped by the review document's root-cause sections (A–G), one package per group except where a
group splits; R17 is the plan's post-plan review and R18 its burndown drafting ticket. The
dropped nits (C4, D2, E4, E7–E12, F2, F4, F6–F12, G4, G5) and the rejected G1 are not work here.
One finding is held out of its package: A8's first half, whose stated revision `280a8c1a` does
not exist in this history (`git log --oneline -S 'function parkedCard' -- devpro/kanban/assets/board.js`
returns only `bb90a6b0`, where `parkedCard` and its destructure were introduced and never
changed since) and whose "empty parked card" the current tree does not produce — the served
`ParkedCard` (`devpro/kanban/board.py:89-92`) carries every field `parkedCard` destructures
(`board.js:275`) but `href`, which `titleEl` handles as no link (`board.js:116-117`). The
package fixes the entry's comment half; the first half waits for the user's ruling.

### R10 — group A: the stale text the capture-only-appends rework left

- **Findings**: A1–A8 in `ACTIVE_PLAN_REVIEW.md` — A8's comment half only; its first half is
  held out, above.
- **Scope**: seven files, one edit each.

  - **A1** — `devpro/definitions/skills/profiler.py:39-41`. Quoted: "It refuses a dispatch whose
    brief does not open with `devpro-dispatch: <target>`, that does not run in the background, or
    whose description does not open with `[<target>] `". The gate stopped checking background
    launches: `git grep -c background -- devpro/profiler/gate.py` returns no match. Delete the
    words "that does not run in the background," so the sentence reads "...does not open with
    `devpro-dispatch: <target>`, or whose description does not open with `[<target>] `".
  - **A2** — `PROJECT_DOCS/ARCHITECTURE/harness-profiler/wiring.md:12-13`. Quoted: "The eleventh
    runs `gate claude`, the dispatch gate (the "dispatch note write" leaf:
    `the-dispatch-note-write.md#the-dispatch-note-write`)".
    The link names the wrong leaf for the gate; the referent is the dispatch gate's own leaf,
    `the-dispatch-gate.md`, whose H1 is the anchor — quoted: `# The dispatch gate`
    (`the-dispatch-gate.md:1`) — so `#the-dispatch-gate` resolves against it, and the done-line's
    `check-links` confirms the fragment after the edit. The link text becomes "the
    dispatch gate" and its target `the-dispatch-gate.md#the-dispatch-gate`.
  - **A3** — `wiring.md:23-25`. Quoted: "A capture hook only appends: claude's and opencode's
    alike write each record as one `write()` on the store opened for append, and read nothing of
    the store — no head, no tail, no repair — and none opens a transcript." The opencode capture
    stats the store before its first append
    (`the-opencode-capture.md:20-22`: "it knows a record is the session's first by a stat of the
    store before the append ... The stat reads no content"). Reword to: "A capture hook only
    appends: claude's and opencode's alike write each record as one `write()` on the store opened
    for append and read nothing of its content — no head, no tail, no repair — save the stat the
    opencode capture runs before the append, which reads the
    store's size alone (the "opencode capture" leaf:
    `the-opencode-capture.md#the-opencode-capture`), and
    none opens a transcript."
  - **A4** — `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-code-belongs-to-devpro.md:5-8, 14`.
    Quoted line 14: "Its subcommands are `capture`, `tree` and `init`". The package's
    subcommands are five (`devpro/profiler/gate.py`, `report.py` exist): line 14 becomes "Its
    subcommands are `capture`, `gate`, `report`, `tree` and `init`;", and the module list at
    line 5 gains, between "…masking and record serialization," and "`directives.py` the stamp's
    directive walk", the text
    "`gate.py` the dispatch gate, `report.py` the claude bridge,"
  - **A5** — `devpro/harness.py:11`. Quoted: "the guardrail hook it registers, where it has one."
    Claude's registration now carries the profiler's eleven hook entries and the dispatch gate
    beside the guardrail's (`wiring.md:3-5`, quoted in `ACTIVE_PLAN_REVIEW.md` A5). The clause
    becomes: "the hooks it registers — the guardrail where it has one, and under claude the
    profiler's eleven entries and the dispatch gate beside them."
  - **A6** — `devtools/dupe_sweep/python_corpus.py:1-4`. Quoted line 3: "``tests/`` is unswept
    because a fixture is data and a test function is called by pytest." `cfacc9d1` removed
    `CODE_UNSWEPT = ("devtools/tests/",)` — `git show cfacc9d1 -- devtools/dupe_sweep/python_corpus.py`
    — so `devtools/tests/` is swept now and the sentence's rationale survives only for the root
    `tests/`, outside `CODE_PREFIXES` (line 13: `CODE_PREFIXES = ("devpro", "devtools")`). The
    docstring's second sentence becomes: "The owned trees are `devpro/` and `devtools/` —
    `devtools/tests/` among them; the repository's `tests/` is unswept because a fixture is data
    and a test function is called by pytest."
  - **A7** — `devpro/profiler/directives.py:5-8`. Quoted: "the opencode capture's on a session's
    first record, which walks the same set the same way and hashes it by the same construction in
    the plugin's TypeScript." The manifest-write guards differ in form: the Python guards on the
    per-file digests being empty (`directives.py:131`, `if not digested: return`), the
    TypeScript's on the stamp's `directives` being null
    (`devpro/harnesses/resources/opencode/profiler.ts:715`, `if (stamp.directives === null)
    return`), the same cases through each reader's null-where-none rule (`directives.py:122`,
    `profiler.ts:587`). Narrow the claim — delete "the same way" and add the guards' difference,
    so the sentence reads: "the opencode capture's on a session's first record, which walks the
    same set and hashes it by the same construction in the plugin's TypeScript; the manifest
    write each guards on its own side, this one on the per-file digests being empty and the
    TypeScript's on the stamp's `directives` being null, the same cases through each reader's
    null-where-none rule."
  - **A8** — `devpro/kanban/assets/board.js:224-227`, the comment. Quoted: "The heading stays in
    the outline and holds a native button for the cards below it: a double click, Enter or Space
    collapses them and shows them again". The handlers state the fuller behavior
    (`board.js:539-540`: "Only a double click toggles, so the button's activation, a click, is no
    toggle: Enter and Space are taken here"). The comment gains the clause "— the button's own
    activation, a single click, does not —" after "shows them again".

- **Lifetime**: shipped — A1 reaches users through the rendered profiler skill (the install
  re-renders the definitions); A2–A4 through the contract documents; the rest tracked.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just lint` (the definitions, the docstrings and `board.js` are in its programs) and
  `just check-links` (the two ARCHITECTURE leaves), then `just dev-check-plan`, run once, at the
  package's end.

### R11 — group B: the status-document move not fully propagated

- **Findings**: B1, B2 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: two SPEC leaves.

  - **B1** — `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/live-following.md:6-8`. Quoted: "The
    watched files are `ROADMAP.md`, each parked file and each parked tree's `entry-point.md`, and
    the active design and the active plan, a diced one as every `.md` file beneath its entry
    point's directory." The code watches the active plan's status document (`devpro/kanban/board.py:205`,
    quoted: `paths = [os.path.join(root, name) for name in (ROADMAP, ACTIVE_DESIGN, ACTIVE_PLAN,
    ACTIVE_PLAN_STATUS)]`), and a status edit does not live-follow without it. The list gains
    "and the active plan's status document" after "the active plan".
  - **B2** — `PROJECT_DOCS/SPEC/dicing-and-checks/kanban/columns-and-cards.md:7-8`. Quoted: "The
    board is in planning mode while the active plan's status table holds no `in progress` and no
    `landed` row". The table is read from the plan's **status document** (`SPEC/dicing-and-checks/check-plan.md:17-18`,
    quoted: "The table is read from the plan's status document"). The phrase becomes "the active
    plan's status document's status table".

- **Lifetime**: persistent — the contract documents.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just check-links` and `just dev-check-plan`, run once, at the package's end.

### R12 — group C: one side of a contract wider than the other

- **Findings**: C1, C2, C3 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: two SPEC leaves and one ARCHITECTURE leaf.

  - **C1** — `PROJECT_DOCS/SPEC/plan-status-form.md:82-87`. Quoted: "A dispatch note is written
    once the capture holds the dispatch's record, by the activity capture, into the row of the
    package the dispatched brief's header line names, once per dispatch, at its launch". The note
    is written only for a background launch: the ARCHITECTURE leaf states it
    (`harness-profiler/the-dispatch-note-write.md:19-23`, quoted: "A call that did not launch in the background
    writes no note, and no other record writes one"), and the capture's code gates on it
    (`devpro/profiler/capture.py:334-339`: `launched_child` returns the child only where
    `tool_response.status` is the launched status). After "at its launch," the sentence gains:
    "for a dispatch launched in the background alone — a call that waited on its child writes
    none."
  - **C2** — `PROJECT_DOCS/ARCHITECTURE/install/renders-and-copies.md:99-102`. Quoted: "A
    user-level install's resource copies are the harness's entry (`Harness.entry_resource`,
    opencode's `index.ts`) and the guardrail resource beside it". Read for claude it contradicts
    SPEC's "it copies no claude resource" (`SPEC/deployed-surfaces/shipped-files.md:186`,
    quoted), and `guardrail-registration.md:24-26` already scopes the copies to opencode. "A
    user-level install's" becomes "An opencode user-level install's".
  - **C3** — `PROJECT_DOCS/SPEC/rendering.md:40-43`. Quoted: "the effective category map resolves
    it: the category's member is both what the definition is tuned against and the model it
    renders with, except where an agent pin (below) sets another." What an unpinned agent
    renders with on a harness that pins nothing is never stated; the reference behavior answers
    it (`ARCHITECTURE/rendering/harnesses-and-families.md:123-124`, quoted: "each falling back to
    the category map's member where the entry names none"). After "sets another." the sentence
    gains: "An agent no pin matches renders with that member, whatever the harness's pin tables
    state: on a harness whose settings file carries no `[<harness>.agent-pins]` table, every
    agent renders with its category map's member."

- **Lifetime**: persistent — the contract documents.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just check-links` and `just dev-check-plan`, run once, at the package's end.

### R13 — group D: the board payload's shape has drifted from its description

- **Findings**: D1, D3 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: one Python file and one ARCHITECTURE leaf.

  - **D1** — the snapshot agents' `parent` field: validated and held (`devpro/kanban/server.py:106`,
    quoted: `_AGENT_FIELDS = ("id", "name", "model", "parent", "target")`) but produced by no
    bridge and read by no consumer — the claude bridge reports none (`devpro/profiler/report.py:63`,
    quoted: "claude's account names no model and no parent, so none is reported"), no opencode
    bridge posts agent states (`git grep -n "api/agent-state" -- devpro` names `server.py`,
    `dashboard/server.py`, `address.py` and the opencode `bridge.ts`; the bridge's
    `bridge.ts:137-148` builds agents as `{id, name, target, model}` — no `parent`), and `board.js`
    reads no agent `parent`
    (`git grep -n '"parent"' -- devpro/kanban/assets/board.js` returns only unrelated DOM-append
    parameter names). Drop it until a bridge reports it:

    - `server.py:106` becomes `_AGENT_FIELDS = ("id", "name", "model", "target")`;
    - `server.py:29`'s module docstring drops `parent` from `[{ "id", "name", "model", "parent",
      "target" }]`;
    - `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md:15` drops `"parent"` from
      the snapshot shape;
    - `the-agents-column.md:19` — quoted: "its model, its parent and its target" — becomes "its
      model and its target";
    - `the-agents-column.md:51` — quoted: "Claude's account names no model and no parent, so a
      claude agent carries neither." — becomes "Claude's account names no model, so a claude
      agent carries none."

  - **D3** — the payload's `project` key. `PROJECT_DOCS/ARCHITECTURE/harness-profiler/serving.md:165-167`
    lists the payload's keys without `project`, which `board.js` reads for the title
    (`board.js:139`, quoted: `const title = \`${payload.project} kanban\`;`). The key list's
    sentence becomes the whole: "Its payload carries `devpro_version`, the version the board's
    connection indicator names, beside its `version`, `board`, `plan_columns`, `mode`, `agents`
    and `project` keys — `project` the served project's name — and each package card's
    `dispatch_colors`." `server.py:11-15` needs no edit: it already names the
    key (quoted: "the `project`'s name").

- **Lifetime**: shipped — D1's server change reaches users through the served board.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just lint` (the Python), `just check-links` (the ARCHITECTURE leaf) and `just
  dev-check-plan`, run once, at the package's end.

### R14 — group E: the README against its own install (and SPEC's coverage of it)

- **Findings**: E1, E2, E3, E5, E6, E13 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: `README.md`, `devpro/dashboard/cli.py`, `PROJECT_DOCS/SPEC/guide-and-readme.md`.

  - **E1** — `README.md:45-50`, the Requirements and Supported Platforms list. Quoted, the whole
    list today: "- Platforms: macOS and Linux. ... - Harness: claude, opencode, or mage; ... -
    Homebrew or pipx to install". The install enforces or needs three requirements the list
    never states: the Python floor (`pyproject.toml:12`, quoted: `requires-python = ">=3.11"`;
    R5's probe, recorded in `ACTIVE_PLAN_REVIEW.md` E1 — an install under `/usr/bin/python3` 3.9.6
    refuses, naming the floor), the
    `just` floor and the `perl` requirement (`devpro/definitions/skills/guide.py:71-76`, quoted:
    "- `just` 1.33.0 or later, where the project's runner is a justfile: ... No install checks
    the version. - `perl` on `PATH` with core `JSON::PP`, for the claude guardrail hook. Without
    them a claude install skips the hook and its registration, says why in one line, and installs
    everything else."). The list gains, after the "Homebrew or pipx" bullet:
    "- Python 3.11 or later: the interpreter devpro runs on; an older one is refused, naming the
    floor.
    - `just` 1.33.0 or later, where the project's runner is a justfile: the `import?` include
      line a project install writes needs it — and so does the `kb` include line an install
      with the kbase component writes; no install checks the version.
    - `perl` on `PATH` with core `JSON::PP`, for the claude guardrail hook: without them the
      install skips the hook and its registration, says why in one line, and installs everything
      else."
  - **E2** — `README.md:227-228`. Quoted: "Installed with pipx, update by reinstalling with
    `pipx install --force`, then `pipx ensurepath` and a new shell, then the same install line."
    `pipx install --force` alone is a usage error; the Installation section's line is
    `pipx install "git+https://github.com/benn-herrera/devpro"` (`README.md:63`, quoted). The
    sentence becomes: "Installed with pipx, update by reinstalling with the installation line's
    command and `--force`: `pipx install --force "git+https://github.com/benn-herrera/devpro"`,
    then `pipx ensurepath` and a new shell, then the same install line."
  - **E3** — `README.md:114-119`, the dry-run safety sentence. Quoted: "`devpro install .
    --dry-run` writes nothing and lists what the install would create, change and remove — a
    hand-written file or a safety copy inside the directory among the removals — so a file you
    mean to keep lives outside it." R6's probes establish the safety holds only in the update
    state: in a first install the dry run's removals list omits a planted hand-written file the
    real run deletes silently; with an install already present the dry run does name it
    (`ACTIVE_PLAN_REVIEW.md` E3 carries the probe record). The second sentence becomes: "`devpro
    install . --dry-run` writes nothing and lists what the install would create, change and
    remove — but its removals list is complete only where an install already stands: the first
    install's dry run does not name a hand-written file or safety copy inside the directory, and
    the run that follows deletes it without saying so. A file you mean to keep lives outside the
    directory, before the first install as after."
  - **E5** — `README.md:212-214`. Quoted: "A claude session on the web loads no plugin's hooks
    and records nothing there until `init` commits the hook; the skill names that `init`." The
    blame is the profiler's alone, and `init` restores the capture, the claude bridge and the
    dispatch gate (`devpro/profiler/hooks.py:3-5`, quoted: "`init` ... registers the capture on
    every event it records, the claude bridge on each event it reports on, and the dispatch gate
    on the `Agent` call's start"). The sentence becomes: "A claude session on the web loads no
    plugin's hooks and records nothing there until `init` writes and registers the hook set — the
    capture, the claude bridge and the dispatch gate; the skill names that `init`."
  - **E6** — the port sentence, two files. `README.md:177-180`, quoted: "The port is loopback
    only, `127.0.0.1`, and is the one `--port` names; else the one the project's earlier
    dashboard held, where it comes free within a short wait after that dashboard is asked to
    stop; else a free one the system picks." (`README.md:176` up to the sentence's opening "The
    port is" — "It serves the project the command runs in, up to the nearest directory holding a
    `.git` entry;" and "`<project-dir>` names another directory inside the project to serve from
    anywhere." — is unchanged.) The fallback applies only when no `--port` is
    passed: `devpro/dashboard/server.py:169-173` — quoted: "with port 0 and previous the port a
    stopped dashboard held, at previous where it comes free within `TAKEOVER_SECONDS` ... else at
    the system's free port"; a named busy port is refused (`server.py:160-162`, quoted: `raise
    InputError(f"cannot listen: ...")`, exit 2 per `devpro/cli.py:260-265`). The README sentence
    becomes: "The port is loopback only, `127.0.0.1`. Without `--port`, it is the one the
    project's earlier dashboard held, where that comes free within a short wait after that
    dashboard is asked to stop, and otherwise a free one the system picks. A `--port` that names
    a port that cannot be bound is refused with `error: cannot listen: ...` on stderr and exit
    2." `devpro/dashboard/cli.py:51`'s help — quoted: "the port to bind on 127.0.0.1, 0 to 65535;
    default %(default)s, a free port the system chooses" — states the default as the rule for
    every run; it becomes: "the port to bind on 127.0.0.1, 0 to 65535; default %(default)s, and
    then the port an earlier stopped dashboard held where it comes free within a short wait, else
    a free port the system chooses".
  - **E13** — `PROJECT_DOCS/SPEC/guide-and-readme.md:95-115`, the itemization of what the README
    holds. It does not cover the README's dashboard, profiler and Updating sections, all
    rewritten in the aperture. After the "what to do next" item, before the third-party
    acknowledgments item (`guide-and-readme.md:109-115`), the list gains three:
    "- the dashboard: `devpro dashboard`, the project and the port it serves, its URL and its
      two views, and the stop in its nav;
    - the activity profiler: what a claude or opencode project install records and the store
      names it records to, and the mage and web-session states where nothing records;
    - updating: the brew and pipx update lines, the dry-run preview of an install, and what an
      install run from the project's own copy passes over."

- **Lifetime**: shipped — the README and the dashboard's `--port` help reach users.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just lint` (the Python), `just check-links` (`README.md` and the SPEC leaf are in
  its scan) and `just dev-check-plan`, run once, at the package's end.

### R15 — group F: code the aperture added, by its own criteria

- **Findings**: F1, F3, F5 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: `devpro/profiler/read.py`, `devpro/profiler/values.py`, `devpro/profiler/capture.py`,
  `devpro/dashboard/server.py`.
  - **F1** — `dispatcher_of` (`read.py:438-480`). Quoted, the walk: the `while` loop calls
    `dispatcher_of(upstream, ...)` recursively (`read.py:469-474`), each self-call re-running
    `dispatches` over the same session list — O(2^depth) self-calls, no cycle protection in the
    recursive path (each call's `visited` is its own) — against the `Depth` docstring's claim
    (`read.py:269-270`, quoted: "nothing being rebuilt per render"). Rewrite the walk as one
    iterative pass over the hierarchy the caller already holds, self-call-free and cycle-safe;
    the docstring's claim then holds.
  - **F3** — the WAL reader trusts writer shape, and the stamp fields are asymmetric:
    - `read_trace` (`read.py:36-39`) appends whatever `json.loads` returns; a torn write's bare
      `null` line parses as `None` and `first_stamp` raises `TypeError` on it
      (`values.py:165`, quoted: `{"plan", "directives"} & set(record)`). The record is dropped:
      `read_trace` appends only dict records, skipping a line that parses to a non-dict as it
      skips a line that does not parse (`read.py:31`, quoted: "The records a trace holds: a torn
      line is skipped."). The fact that decided it: the store's only writer appends dicts —
      `capture` writes the record `build_record`/`build_event_record` built
      (`capture.py:317`, quoted: `record = build_record(payload, harness) if is_tool else
      build_event_record(payload, harness)`; `capture.py:322`, quoted: `handle.write(serialize(record) + "\n")`) —
      so a non-dict line is a malformed write, and `first_stamp` is one consumer among several:
      `session_of` calls `record.get` on every record (`read.py:288-293`), so tolerating the
      non-dict at `first_stamp` alone would leave the rest exposed. A dropped stamp line is the
      `{}` case `first_stamp`'s docstring states (`values.py:162-164`, quoted: "`{}` where no
      record carries either"): no stamp, not a failure.
    - The stamp's fields diverge: `capture.py:300-301` masks and clips `plan` and passes
      `directives` through unmasked. The asymmetry is deliberate, and the comment
      `session_stamp` gains names why the digest takes no mask: `mask` replaces what looks like
      a credential in free text (`values.py:113-114`, quoted: "`text` with what looks like a
      credential replaced"), every `SECRETS` pattern keyed on a credential word
      (`values.py:57-64`), and `plan` is that free text — the active plan's title read from its
      first heading (`directives.py:105-112`) — while `directives` is the sha256 digest of the
      per-file digests (`directives.py:100-102`, quoted: "The digest of the per-file digests:
      sha256 over their sorted `(path, digest)` pairs"), a value already hashed that no
      credential pattern names and that masking would corrupt. `plan` stays masked and clipped,
      `directives` unmasked; the masking itself does not change.
  - **F5** — the dashboard's page path rebuilds the session join per request
    (`devpro/dashboard/server.py:237`, quoted: `joined_session(session_record, sessions)`), where
    `joined_sessions` exists for exactly this and the index feed calls it
    (`devpro/profiler/read.py:90-95`; `devpro/profiler/pages/index.py:27`, quoted:
    `joined_sessions(sessions)`). The page path joins
    through `joined_sessions`, the same one call the index feed makes.
- **Lifetime**: shipped — the profiler's reads and the dashboard's page path reach users.
- **Rating**: expert — F1's walk and F5's join shape are the executor's to
  get right, not to type.
- **Done**: `just lint` (mypy over the package) and `just dev-check-plan`, run once, at the
  package's end.

### R16 — group G: model-facing text — the periodic-review trigger and the prose seat's tiers

- **Findings**: G2, G3 in `ACTIVE_PLAN_REVIEW.md`.
- **Ruling on G3** (the owner's, recorded at the entry): the trigger is stated once — the
  `development` skill's *Periodic review* section owns the one statement; the Route row takes its
  wording; the guide points instead of paraphrasing; the CONVENTIONS leaf drops the restated
  trigger. One statement, the rest pointers. This is a change to CONVENTIONS.md, and it travels
  through this plan.
- **Scope**: three definition modules and one CONVENTIONS leaf.

  - **G2** — `devpro/definitions/agents/prose_architect.py:43-44`. Quoted: "`{clauses.REVIEW_SEVERITY}`
    The audit's bracket tags carry these tiers: `[Note]` its Note, `[Warning]` its Warning,
    `[Critical]` its Critical." The shared clause renders the code-severity ladder — "wrong or
    unsafe as shipped" (`devpro/clauses.py:223`) — into a seat whose role forbids code, and
    buries the bold lead in a bullet. Replace the interpolation and its sentence with the seat's
    own one-line bracket definitions: "**Severity by when the cost lands** — `[Critical]`: the
    passage is wrong or misleading as it stands; `[Warning]`: it reads, but the cost lands on the
    next change or reader; `[Note]`: correct, the point local tidiness. When uncertain which a
    finding takes, name the one whose cost lands sooner." The shared clause stays where its other
    users are (`git grep -n "REVIEW_SEVERITY" -- devpro` names `clauses.py`,
    `security_reviewer.py`, `architect.py`, `tech_writer.py`, `shell_dsl_coder.py` — none
    edited).
  - **G3** — the trigger's four statements become one and three pointers:
    - The owner: `devpro/definitions/skills/development/skill.py:446-448`, quoted: "the user
      judges the project to hold a coherent set of functionality" — no edit.
    - The Route row: `skill.py:43`, quoted: "the user judges the project at a coherent boundary"
      — becomes "the user judges the project to hold a coherent set of functionality".
    - The guide: `devpro/definitions/skills/guide.py:460-463`, quoted: "the periodic review
      interval's count of plans (this page's *Getting started*) has landed since the last
      periodic review, counted from the landing commits' messages, and a coherent feature
      boundary is reached. A review the user directs over accumulated work is this same
      review." — the sentence's final condition, "and a coherent feature boundary is reached",
      becomes "and the second condition the `development` skill's *Periodic review* states.";
      the count clause before it and the closing sentence are unchanged.
    - The CONVENTIONS leaf: `PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md:14-19`,
      quoted: "The periodic review runs at a coherent feature boundary, the user's direction: ..."
      — the restated trigger goes, and the rationale's current text stays in place. The
      paragraph's opening clause becomes: "The periodic review waits for the trigger the
      `development` skill's *Periodic review* states: the periodic review interval's count of
      plans landed, and the user's judgment that the project holds a coherent set of
      functionality. This leaf carries the why, not a second statement:" — followed by the
      rationale the leaf now holds ("a full project review makes sense only when ... not
      signal. The count below says when the review is *due*; this says when its result is
      worth anything."), unchanged.

- **Lifetime**: shipped — the rendered definitions and the install carry G2 and G3's skill and
  guide edits to users; the CONVENTIONS leaf is tracked.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just lint` (the definition modules), `just check-links` (the CONVENTIONS leaf) and
  `just dev-check-plan`, run once, at the package's end.

### R17 — Post-plan review of packages R10–R16

- **Seat**: the post-plan reviewers the development skill names for what R10–R16 changed
  substantively: `devpro-python-coder` (the Python, and `board.js`), `devpro-architect`
  (structure, and the project documents' claims about the code), `devpro-tech-writer`
  (`README.md` and the human-facing `--port` help), `devpro-prompt-engineer` (the model-facing
  definitions, the contract documents). Each writes their own review in `.devpro-temp/`;
  the session synthesizes them into `ACTIVE_PLAN_REVIEW.md`, one entry per defect.
- **Scope**: the changes R10–R16 landed, judged against the project documents and fitness for
  purpose, not against this plan's account of itself. R17 dispatches once R10–R16 are all
  `landed`.
- **Lifetime**: persistent — findings only.
- **Rating**: expert.
- **Done**: the findings reply returns; the review document holds the synthesis; the seats leave
  no tree change outside `.devpro-temp/` (`git status --porcelain -- . ':!.devpro-temp'` carries
  nothing they wrote).

## Post-plan burndown

The items R10–R16 above were drafted from `ACTIVE_PLAN_REVIEW.md` — the December 2026 periodic
review's synthesis — by R9. R9's remaining process runs before any item is dispatched: one
`devpro-prompt-engineer` usability review over the drafted items together, the `devpro-architect`
revision applied, then each item's row set by its state.

### R18 — Post-plan burndown: draft R17's items

- **Seat**: `devpro-architect`, plan drafting.
- **Scope**: the review document R17 synthesizes, and this plan's package list.
- **Lifetime**: persistent — the drafted items are tracked work.
- **Rating**: expert.
- **Done**: the drafted items are in this plan and `just dev-check-plan` passes over it.

The draft below is R18's product: packages R19–R20 fix the review's post-plan findings, grouped
by the review document's root-cause sections (H — the documents R10–R16's own fixes left; I — the
code), one package per group. The dropped nits (none in H–I), the owner-held-out items and the
unsettled R3 one-liners are not work here. One docketed item is held out of R19: the
`shipped-files.md:185` one-word scope fix — a review finding proposed spelling the sentence's
head noun "An opencode user-level install"; that would attach the opencode scope to the
sentence's rendering clause, which holds for claude too: the install renders definitions
whatever its level
(`devpro/install/install.py:541`, `renders = render_all(ctx)` unconditional;
`devpro/render.py:287-298`, every definition the plugin ships rendered; `devpro/components.py:44-47`,
the profiler skill named by no component and so shipped on every selection), and the sentence's
resource-copy half is already scoped in place (`shipped-files.md:187`, "under opencode it copies
its entry and the guardrail resource beside it"). The wording fix the finding wants lives in the
copies clause, not the head noun — held out for the owner's ruling.

### R19 — group H: the documents R10–R16's own fixes left

- **Findings**: H1–H11 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: ten files, one to three edits each.

  - **H1** — `README.md:120-125`. Quoted, from the paragraph's second sentence through its last:
    "`devpro install . --dry-run` writes nothing and lists what the install would create, change
    and remove — but its removals list is complete only where an install already stands: the first
    install's dry run does not name a hand-written file or safety copy inside the directory, and
    the run that follows deletes it without saying so. A file you mean to keep lives outside the
    directory, before the first install as after." The dry run's removals list is complete in every
    state — the preflight diffs the managed tree file by file before any install; the silent
    deletion is the *real run's*, which lists none of its removals. The two sentences become one:
    "`devpro install . --dry-run` writes nothing and lists what the install would create, change
    and remove, a hand-written file or safety copy inside the directory among the removals — but
    the real run, which replaces the plugin directory whole before it writes, lists none of its
    removals, so a file you mean to keep lives outside the directory."
  - **H2** — `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md:85-87`. Quoted:
    "The account's parent is the reporting session itself, so an opencode agent carries no
    `parent`, and an entry whose `agent` names nothing reports no `name`." R13 dropped `parent`
    from the snapshot shape; the clause about the dropped field survives. The sentence loses
    "so an opencode agent carries no `parent`", becoming: "The account's parent is the reporting
    session itself, and an entry whose `agent` names nothing reports no `name`."
  - **H3** — `devpro/profiler/read.py:456-458`, the `dispatcher_of` docstring. Quoted: "0 where
    nothing did, and 0 at the session where the walk meets one it has already visited." The cycle
    break (`read.py:480-482`) fires before the hue read: the root hue there is the last step's own
    — the walk's initial 0 where the cycle is met on the first step, as the code's own comment
    (`read.py:481`, "the root hue is the step's own") states. The quoted half-sentence becomes:
    "0 where nothing did, and the step's own hue where the walk meets one it has already visited —
    the walk's initial 0 where that meeting is the first step."
  - **H4** — `devpro/definitions/skills/development/skill.py:253-255`. Quoted: "**dispatch note**
    — the identifier of the dispatched agent run a package is under, as the activity capture
    records it, written into the package's row's `Dispatch` cell once the capture holds the
    dispatch's record." The note is written only for a background launch, as SPEC now states
    (`PROJECT_DOCS/SPEC/plan-status-form.md:82-85`, quoted: "for a dispatch launched in the
    background alone — a call that waited on its child writes none") and the code gates on
    (`devpro/profiler/capture.py:334-341`). The definition gains the clause in the SPEC's wording
    after "once the capture holds the dispatch's record": ", for a dispatch launched in the
    background alone — a call that waited on its child writes none". The sentence after continues
    unchanged.
  - **H5** — `PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md:14-21`. Quoted: "The
    periodic review waits for the trigger the `development` skill's *Periodic review* states: the
    periodic review interval's count of plans landed, and the user's judgment that the project
    holds a coherent set of functionality. This leaf carries the why, not a second statement:" —
    the conditions are restated inside the sentence that disclaims restating them. Three parts:
    the first sentence ends at "states." — the colon and both conditions go; the two sentences
    closing the paragraph — "a full project review makes sense only when the project holds a
    coherent set of functionality — because the review's purpose is high-level signal, and a
    project mid-flight distracts it with undone work that is not signal." — stay unchanged; and
    the paragraph's final sentence — "The count below says when the review is *due*; this says
    when its result is worth anything." — is replaced, its referent dead: the binding sits in
    the leaf's fenced block at `:6`, above the paragraph, not below it. It becomes: "The
    `{PERIODIC_REVIEW_INTERVAL_TERM}` above says when the review is *due*; this says when its
    result is worth anything." — the term the project's placeholder convention spells for the
    development skill's own tuning table (`devpro/definitions/skills/development/skill.py:74`,
    the row written from `{PERIODIC_REVIEW_INTERVAL_TERM}`; `:19` gives its fill), not a third
    spelling beside the fenced block's key.
  - **H6** — `devpro/definitions/agents/prose_architect.py:44-46`. Quoted: "**Severity by when the
    cost lands** — `[Critical]`: the passage is wrong or misleading as it stands; `[Warning]`: it
    reads, but the cost lands on the next change or reader; `[Note]`: correct, the point local
    tidiness. When uncertain which a finding takes, name the one whose cost lands sooner." The
    block is a word-for-word copy of the span's wording (`devpro/clauses.py:223`) with the code
    noun dropped — the `[Warning]` text and the tail are lifted verbatim — where the seat's
    siblings narrow the span instead of copying it (`tech_writer.py:169-170`, quoted: "A
    document's Critical is a reader who cannot succeed: a flatly wrong claim...";
    `security_reviewer.py:102-104`, quoted: "This calibration narrows the span's Critical to
    hazards rather than replacing it"). Three edits:
    - `:3-5` gains the sibling's import: `from devpro import clauses`;
    - `:19` the body becomes an f-string: `body="""` → `body=f"""` (the body holds no literal
      braces — the only replacement brace the f-string reads is the interpolation's);
    - `:44-46` the block becomes the span, interpolated and narrowed, the bracket codes kept:

      "{clauses.REVIEW_SEVERITY} For a passage of prose the span narrows: `[Critical]` the passage
      drives its reader to a wrong result — a wrong number, a wrong name, an instruction that does
      not work; `[Warning]` the passage reads, but a careful reader stumbles — a stutter, a buried
      subject, a sentence that takes a second read; `[Note]` correct, the point local tidiness."

      The span's own closing sentence ("When uncertain which severity a finding takes, name the
      one whose cost lands sooner.") arrives with the interpolation; the verbatim tail is not
      rewritten.
  - **H7** — `PROJECT_DOCS/SPEC/guide-and-readme.md`, two edits.
    - `:114-115`, the dashboard item. Quoted: "- the dashboard: `devpro dashboard`, the project
      and the port it serves, its URL and its two views, and the stop in its nav;" — the README's
      dashboard paragraph is a port *rule* (`README.md:177-180`: the `--port` flag, the no-flag
      fallback, the bound-port refusal with `error: cannot listen: ...` and exit 2), and the item
      gives the README owner nothing to check the flag against. It becomes: "- the dashboard:
      `devpro dashboard`, the project and `--port` its help states, its URL and its two views, and
      the stop in its nav;"
    - After the bullet ending "what using devpro gets the user", before the bullet opening "a
      minimal installation path, with no runner recipe:" — the README's section order, Requirements
      (`README.md:45-56`) before Quick Start Guide (`README.md:58`) — the list gains one item
      naming the floors and each consequence: "- the requirements and supported platforms: the
      platforms and the harnesses devpro runs on, the Python 3.11 floor an older interpreter is
      refused naming, the `just` 1.33.0 floor the include lines need where no install checks the
      version, and `perl` on `PATH` with core `JSON::PP` for the claude guardrail hook the install
      skips — with its registration and one line of why — where they are missing;"
  - **H8** — `PROJECT_DOCS/SPEC/guide-and-readme.md:118-119`. Quoted: "- updating: the brew and
    pipx update lines, the dry-run preview of an install, and what an install run from the
    project's own copy passes over;" — "passes over" resolves to nothing from SPEC alone; the
    README's own text names it (`README.md:111-116`, quoted: "a `tools/devpro.sh`, ... one run
    from the project's own copy, as the wrapper runs it, passes over that copy and the wrapper
    that runs it — writing everything else"). The item becomes: "- updating: the brew and pipx
    update lines, the dry-run preview of an install, and what an install run from the project's
    own copy passes over — the `tools/devpro/` copy and the `tools/devpro.sh` wrapper, replaced
    only by an install run from the global devpro;"
  - **H9** — `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md:97-98`. Quoted: "A
    parent whose child died keeps the child in its own next idle's account and so in the column
    until then — the freshness the SPEC leaf states." "its own next idle" reads the child's; the
    account is the reporting session's (`:77-78`, quoted: "A held pairing is dropped when its
    reporting session's next idle omits the child, not when the child idles under its own id.").
    It becomes: "A parent whose child died keeps the child in the reporting session's next idle's
    account and so in the column until then — the freshness the SPEC leaf states."
  - **H10** — the manifest-guard paragraph moves to its home,
    `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-operational-context-stamp.md`. R10's A7
    landing put it in the module docstring (`devpro/profiler/directives.py:5-10`), where
    per-capture timing and manifest guards belong to the stamp's contract document. Two edits:
    - `directives.py:5-10` — quoted: "Read when a capture stamps a session-start record
      (`read_stamp`) — claude's on each `SessionStart`, and the opencode capture's on a session's
      first record, which walks the same set and hashes it by the same construction in the
      plugin's TypeScript; the manifest write each guards on its own side, this one on the
      per-file digests being empty and the TypeScript's on the stamp's `directives` being null,
      the same cases through each reader's null-where-none rule." — the sentence goes from the
      docstring, and the next sentence's opening is amended to keep its antecedent: "The set is
      whatever stands at that moment" becomes "The set is whatever stands when the stamp is
      taken". The rest of the docstring is unchanged.
    - `the-operational-context-stamp.md`, after the sentence ending "so a store may hold
      several." (`:26`) — the guards, which it nowhere states, in the leaf's own words, each file
      named once for attribution: "The manifest write each capture guards on its own side is one
      rule's two forms — no digest, no manifest: the Python capture's writes none where the
      stamp's per-file digests are empty (`devpro/profiler/directives.py:133-134`), the plugin's
      TypeScript's where the stamp's `directives` is null
      (`devpro/harnesses/resources/opencode/profiler.ts:715`) — a digest's absence the same
      `null` a session-start record carries under either capture." The per-capture timing — the
      record each capture stamps, claude's every `SessionStart` whatever the store holds,
      opencode's the one a stat finds the store absent or empty for — is not carried over: the
      leaf states it already (`:21-26`).
  - **H11** — `devpro/dashboard/cli.py:51`, the `--port` help. Quoted: "the port to bind on
    127.0.0.1, 0 to 65535; default %(default)s, and then the port an earlier stopped dashboard
    held where it comes free within a short wait, else a free port the system chooses" — "default
    0" renders as the takeover port itself, where the default *asks for* it, and an explicit
    `--port 0` is identical to the default (`devpro/dashboard/server.py:174`; the ask is
    `_bind`'s `previous` branch, taken where `previous` is not None — on a first start
    `previous` is None and `0` binds the system's free port straight away,
    `devpro/dashboard/server.py:170-184`). `0` becomes the subject that asks: from "; default
    %(default)s, and then the port" to "; `0` is the default and asks for the port", so the help
    reads: "the port to bind on 127.0.0.1, 0 to 65535; `0` is the default and asks for the port
    an earlier stopped dashboard held where it comes free within a short wait, else a free port
    the system chooses".

- **Lifetime**: shipped — H1 reaches users through the README; H4 and H6 through the rendered
  definitions (the install re-renders them); H11 through the CLI's help; the rest tracked.
- **Rating**: mechanical — every edit above is enumerated.
- **Done**: `just lint` (the two docstring modules, the two definition modules and the dashboard
  CLI are in its programs) and `just check-links` (`README.md`, the ARCHITECTURE leaves, the SPEC
  leaf and the CONVENTIONS leaf are in its scan), then `just dev-check-plan`, run once, at the
  package's end. `just test` is not named by decision: the package edits no code the suites read
  — the dashboard, profiler and render suites are placeholders
  (`tests/dashboard/test_dashboard.py:1-2`, `tests/profiler/test_profiler.py:1-2`,
  `tests/render/test_render.py:1-2`) — and the checkpoint gates run over the plan's landing
  commit, not over each package's
  (`PROJECT_DOCS/CONVENTIONS/planning-and-execution/the-gates.md:9-12`), `just test` among them.

### R20 — group I: the code R10–R16's own fixes left

- **Findings**: I1–I4 in `ACTIVE_PLAN_REVIEW.md`.
- **Scope**: `devpro/profiler/read.py`, `devpro/kanban/server.py`, `devpro/dashboard/server.py`.

  - **I1** — `devpro/profiler/read.py:31-32`, the `read_trace` docstring. Quoted: "The records a
    trace holds: a torn line is skipped, and so is a line parsing to a non-dict — the store's only
    writer appends objects, so either is a malformed write." The "line-per-record" identity
    overstates the writer's shape: a record can carry several calls or agent ids. The docstring
    states the rule the code exercises (`read.py:33-43`) instead of a shape it follows: "The
    records a trace holds: each line that parses to a dict is kept whatever it carries; a line
    that does not, or parses to a non-dict, is skipped — the store's only writer appends objects,
    so either is a malformed write."
  - **I2** — `_AGENT_FIELDS` checks required-ness, not shape (`devpro/kanban/server.py:129-131`,
    quoted: `for name in _AGENT_FIELDS: if name == "id" or name in agent: _text(agent, name,
    f"agents[].{name}")`) — a `parent` key R13 dropped from the shape is still held when posted.
    Either the validator refuses keys outside `_AGENT_FIELDS` — a `BadRequest` naming the key,
    beside the required-`id` check it already makes — or the endpoint's body description states
    the pass-through. The criterion is the contract document's own field set, not the body
    description I3 writes and not what a bridge happens to send today: the shape and the panel's
    boundary rule the ARCHITECTURE leaf states
    (`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md:14-25` — the agent state's
    shape `:14-21`, the `400` naming the field `:23-25`); the SPEC kanban leaves state the
    outcomes, and no leaf beneath them carries the field set. I2 reads that file and decides by
    what its shape covers. Order with I3: I3 first — I2 edits the docstring entry as I3 leaves
    it, only where its decision is to state the pass-through there. The opencode bridge posts
    none (`devpro/harnesses/resources/opencode/bridge.ts:136-147`, quoted in
    `ACTIVE_PLAN_REVIEW.md` I4's neighborhood: agents built as `{id, name, target, model}`).
  - **I3** — the endpoint's body description carries none of its refused cases
    (`devpro/kanban/server.py:28-32`, quoted: "- `POST /api/agent-state` `{"project", "source":
    {"harness", "session", "pid"}, "taken_at", "agents": [{"id", "name", "model", "target"}]}`:
    one session's running dispatches, as a harness bridge reports them; answers `{}` where held
    or dropped as older than the one held, 400 with `{"error": ...}` naming the field where the
    body is not of that shape, and 409 where its `project` is not the board's.") — which fields
    are required, of what type, and the 400 text each refusal names live only in `_report_of`
    (`:109-132`). One home, named: a module constant in `devpro/kanban/server.py`, a single table
    literal named once — `_AGENT_STATE_FIELDS` — one row per body field, each row the field's
    key, its required-ness as its check enforces it, its type, and the refusal text its check
    raises. The key set, precisely, the dotted keys `_report_of`'s raises already name
    (`:112-131`): `project`, `source`, `source.harness`, `source.session`, `source.pid`,
    `taken_at`, `agents`, `agents[].id`, `agents[].name`, `agents[].model`, `agents[].target` —
    `id` required, `name`, `model` and `target` where present, as `_AGENT_FIELDS` holds today,
    whose names are the `agents[]` rows' and stand in the table alone. Both sides read that one
    literal: `_report_of`'s checks apply the table — a row's refusal text is the 400 text its
    check raises, the wording the 400s carry — and the docstring's `POST /api/agent-state` entry
    names the constant for its shape instead of restating it. The observation: the checks are the
    table's application, so the docstring's shape and the 400 texts are one artifact, and no
    prose copy stands beside the code to drift.
  - **I4** — the page render joins every session to render one
    (`devpro/dashboard/server.py:230-237`, quoted: `session_record = session_for(PAGE_PREFIX +
    session, self.root)` ... `sessions = read_sessions(self.root)` ...
    `next(chosen for chosen in joined_sessions(sessions) if chosen["id"] == session_record["id"])`):
    each page request reads every store twice — `session_for`'s own read, then `read_sessions` —
    ~205–230 ms per miss, where the one session could be joined from the list already read; and
    the bare `next(...)` raises a latent `StopIteration` where a store vanishes between the two
    reads. The criterion: the branch that drops the double read is preferred — one
    `read_sessions` in `page`, the session looked up in that list, the join drawn from it,
    `Depth` threading the same one list as before (`:241-247`, which already carries `sessions`)
    — and it closes the vanish window by construction: `session_for` is itself a lookup over a
    `read_sessions` list (`devpro/profiler/pages/session.py:741-742`), answering `None` where
    the session is absent, and `joined_sessions` maps the list one to one
    (`devpro/profiler/read.py:93-98`), so a session the lookup found cannot miss in the join.
    The `next(..., None)` default is taken only where the executor names the failing case a
    separate read answers that the list read cannot — and runs that case before choosing.

- **Lifetime**: shipped — I2's validation and I4's join reach users through the served board and
  pages; I1 and I3 are docstrings, tracked.
- **Rating**: expert — I2's refuse-or-state choice, I3's table and I4's join shape are the
  executor's to get right, not to type.
- **Done**: `just lint` (mypy's program is `devpro devtools` — `justfile:229` — and the
  package's three files, `profiler/read.py`, `kanban/server.py` and `dashboard/server.py`, are
  inside it) and `just dev-check-plan`, run once, at the package's end.
