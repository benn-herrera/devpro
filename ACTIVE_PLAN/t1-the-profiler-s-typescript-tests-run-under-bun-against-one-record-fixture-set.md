# T1 The profiler's TypeScript tests run under bun against one record fixture set

Lifetime: persistent. Rating: expert.

Applies [Repo Layout](../ACTIVE_DESIGN.md#repo-layout): the second pair, the `profiler/*.test.ts`
listing line. After this package lands, the deltas-applied run reports `landed: 36`.

Scope:

- New `tests/profiler/*.test.ts` files and `tests/fixtures/profiler-records/`.
- `tests/profiler/profiler_*_runner.ts`, shrunk to the cross-language cases.
- `tests/profiler/conftest.py` (`_run_ts`, :206-226) and the Python tests that call it.
- `devtools/scripts/test.sh`: a `bun` surface (`bun test tests/profiler`), run by the unscoped run
  after pytest.
- The justfile's `TEST_SURFACE_MAP`, three rows:
  - `devpro/harnesses/resources/opencode/ bun devpro wheel`, added above the `devpro/` row. The
    `devpro` and `wheel` surfaces it selects today (through `devpro/ devpro wheel`) stay, since the
    guardrail and opencode-entry cases stay in pytest.
  - `tests/fixtures/profiler-records/ bun profiler`, added above the `tests/` row.
  - `tests/profiler/ profiler bun`, replacing `tests/profiler/ profiler`.

  The map has no row form for `tests/profiler/*.test.ts`. A `*` glob matches only top-level file
  names (the justfile's comment above `TEST_SURFACE_MAP`: "one starting `*` is a glob over
  top-level file names"), so any change under `tests/profiler/` selects both surfaces.
- `tests/profiler/test_record_fixtures.py`, the added Python reader test.
- `PROJECT_DOCS/ARCHITECTURE/repo-layout.md`.

Facts:

- `grep -c "_run_ts\|_contract" tests/profiler/*.py` counts lines, not cases:
  `conftest.py` 2, `test_capture.py` 22, `test_dispatch_note.py` 2, `test_tree.py` 3,
  `test_stamp.py` 3. The runners are
  `tests/profiler/profiler_{banner,contract,digest,mask,serialize,stamp}_runner.ts`.
- The bun tests make their scratch with `mkdtempSync(join(tmpdir(), "devpro-"))`, one directory
  per test file. T4 points `TMPDIR` at `.devpro-temp/tmp/` for the `bun` surface and pytest alike.
- A case that holds the shipped `profiler.ts`'s output to a record shape moves to `bun test`,
  asserting against the fixture files. A case comparing the two languages' outputs on one input
  stays in pytest, driving bun (for example the digest agreement,
  [Digest pins the two captures' agreement](../PROJECT_DOCS/CONVENTIONS/code-definitions-and-install/digest-pins-the-two-captures-agreement.md#digest-pins-the-two-captures-agreement)).
  The Python reader's tests read the same fixture files.
- The guardrail and opencode-entry runners (`tests/guardrail_ts_runner.ts`,
  `tests/opencode_entry_runner.ts`) stay driven from pytest.
- `bun --version` returns `1.4.4`.

Tests pinning it: the moved cases. A moved case keeps the defect it names. Count the cases before
and after the move, and report them.

Test added: `tests/profiler/test_record_fixtures.py`, the Python reader's tests over
`tests/fixtures/profiler-records/`. The defect they fail on: a field the TS writer emits under one name and the Python reader reads under another, which
both sides' own tests pass.

Done-line: `just test bun` (new; the package measures it and states it); `just test profiler` (about 16s);
`just test dupe_sweep` (under 1s); `just lint` (2.3s); `just lint-runner-typescript` (0.2s);
the three re-measuring `just test` runs and the limit left (T0; about 126s each at base; the
`bun` surface now runs inside them); `just dev-check-design-deltas-applied` (`landed: 36`, the
last pair; exit 0, under 1s); `just check-links` (under 1s).

