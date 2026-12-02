# B10 The project documents name the code as it stands

Lifetime: persistent. Rating: expert. Seat: `devpro:prompt-engineer`. Covers R25, except README.

Scope:

- `devpro/profiler/__init__.py`'s module map (:4-11) names `gate`.
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`'s `profiler/` line (:15) names `address.py`.
- **The gate gets a leaf of its own.**
  `PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md` carries the claude gate
  as a second concern, and uses "the gate" before defining it. The claude gate's paragraphs move to
  a new leaf, `harness-profiler/the-dispatch-gate.md`, and the note-write leaf links it.
  - The new leaf takes its contents entries in `harness-profiler/index.md` and the ARCHITECTURE
    entry point
    ([A renamed leaf takes its contents entries](../../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-renamed-leaf-takes-its-contents-entries.md#a-renamed-leaf-takes-its-contents-entries)).
  - It defines the gate at its first use.
- `PROJECT_DOCS/ARCHITECTURE/rendering/harnesses-and-families.md` paraphrases the harness
  constants' texts. Each clause names the constant and its role, and cites it instead of
  restating its text.

Facts: `git grep -n 'the gate' -- PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-dispatch-note-write.md`
gives the first use, before the paragraph that defines it. `git grep -n 'address' -- PROJECT_DOCS/ARCHITECTURE/repo-layout.md`
answers no `address.py`.

Tests pinning it: none. Done-line: `just check-links` (under 1s).

