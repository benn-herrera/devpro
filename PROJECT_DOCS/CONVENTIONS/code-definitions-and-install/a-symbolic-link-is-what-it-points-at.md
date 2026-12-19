# A symbolic link is what it points at

Code reads through a symbolic link as the file or directory it points at, and treats a dangling one
as a file it cannot read, as it would a missing one. Nothing handles a link specially when reading:
no option, no check for one. Where code normalizes `..` in a path's text before opening it, the
result stands, even where the operating system would resolve the link differently. Whoever made the
link chose what it points at, and what follows from that choice is theirs. A review finding that
turns only on how a read follows a symbolic link is closed by this rule, not fixed.

A write, replacement or deletion handles links as SPEC
[Write Safety](../../SPEC/write-safety.md) states; a finding that one follows a link out of where
the code may write is a defect this rule does not close.
