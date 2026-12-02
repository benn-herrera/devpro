// The shipped `profiler.ts` driven through a stand-in plugin context: the records its capture writes
// for host-shape inputs, its resolver's ticks over stores of its own, and its idle reconciliation.
//
// The capture scenario, `capture-scenario.ts`, runs first and in order, before any case reads it, and
// the resolver's and reconciliation's runs after it: the module's state — the resolver's digests, the
// debug sink the last `setup` named, the per-session stamps — is one instance for the file, and every
// phase reads the state the phase before it left. The scenario's stores are the record fixture set
// `tests/fixtures/profiler-records/`, which the Python reader's tests read too: the capture runs under
// a stepped system clock, so what it writes is the fixture byte for byte.

import { afterAll, beforeAll, describe, expect, setSystemTime, test } from "bun:test"
import { execFileSync } from "node:child_process"
import { chmodSync, cpSync, existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, statSync, utimesSync } from "node:fs"
import { tmpdir } from "node:os"
import { join } from "node:path"
import {
  call,
  captureRun,
  clearIntervals,
  closeSetRun,
  completed,
  context,
  dispatch,
  fire,
  heldList,
  hooks,
  jsonl,
  listed,
  nesting,
  nestingChild,
  nestingGrandchild,
  profiler,
  readStore,
  reconciler,
  type ReconcileContext,
  type ReconcileIdle,
  type Records,
  type ResolverContext,
  type SetupContext,
  standInList,
  STORE,
  storesIn,
  stepClock,
  type Unhooked,
  unhooked,
  writeText,
} from "./capture-scenario"

const fixtures = join(import.meta.dir, "../fixtures/profiler-records")
const scratch = mkdtempSync(join(tmpdir(), "devpro-"))

// The resolver's cases, driven by the shipped export directly — the tick observed, not the timer — over
// a root of their own. The host's held list is the whole discriminator: a candidate the list omits is a
// zombie and one it holds is not. `d-c1` … `d-c8` each carry the one acknowledgment naming their child, so
// `c1`, `c2`, `c5`, `c6`, `c7` and `c8` are candidates; `c3`'s store holds no record, `c4`'s a call and a
// close, and `s-dispatcher`'s only an answer's store, so none of the three is. The candidate source beside
// the file scan is the dispatch records themselves: `d-c7` and `d-c8` each acknowledge a second child
// holding no store, `u-stale` past the start grace and `u-fresh` inside it. The startup pass runs over the
// candidates' calls alone and discovers five, `c1`, `c2`, `c5`, `c6` and `c7`: its discoveries are lifted
// back out, and the scans open on stores carrying a call and nothing else. `c8` is no call when the pass
// runs — its store is empty — and the call its acknowledgment's child makes comes after. No
// acknowledgment names `s-idle`, and the dispatcher's own store is no child's.
type Tick = { written: string[]; stores: Record<string, Records> }
type ResolverCases = {
  named: Tick
  omitted: Tick
  closed: Tick
  naming: Tick
  failed: Tick
  empty: Tick
  bootstrap: { passes: Records; written: unknown[] }
  freshStore: boolean
  reread: { held: string[]; omitted: string[]; quiet: string[]; quietListReads: number }
}

async function resolverRun(resolverRoot: string): Promise<ResolverCases> {
  const resolverStore = join(resolverRoot, STORE)
  const shell = (at: string, inSession: string) => ({ v: 5, harness: "opencode", at, session: inSession, tool: "shell", ok: true })
  const sink = join(resolverRoot, ".devpro-temp", "resolver-debug.jsonl")
  const candidate = (id: string, n: number) => shell(`2026-01-01T00:00:0${n}.000Z`, id)
  const dispatchRecord = (dispatcher: string, child: string) => ({
    ...shell("2026-01-01T00:00:11.000Z", dispatcher),
    tool: "Agent",
    name: "devpro-coder",
    child_agent_id: child,
  })
  // The spawn that never ran: the dispatch record a launch acknowledgment writes for a child refused or
  // killed before its first record. Its whole input is the acknowledgment's `at`, `minutes` behind the
  // tick's own `now()`, so the grace is exercised through the record.
  const unstartedRecord = (dispatcher: string, child: string, minutes: number) => ({
    ...shell(new Date(Date.now() - minutes * 60_000).toISOString(), dispatcher),
    tool: "Agent",
    name: "devpro-coder",
    child_agent_id: child,
  })
  const candidates: Record<string, Records> = {
    c1: [candidate("c1", 6)],
    c2: [candidate("c2", 7)],
    c3: [],
    c4: [
      { ...candidate("c4", 8), event: "experimental.idle", background: 0 },
      { v: 5, harness: "opencode", session: "c4", event: "discovered", at: "2026-01-01T00:00:08.500Z" },
    ],
    c5: [candidate("c5", 9)],
    c6: [candidate("c6", 10)],
    c7: [candidate("c7", 11)],
    c8: [],
  }
  // `d-<child>` acknowledges that child, and `s-dispatcher` is a session whose own store holds an
  // acknowledgment for `c7` and then an idle — no `ended` and no `discovered` in it.
  const dispatchStores: Record<string, Records> = Object.fromEntries(
    ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"].map((child) => [
      `d-${child}`,
      [{ ...dispatchRecord(`d-${child}`, child), session: `d-${child}` }],
    ]),
  )
  dispatchStores["s-dispatcher"] = [
    dispatchRecord("s-dispatcher", "c7"),
    { v: 5, harness: "opencode", session: "s-dispatcher", event: "experimental.idle", background: [], at: "2026-01-01T00:00:12.000Z" },
  ]
  // A store no acknowledgment names, whose only record is an idle with an empty background array.
  const idleStore = { "s-idle": [{ v: 5, harness: "opencode", session: "s-idle", event: "experimental.idle", background: [], at: "2026-01-01T00:00:14.000Z" }] }
  const write = (id: string, lines: Records) => writeText(join(resolverStore, `${id}.jsonl`), jsonl(lines))
  for (const [id, lines] of Object.entries({ ...candidates, ...dispatchStores, ...idleStore })) write(id, lines)
  const before = readStore(sink).length

  // The startup pass, before the first tick: the root is set up over the stores above, and the pass runs
  // while that setup runs — no tick fired, no interval awaited. Its line in the sink is its witness.
  // `setup` starts the pass without awaiting it, so the read waits one macrotask for the pass to settle.
  hooks.clear()
  await profiler.default.setup(context(resolverRoot, async () => ({ data: [] })) as SetupContext)
  await new Promise((resolve) => setTimeout(resolve, 0))
  const bootstrap = {
    passes: readStore(sink).slice(before).filter((line) => line.probe === "resolveDiscovered"),
    written: ["c1", "c2", "c5", "c6", "c7"]
      .flatMap((id) => readStore(join(resolverStore, `${id}.jsonl`)))
      .filter((record) => record.event === "discovered")
      .map((record) => record.session),
  }
  // The pass's discoveries are lifted off every candidate, so each tick below reads the case it sets. Each
  // store is rewritten to its own lines, a size the pass did not stat — the scan compares modification
  // time with size, and a rewrite can fall inside the second the pass stat at, so the size is what moves.
  // `d-c7` and `d-c8` each take a `pad` beside their acknowledgment, so the picks read `c7` and `c8`
  // afresh, and each gains a second acknowledgment of a child holding no store at all: `d-c7`'s six
  // minutes behind the tick's `now()`, past the grace, and `d-c8`'s one, inside it.
  for (const id of ["c1", "c2", "c4", "c5", "c6", "c7"]) write(id, candidates[id])
  write("d-c7", [...dispatchStores["d-c7"], { pad: 1 }, unstartedRecord("d-c7", "u-stale", 6)])
  write("d-c8", [...dispatchStores["d-c8"], { pad: 1 }, unstartedRecord("d-c8", "u-fresh", 1)])
  // `c8`'s store is written after the startup pass: the child its acknowledgment names makes a call after
  // it, and the call is a candidate of the first tick.
  write("c8", [candidate("c8", 13)])

  const resolver: Unhooked = { tool: { hook: unhooked }, session: { hook: unhooked, list: standInList(heldList) } }
  // One tick under the held list `held`: the ids it wrote and every store as the tick left it.
  const tick = async (held: string[] | undefined): Promise<Tick> => {
    listed.ids = held
    const written = await profiler.resolveDiscovered(resolver as ResolverContext, resolverRoot)
    const ids = ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "s-dispatcher", "s-idle", "u-stale", "u-fresh"]
    return { written, stores: Object.fromEntries(ids.map((id) => [id, readStore(join(resolverStore, `${id}.jsonl`))])) }
  }
  // The first list holds `c1`, `c6` and `c8`: `c7` and `c2` land on this turn, `c5`'s store the lift left
  // is reached later, and `u-stale`, past the grace, is discovered into the store its id names.
  const named = await tick(["c5", "c1", "c6", "c8"])
  // `c6` and `c8` are the candidates the first list held and this one omits, and no record stands in
  // either store since, so both are discovered here, `c5`'s call beside them.
  const omittedTick = await tick(["c1"])
  // The list holds no candidate: `c5` and `c2` are each a store a discovery closed and are not written
  // again; `c1`, which the list held before, is read afresh and discovered.
  const closed = await tick([])
  const naming = await tick(["c1", "c2", "c5"])
  // The held list cannot be read while open candidates stand: nothing is written.
  const failed = await tick(undefined)
  write("c1", [])
  const empty = await tick([])
  // The file's existence is read off the file, not inferred from an empty read back, so a store created
  // and left empty is still a create.
  const freshStore = existsSync(join(resolverStore, "u-fresh.jsonl"))

  // The resolver's reads, over a root of their own: `d-k` acknowledges `k`, whose store holds a call. Every
  // write leaves the file's modification time at one fixed moment, so a rewrite of equal length leaves the
  // stat the pass digests unchanged. After the tick that reads both, `d-k`'s bytes are swapped for an
  // acknowledgment of `q` — no store, launched long past the grace — at the same length and moment: a pass
  // that re-reads an unchanged store decides on `q`, and one that does not decides on `k`. The stand-in's
  // list counts its reads.
  const rereadRoot = join(scratch, "reread")
  const settled = new Date("2026-01-01T00:00:00.000Z")
  const settle = (id: string, lines: Records) => {
    const file = join(rereadRoot, STORE, `${id}.jsonl`)
    writeText(file, jsonl(lines))
    utimesSync(file, settled, settled)
  }
  settle("d-k", [dispatchRecord("d-k", "k")])
  settle("k", [candidate("k", 1)])
  let listReads = 0
  const counting: Unhooked = {
    ...resolver,
    session: {
      ...resolver.session,
      list: standInList(async () => {
        listReads += 1
        return heldList()
      }),
    },
  }
  const rereadTick = () => profiler.resolveDiscovered(counting as ResolverContext, rereadRoot)
  listed.ids = ["k"]
  const held = await rereadTick()
  settle("d-k", [dispatchRecord("d-k", "q")])
  listed.ids = []
  const omitted = await rereadTick()
  const listedBefore = listReads
  const quiet = await rereadTick()
  const reread = { held, omitted, quiet, quietListReads: listReads - listedBefore }
  return { named, omitted: omittedTick, closed, naming, failed, empty, bootstrap, freshStore, reread }
}

// The reconciliation, driven through the shipped export over its own stores and session ids, the records
// carrying `at`s of their own: the module's per-session stamps are keyed by id alone, so an id the
// capture's run used would carry that run's stamp. Its sink is the one the last `setup` named, the
// resolver's.
type ReconcileCases = {
  ended: { record: Record<string, unknown> | undefined; nameless: unknown[]; stamped: unknown[] }
  absent: { ended: number; stamped: unknown[] }
  pass: Record<string, unknown> | undefined
}

async function reconcileRun(reconcileRoot: string, sink: string): Promise<ReconcileCases> {
  const store = join(reconcileRoot, STORE)
  const parent = "rec_parent"
  const child = (id: string) => ({ v: 5, harness: "opencode", at: "2026-01-01T00:01:00.000Z", session: id, tool: "shell", name: "make", ok: true })
  writeText(
    join(store, `${parent}.jsonl`),
    jsonl([
      ...["rec_ended", "rec_unstarted", "rec_running", "rec_idleonly"].map((id) => ({
        ...child(id),
        session: parent,
        tool: "Agent",
        name: "devpro-coder",
        child_agent_id: id,
      })),
      { v: 5, harness: "opencode", session: parent, event: "experimental.idle", background: [], at: "2026-01-01T00:02:00.000Z" },
    ]),
  )
  writeText(join(store, "rec_ended.jsonl"), jsonl([child("rec_ended")]))
  writeText(join(store, "rec_running.jsonl"), jsonl([child("rec_running")]))
  writeText(join(store, "rec_nameless.jsonl"), jsonl([child("rec_nameless")]))
  writeText(
    join(store, "rec_idleonly.jsonl"),
    jsonl([{ v: 5, harness: "opencode", session: "rec_idleonly", event: "experimental.idle", background: [], at: "2026-01-01T00:01:30.000Z" }]),
  )
  const endedIndex = readStore(join(store, "rec_ended.jsonl")).length
  const reconcileContext = context(reconcileRoot, async () => ({ data: [] }))
  listed.ids = []
  // The array names `rec_running`, so it is spared while `rec_ended` and `rec_idleonly` close. The ids carry
  // the `SessionID` brand of the host's schema, which a string does not hold.
  const id = (session: string) => session as ReconcileIdle["sessionID"]
  const idle: ReconcileIdle = {
    sessionID: id(parent),
    background: [{ kind: "subagent", sessionID: id(parent), childSessionID: id("rec_running"), agent: "devpro-coder", description: "port" }],
  }
  await profiler.reconcileIdle(reconcileContext as ReconcileContext, reconcileRoot, idle)
  const ended = {
    record: readStore(join(store, "rec_ended.jsonl"))[endedIndex],
    nameless: readStore(join(store, "rec_nameless.jsonl")).map((record) => record.event ?? null),
    stamped: readStore(join(store, `${parent}.jsonl`)).map((record) => record.background ?? null).slice(-1),
  }
  // An idle carrying no array closes nothing — the array's absence is not its emptiness — and stamps `null`.
  // The declarations require the array, so this idle is outside them by intent.
  await profiler.reconcileIdle(reconcileContext as ReconcileContext, reconcileRoot, { sessionID: id(parent) } as ReconcileIdle)
  const absent = {
    ended: readStore(join(store, "rec_ended.jsonl")).length,
    stamped: readStore(join(store, `${parent}.jsonl`)).map((record) => record.background ?? null).slice(-2),
  }
  const pass = readStore(sink).find((line) => line.probe === "reconcileIdle" && line.result === "pass")
  return { ended, absent, pass }
}

// The capture's stores as the fixture set holds them, read in the fixture directory's sorted listing.
const captureFixtures = join(fixtures, "capture")
const fixtureStores = storesIn(captureFixtures)
const records: Records = Object.values(fixtureStores).flat()

// storeTexts is every store a directory holds, as its file's text, by file name.
function storeTexts(directory: string): Record<string, string> {
  return Object.fromEntries(
    readdirSync(directory)
      .filter((name) => name.endsWith(".jsonl"))
      .sort()
      .map((name) => [name, readFileSync(join(directory, name), "utf8")]),
  )
}

let written: Record<string, Record<string, string>>
let resolverCases: ResolverCases
let reconcileCases: ReconcileCases
let closeSetWritten: string[]

beforeAll(async () => {
  const captureRoot = join(scratch, "capture")
  await captureRun(captureRoot)
  const closeSetRunRoot = join(scratch, "close-set-run")
  await closeSetRun(closeSetRunRoot)
  written = { capture: storeTexts(join(captureRoot, STORE)), "close-set": storeTexts(join(closeSetRunRoot, STORE)) }
  const resolverRoot = join(scratch, "resolver")
  resolverCases = await resolverRun(resolverRoot)
  reconcileCases = await reconcileRun(join(scratch, "reconcile"), join(resolverRoot, ".devpro-temp", "resolver-debug.jsonl"))
  // The close-set fixtures the Python reader's tests read, through the resolver's scan: a store the scan
  // finds open is a candidate, so the held list's omission writes its discovery.
  const closeSetRoot = join(scratch, "close-set")
  cpSync(join(fixtures, "close-set"), join(closeSetRoot, STORE), { recursive: true })
  listed.ids = []
  const closeSetReader: Unhooked = { tool: { hook: unhooked }, session: { hook: unhooked, list: standInList(heldList) } }
  closeSetWritten = await profiler.resolveDiscovered(closeSetReader as ResolverContext, closeSetRoot)
  setSystemTime()
})

afterAll(() => {
  setSystemTime()
  clearIntervals()
  rmSync(scratch, { recursive: true, force: true })
})

describe("the capture", () => {
  test("writes the record fixture set", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the capture's output and the records the Python reader's
    // tests read drift apart, each side's tests passing over its own picture of the format. The capture's
    // stores are the fixture files whole, as file text: every field, its order and spacing, and every
    // store, the close-set's included.
    expect(written).toEqual({ capture: storeTexts(captureFixtures), "close-set": storeTexts(join(fixtures, "close-set")) })
  })

  test("builds its record over host-shape inputs", () => {
    // `clauses.TEST_PRECONDITION`. The defect: an opencode record that names no model where its session's
    // request named one, or one that names a model no request reported, or — the background dispatch's,
    // seen live — a dispatch whose result is the prose string alone, which recorded `child_agent_id`
    // `null` and left the running subagent off the board's agents column.
    const calls = records.filter((record) => record.event === undefined && record.session === "ses_capture")
    expect(calls.map((record) => [record.tool, record.name])).toEqual([
      ["shell", "printf 'hi\\n'"],
      ["shell", "rm -rf /"],
      ["Skill", "profiler"],
      ["Agent", "devpro-python-coder"],
      ["Agent", "devpro-typescript-coder"],
      ["Agent", "devpro-go-coder"],
    ])
    // The completed and failed texts, the failure's being the host's error object's message.
    expect(calls[0].result).toBe("hi")
    expect([calls[1].ok, calls[1].result]).toEqual([false, "The user rejected this tool call"])
    expect(calls[2].result).toBe("loaded")
    // A subagent dispatch: the child's id the result names, and the kind its input names; a top-level id
    // that is not a string is refused and no home below it names one; a background result's prose names
    // the child.
    expect(calls.slice(3).map((record) => [record.child_agent_id, record.child_agent_type])).toEqual([
      ["ses_output", "devpro-python-coder"],
      [null, "devpro-typescript-coder"],
      ["ses_background", "devpro-go-coder"],
    ])
    // A dispatch returns at once and its child runs in the background; any other call runs in its own
    // session's foreground. The dispatch rows carry no joined field: the join is the render's, at read.
    expect(calls.map((record) => record.background)).toEqual([false, false, false, true, true, true])
    expect(new Set(records.filter((record) => record.event).map((record) => record.event))).toEqual(
      new Set(["experimental.idle", "resume", "ended"]),
    )
    // The model: the one request `ses_capture` fired, `providerID/id`, on every call the session made
    // after it; `null` on a call in a session that fired none.
    expect(calls.map((record) => record.model)).toEqual(Array(6).fill("wafer.ai/GLM-5.3-Flash"))
    const modelless = records.filter((record) => record.session === "ses_modelless")
    expect(modelless.map((record) => record.model)).toEqual([null])
    // The child's own idles: the agent and the model its request named are stamped on each, and each
    // states the background work it was seen with — the first one's shell, the end signal's none.
    const [first, end] = records.filter((record) => record.session === "ses_child")
    const stamp = { agent_type: "devpro-go-coder", model: "reaper/Qwen3.8-Flash-Next" }
    expect([{ agent_type: first.agent_type, model: first.model }, first.background]).toEqual([stamp, 1])
    expect([{ agent_type: end.agent_type, model: end.model }, end.background]).toEqual([stamp, 0])
  })

  test("stamps every event record with the signal's keys", () => {
    // `clauses.TEST_PRECONDITION`. The defect (R4): the idle record's stamp grew `background`,
    // `agent_type` and `model` only where a signal carried them, so a record could arrive missing keys; a
    // payload naming no agent persisted the text `"undefined"`; and a title request's agent and model were
    // stamped as the run's. Every event record carries the signal's three keys, `null` where the host
    // reported none, and only a primary request's fields are the session's.
    const events = records.filter((record) => record.event !== undefined)
    const idleKeys = new Set(["v", "harness", "at", "session", "event", "trigger", "source", "context_tokens", "transcript"])
    for (const record of events) {
      expect(Object.keys(record).filter((key) => !idleKeys.has(key)).sort()).toEqual(
        ["agent_type", "background", "directives", "model", "plan"],
      )
    }
    const worker = records.filter((record) => record.session === "ses_worker")
    const titled = worker.filter((record) => record.event !== undefined)
    const untitled = worker.filter((record) => record.event === undefined)
    expect(titled.map((record) => [record.agent_type, record.model])).toEqual([[null, null]])
    expect(untitled.map((record) => record.model)).toEqual([null])
    // A primary request naming no agent: the model stands, the agent is `null` and never `"undefined"`.
    const anonymous = events.filter((record) => record.session === "ses_anonymous")
    expect(anonymous.map((record) => [record.agent_type, record.model])).toEqual([[null, "reaper/Qwen3.8-Flash-Next"]])
  })

  test("records a dispatched brief's header line as the record's plan target", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the opencode capture never reads a dispatched brief's
    // header line, so no record carries the target a dispatch attends, and the board's Plan columns have
    // no record to derive a header dot from. The header line is the first line holding a non-whitespace
    // character, and its word is the record's `plan_target`; a brief opening with no header line records
    // no target, and one whose line is not the first non-blank line is no header line either. The
    // whole-document targets are recorded as their word: the record is their only carrier.
    const calls = records.filter((record) => record.session === "ses_plans" && record.event === undefined)
    expect(calls.map((record) => record.plan_target)).toEqual(["P3", null, "design", "plan", null])
    // Every call's record carries the field, the empty rendering included: a reader never meets a key
    // missing from a record the capture wrote.
    for (const record of records.filter((record) => record.event === undefined)) expect(record).toHaveProperty("plan_target")
  })

  test("writes no child id for a result naming the dispatching session", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: a subagent call whose result's top-level `sessionID` is
    // the dispatching session's own wrote an acknowledgment naming the dispatcher as its child, and the
    // dispatcher itself became a running dispatch — the board's agents card wearing the last dispatch's
    // name over the dispatching session's id. The call goes through the hooks `setup` registered, into a
    // root of its own: the record carries `child_agent_id: null`, and the sink names the miss.
    const missRoot = join(scratch, "self-naming")
    const sink = join(missRoot, ".devpro-temp", "resolver-debug.jsonl")
    const caller = "ses_self_naming"
    hooks.clear()
    stepClock()
    writeText(sink, "")
    const registration = context(missRoot, async () => ({ data: [] })) as SetupContext
    await profiler.default.setup(registration)
    await completed(
      "call_70",
      "subagent",
      dispatch("devpro-python-coder"),
      { sessionID: caller, output: "working" },
      caller,
    )
    const [record] = readStore(join(missRoot, STORE, `${caller}.jsonl`))
    expect([record.tool, record.child_agent_id, record.session]).toEqual(["Agent", null, caller])
    const line = readStore(sink).find((entry) => entry.probe === "childSessionOf" && entry.why === "self-naming")
    expect(line?.shape).toBe("object")
  })

  test("reads the child's id from the result's metadata", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the floor's child-id read reaches `metadata.sessionID`, but
    // the capture read the top-level field and the prose alone, so a host reporting the child there
    // dispatched and the record's `child_agent_id` was `null` — no dispatch the render can join, the
    // child off the board's agents column. The call goes through the hooks `setup` registered, into a
    // root of its own: the record is the dispatcher's, `child_agent_id` the child's id, and no sink line
    // names the miss.
    const missRoot = join(scratch, "metadata-child")
    const sink = join(missRoot, ".devpro-temp", "resolver-debug.jsonl")
    const caller = "ses_metadata_caller"
    const child = "ses_metadata_child"
    hooks.clear()
    stepClock()
    writeText(sink, "")
    await profiler.default.setup(context(missRoot, async () => ({ data: [] })) as SetupContext)
    await completed(
      "call_71",
      "subagent",
      dispatch("devpro-python-coder"),
      { metadata: { sessionID: child }, output: "working" },
      caller,
    )
    const [record] = readStore(join(missRoot, STORE, `${caller}.jsonl`))
    expect([record.tool, record.child_agent_id, record.session]).toEqual(["Agent", child, caller])
    expect(readStore(sink).filter((entry) => entry.probe === "childSessionOf")).toEqual([])
  })

  test("writes the sink line for the result the prose rescued", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: a result whose top-level id names the dispatching session
    // and whose prose names a real child returned the child and wrote no sink line, so the one case the
    // host answered in two shapes at once — the capture's forensics' shape surprise — was the one
    // unobservable. The record still carries the child; the sink line says the prose is where it was
    // found, beside the result's keys and head.
    const rescueRoot = join(scratch, "prose-rescue")
    const sink = join(rescueRoot, ".devpro-temp", "resolver-debug.jsonl")
    const caller = "ses_rescue_caller"
    const child = "ses_rescuekid"
    hooks.clear()
    stepClock()
    writeText(sink, "")
    await profiler.default.setup(context(rescueRoot, async () => ({ data: [] })) as SetupContext)
    await completed(
      "call_74",
      "subagent",
      dispatch("devpro-python-coder"),
      {
        sessionID: caller,
        metadata: { exit: 0 },
        stdout: `The subagent is working in the background (sessionID: ${child})`,
      },
      caller,
    )
    const [record] = readStore(join(rescueRoot, STORE, `${caller}.jsonl`))
    expect([record.tool, record.child_agent_id, record.session]).toEqual(["Agent", child, caller])
    // The read runs twice, in the record's `child_agent_id` and in the resumed path's question, and each
    // pass writes the line: the lines are all one read's, and each names the prose and the child's head.
    const lines = readStore(sink).filter((entry) => entry.probe === "childSessionOf")
    expect(lines.length).toBeGreaterThan(0)
    expect(lines.map((entry) => entry.why)).toEqual(Array(lines.length).fill("prose-rescue"))
    for (const line of lines) expect(String(line.head)).toContain(`sessionID: ${child}`)
  })

  test("reads the child's id from the result's output", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the floor's child-id read reaches `output.sessionID`, but
    // the capture read the top-level field and the prose alone, so a host reporting the child there
    // dispatched and the record's `child_agent_id` was `null` — the same unjoined dispatch. The output is
    // an object, not the background acknowledgment's prose, so the read names the child or none. The
    // record is the dispatcher's, `child_agent_id` the child's id, and no sink line names the miss.
    const missRoot = join(scratch, "output-child")
    const sink = join(missRoot, ".devpro-temp", "resolver-debug.jsonl")
    const caller = "ses_output_caller"
    const child = "ses_output_child"
    hooks.clear()
    stepClock()
    writeText(sink, "")
    await profiler.default.setup(context(missRoot, async () => ({ data: [] })) as SetupContext)
    await completed(
      "call_72",
      "subagent",
      dispatch("devpro-python-coder"),
      { output: { sessionID: child } },
      caller,
    )
    const [record] = readStore(join(missRoot, STORE, `${caller}.jsonl`))
    expect([record.tool, record.child_agent_id, record.session]).toEqual(["Agent", child, caller])
    expect(readStore(sink).filter((entry) => entry.probe === "childSessionOf")).toEqual([])
  })

  test("writes a follow-up to a dispatched child as the resume record", () => {
    // `clauses.TEST_PRECONDITION`. The defect: a follow-up to a dispatched child writes a second dispatch
    // record, so the stores hold two dispatches of one child — one card's dispatch counted twice, and the
    // board's agents column read as two runs where one reopened. The return writes the child's next run's
    // opening into the child's store — the resume event, an event and no tool key, its `session` the
    // child's id — and one dispatch record for the child stands, the first call's.
    const dispatches = records.filter((record) => record.child_agent_id === "ses_output")
    expect(dispatches.map((record) => record.tool)).toEqual(["Agent"])
    const resumes = records.filter((record) => record.event === "resume")
    expect(resumes.map((record) => [record.session, "tool" in record])).toEqual([["ses_output", false]])
  })

  test("writes no resume for a follow-up naming the dispatching session", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: a follow-up whose `to` names the dispatching session must
    // write no resume, and no test carries that. The case before this one catches a regression only by
    // omission: it reads the fixture run, where no follow-up names its caller, so a resumed path that
    // took the caller for the child passes it. The call goes through the hooks `setup` registered, into
    // a root of its own, and the child's store stands so either answer reaches the resumed path: the
    // caller's store holds its own call and no resume, and neither store holds a dispatch record.
    const resumeRoot = join(scratch, "self-naming-resume")
    const caller = "ses_self_resume"
    hooks.clear()
    stepClock()
    await profiler.default.setup(context(resumeRoot, async () => ({ data: [] })) as SetupContext)
    writeText(
      join(resumeRoot, STORE, `${caller}.jsonl`),
      jsonl([{ v: 5, harness: "opencode", at: "2026-03-01T00:09:59.000Z", session: caller, tool: "shell", ok: true }]),
    )
    // The child the home names has a store, so whichever id the read answers, `resumed` finds one and the
    // call's return is the resumed path's: the resume lands where the read pointed, or, a self-naming
    // read's `undefined`, nowhere.
    const child = "ses_self_resume_own"
    writeText(
      join(resumeRoot, STORE, `${child}.jsonl`),
      jsonl([{ v: 5, harness: "opencode", at: "2026-03-01T00:09:58.000Z", session: child, tool: "shell", ok: true }]),
    )
    await completed(
      "call_73",
      "subagent",
      dispatch("devpro-python-coder"),
      { sessionID: child, output: `The subagent is working in the background (sessionID: ${caller})` },
      caller,
    )
    expect(readStore(join(resumeRoot, STORE, `${caller}.jsonl`)).map((record) => record.tool)).toEqual(["shell"])
    expect(readStore(join(resumeRoot, STORE, `${child}.jsonl`)).map((record) => record.tool)).toEqual(["shell"])
  })
})

// The gate's judgment, called directly over a staged root: the shipped export is the hook's own body.
// Each root carries one plan form and, where the case needs one, a status document — the plan is the
// trigger (`ACTIVE_PLAN.md`, else `ACTIVE_PLAN/entry-point.md`) and the status table the valid targets.
describe("the dispatch gate", () => {
  const gateRoot = (name: string) => join(scratch, "gate", name)
  const plan = (root: string, at = "ACTIVE_PLAN.md") => writeText(join(root, at), "# Plan\n\nThe gate's case.\n")
  const status = (root: string, rows: string[]) =>
    writeText(
      join(root, "ACTIVE_PLAN_STATUS.md"),
      ["# Status", "", "## Status", "", "| Package | State | Rating | Lifetime | Dispatch | Notes |", "| --- | --- | --- | --- | --- | --- |", ...rows, ""].join(
        "\n",
      ),
    )

  test("refuses a dispatch whose brief carries no header line", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate lets a malformed dispatch pass. While the plan
    // under way exists, a dispatch whose brief has no line opening with the header word is refused —
    // the refusal carries it, names the missing line, the accepted form and the valid targets.
    const root = gateRoot("no-line")
    plan(root)
    status(root, ["| P2 | in progress | expert | shipped |  |  |"])
    let refusal: unknown
    try {
      profiler.dispatchCheck(root, "Port the package, under P2.")
    } catch (error) {
      refusal = error
    }
    expect(refusal).toBeInstanceOf(profiler.DispatchRefusal)
    const message = refusal instanceof Error ? refusal.message : ""
    expect(message).toContain("no header line")
    expect(message).toContain("devpro-dispatch: <target>")
    expect(message).toContain("design, plan, no-doc-or-ticket, P2")
    expect(message).toContain("Port the package, under P2.")
  })

  test("refuses a header line no target parses from", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate lets a malformed dispatch pass. A first non-blank
    // line opening with the header word and naming no one target — the word alone, or a target with
    // spaces after it — is refused, and the refusal says the line is no header line, not that its target
    // is no row's.
    const root = gateRoot("malformed")
    plan(root)
    status(root, ["| P2 | in progress | expert | shipped |  |  |"])
    for (const brief of ["devpro-dispatch:", "devpro-dispatch: P2 also\n\nPort it.", "  devpro-dispatch:  \nPort it."]) {
      expect(() => profiler.dispatchCheck(root, brief)).toThrow(/opens with the header word but is no header line/)
    }
  })

  test("records the whole documents the header line's vocabulary passes", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate refuses a valid dispatch. `design`, `plan` and
    // `no-doc-or-ticket` name no row of the status table and are the header line's targets all the same;
    // a `no-doc-or-ticket` dispatch is the dispatcher's declaration, and the gate passes it unaltered.
    const root = gateRoot("whole-documents")
    plan(root)
    status(root, ["| P2 | in progress | expert | shipped |  |  |"])
    for (const target of ["design", "plan", "no-doc-or-ticket"]) {
      expect(profiler.dispatchCheck(root, `\n \ndevpro-dispatch: ${target}\n\nAttend the whole document.`)).toBe(target)
    }
    // The status document absent as well: the literals are the vocabulary's, never a table's.
    const unstatused = gateRoot("whole-documents-no-status")
    plan(unstatused)
    for (const target of ["design", "plan", "no-doc-or-ticket"]) {
      expect(profiler.dispatchCheck(unstatused, `devpro-dispatch: ${target}`)).toBe(target)
    }
  })

  test("records a package ID the staged status document names", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate refuses a valid dispatch. The target is read from
    // the brief's first non-whitespace line and matched against the table's first cell alone, a row's
    // other cells carrying anything — a blank Dispatch cell, prose in Notes — and prose and headings
    // around the table are none of its rows. The plan's diced form is the same trigger as its monolith.
    const root = gateRoot("package")
    plan(root, join("ACTIVE_PLAN", "entry-point.md"))
    status(root, [
      "| P2 | in progress | expert | shipped | ses_abc | the row's note |",
      "| PR1 | drafted | expert | persistent |  |  |",
      "| PB1 | drafted | expert | persistent |  |  |",
    ])
    for (const target of ["P2", "PR1", "PB1"]) {
      expect(profiler.dispatchCheck(root, `devpro-dispatch: ${target}\n\nDo the work.`)).toBe(target)
    }
    // The first cell alone is the match: a target a later cell names is no row's.
    expect(() => profiler.dispatchCheck(root, "devpro-dispatch: ses_abc")).toThrow(profiler.DispatchRefusal)
    expect(() => profiler.dispatchCheck(root, "devpro-dispatch: the row's note")).toThrow(profiler.DispatchRefusal)
  })

  test("refuses an unknown package ID", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate lets a dispatch under a package the plan does not
    // hold pass. A target that is no whole document and matches no row is refused, the refusal naming
    // the target, the status document, and the targets that would have passed.
    const root = gateRoot("unknown")
    plan(root)
    status(root, ["| P2 | in progress | expert | shipped |  |  |"])
    let refusal: unknown
    try {
      profiler.dispatchCheck(root, "devpro-dispatch: P9\n\nDo the work.")
    } catch (error) {
      refusal = error
    }
    const message = refusal instanceof Error ? refusal.message : ""
    expect(refusal).toBeInstanceOf(profiler.DispatchRefusal)
    expect(message).toContain("no row of ACTIVE_PLAN_STATUS.md names the target P9")
    expect(message).toContain("design, plan, no-doc-or-ticket, P2")
  })

  test("refuses a package ID while the status document is absent", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate refuses a valid dispatch, or passes an invalid one,
    // where the plan exists and its status document does not — the package ID is refused, the refusal
    // naming the document it could not read rather than a row it did not find.
    const root = gateRoot("no-status")
    plan(root)
    let refusal: unknown
    try {
      profiler.dispatchCheck(root, "devpro-dispatch: P2\n\nDo the work.")
    } catch (error) {
      refusal = error
    }
    const message = refusal instanceof Error ? refusal.message : ""
    expect(refusal).toBeInstanceOf(profiler.DispatchRefusal)
    expect(message).toContain(`the status document ${join(root, "ACTIVE_PLAN_STATUS.md")} does not exist`)
    // A status document at no path the gate reads — a directory of the name — is unreadable, and the
    // refusal says so rather than naming a row it never found.
    mkdirSync(join(root, "ACTIVE_PLAN_STATUS.md"))
    expect(() => profiler.dispatchCheck(root, "devpro-dispatch: P2")).toThrow(/cannot be read/)
    expect(profiler.dispatchCheck(root, "devpro-dispatch: no-doc-or-ticket")).toBe("no-doc-or-ticket")
  })

  // The same judgment over the resource as the base commit shipped it: `git show HEAD:` writes that
  // file into a root of its own, beside the header-line constants it names, and the module is imported
  // inert. It carries no `dispatchCheck` — the base lets a malformed dispatch pass, its `plan_target`
  // read taking any first line — so the case is the export's absence, which is the defect stated.
  test("the base commit's resource carries no judgment", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate lets a malformed dispatch pass. HEAD's resource
    // has no gate at all, so every brief reaches `execute.after` and records its `plan_target` as `null`
    // or its word; the pin is that the export this package adds is absent there and present here.
    const base = join(scratch, "gate", "base")
    const prior = join(base, "profiler-base.ts")
    writeText(prior, execFileSync("git", ["show", "HEAD:devpro/harnesses/resources/opencode/profiler.ts"], { cwd: join(import.meta.dir, "../.."), encoding: "utf8" }))
    const shippedBase: Record<string, unknown> = await import(prior)
    expect(shippedBase.dispatchCheck).toBeUndefined()
    expect(typeof profiler.dispatchCheck).toBe("function")
    expect(readFileSync(prior, "utf8")).not.toContain("dispatchCheck")
  })

  test("judges nothing where the plan under way does not exist", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate taxes a dispatch made with no plan to attribute it
    // to — the first draft's dispatch among them. No `ACTIVE_PLAN.md` and no tree: the trigger is absent,
    // and the hook's own test of it refuses nothing, whatever the brief. An `ACTIVE_PLAN` directory with
    // no entry point is no plan either; an entry point under a directory of another name is none.
    const root = gateRoot("no-plan")
    status(root, ["| P2 | in progress | expert | shipped |  |  |"])
    const decided = (at: string) => existsSync(join(at, "ACTIVE_PLAN.md")) || existsSync(join(at, "ACTIVE_PLAN", "entry-point.md"))
    expect(decided(root)).toBe(false)
    mkdirSync(join(root, "ACTIVE_PLAN"))
    expect(decided(root)).toBe(false)
    writeText(join(root, "PLAN", "entry-point.md"), "# Plan\n")
    expect(decided(root)).toBe(false)
    plan(root)
    expect(decided(root)).toBe(true)
  })

  test("refuses a dispatch at the hook, before its start is stamped", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate's judgment sits inside `silently`'s step, whose
    // catch swallows the refusal, so the call runs and a start is stamped for it. Fired through the hooks
    // `setup` registered: the plan exists under the root, and the `execute.before` hook throws for a
    // brief with no header line, so `execute.after` never fires and the store holds no call — and a
    // header line the gate passes reaches `execute.after` and is recorded. The base's hook, registered
    // beside it, passes the same call: the gate's absence is what the refusal is measured against.
    const gateHookRoot = gateRoot("hook")
    plan(gateHookRoot)
    status(gateHookRoot, ["| P2 | in progress | expert | shipped |  |  |"])
    const caller = "ses_gate"
    hooks.clear()
    const prior = join(scratch, "gate", "base", "profiler-hook.ts")
    writeText(prior, execFileSync("git", ["show", "HEAD:devpro/harnesses/resources/opencode/profiler.ts"], { cwd: join(import.meta.dir, "../.."), encoding: "utf8" }))
    await (await import(prior)).default.setup(context(gateHookRoot, async () => ({ data: [] })) as SetupContext)
    await expect(fire("execute.before", call("call_82", "subagent", dispatch("devpro-python-coder"), caller))).resolves.toBeUndefined()
    hooks.clear()
    stepClock()
    await profiler.default.setup(context(gateHookRoot, async () => ({ data: [] })) as SetupContext)
    await expect(fire("execute.before", call("call_80", "subagent", dispatch("devpro-python-coder"), caller))).rejects.toThrow(
      profiler.DispatchRefusal,
    )
    expect(readStore(join(gateHookRoot, STORE, `${caller}.jsonl`))).toEqual([])
    await completed("call_81", "subagent", { ...dispatch("devpro-python-coder"), prompt: "devpro-dispatch: P2\n\nPort it." }, { sessionID: "ses_gate_child", output: "working" }, caller)
    expect(readStore(join(gateHookRoot, STORE, `${caller}.jsonl`)).map((record) => record.plan_target)).toEqual(["P2"])
  })
})

describe("the reconciliation", () => {
  test("closes the child the idle's own array ends", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the reconciliation's close consulted a session map the live
    // host's context never exposed — `ctx.session.active` — so every idle's close was silently dead. The
    // stand-in carries no `active` at all. The acknowledged child the array omits, `rec_ended`, gains its
    // `ended` record — an event and no tool, its `session` the child's id, its `at` the idle's own moment —
    // and the idle stamps its array's own length, 1, with no subtraction for the child it closed. A child
    // no parent acknowledged, `rec_nameless`, keeps its store. An idle carrying no array closes nothing
    // and stamps `null`.
    const record = reconcileCases.ended.record ?? {}
    expect([record.session, record.event, "tool" in record]).toEqual(["rec_ended", "ended", false])
    expect(String(record.at) > "2026-01-01T00:02:00.000Z").toBe(true)
    expect(reconcileCases.ended.nameless).toEqual([null])
    expect(reconcileCases.ended.stamped).toEqual([1])
    expect(reconcileCases.absent).toEqual({ ended: 2, stamped: [1, null] })
    // The capture's own run, through the idle hook: the parent's first idle names `ses_running`, its
    // second, an empty array, closes the rest of its acknowledged children; `ses_runner` is the close of
    // the nested case's parent, `ses_nesting`. The stores are read in their listing's order, so the
    // closed ids are read as a set.
    const idles = records.filter((record) => record.session === reconciler && record.event === "experimental.idle")
    expect(idles.map((record) => record.background)).toEqual([1, 0])
    const ended = records.filter((record) => record.event === "ended").map((record) => String(record.session))
    expect(ended.sort()).toEqual(["ses_ended", "ses_runner", "ses_running"])
  })

  test("reads a nested array item as the grandchild and leaves the child to close", () => {
    // `clauses.TEST_PRECONDITION`. The regression: a store-wide acknowledgment set in place of the idle's
    // own array closes the grandchild's store while the child still runs. `ses_nesting` idles on one
    // `subagent` item, `sessionID` its child `ses_runner`, `childSessionID` the grandchild: the item is
    // read as the grandchild, so the array names no acknowledged child and the child's store gains its
    // `ended` record; the grandchild is outside the parent's close set and gains nothing. What stays open,
    // for the host's observation and the owner: whether the host's array surfaces a descendant's work this
    // way, and so whether the reconciliation should read an item's `childSessionID` or its `sessionID`.
    const nested = new Set([nestingChild, nestingGrandchild])
    const ended = records.filter((record) => record.event === "ended" && nested.has(String(record.session)))
    expect(ended.map((record) => record.session)).toEqual([nestingChild])
    const idles = records.filter((record) => record.session === nesting && record.event === "experimental.idle")
    expect(idles.map((record) => record.background)).toEqual([1])
  })

  test("leaves a sink line for its pass", () => {
    // `clauses.TEST_PRECONDITION`. The defect: `reconcileIdle`'s catch swallowed its failure and
    // `reconcile` wrote no sink line, so a failed or malformed pass was indistinguishable from one that
    // never ran. The pass's line carries the array's own length, the children considered for a close and
    // the closes written. No staged shape raises the catch — every malformed input the reconciliation
    // reads answers null or empty — so the catch's line is code-reviewed, not fixture-pinned.
    expect(reconcileCases.pass).toMatchObject({ background: 1, candidates: ["rec_ended", "rec_running"], closed: ["rec_ended"] })
  })
})

describe("the resolver", () => {
  const discovery = (child: string) => ({ v: 5, harness: "opencode", session: child, event: "discovered", discovery: "post-hoc" })
  const withoutAt = (record: Record<string, unknown>) => Object.fromEntries(Object.entries(record).filter(([key]) => key !== "at"))
  const events = (stores: Record<string, Records>, id: string) => stores[id].map((record) => record.event ?? null)
  const isMoment = (at: unknown) => typeof at === "string" && at.endsWith("Z") && !Number.isNaN(Date.parse(at))
  const sortedIds = (ids: unknown) => (Array.isArray(ids) ? ids.map(String).sort() : ids)

  test("discovers the child the held list omits", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the resolver's pass gated on a session read the live host's
    // context never exposed — `session.active` — so every tick exited before the held list could decide,
    // and the child the host has ended stood in the running set forever. Of the acknowledged open
    // children the first list omits `c2`, `c5` and `c7` and holds `c1`, `c6` and `c8`: the omissions are
    // discovered, each gaining the discovery record of the accepted shape, and the cycles after write no
    // second close.
    const { named, omitted, closed } = resolverCases
    expect([...new Set([...named.written, ...omitted.written])].sort()).toEqual(["c2", "c5", "c6", "c7", "c8", "u-stale"])
    expect(events(named.stores, "c8")).toEqual([null])
    expect(resolverCases.bootstrap.written).not.toContain("c8")
    expect(named.written).not.toContain("c8")
    const [stamped, discovered] = closed.stores["c5"]
    expect(withoutAt(discovered)).toEqual(discovery("c5"))
    expect(withoutAt(named.stores["c2"][1])).toEqual(discovery("c2"))
    // The `at` is the wall clock's, read as a moment and nowhere pinned.
    expect(isMoment(discovered.at)).toBe(true)
    expect(stamped).toEqual({ v: 5, harness: "opencode", at: "2026-01-01T00:00:09.000Z", session: "c5", tool: "shell", ok: true })
    expect(events(closed.stores, "c5")).toEqual([null, "discovered"])
    expect(closed.stores["c2"]).toEqual(named.stores["c2"])
    expect(closed.written).toEqual(["c1"])
  })

  test("discovers a store-less child past the start grace", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the candidate derivation scanned store files alone, so a
    // dispatch whose spawn died before its first record was named by its dispatcher's acknowledgment and
    // by nothing the pass read. `u-stale`'s acknowledgment stands six minutes behind the tick's `now()`:
    // the turn writes its discovery into the store its id names, creating it. `u-fresh`'s stands one
    // minute behind, inside the grace: no tick names it, and no store is created for it.
    const created = resolverCases.named.stores["u-stale"]
    expect(created.map(withoutAt)).toEqual([discovery("u-stale")])
    expect(isMoment(created[0].at)).toBe(true)
    expect(resolverCases.named.written).toContain("u-stale")
    expect(resolverCases.closed.stores["u-stale"]).toEqual(created)
    const { named, omitted, closed, naming, failed, empty } = resolverCases
    for (const tick of [named, omitted, closed, naming, failed, empty]) expect(tick.written).not.toContain("u-fresh")
    expect(resolverCases.named.stores["u-fresh"]).toEqual([])
    expect(resolverCases.freshStore).toBe(false)
  })

  test("discovers a child on the tick after the list omits it", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the scan adopted every store's digest and not only the
    // candidates it decided, so a child the held list named was stamped with the bytes it held while held,
    // and the next tick's omission found no change: the ghost stood on the board forever. `c8` is held by
    // the first list and omitted by the second with no append between; `c6` is the same one turn earlier.
    expect(events(resolverCases.named.stores, "c8")).toEqual([null])
    expect(resolverCases.omitted.written).toContain("c8")
    expect(events(resolverCases.omitted.stores, "c8")).toEqual([null, "discovered"])
    expect(events(resolverCases.omitted.stores, "c6")).toEqual([null, "discovered"])
  })

  test("discovers a child whose discovery write failed once the write returns", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the pass stamped every zombie it decided at the digest its
    // append left, the re-stat taken whether or not the write landed, so a swallowed append failure left a
    // mark at the unchanged digest and the child no candidate on any later tick — its close never written,
    // its card standing until the plugin restarted. `f-c1`'s store is made read-only as the tick that omits
    // it runs: the append throws, the store holds the call alone, and the discovery lands on the tick after
    // its own mode returns.
    const faultyRoot = join(scratch, "faulty")
    const faultyStore = join(faultyRoot, STORE)
    const resolver: Unhooked = { tool: { hook: unhooked }, session: { hook: unhooked, list: standInList(heldList) } }
    const faultyTick = (held: string[]) => {
      listed.ids = held
      return profiler.resolveDiscovered(resolver as ResolverContext, faultyRoot)
    }
    writeText(
      join(faultyStore, "f-c1.jsonl"),
      jsonl([{ v: 5, harness: "opencode", at: "2026-01-01T00:00:06.000Z", session: "f-c1", tool: "shell", ok: true }]),
    )
    writeText(
      join(faultyStore, "d-f-c1.jsonl"),
      jsonl([{ v: 5, harness: "opencode", at: "2026-01-01T00:00:11.000Z", session: "d-f-c1", tool: "Agent", name: "devpro-coder", child_agent_id: "f-c1", ok: true }]),
    )
    expect(events(storesIn(faultyStore), "f-c1")).toEqual([null])
    // The store's mode is put aside and restored to what it was, not to some other readable mode.
    const faultyFile = join(faultyStore, "f-c1.jsonl")
    const made = statSync(faultyFile).mode & 0o777
    chmodSync(faultyFile, 0o444)
    // The append fails alone: the store's own write is the only one the failed tick attempted, so the call
    // alone stands and the id the tick answers is the one it decided.
    expect(await faultyTick([])).toEqual(["f-c1"])
    expect(events(storesIn(faultyStore), "f-c1")).toEqual([null])
    chmodSync(faultyFile, made)
    expect(await faultyTick([])).toEqual(["f-c1"])
    expect(events(storesIn(faultyStore), "f-c1")).toEqual([null, "discovered"])
    // The close that landed keeps it out of the ticks after.
    expect(await faultyTick([])).toEqual([])
  })

  test("leaves a dispatcher's own store undiscovered", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the scan's candidates were every open store under the root,
    // so the dispatcher's own store stood a candidate and a false `discovered` record landed in it.
    // `s-dispatcher` acknowledges `c7` and idles; only the acknowledgment rule keeps it out.
    expect(resolverCases.empty.stores["s-dispatcher"]).toEqual([
      { v: 5, harness: "opencode", at: "2026-01-01T00:00:11.000Z", session: "s-dispatcher", tool: "Agent", ok: true, name: "devpro-coder", child_agent_id: "c7" },
      { v: 5, harness: "opencode", session: "s-dispatcher", event: "experimental.idle", background: [], at: "2026-01-01T00:00:12.000Z" },
    ])
    expect(events(resolverCases.empty.stores, "c7")).toEqual([null, "discovered"])
  })

  test("writes no second close for an idle-only store", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the plugin's `isClose` counted `ENDED` and `DISCOVERED`
    // alone, so a store the reader's last-record rule closes stood open to the scan and received a false
    // `discovered` record. `s-idle` holds one idle with an empty background array, and the held list
    // omits it: the store stands as the one idle.
    expect(resolverCases.empty.stores["s-idle"]).toEqual([
      { v: 5, harness: "opencode", session: "s-idle", event: "experimental.idle", background: [], at: "2026-01-01T00:00:14.000Z" },
    ])
  })

  test("names the discovery's bracket class", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the discovery write path carried no `discovery` field, so
    // the record could not say which bracket it bounds. Each discovery names the `post-hoc` bracket the
    // held list's omission is; a list read that fails writes nothing. The record's `v` is the capture's
    // schema, the one the fixture set's records carry.
    expect(["c2", "c5"].map((child) => resolverCases.closed.stores[child][1].discovery)).toEqual(["post-hoc", "post-hoc"])
    expect(resolverCases.failed.written).toEqual([])
    expect(events(resolverCases.failed.stores, "c5")).toEqual([null, "discovered"])
    expect(resolverCases.empty.stores["c2"][1].v).toBe(fixtureStores["ses_capture"][0].v)
  })

  test("discovers nothing for a held child or a failed read", () => {
    // `clauses.TEST_PRECONDITION`. The defect: an export absent from the plugin — the call raises — so
    // neither the held child nor the failed read was shown to write nothing. An empty store — a child
    // acknowledged and never started — gains none: the started-store guard, the module's `open()`.
    expect(resolverCases.naming.written).toEqual([])
    expect(events(resolverCases.naming.stores, "c2")).toEqual([null, "discovered"])
    expect(resolverCases.failed.written).toEqual([])
    expect(events(resolverCases.failed.stores, "c5")).toEqual([null, "discovered"])
    expect(resolverCases.empty.written).toEqual([])
    expect(resolverCases.empty.stores["c1"]).toEqual([])
  })

  test("reads only the stores that changed", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the resolver read and parsed every store on every tick,
    // though it digests each store's stat beside the read, and read the held list on a tick with nothing
    // to decide. A pass that re-reads the unchanged `d-k` discovers `q`; one deciding on its earlier read
    // discovers `k`. The tick after has no candidate and no store-less child, and reads no list.
    const { held, omitted, quiet, quietListReads } = resolverCases.reread
    expect([held, omitted, quiet]).toEqual([[], ["k"], []])
    expect(quietListReads).toBe(0)
  })

  test("discovers the child the host does not hold", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the resolver's pass gated on the same dead session map
    // read, so a child the host no longer holds was never discovered. The list omitting an acknowledged
    // open child writes its `post-hoc` discovery; the list holding one writes none.
    const writtenChildren = resolverCases.named.written.filter((child) => !child.startsWith("u-"))
    expect(sortedIds(writtenChildren)).toEqual(["c2", "c7"])
    expect(resolverCases.named.stores["c2"][1].discovery).toBe("post-hoc")
    expect(resolverCases.naming.written).toEqual([])
  })

  test("runs its first pass at setup", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the plugin's setup registered the resolver's timer and ran
    // no pass, so the post-hoc backlog waited one `RESOLVE_MS` at best. Setup's own run discovers every
    // acknowledged open child that has started, `c1`, `c2`, `c5`, `c6` and `c7`, and the sink's pass line
    // — naming the candidates and zombies it decided — is its witness. The first tick after writes no
    // second close; `u-stale` is that tick's alone.
    const { passes, written: discovered } = resolverCases.bootstrap
    expect(passes.map((line) => line.result)).toEqual(["pass"])
    expect(discovered).toEqual(["c1", "c2", "c5", "c6", "c7"])
    // The scan's order is the directory's, so the ids are read as a set.
    expect(sortedIds(passes[0].candidates)).toEqual(["c1", "c2", "c5", "c6", "c7"])
    expect(sortedIds(passes[0].zombies)).toEqual(["c1", "c2", "c5", "c6", "c7"])
    expect(sortedIds(resolverCases.named.written)).toEqual(["c2", "c7", "u-stale"])
    expect(events(resolverCases.named.stores, "c2")).toEqual([null, "discovered"])
  })

  test("reads the close-set fixtures as the Python reader reads them", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the resolver's close set and the Python reader's drift —
    // a resume after a discovery reopening the run on one side alone — so a dispatch the board shows
    // running is one the resolver never reconsiders. `a-child`'s resume follows its discovery and reopens
    // it; `b-child`'s `ended` follows its discovery with no resume: the list holding neither, the open one
    // alone is discovered, the dispatch `tests/profiler/test_record_fixtures.py` reads as running.
    expect(closeSetWritten).toEqual(["a-child"])
  })
})
