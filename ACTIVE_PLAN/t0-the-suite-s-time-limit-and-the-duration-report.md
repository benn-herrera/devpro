# T0 The suite's time limit and the duration report

Lifetime: persistent. Rating: expert.

Applies [Repo Layout](../ACTIVE_DESIGN.md#repo-layout): the third pair, the `test-durations` recipe
and the time limit. It implements the [Repo Layout](../ACTIVE_DESIGN.md#repo-layout-1) Code entry's
limit sentence: the limit lands first among the test-suite packages, at today's figure, and each
later package that cuts the runtime lowers it. After this package lands, the deltas-applied run
reports `landed: 36`.

Scope:

- `devtools/scripts/test.sh`: the limit and its check on the unscoped run.
- The justfile: a `test-durations [surface]` recipe, its body a script under `devtools/scripts/`
  ([Long recipe bodies are scripts](../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/long-recipe-bodies-are-scripts.md#long-recipe-bodies-are-scripts)).
  The pair states the recipe, so it lands with the pair.
- Any reporting hook in `tests/conftest.py`. It holds no test
  ([A conftest holds no test](../PROJECT_DOCS/CONVENTIONS/planning-and-execution/a-conftest-holds-no-test.md#a-conftest-holds-no-test)).
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`.

Facts:

- **What the limit covers:** the whole wall time of `just test`'s default run, every step it runs
  today: pytest, then `check-links`, then `check-wheel` (`devtools/scripts/test.sh:111-121`).
  `test.sh` times the run from its start through its last step and fails where the time exceeds
  the limit, naming both.
- **The measure.** Run `/usr/bin/time -p just test` three times, one after another, writing each
  run's output to `.devpro-temp/T0-measure-1.log`, `-2.log` and `-3.log`. A run's time is the
  `real` line `time -p` writes. The `just` recipe's dependency steps (`_venv`, `_js-deps`) fall
  inside that time and outside `test.sh`'s, so the limit is never below what `test.sh` times.
- **The limit** is the slowest of the three plus 1 second, rounded up to a whole second, written
  as whole seconds in `test.sh`.
- **The recipe.** pytest's `--durations` reports setup, call and teardown separately.
  `test-durations` reports each test's three phases summed, by file and by test, slowest first,
  and names every test over 100ms that is not marked `slow` (the pair's text).
- At the plan's base, one `just test` took 126s wall time. Back-to-back runs on an unchanged tree
  vary by about 7s, which the slowest-of-three measure absorbs.

Tests pinning it: none. The limit is a runner check. No test is added.

Done-line:

- The three measuring runs of `just test` (about 126s each), before the limit is written. The
  report quotes each run's `real` time from `.devpro-temp/T0-measure-<n>.log`, names the slowest,
  and states the limit taken, which `test.sh` then holds.
- One confirming `just test` run with the limit in place. **It must pass.** If it exceeds the
  limit, the executor reports the four times and stops; the package does not land.
- `just test-durations` (about 120s); `just lint` (2.3s);
  `just dev-check-design-deltas-applied` (`landed: 36`, under 1s); `just check-links` (under 1s).

**Lowering the limit, in every later package that cuts the runtime.** T1, T2 and T3 each end by
re-measuring: three `/usr/bin/time -p just test` runs, their output to
`.devpro-temp/<ID>-measure-<n>.log`. Where the slowest plus 1 second, rounded up, is below the
limit `test.sh` holds, the package lowers the limit to it in its own commit. Its done-line reports
the three times and the limit it leaves. T4 and T5 cut no runtime. They re-measure only where
their own `just test` reads 5 seconds or more below the limit, and lower it by the same measure.
Every package's `just test` runs under the limit then in place. A package whose run exceeds it
reports the times and stops.

