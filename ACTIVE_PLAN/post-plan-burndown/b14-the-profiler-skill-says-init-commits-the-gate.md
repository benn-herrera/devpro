# B14 The profiler skill says `init` commits the dispatch gate

Lifetime: shipped. Rating: expert. Seat: `devpro:prompt-engineer`. Covers R4, by the owner's
decision: `profiler init claude` keeps registering the gate, and the profiler skill says so and
what the gate refuses.

Scope:

- `devpro/definitions/skills/profiler.py`, the *Locate the profiler* paragraph on `init claude`
  (:35-40) and the closing paragraph's `init` sentence (:74-77). Each says that `init claude` also
  commits the dispatch gate.
  - The gate is a hook that judges every `Agent` call in the repository at every depth, for every
    collaborator whose session loads the committed settings.
  - It refuses a dispatch whose brief does not open with `devpro-dispatch: <target>`, that does not
    run in the background, or whose description does not open with `[<target>] `.
  - The refusal names the form and the valid targets.
  - The skill names this before the session offers to run `init`, so the user's ask covers it.
- No code change: `devpro/profiler/hooks.py`'s `merge_hooks` keeps registering the gate.

Facts:

- `git grep -n 'init claude' -- devpro/definitions/skills/profiler.py` answers :35, :37-38 and :74.
- `git grep -n 'gate' -- devpro/definitions/skills/profiler.py` answers nothing, so the skill names
  no gate today.
- `git grep -n 'gate_command\|_gate_command' -- devpro/profiler/hooks.py` shows `init`'s gate entry
  (`gate_command` after B1).

Tests pinning changed behavior: none. The render references are no test, and their retake waits
for acceptance ([Reference retakes follow acceptance](../../PROJECT_DOCS/CONVENTIONS/planning-and-execution/reference-retakes-follow-acceptance.md#reference-retakes-follow-acceptance)).
Tests added: none.

Done-line:

- `just render`, then `just render-diff`: the profiler skill's `SKILL.md` pair shows the two
  paragraphs' edits;
- `just test render` (unmeasured);
- `just lint` (unmeasured).
