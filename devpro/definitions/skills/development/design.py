"""The development skill's `references/design.md` body."""

from devpro import clauses

from .skill import ARCHITECTURE_DELTA_TERM, CODE_DELTA_TERM, DESIGN_SUMMARY_LINE_TERM, SPEC_DELTA_TERM

DESIGN_BODY = f"""The opening and entries a design's final form holds (SKILL.md, *Design*), in the sections it carries.

- A design opens with a level-1 heading naming the change, then its intent statement before any `##`
  heading, then this line as its own paragraph, verbatim apart from where it wraps:
  "{DESIGN_SUMMARY_LINE_TERM}"
  A diced design holds all three in its `entry-point.md`. *Purpose:* a reader of the entries knows
  what they are for, and a summary is never checked against them.
- `{SPEC_DELTA_TERM}` and `{ARCHITECTURE_DELTA_TERM}` hold one `###` entry per leaf they change; in an
  undiced document, one per section at the level whose `#anchor` the entry's heading links. An entry
  runs to the next `#`, `##` or `###` heading, so a `####` heading inside it is part of its body.
  - The heading of an entry for a diced document names the leaf: a markdown link where the leaf
    exists, plain text where the change creates it.
  - The heading of an entry for an undiced document names the document and section: a markdown link
    to the section's `#anchor` where the section exists, plain text where the change creates it.
  - The body, in that document's voice, is exactly one of: one or more pairs of a passage of the
    target and its replacement; the whole text of a new leaf or section; a statement that the leaf
    or section is removed. Each passage, each replacement and each whole text is a fenced block, a
    pair's passage marked `**As it stands:**` and its replacement `**Becomes:**`. A passage writes each
    link as its target holds it — relative to the target's directory, spelled as the target spells the links it already
    holds — unlike the entry's heading, which links relative to the design file.

  *Purpose:* an entry is applied to its target as written, with nothing left to interpret, and the
  headings and tables it carries are never read as the design's or the plan's own.
- `{CODE_DELTA_TERM}` holds every code change the design makes, a change that implements one of its
  `{SPEC_DELTA_TERM}` or `{ARCHITECTURE_DELTA_TERM}` entries included; those entries change only
  their documents. It holds one `###` entry per leaf or section the code is held to. Code that no
  leaf or section describes gets an entry under `{ARCHITECTURE_DELTA_TERM}` describing it, and its
  change a `{CODE_DELTA_TERM}` entry held to that description.
  - The heading names the leaf or section whose statements the entry's code change must keep true,
    as for the other deltas: a link where it exists, plain text where this design creates it.
  - The body holds two parts, each opened by its label at the start of a line, leading spaces
    aside, with nothing before the first: `**CODE:**`, the code change, then `**TEST:**`, the
    design of the tests that show it. What a part holds is the design's own; `**TEST:** none` is a
    test part.
  - The code part states, for new behavior, what the code does to meet the leaf or section; for a
    fix, what the code does against what the leaf or section says; for a refactor, what changes in
    the code and that the leaf or section stays true. Nothing is applied to the leaf or section.
  - The test part is the entry's test entry. Before designing it, look for the existing tests and
    fixtures near the code the change touches. For each test, it gives: whether it is new, changes
    a named existing test, or splits a named larger existing test that covers it; the behavior the
    test shows, as a SPEC.md or ARCHITECTURE.md statement gives it; its tier, unit only for an
    interface, tricky logic or tricky math, and otherwise an integration test; its oracle, the
    source of its expected answer, never the code's own output; its setup, what runs real and what
    is faked, each fake at a collaborator's public interface; and the wrong implementation it fails
    on. A test whose setup resembles an existing fixture states why it does not use that fixture,
    and what its own setup adds to the suite's run time. After the tests, it names each existing
    test the change makes obsolete or changes, and what becomes of it: deleted, or its new
    expectation.
  - Two cases are called out. An entry whose `**CODE:**` is none may have tests that make an
    existing behavior an invariant. A change that keeps behavior has a `**TEST:**` of none where no
    existing test is expected to break, which the package's done-line run confirms; otherwise its
    `**TEST:**` names each existing test the change would break as over-catching, to be loosened
    or deleted, never updated to the new code.

  *Purpose:* each designed code change answers to a statement the documents make and arrives with
  its tests designed, so no design lands code the documents do not describe and no executor
  decides what a test shows.

A test entry is designed to these criteria, which the coding seats carry too:

{clauses.TESTS_PROTECT_LOGIC}

{clauses.INTEGRATION_ARTIFACT}

Its mocking threshold is the one the seat that writes its tests carries. The coders carry this one:

{clauses.MOCKING_THRESHOLD_GENERAL}

The platform experts carry this one:

{clauses.MOCKING_THRESHOLD_PLATFORM}"""
