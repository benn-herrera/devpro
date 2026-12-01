"""The development skill's `references/design.md` body."""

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
    pair's passage marked `**As it stands:**` and its replacement `**Becomes:**`.

  *Purpose:* an entry is applied to its target as written, with nothing left to interpret, and the
  headings and tables it carries are never read as the design's or the plan's own.
- `{CODE_DELTA_TERM}` holds one `###` entry per leaf or section the code is held to, for code changes
  that leave SPEC.md and ARCHITECTURE.md as they stand: a fix, where the code breaks a statement the
  leaf or section makes, or a refactor, where it reworks code the leaf or section describes without
  changing what it says. A change to code no leaf or section describes either gets an entry under
  `{ARCHITECTURE_DELTA_TERM}` describing that code, or is finer than the documents record and is the
  executing agent's call.
  - The heading names the leaf or section the entry holds the code to, as for the other deltas; it
    is a link, since the target exists.
  - The body states, for a fix, what the code does against what the leaf or section says; for a
    refactor, what changes in the code and that the leaf or section stays true. Nothing is applied
    to the leaf or section.

  *Purpose:* each designed code change answers to a statement the documents make, so no design
  lands code they do not describe."""
