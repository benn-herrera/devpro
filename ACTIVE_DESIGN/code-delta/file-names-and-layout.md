# [File names and layout](../../PROJECT_DOCS/SPEC/dicing-and-checks/the-diced-tree/file-names-and-layout.md)

Refactor, in `devpro/dicing/outline.py`. The leaf's paths and errors, and the extra-level-1 report
SPEC.md's Which headings split states, stay true.

`plan_sections` runs three passes in one body: it collects the split headings under the level-1 title
rule, finds each heading's parent with a stack, then gives each heading its name, path and kind.

- **A heading is a named record** of its level, line number and plain text, in place of the tuple
  under the comment `# (level, line number, plain text)`, and is read by field everywhere
  `plan_sections` reads one, not as `headings[open_headings[-1] - 1][0]`, `headings[i][1]` or
  `headings[0][1]`.
- **The heading pass is a function of its own,** taking the lines, `titled`, `deepest` and `err` and
  returning the records, with each heading's text computed once: today
  `plain_text(line[m.end() :].rstrip(" "))` is written in the untitled level-1 branch and again for
  levels 2 to `deepest`.
- **Each section's kind is decided once** in the last pass, and its path (`index.md` or `<name>.md`)
  is derived from that decision; today `i in has_children` is asked for each.

The parent pass may stay inline: it is short and repeats no decision. `plan_sections`'s signature and
results, the early return on an empty slug with the sections planned so far and `False` included, are
unchanged, and so is every report and its order: each `extra level-1 heading at line <N> kept as
text` is printed during the heading pass, before any `empty slug` or `path collision` report.

