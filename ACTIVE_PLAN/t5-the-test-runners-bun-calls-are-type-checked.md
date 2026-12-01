# T5 The test runners' Bun calls are type-checked

Lifetime: persistent. Rating: expert.

Implements [A runner's stand-in is type-checked](../ACTIVE_DESIGN.md#a-runners-stand-in-is-type-checked).

Scope:

- `package.json` and `bun.lock` (through `just js-lock`).
- `tests/tsconfig.json`.
- `tests/opencode_entry_runner.ts:55-65`, the hand-written `Bun` global.
- `tests/profiler/profiler_contract_runner.ts:71-76`, `writeText`, which works around that global's
  missing `write`.
- Any type error that widening `include` surfaces in the TypeScript under `tests/`.

Facts:

- `tests/tsconfig.json` reads `"types": ["node"]` and
  `"include": ["opencode_entry_runner.ts", "profiler/profiler_contract_runner.ts"]`. It becomes
  `["node", "bun"]` and an include of every `.ts` file under `tests/`, recursively. The root
  `tsconfig.json` keeps `["node"]`.
- `@types/bun` on the npm registry (`npm view @types/bun version time.modified license dependencies deprecated`):
  - version `1.4.5`, modified `2026-11-20`, license MIT, not deprecated;
  - dependencies `bun-types 1.4.5`, which needs `@types/node *` (already pinned `^26.6.6`) and
    `undici-types *`;
  - about 28.0M downloads in the week of 2026-11-23 to 29
    (`api.npmjs.org/downloads/point/last-week/@types/bun`).

  `bun --version` returns `1.4.4`. The pin follows `package.json`'s existing caret form.
- `git grep -n -E "Bun\.(stdin|write|plugin|file)" -- '*.ts'` returns the runners under `tests/`
  and `tests/opencode_plugin_stub.ts:5`.

Tests pinning it: none (types only). No test is added.

Done-line: `just lint-runner-typescript` (0.2s at base, over two files); `just lint` (2.3s);
`just test bun`; `just test` (126s at base, under the limit in place);
`just dev-check-design-deltas-applied`, **the plan's final delta check**: `pairs: 37, landed: 37,
pending: 0, drifted: 0, conflicting: 0, problems: 0`, exit 0 (under 1s); `just check-links`
(under 1s).

