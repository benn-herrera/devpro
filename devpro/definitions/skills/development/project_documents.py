"""The development skill's `references/project-documents.md` body."""

from devpro import clauses

PROJECT_DOCUMENTS_BODY = f"""How the project documents are written and kept right. They rank THESIS.md, SPEC.md, ARCHITECTURE.md,
CONVENTIONS.md: the documents *above* one are those before it in that order, and each is written and
checked against them.

## Vocabulary first

One term for each meaning and one meaning for each term, across every document. Use the standard
word wherever one exists. Define only a coinage, or a common word used in a sense a reader would not
assume; a term of art used as its field uses it gets no definition, and a standard word used in its
standard senses, pinned by its context, is not a collision. No all-caps terms: a model reads one as
a placeholder. No location term whose place changes by case: name the directory each case uses.
Terms are settled in THESIS.md first and carry downward: a THESIS.md piece is named with the term
its field uses for that kind of piece, never with the lower documents' current words, and a lower
document may coin a narrower term tied to it. Before the first set is drafted, and before a full
review or a recovery revises a set, write the inventory — each concept, its one term, its meaning in
a sentence, every variant in use and where — in the plan doing the work, and have the user accept
it before any other text changes. A routine edit uses the settled terms; one that needs a new term,
or a new meaning for one, puts it to the user as one line with the proposed term. *Purpose:* a
requirement means one thing only when its words do.

## What each document holds

- **THESIS.md**: what the project is, what each piece is most like, and where each piece stops. A
  passage stays only if it changes what an agent building the project decides; motivation written
  for a person goes in the README.
- **SPEC.md**: outcomes the project's consumer observes, which any compliant implementation, in any
  language, meets.
  It defines every term it uses and never sends its reader to another document for a requirement.
  It presents the one way every consumer runs the system; maintainer conveniences are
  ARCHITECTURE.md's or CONVENTIONS.md's.
- **ARCHITECTURE.md**: how this implementation meets each SPEC.md outcome.
- **CONVENTIONS.md**: the project's own process and house rules. A rule that would hold in every
  project using this skill is not the project's: report it as a change to the installed agent set,
  requested where its `!GENERATED!` banner says.

Code symbols, internal layout, tools and checks are mechanism, never THESIS.md's or SPEC.md's. Each
document opens by listing what it does not hold, in these words, the same across the set: no
consumer-facing behaviors or outcomes (SPEC.md's), no mechanisms or code structure
(ARCHITECTURE.md's), no project-specific process (CONVENTIONS.md's) — naming each that is not its
own. *Purpose:* content drifting into the wrong document shows against its list.

A document kept as a tree (*Terms*) carries that list in its entry point.

## THESIS.md: what each piece is most like

THESIS.md opens with a paragraph saying in plain terms what the project does, and, where its scale
is small, saying so once. Then a table, `piece | most like | it is not`, with a row for every kind of
thing THESIS.md names, or a line saying that kind has none yet:

- **most like** names the standard pattern. A small, scoped version of a larger system carries the
  scoping word here. A new piece is described by the standard pattern it departs from, and how.
- **it is not** names the larger system the piece resembles and must not become, by what makes that
  system larger — external consumers, further media — never by the row's own pattern. It never rules
  out something the system does, and never names something the system already uses.
- For example: `| Storage | A local, internal tiered storage and retrieval scheme | A backup system
  or external tiered storage |`.
- A row is plain, not thin: it names every job the piece does and states no behavior of any of
  them. How a piece treats its inputs (verbatim, merged, replaced whole) is SPEC.md's; what it is
  built from is ARCHITECTURE.md's. Where a check is cut from THESIS.md as mechanism, the property it
  secured stays, stated as a property.

Then two rules: a piece's conventional answer is its default; growing a piece toward its "is not" is
out of scope. Then the new pieces and the new effect, as a closed list: these, and only these. A new
effect is a result the pieces produce together that no piece produces alone, stated as an outcome; a
project with none states none. Novelty language appears only in that list. *Purpose:* an agent
building a piece described as what it is most like draws on everything known about that kind of
piece and makes the expected choices; a piece framed as unprecedented leaves it nothing to
interpolate from, so it invents.

## What the documents leave out

- A topic named only to dismiss it is purged, not disclaimed: the disclaimer teaches the reader the
  topic matters, and a reader working from the standard pattern never raises it unless the text
  does. A concern the user rules out appears in no document and is handled by no code — not even
  code that implements the ruling; errors the platform raises are handled like any other error.
- A check earns its place by enforcing something the contract documents state; a check for a
  condition they do not name is a rule nobody asked for, and goes.
- Specificity past the reader's need: a project document states each subject at the exactness its
  reader needs to act on it or check it, and no finer. Where the code states a fact in its own text —
  a signature, a field list, a value's spelling — the document names the fact and leaves the exact
  form to the code it names, transcribes it only where the document's reader must check that form:
  a transcription is a second home for a statement only the code's changes move.
  The rule holds the durable documents; a plan or a design is
  short-lived and states whatever its work needs.
- A guard that standard tools in the same role lack is a departure: it tells every reader the
  project is different, and they reach for unusual designs elsewhere. It goes unless ARCHITECTURE.md
  states a reason for it that holds.
- Where a comparison with standard tools decides whether one check stays, apply the same comparison
  to every check of that concern.
- A statement of the owner's intent, permission or practice is authorized only by the owner's own
  words; without them it goes. *Purpose:* a claim the owner never made reads the same as one the
  owner made.

*Purpose:* the documents and the code teach their readers only what the project does.

## Cold reads

After a document is drafted, or revised under *Full review* or *Recovering a drifted set*, give it,
with only the documents above it, to `{clauses.ref(name="architect")}` and to the project's coder agent
(`{clauses.ref(name="tech-writer")}` for a project with no code).

- {clauses.COLD_READ_RULE}
- Ask orientation questions only: for THESIS.md, what each piece is most like and what it must not
  grow into; for a lower document, what it promises or how it meets that, where it pushes a piece
  past its "is not", what it contradicts, and what in it belongs in another document. Never ask what
  the reader would build or where it was left guessing: the answer is a specification, not a
  reading. Do not point the reader at the "is not" column: the test is whether the document holds
  it unaided.
- SPEC.md is read twice: with THESIS.md, and with no other document.
- A finding counts when it shows a reach past an "is not", a contradiction, content in the wrong
  document, or a term the document uses and does not define. A request for more detail is the next
  document's to answer, not a gap. The reader sets aside the project's context, not general
  knowledge: a finding no generally informed reader would raise is dropped.
- Fix the document read, then read again with fresh readers; stop when findings shrink to trivia,
  usually after two reads.

*Purpose:* the document is tested as its readers will meet it.

## Writing the first set

1. The vocabulary inventory (*Vocabulary first*).
2. Write THESIS.md with the user, from the project's breakdown into pieces; cold-read it.
3. Write SPEC.md against THESIS.md; cold-read it both ways.
4. Write ARCHITECTURE.md against both; cold-read it.
5. Write CONVENTIONS.md last, holding only the rules the work has turned up so far; it grows as the
   project does.

Each document is accepted before the next is started. *Purpose:* each document is written against
settled ones, so a fault is found in the document that holds it, not two documents later.

## Full review

Because each edit to a document is reviewed only as a diff, the documents drift from each other and
from the code unseen. The periodic review (`references/periodic-review.md`) holds a full review of the
project documents, skipped when no substantive document change has landed since the last one. It
reads each changed document whole against the documents above it and against the code, and judges
only what changed since the last full review: a settled passage is not reopened.

Where the documents are diced (*Terms*), the full review reads each one undiced.

Its faults, in the order they are settled, each fix resting on the ones before it:

1. vocabulary;
2. novelty language outside the closed list;
3. contradictions, each checked against the code before the user decides;
4. terms left undefined, and requirements sent to another document;
5. mechanism in the wrong document;
6. a piece pushed past its "is not", where the user decides whether the document or THESIS.md moves.

*Purpose:* drift no diff shows is found on a trigger the process holds, not one someone must
remember, and each review converges because it judges only text no full review has seen.

Where the periodic review staffs it with the panel, the seats report and the order above sequences
the fixes.

## Recovering a drifted set

A set whose faults are too many to correct one by one is revised whole, as its own plan:

- The vocabulary inventory (*Vocabulary first*).
- Undice the documents, where diced, into a tracked working directory the plan names. Revise each as
  one document, top down, against the accepted ones above it, cold-read before the next; then dice
  them back over the originals.
- Within a document, settle one kind of fault at a time, in the order *Full review* lists. A cold
  read lists every kind; each finding waits for its turn.
- Have the user decide principles once, and single findings only where a fact or a call between
  THESIS.md and the document needs it — one line per question, with the proposed answer.
- Another plan that edits the same documents waits until they are diced back. Text that plan will
  delete is cut where this revision meets it, never reworded.

*Purpose:* a whole document is revised more reliably than its leaves."""
