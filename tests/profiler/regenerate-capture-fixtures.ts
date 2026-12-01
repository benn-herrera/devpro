// Writes the record fixture set `tests/fixtures/profiler-records/` from the capture scenario: the stores
// `captureRun` leaves become `capture/`, and those `closeSetRun` leaves become `close-set/`, each set
// replaced whole. `just regenerate-profiler-fixtures` runs it under bun.

import { setSystemTime } from "bun:test"
import { copyFileSync, mkdirSync, mkdtempSync, readdirSync, rmSync } from "node:fs"
import { join } from "node:path"
import { captureRun, closeSetRun, STORE } from "./capture-scenario"

const repository = join(import.meta.dir, "../..")
const fixtures = join(repository, "tests/fixtures/profiler-records")
const scratchParent = join(repository, ".devpro-temp")
mkdirSync(scratchParent, { recursive: true })
const scratch = mkdtempSync(join(scratchParent, "regenerate-capture-"))

function replaceSet(run: string, set: string): void {
  const from = join(run, STORE)
  const to = join(fixtures, set)
  rmSync(to, { recursive: true, force: true })
  mkdirSync(to, { recursive: true })
  for (const name of readdirSync(from).filter((name) => name.endsWith(".jsonl"))) copyFileSync(join(from, name), join(to, name))
}

try {
  const capture = join(scratch, "capture")
  await captureRun(capture)
  const closeSet = join(scratch, "close-set")
  await closeSetRun(closeSet)
  setSystemTime()
  replaceSet(capture, "capture")
  replaceSet(closeSet, "close-set")
} finally {
  rmSync(scratch, { recursive: true, force: true })
}
