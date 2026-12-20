# A delta application ends verified

Applying a design entry's passage pair ends with a mechanical byte-check, run before the
application's commit: each `becomes` block of the entry occurs in its target leaf as SPEC
check-design, *The delta claims*, matches a passage, and where the becomes-text does not
contain it, the from-text is gone rather than surviving beside it.
"Applied as written, with nothing left to interpret" has no other witness: a partial application
diffs clean against nothing and reads as done until something trusts the leaf. The runner target
that runs this check is `just dev-check-design-deltas-applied`, which runs `python3 -m devpro
check-design --deltas-applied`, exiting non-zero naming each miss. `check-design` without the flag requires each pair's from-text to match its target or, where it
does not, its becomes-text: a landed pair passes, so it reads a design before and while its plan
applies it; whether every pair has landed is `--deltas-applied`'s to report. It reads fences as CommonMark does — a closer is the opener's
character, at least as long — so an applied passage may quote a fenced block.

A link the application rebases to its target leaf keeps the passage's `#fragment` exactly: it adds
none and drops none, even where the leaf's neighbors write the same link with one. The check
compares fragments, so a link whose fragment differs leaves the pair unlanded: `pending` for an
addition, `drifted` for a replacement.

A pair whose target leaf a later change retouches is amended in that change: the Becomes is
re-pointed to the leaf's final wording, the As moved to what stood when the pair was written. Of
the two edits, only the Becomes moves the pair's state: an applied pair is `landed` because its
Becomes is in the leaf, and the check reads the As to classify the pair only where the Becomes has
not landed. The As left where it was is therefore not caught: against the retouched leaf its text
is gone, but the Becomes alone still reads the pair `landed`, with the design telling the reader
the leaf holds a sentence it dropped. No target reads the As's content; the As move is the
application discipline, and the residue the check cannot see is a design that reads `landed`
against a leaf it no longer describes.
