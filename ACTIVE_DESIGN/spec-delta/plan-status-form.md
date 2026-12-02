# [Plan Status Form](../../PROJECT_DOCS/SPEC/plan-status-form.md)

**As it stands:**

```
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**, and so does a follow-up message that resumes a dispatch to
  work under a work package, the whole design or the whole plan: `devpro-dispatch: <target>` as
  the first line of the brief or follow-up message holding a non-whitespace character, `<target>` the package's ID, `design`, `plan` or `no-doc-or-ticket`. Any other brief or follow-up message
  carries no header line.
```

**Becomes:**

```
- A brief dispatched under a work package, or attending the whole design or the whole plan under
  way, opens with a **header line**: `devpro-dispatch: <target>` as the first line of the brief
  holding a non-whitespace character, `<target>` the package's ID, `design`, `plan` or
  `no-doc-or-ticket`. Under opencode a follow-up message that resumes a dispatch to work under a
  work package, the whole design or the whole plan opens with a header line in the same form, and
  any other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`. Under claude
  every dispatched brief opens with a header line — `no-doc-or-ticket` where it attends none of these — the dispatch's
  description opens with the same target in brackets and a space, `[P2] fix the parser`, and a
  follow-up message carries no header line.
```

**As it stands:**

```
- A dispatch note is written once the capture holds the dispatch's record, by the activity
  capture, into the row of the package the dispatched brief's header line names, or a resuming follow-up's
  header line names, and nothing is read from the brief or the follow-up beyond that line's
  declaration. The Dispatch cell is the capture's to write, and no
  session edits it by hand.
```

**Becomes:**

```
- A dispatch note is written once the capture holds the dispatch's record, by the activity
  capture, into the row of the package the dispatched brief's header line names, once per
  dispatch, at its launch, and nothing is read from the brief beyond that line's declaration.
  Under opencode a resuming follow-up's header line writes the resumed dispatch's note into the row
  it names as well; under claude a follow-up writes none. The Dispatch cell is the capture's to
  write, and no session edits it by hand; it records the dispatches that worked the package.
```

**As it stands:**

```
- While the plan under way exists at the project root, the capture enforces the header line at the
  dispatch itself:
```

**Becomes:**

```
- Under opencode, while the plan under way exists at the project root, the capture enforces the
  header line at the dispatch itself:
```

**As it stands:**

```
the form is named there, as it is today.
```

**Becomes:**

```
the form is named there, as it is today.
- Under claude the **dispatch gate**, a hook entry beside the capture's, enforces the dispatch's
  form at every dispatching call, at every depth, whether or not the plan under way exists: a
  dispatch is refused unless its brief opens with a header line whose target is a row of the
  status table or one of `design`, `plan` and `no-doc-or-ticket`, it runs in the background, and
  its description opens with that target in brackets and a space. The refusal names what was
  missing — for a description whose bracketed target differs from the header line's, both values —
  the accepted form and the valid targets; it reaches the dispatching agent, no child starts, and
  the dispatcher corrects the call and reissues. A failure of the gate's own refuses the call the
  same way, naming the gate's failure. The one call that passes unjudged is one whose gate runs
  past its hook's timeout, which the harness lets through. A follow-up is not judged: under claude
  a dispatch keeps the target it launched with for its life, and work needing another target is a
  new dispatch.
```

**As it stands:**

```
any other brief or follow-up message carries none.
```

**Becomes:**

```
any other brief or follow-up message opens with `devpro-dispatch: no-doc-or-ticket`.
```

**As it stands:**

```
made then — one that writes the plan's or the design's first draft among them — carries no header
  line, and no note is written for it.
```

**Becomes:**

```
made then — one that writes the plan's or the design's first draft among them — opens with a header
  line as any brief does, and no note is written for it.
```

**As it stands:**

```
follow-up message carries no header line.
```

**Becomes:**

```
follow-up message carries no header line. Under either harness, a dispatch an agent makes from
  inside its own dispatched work takes the target its own brief's header line names.
```

