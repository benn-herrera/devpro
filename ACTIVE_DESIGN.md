# A test justifies setup it does not share

In every project the shipped process runs, a test whose setup resembles an existing fixture states
why it does not use that fixture, and what its own setup adds to the suite's run time. The test
review finds one that gives no reason.

The preceding is a summary of the detailed design below. Summaries are unavoidably lossy. The summary text is not to be consistency checked. The design is authoritative.

## ARCHITECTURE delta

### [subsystem-map.md](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**As it stands:**

```markdown
  part holds, which its author designs after looking for the existing tests near the code the
  change touches: for each test, whether it is new, changes a named existing test, or splits a
  named larger existing test that covers it; the behavior it shows, as a SPEC.md or
```

**Becomes:**

```markdown
  part holds, which its author designs after looking for the existing tests and fixtures near the
  code the change touches: for each test, whether it is new, changes a named existing test, or
  splits a named larger existing test that covers it; the behavior it shows, as a SPEC.md or
```

**As it stands:**

```markdown
  the code's own output; its setup, what runs real and what is faked, each fake at a
  collaborator's public interface; and the wrong implementation it fails on; then each existing
```

**Becomes:**

```markdown
  the code's own output; its setup, what runs real and what is faked, each fake at a
  collaborator's public interface, and, where that setup resembles an existing fixture, why it
  does not use that fixture and what its own setup adds to the suite's run time; and the wrong
  implementation it fails on; then each existing
```

**As it stands:**

```markdown
  never updated to the new code. The tier rule is the design reference's own; the other criteria
  a test entry is designed to are the coding seats' clauses `clauses.TESTS_PROTECT_LOGIC`,
  `clauses.INTEGRATION_ARTIFACT` and the two mocking thresholds,
```

**Becomes:**

```markdown
  never updated to the new code. The tier rule and the fixture rule are the design reference's
  own; the other criteria a test entry is designed to are the coding seats' clauses
  `clauses.TESTS_PROTECT_LOGIC`, `clauses.INTEGRATION_ARTIFACT` and the two mocking thresholds,
```

**As it stands:**

```markdown
  tests show. The coder may look up and read existing tests near the code the `**CODE:**` part
  changes, to judge whether a designed test overlaps one, whether changing an existing test serves
  better than adding one, or whether a larger existing test should be split; it reads tests to
  settle those questions, never to survey the suite. It judges by `clauses.TEST_REVIEW`, under
  which a missing test is a finding only where a plausible wrong implementation passes every test
  already designed or written, the existing tests it read among them, and a test whose setup
  resembles an existing fixture, with no stated reason, is a finding.
```

**Becomes:**

```markdown
  tests show. The coder may look up and read existing tests and fixtures near the code the
  `**CODE:**` part changes, to judge whether a designed test overlaps one, whether changing an
  existing test serves better than adding one, or whether a larger existing test should be split;
  it reads them to settle those questions, never to survey the suite. It judges by
  `clauses.TEST_REVIEW`, under which a missing test is a finding only where a plausible wrong
  implementation passes every test already designed or written, the existing tests it read among
  them. It also finds a test whose setup resembles an existing fixture, with no stated reason.
```

## Code delta

### [subsystem-map.md](PROJECT_DOCS/ARCHITECTURE/subsystem-map.md)

**CODE:** The two texts the leaf's changed passages describe come to say what those passages now
say.

- The test entry in the design reference (`devpro/definitions/skills/development/design.py`)
  gains one sentence, after the sentence that lists what the test part gives for each test (the
  one ending "and the wrong implementation it fails on.") and before "After the tests, it names
  each existing test": "A test whose setup resembles an existing fixture states why it does not use
  that fixture, and what its own setup adds to the suite's run time."
- `clauses.TEST_REVIEW` (`devpro/clauses.py`) gains one item, after *Form pins* and before the
  missing-test sentence: "*Unshared setup*: a test whose setup resembles an existing fixture, with
  no stated reason — move it onto the fixture, or state the reason."

- The test entry's "look for the existing tests near the code the change touches"
  (`design.py`) and the test-review brief's "read existing tests near the code" (`skill.py`) name
  fixtures beside tests, and the brief's "it reads tests to settle those questions" reads "it reads
  them".

**TEST:** none: model-facing text; `just render-diff` shows the rendered change.
