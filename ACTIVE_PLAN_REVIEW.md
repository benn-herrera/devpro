# Post-plan review — a test justifies setup it does not share (U1)

Reviewers: `devpro:prompt-engineer`, `devpro:architect`, each given the project documents and
`ACTIVE_DESIGN.md`, not the plan. Change reviewed: commit ccecf219, read in the rendered
references after `just retake-reference`. Both reviewers found the two added sentences true to the
design and placed where it specifies; the findings concern the text around them.

## R1 — Nothing directs the designer or the test reviewer to look at fixtures (warning)

The design reference's test entry tells the designer to "look for the existing tests near the code
the change touches" (`devpro/definitions/skills/development/design.py`), and the development skill's
test-review brief lets the coder read existing tests only, to settle three named questions, "never to
survey the suite" (`devpro/definitions/skills/development/skill.py`). A fixture often lives outside
the tests (`conftest.py`), so a designer can miss it and a reviewer cannot look for it without
breaking the brief; the new rule then never fires at design time. `PROJECT_DOCS/ARCHITECTURE/subsystem-map.md`
restates both passages.
Fix: "existing tests" becomes "existing tests and fixtures" in both, and in the leaf's restatements.
(prompt-engineer 1)

## R2 — `subsystem-map.md` names one rule as the design reference's own; now there are two (warning)

`subsystem-map.md` says "The tier rule is the design reference's own; the other criteria a test
entry is designed to are the coding seats' clauses …". The fixture rule is the design reference's
own too: no interpolated clause carries it. Fix: name it beside the tier rule. (architect W1)

## R3 — `subsystem-map.md`'s second new passage reads as part of the missing-test rule (note)

"…the existing tests it read among them, and a test whose setup resembles an existing fixture, with
no stated reason, is a finding." first reads as one more item of the list before it. Fix: end the
sentence at "among them." and state the fixture finding as its own sentence. (prompt-engineer 2)

## Seen, not burndown

- `subsystem-map.md` restates the test entry and the test-review brief nearly word for word, with
  nothing keeping it in step with `design.py` and `clauses.TEST_REVIEW`. This predates U1.
  (prompt-engineer 3)
- The design reference asks for the reason and the run-time cost; `TEST_REVIEW` finds a missing
  reason only. This is the owner's settled wording. (architect N1, prompt-engineer)
