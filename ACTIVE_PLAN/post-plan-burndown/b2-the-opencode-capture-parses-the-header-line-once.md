# B2 The opencode capture parses the header line once

Lifetime: shipped. Rating: mechanical. Seat: `devpro:typescript-coder`. Covers R15.

Scope: `devpro/harnesses/resources/opencode/profiler.ts`.

- `planTarget` (:697-699) and `dispatchCheck` (:741-742) each parse the brief's first line. They
  share one parse that takes the line.
- `recordFinished` reads the first line once (:919) and hands that line to the parse.

Facts: `git grep -n 'firstLine(textFrom' -- devpro/harnesses/resources/opencode/profiler.ts`
answers :225, :698, :742 and :919. :225 is the record's `args`, not a header parse, and stays.

Tests pinning changed behavior: the gate and note cases of `tests/profiler/opencode-capture.test.ts`.
Tests added: none, since the behavior is unchanged.

Done-line: `just test bun` (under 1s); `just lint` (unmeasured).

