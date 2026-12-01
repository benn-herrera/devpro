// The shipped `profiler.ts`'s module-private functions, measured through a copy of the module that exports
// them: what the copy runs is the function the capture appends with.

import "../opencode_plugin_stub.ts"
import { afterAll, beforeAll, expect, test } from "bun:test"
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, utimesSync, writeFileSync } from "node:fs"
import { tmpdir } from "node:os"
import { join } from "node:path"

const source = join(import.meta.dir, "../../devpro/harnesses/resources/opencode/profiler.ts")
const fixtures = join(import.meta.dir, "../fixtures/profiler-records")
const scratch = mkdtempSync(join(tmpdir(), "devpro-"))

type Stamp = { plan: string | null; directives: string | null }
let serialize: (record: Record<string, unknown>) => string
let sessionStamp: (root: string, session: string) => Stamp

beforeAll(async () => {
  const copy = join(scratch, "profiler-internals-probe.ts")
  writeFileSync(
    copy,
    readFileSync(source, "utf8")
      .replace("function serialize(", "export function serialize(")
      .replace("function sessionStamp(", "export function sessionStamp("),
  )
  ;({ serialize, sessionStamp } = await import(copy))
  // The signatures above are declared by hand, the functions being private to the shipped module: a
  // rename the copy's patch misses leaves the import without them, which fails here.
  expect(typeof serialize).toBe("function")
  expect(typeof sessionStamp).toBe("function")
})

afterAll(() => rmSync(scratch, { recursive: true, force: true }))

test("a line over the bound is fitted at its root", () => {
  // `serialize` holds every line to `LINE_LIMIT`, which the torn-tail read relies on: a record whose fixed
  // `session` alone is longer than the bound is fitted by clipping that field too, and a line already
  // inside the bound is left as it stands. The record measured is a dispatch the capture wrote, from the
  // record fixture set, at a fixed instant so the length under measure is the fields', not the clock's.
  const lineLimit = 4096
  const [, , , dispatch] = readFileSync(join(fixtures, "capture", "ses_capture.jsonl"), "utf8")
    .trim()
    .split("\n")
    .map((line) => JSON.parse(line))
  expect(dispatch.tool).toBe("Agent")
  const fitted = (sessionLength: number) => {
    const line = serialize({ ...dispatch, at: "2026-11-20T00:00:00.000Z", session: "s".repeat(sessionLength) })
    return { bytes: Buffer.byteLength(line, "utf8"), session: JSON.parse(line).session.length }
  }
  const over = fitted(4090)
  expect(over.bytes).toBeLessThanOrEqual(lineLimit)
  expect(over.session).toBeLessThan(4090)
  // A line inside the bound keeps its session whole: the field the over case clips is untouched here,
  // which is what says the measure took the length it was given.
  const inside = fitted(200)
  expect(inside.session).toBe(200)
  expect(inside.bytes).toBeLessThanOrEqual(lineLimit)
})

test("the opencode capture reads the store it opens after an unstamped one", () => {
  // `clauses.TEST_PRECONDITION`. The defect: a store holding records with neither stamp field — what
  // opencode wrote before this capture stamped anything — was read as holding no stamp, and the plugin
  // minted a fresh one beside those records, so one process's records disagreed on the context they ran
  // under. This session's store follows the plugin's own in the directory, so a read that starts at the
  // first of the two cannot open the session's.
  //
  // A project whose plan and installed definition stand now: the stamp the plugin's next record for the
  // session carries is unstamped — the window read no stamped record, so no fresh digest is taken beside
  // the records it holds — and the session's records keep the state they were written under, the fresh
  // digest's manifest written beside them as a manifest may postdate the digest it is keyed by.
  const project = join(scratch, "project")
  const definition = join(project, ".opencode", "plugins", "devpro", "agents")
  mkdirSync(definition, { recursive: true })
  writeFileSync(join(project, "ACTIVE_PLAN.md"), "# a plan\n\nbody\n")
  writeFileSync(join(definition, "coder.md"), "<!-- !GENERATED! from devpro/definitions/agents/coder.py -->\nbody\n")
  const store = join(project, ".devpro-temp", ".profiler-opencode")
  mkdirSync(store, { recursive: true })
  const legacy = { v: 1, harness: "opencode", at: "2026-01-01T00:00:00.000Z", session: "ses_stamp", tool: "shell" }
  writeFileSync(join(store, "ses_stamp.jsonl"), `${JSON.stringify(legacy)}\n`)
  // The plugin's store holds a record of another session too: this session's store follows it.
  const first = { v: 1, harness: "opencode", at: "2026-01-01T00:00:00.000Z", session: "ses_first" }
  writeFileSync(join(store, "ses_first.jsonl"), `${JSON.stringify(first)}\n`)
  for (const name of ["ses_first.jsonl", "ses_stamp.jsonl"]) utimesSync(join(store, name), 0, 0)

  expect(sessionStamp(project, "ses_stamp")).toEqual({ plan: null, directives: null })
  const stored = readFileSync(join(store, "ses_stamp.jsonl"), "utf8").trim().split("\n").map((line) => JSON.parse(line))
  expect(stored.map((record) => "plan" in record || "directives" in record)).toEqual([false])
  const manifests = join(project, ".devpro-temp", ".profiler-directives")
  const [manifest, ...more] = readdirSync(manifests)
  expect(more).toEqual([])
  expect(Object.keys(JSON.parse(readFileSync(join(manifests, manifest), "utf8"))).sort()).toEqual([
    ".opencode/plugins/devpro/agents/coder.md",
  ])
})
