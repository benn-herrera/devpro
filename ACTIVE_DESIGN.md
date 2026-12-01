# The dispatch gate: the header line enforced at the dispatch

For the owner and the sessions that dispatch work under a plan. The Dispatch cell's binding no
longer rests on an agent's memory: while the plan under way exists, the capture validates the
header line at the dispatching call itself and refuses a malformed dispatch — naming what was
missing, the accepted form and the valid targets — so every dispatch that is not declared
unaffiliated is attributed by construction. Under opencode the gate is the before-hook's to
enforce; under claude the requirement is stated and the mechanism is the claude ticket's to
decide, the review's facts recorded beside it.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

The implementation's three literal homes, each a place the vocabulary's words stand and the work
must touch together: `devpro/definitions/skills/development/skill.py`'s dispatch-note bullet
(:259), `devpro/profiler/read.py`'s `WHOLE_DOCUMENTS` (:135) and the resource's
`WHOLE_DOCUMENTS` literal (`devpro/harnesses/resources/opencode/profiler.ts:704`) — the last two
held to one text by `tests/profiler/test_dispatch_note.py`. Three facts the tree does not
establish, which the work runs before it lands: whether a throwing opencode before-hook denies the
call at runtime (the typings' `ToolFailures` and the capture's own comment say so; no test has
shown it); whether the `Agent` call's input at `execute.before` carries its brief field at runtime
(the typing promises `unknown`); and, on claude, the hook ordering and denial path a gate can use.

## SPEC delta

### [Plan Status Form](PROJECT_DOCS/SPEC/plan-status-form.md)

**As it stands:**

```
the package's ID, `design` or `plan`. Any other brief or follow-up message carries no header line.
```

**Becomes:**

```
the package's ID, `design`, `plan` or `no-doc-or-ticket`. Any other brief or follow-up message
carries no header line.
```

**As it stands:**

```
The Dispatch cell is the capture's to write, and no session edits it by hand.
```

**Becomes:**

```
The Dispatch cell is the capture's to write, and no session edits it by hand.
- While the plan under way exists at the project root, the capture enforces the header line at the
  dispatch itself: a subagent dispatch whose brief carries no header line, or whose target names no
  row of the status table and is none of `design`, `plan` and `no-doc-or-ticket`, is refused at the
  dispatching call, the refusal naming what was missing, the accepted form and the valid targets,
  and the dispatcher corrects the brief and reissues; a resuming follow-up without its line is
  refused the same way. Where the plan under way does not exist, nothing is refused: a dispatch
  made then — one that writes the plan's or the design's first draft among them — carries no header
  line, and no note is written for it. `no-doc-or-ticket` is one of the header line's targets, and
  a dispatch the capture read as `no-doc-or-ticket` is the dispatcher's declaration: the dispatch is
  recorded, and no note is written, the Dispatch cell left empty. What remains visible beside the
  gate is what stderr already carries: a first line opening with the header word and not parsing as
  the form is named there, as it is today.
```

## ARCHITECTURE delta

### [The dispatch note write](PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md)

**As it stands:**

```
A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a header line
is named on stderr as well, and its dispatch shows unjoined.
```

**Becomes:**

```
A brief whose first non-blank line opens with `devpro-dispatch` but does not parse as a header line
is named on stderr as well; while the gate applies, it is refused before the call runs, and where
it does not, its dispatch shows unjoined.

The gate. The gate's trigger is the one plan under way's existence, checked the way the tree's own
readers check it: `ACTIVE_PLAN.md` at the project root, else the `ACTIVE_PLAN/` tree's entry point
(`devpro/profiler/directives.py`'s `PLAN_FILES`, and the state-table reminder's file-or-directory
test). Where it does not exist, there is no header-line requirement: nothing to attribute to, and
no tax on a dispatch — and a dispatch made then, one that writes the plan's or the design's first
draft among them, is ungated. Where the plan under way exists, the capture validates the dispatch
act itself at the dispatching call. Under opencode the capture judges the call in its
`execute.before` hook: the hook receives the tool's name and the call's input, and its failure the
host reports as the call's own error — the call never runs and never reaches `execute.after`. Under
claude the capture's synchronous `PreToolUse` entry on `Agent` is the one hook the capture holds in
band, the call waiting on it, and today it denies nothing: its subcommand exits 0 on every path,
the event's handling returns before any append and writes no `PreToolUse` record, and a refusal
message through the hook as it stands reaches the user's permission flow, never the dispatching
agent. What claude can enforce today is post-hoc visibility alone; the requirement — a dispatch
without the header line, or with a target outside the vocabulary, must not pass silently, and the
dispatcher must learn of the refusal in a form it can act on — is stated, and the mechanism that
delivers it on claude is the claude ticket's to decide. The gate judges the dispatching call's
brief and the resuming follow-up's message: a missing header line is refused, and a target that is
neither a row of the status table nor one of the literals `design`, `plan` and `no-doc-or-ticket`
is refused, the refusal naming what was missing, the accepted form and the valid targets — the
draft, error check and revise loop the dispatcher already works — and nothing else is read of the
brief. A `SendMessage` call whose `to` names a session whose store file exists is a resuming
follow-up — the store's existence being the acknowledgement the pre-call gate can read, as
`resumed`'s own test reads it after the call — and its message is judged; one whose `to` names no
session a store holds is no resume, and no gate applies to it. `no-doc-or-ticket` is one of the
header line's targets: the dispatch records, and no note is written, the Dispatch cell left empty
and no card's dot naming it. A dispatch the capture read as `no-doc-or-ticket` is the dispatcher's
declaration — that is the residual the gate cannot close, and what remains visible beside it is
stderr's: the malformed first line the capture names today.
```
