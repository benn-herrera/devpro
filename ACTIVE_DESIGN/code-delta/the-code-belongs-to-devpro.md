# [The code belongs to devpro](../../PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-code-belongs-to-devpro.md)

Refactor, in `devpro/profiler/pages/session.py`. The leaf's `session.py` — a session's contexts, its
text tree and its page — stays true.

1. **`format_line` stops re-parsing the words it is handed.** `context_words` builds
   `new context <id>[, copy of <id>][, background]`, and `format_line` runs
   `re.sub(r"^new context \S+", ...)` over that string to color the id. `context_words` returns its
   parts, and the caller colors the `new context` part directly. No regex reads `context_words`'
   output. `format_line` measures the uncolored text for its width budget, as it does today.
2. **`tree` names its session selection.** Choosing sessions by `--branch`, by id prefix or as the
   newest becomes a function that returns the chosen sessions and raises today's refusals. `tree`
   keeps the format decision: the html page takes its dispatcher and `Depth` from the function under
   Serving, item 4, and the text output adds a `# session` heading only under `--branch`, as today.

Every refusal `tree` raises, its exit status, and the text tree, character for character, are
unchanged.
