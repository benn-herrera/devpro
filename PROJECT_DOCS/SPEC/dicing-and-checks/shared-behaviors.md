# Shared behaviors

A leaf of this document is a file named for its heading; a section holding sections below it is a
directory named for its heading, whose `index.md` holds the section and lists its children.

A wrong argument count, an unknown option, or an argument fault a verb's section names, is a usage
error.

**Streams.** Each line goes to the stream its level gives it, as the output levels of
[Package and Command](../../../PROJECT_DOCS/SPEC/package-and-command.md) state.

**Current directory.** Relative links in a source document, and paths in a verb's output directory,
are resolved against the directory the verb runs in, its current directory, not the document's own
directory.

**Text.** Files are read and written as UTF-8 with lines split on `\n` only. A line's other bytes,
including `\r` and bytes that are not valid UTF-8, are preserved from input to output. Every line
written is terminated by `\n`, so a file whose last line was unterminated gains a final newline.

**Paths in messages.** A path a verb's message prints to name a file — one the verb reads, writes
or checks, or one a link of its input reaches — opens that file from the verb's current directory:
it is relative to that directory, or absolute. A link target a message quotes, as the link check's
`-> <target>` does, is written as the link writes it. A placeholder's name, such as `<file>`,
states no form of its own; a section that states a path's form in words, as
[moves between Roadmap and Design](../../../PROJECT_DOCS/SPEC/dicing-and-checks/kanban/moves-between-roadmap-and-design.md)
states its paths from the project root, holds for its own messages.

