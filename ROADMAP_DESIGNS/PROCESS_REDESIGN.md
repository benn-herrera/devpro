# Process redesign: tool-owned structure, freehand content

A human and a model collaborate on product-quality code through one shared layer of markdown files.
Models edit content with their native tools and change structure — state, placement, order — by
calling verbs that write it; the human reads the same state on the board at a glance. Neither side
carries format requirements written for the other's tools, and a raw model or person with no plugin
installed can read the files and continue the work.

## Drafts

### Markdown is the shared layer and holds all state

No database, cache or sidecar holds state the markdown files depend on. Every file a verb writes
reads on its own: a raw model or a person tells what it means from its headers and plain words,
without the tool. Opaque references, such as the dispatched-run ids in a status table's `Dispatch`
cell, are supplementary: nothing needed to continue the work depends on resolving them.

The test for any verb: with the plugin removed, a raw session opened on the repository can read the
work's state and carry it on.

### One owner per file

Each file is written either by the tool or freehand — by models' native edit tools and by people —
never both. A fenced region inside a shared file does not separate writers: a whole-file
read-modify-write by one writer silently overwrites the other's change made between its read and
its write, and the file is the smallest unit every writer writes atomically.

Hand edits to tool-owned files stay legitimate as recovery: the tool reads each file fresh on every
call, holds nothing in memory between calls, and reads past a malformed hand edit, reporting it
rather than refusing. A verb changes only its own entry, and before replacing the file confirms the
file is unchanged since its read, retrying if not.

The verb is the shorter path to a structural change than a hand edit; definitions do not forbid hand
edits.

### Tool records are keyed by file path

The tool correlates its records with freehand files by path alone. Freehand content carries no IDs,
front matter, required headings or other fields a tool parses. What exists is what the directory
listing holds; the tool never parses content to find structure.

A mismatch is reconciled leniently, never refused: a file with no record is new and takes a default
state; a record with no file is an orphan, shown and flagged. A rename that keeps a file's state
goes through a verb; a hand rename shows as one orphan and one new file, which the tool offers to
pair.

### A ticket's column is its location

Each roadmap ticket is its own file, and the directory it sits in is its column. A move between the
roadmap and the active design is a rename, performed by a verb, that does not touch the ticket's
text. `ROADMAP.md` as one file holding every ticket is replaced by this layout.

### Plans and designs are directories from the start

A plan or a design is created as a directory, one file per package or entry; the directory is the
document, with no monolith beside it. Its `entry-point.md` is freehand text — intent and
cross-cutting notes — with no required shape. Package order, state, rating and lifetime are
structure, held in a tool-owned file as one readable table listing packages in order; a package's
ID is its file name.

The plan size limit and the trigger to dice a plan or design past it go away.

### `undice` prints a single-volume tree to stdout

`devpro undice <tree-dir> -` writes the tree's one document to stdout as a read-only view: a
reviewer or model reads a whole plan or design in one call. A multi-volume tree with `-` is refused
with exit 2 and nothing written. `devpro undice <tree-dir> <out-dir>` is unchanged.

The skill no longer offers undicing a plan or design to a working monolith, editing it and
re-dicing; edits go to the leaves, and an edit spanning the document is edits to several leaves.
