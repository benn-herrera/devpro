// The shipped `profiler.ts` driven through a stand-in plugin context: the records its capture writes
// for host-shape inputs, the server address its setup records, its idle reconciliation, and the
// dispatch gate.
//
// The capture scenario, `capture-scenario.ts`, runs first and in order, before any case reads it, and
// the reconciliation's run after it: the module's state — the debug sink the last `setup` named, the
// per-session stamps — is one instance for the file, and every phase reads the state the phase before
// it left. The scenario's stores are the record fixture set `tests/fixtures/profiler-records/`, which
// the Python reader's tests read too: the capture runs under a stepped system clock, so what it writes
// is the fixture byte for byte.

import { afterAll, beforeAll, describe, expect, setSystemTime, test } from "bun:test"
import { execFileSync } from "node:child_process"
import { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync } from "node:fs"
import { createServer } from "node:http"
import { tmpdir } from "node:os"
import { dirname, join } from "node:path"
import {
  call,
  captureRun,
  closeSetRun,
  completed,
  context,
  dispatch,
  fire,
  hooks,
  jsonl,
  nesting,
  nestingChild,
  nestingGrandchild,
  profiler,
  readStore,
  reconciler,
  type ReconcileContext,
  type ReconcileIdle,
  type Records,
  type SetupContext,
  STORE,
  storesIn,
  stepClock,
  writeText,
} from "./capture-scenario"

const fixtures = join(import.meta.dir, "../fixtures/profiler-records")
const scratch = mkdtempSync(join(tmpdir(), "devpro-"))

// The server the host ran in the environment the address probe established: `service.json` at
// `XDG_STATE_HOME`'s `opencode/`, carrying the URL and the basic password the host's client
// authenticated with. An absent file is the environment with no host.
const hostState = join(scratch, "state", "opencode", "service.json")
function hostStateFile(text: string | null): void {
  if (text !== null) writeText(hostState, text)
}
// The state root the runs' `setup` reads the host's file from, set for the file's duration: the setup
// takes the path at each call, so the run's own file is the one read.
const stateRoot = process.env.XDG_STATE_HOME

// A stand-in for the host's server, its `/api/info` answering the pid it stands for: the address
// check the setup's record makes. Its URL is the stand-in's own and its password the probe's finding.
async function standInHost(pid: number, password: string): Promise<{ url: string; deployed: () => Promise<void> }> {
  const auth = `Basic ${Buffer.from(`opencode:${password}`).toString("base64")}`
  const server = createServer((request, response) => {
    if (request.url !== "/api/info" || request.headers.authorization !== auth) {
      response.writeHead(401).end()
      return
    }
    response.writeHead(200, { "content-type": "application/json" }).end(JSON.stringify({ version: "2.4.3", pid, urls: [] }))
  })
  await new Promise<void>((resolve) => server.listen(0, "127.0.0.1", resolve))
  const address = server.address()
  if (address === null || typeof address === "string") throw new Error("the stand-in host bound no port")
  return {
    url: `http://127.0.0.1:${address.port}`,
    deployed: () => new Promise<void>((resolve, reject) => server.close((error) => (error ? reject(error) : resolve()))),
  }
}

// The address file the setup records, beside the stores, and the board's watched store directory the
// stores and the file stand in.
const addressFile = (root: string) => join(root, STORE, "server.json")

// The reconciliation, driven through the shipped export over its own stores and session ids, the records
// carrying `at`s of their own: the module's per-session stamps are keyed by id alone, so an id the
// capture's run used would carry that run's stamp. Its sink is the one the last `setup` named, the
// capture's.
const reconcileRoot = join(scratch, "reconcile")
const reconcileStore = join(reconcileRoot, STORE)

const parent = "rec_parent"
const reconcileChild = (id: string) => ({ v: 5, harness: "opencode", at: "2026-01-01T00:01:00.000Z", session: id, tool: "shell", name: "make", ok: true })
// The host's `SessionID` brand, which a plain string does not hold.
const brandedId = (id: string) => id as ReconcileIdle["sessionID"]
type ChildStores = Record<string, (unknown | null)[]>
type ReconcileCases = {
  omitted: { children: ChildStores; stamped: unknown[] }
  absent: { children: ChildStores; stamped: unknown[] }
}

async function reconcileRun(): Promise<ReconcileCases> {
  writeText(
    join(reconcileStore, `${parent}.jsonl`),
    jsonl([
      ...["rec_ended", "rec_unstarted", "rec_running", "rec_idleonly"].map((id) => ({
        ...reconcileChild(id),
        session: parent,
        tool: "Agent",
        name: "devpro-coder",
        child_agent_id: id,
      })),
      { v: 5, harness: "opencode", session: parent, event: "experimental.idle", background: [], at: "2026-01-01T00:02:00.000Z" },
    ]),
  )
  writeText(join(reconcileStore, "rec_ended.jsonl"), jsonl([reconcileChild("rec_ended")]))
  writeText(join(reconcileStore, "rec_running.jsonl"), jsonl([reconcileChild("rec_running")]))
  writeText(join(reconcileStore, "rec_nameless.jsonl"), jsonl([reconcileChild("rec_nameless")]))
  writeText(
    join(reconcileStore, "rec_idleonly.jsonl"),
    jsonl([{ v: 5, harness: "opencode", session: "rec_idleonly", event: "experimental.idle", background: [], at: "2026-01-01T00:01:30.000Z" }]),
  )
  // Every child's store as its records stand, each record's event — `null` where it is a call — and the
  // store's length, so a store that gained one reads as the gain it is.
  const children = () =>
    Object.fromEntries(
      ["rec_ended", "rec_unstarted", "rec_running", "rec_nameless", "rec_idleonly"].map((id) => [
        id,
        readStore(join(reconcileStore, `${id}.jsonl`)).map((record) => record.event ?? null),
      ]),
    )
  const reconcileContext = context(reconcileRoot) as ReconcileContext
  // The array names `rec_running` and omits the rest: no child's store takes a record, the omission
  // inferring nothing about an end. The ids carry the `SessionID` brand of the host's schema, which a
  // string does not hold.
  const idle = {
    sessionID: brandedId(parent),
    background: [{ kind: "subagent", sessionID: brandedId(parent), childSessionID: brandedId("rec_running"), agent: "devpro-coder", description: "port" }],
  } as ReconcileIdle
  await profiler.reconcileIdle(reconcileContext, reconcileRoot, idle)
  const omitted = {
    children: children(),
    stamped: readStore(join(reconcileStore, `${parent}.jsonl`)).map((record) => record.background ?? null).slice(-1),
  }
  // An idle carrying no array stamps `null`. The declarations require the array, so this idle is
  // outside them by intent.
  await profiler.reconcileIdle(reconcileContext, reconcileRoot, { sessionID: brandedId(parent) } as ReconcileIdle)
  const absent = {
    children: children(),
    stamped: readStore(join(reconcileStore, `${parent}.jsonl`)).map((record) => record.background ?? null).slice(-2),
  }
  return { omitted, absent }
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
let reconcileCases: ReconcileCases

beforeAll(async () => {
  // The environment the address probe established: the host's service file at the state root, naming a
  // server that answers `/api/info` with its pid.
  process.env.XDG_STATE_HOME = join(scratch, "state")
  const host = await standInHost(4242, "secret")
  hostStateFile(JSON.stringify({ id: "svc", version: "2.4.3", url: host.url, pid: 4242, password: "secret" }))
  const captureRoot = join(scratch, "capture")
  await captureRun(captureRoot)
  const closeSetRunRoot = join(scratch, "close-set-run")
  await closeSetRun(closeSetRunRoot)
  written = { capture: storeTexts(join(captureRoot, STORE)), "close-set": storeTexts(join(closeSetRunRoot, STORE)) }
  await host.deployed()
  rmSync(join(scratch, "state"), { recursive: true, force: true })
  reconcileCases = await reconcileRun()
  setSystemTime()
})

afterAll(() => {
  if (stateRoot === undefined) delete process.env.XDG_STATE_HOME
  else process.env.XDG_STATE_HOME = stateRoot
  setSystemTime()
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
    // The events are the host's own: its idles and a follow-up's resume. No close is written into a
    // child's store — an idle whose array omits a child infers nothing about that child's end.
    expect(new Set(records.filter((record) => record.event).map((record) => record.event))).toEqual(
      new Set(["experimental.idle", "resume"]),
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
    const registration = context(missRoot) as SetupContext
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
    await profiler.default.setup(context(missRoot) as SetupContext)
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
    await profiler.default.setup(context(rescueRoot) as SetupContext)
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
    await profiler.default.setup(context(missRoot) as SetupContext)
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
    await profiler.default.setup(context(resumeRoot) as SetupContext)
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
  // The commit the plan's first package landed on top of: the tree before the gate, and the base the
  // plan's review reads. It is written down, never `HEAD`: HEAD moves with every landing, and once the
  // gate's own commit is HEAD, `git show HEAD:` hands back the very resource the cases mean to find
  // absent — the pin would pass by reading the code it measures the absence of.
  const BASE_COMMIT = "01adad00"
  const baseResource = "devpro/harnesses/resources/opencode/profiler.ts"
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

  // The same judgment over the resource as the pinned base commit ships it: `git show 01adad00:` writes
  // that file into a root of its own, beside the header-line constants it names, and the module is
  // imported inert. It carries no `dispatchCheck` — the base lets a malformed dispatch pass, its
  // `plan_target` read taking any first line — so the case is the export's absence, which is the defect
  // stated.
  test("the base commit's resource carries no judgment", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the gate lets a malformed dispatch pass. The resource
    // as `01adad00` ships it — the plan's base, before the gate — has no gate at all, so every brief
    // reaches `execute.after` and records its `plan_target` as `null` or its word; the pin is that the
    // export this package adds is absent there and present here. Reading `HEAD` would mean nothing: a
    // landing moves it, and the gate's own commit as HEAD hands back the gated resource.
    const base = join(scratch, "gate", "base")
    const prior = join(base, "profiler-base.ts")
    writeText(prior, execFileSync("git", ["show", `${BASE_COMMIT}:${baseResource}`], { cwd: join(import.meta.dir, "../.."), encoding: "utf8" }))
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
    // header line the gate passes reaches `execute.after` and is recorded. The `01adad00` resource's
    // hook — the plan's base, before the gate — registered beside it, passes the same call: the gate's
    // absence is what the refusal is measured against. `HEAD` would hand back the gated resource once the
    // gate's own commit is HEAD, and the baseline would measure nothing.
    const gateHookRoot = gateRoot("hook")
    plan(gateHookRoot)
    status(gateHookRoot, ["| P2 | in progress | expert | shipped |  |  |"])
    const caller = "ses_gate"
    hooks.clear()
    const prior = join(scratch, "gate", "base", "profiler-hook.ts")
    writeText(prior, execFileSync("git", ["show", `${BASE_COMMIT}:${baseResource}`], { cwd: join(import.meta.dir, "../.."), encoding: "utf8" }))
    await (await import(prior)).default.setup(context(gateHookRoot) as SetupContext)
    await expect(fire("execute.before", call("call_82", "subagent", dispatch("devpro-python-coder"), caller))).resolves.toBeUndefined()
    hooks.clear()
    stepClock()
    await profiler.default.setup(context(gateHookRoot) as SetupContext)
    await expect(fire("execute.before", call("call_80", "subagent", dispatch("devpro-python-coder"), caller))).rejects.toThrow(
      profiler.DispatchRefusal,
    )
    expect(readStore(join(gateHookRoot, STORE, `${caller}.jsonl`))).toEqual([])
    await completed("call_81", "subagent", { ...dispatch("devpro-python-coder"), prompt: "devpro-dispatch: P2\n\nPort it." }, { sessionID: "ses_gate_child", output: "working" }, caller)
    expect(readStore(join(gateHookRoot, STORE, `${caller}.jsonl`)).map((record) => record.plan_target)).toEqual(["P2"])
  })
})

describe("the reconciliation", () => {
  test("writes the idle record and no close into a child's store", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the reconciliation inferred each child the idle's
    // `background` array omitted as ended and wrote an `ended` record into the child's store, so a
    // running child the array did not name was closed by its dispatcher's idle. The array names
    // `rec_running`, omits `rec_ended`, `rec_unstarted` and `rec_idleonly`: every child's store stands
    // as staged, the rows the idle's own array names reading exactly as the reader reads them. The idle
    // stamps its array's own length, 1, and an idle carrying no array stamps `null`.
    expect(reconcileCases.omitted.children.rec_ended).toEqual([null])
    expect(reconcileCases.omitted.children.rec_unstarted).toEqual([])
    expect(reconcileCases.omitted.children.rec_running).toEqual([null])
    expect(reconcileCases.omitted.children.rec_nameless).toEqual([null])
    expect(reconcileCases.omitted.children.rec_idleonly).toEqual(["experimental.idle"])
    expect(reconcileCases.omitted.stamped).toEqual([1])
    expect(reconcileCases.absent.stamped).toEqual([1, null])
    expect(reconcileCases.absent.children).toEqual(reconcileCases.omitted.children)
    // The capture's own run, through the idle hook: the parent idles twice, on one named child and then
    // on none, and no store the run wrote holds a close.
    const idles = records.filter((record) => record.session === reconciler && record.event === "experimental.idle")
    expect(idles.map((record) => record.background)).toEqual([1, 0])
    expect(records.filter((record) => record.event === "ended" || record.event === "discovered")).toEqual([])
  })

})

describe("the address file", () => {
  const read = (root: string) => JSON.parse(readFileSync(addressFile(root), "utf8")) as Record<string, unknown>
  // The address's write is a step `silently` starts and does not await — the host's startup waits on
  // the capture only — so the run waits one macrotask for it to settle.
  const hostRun = async (name: string, state: string | null): Promise<string> => {
    const root = join(scratch, "address", name)
    hostStateFile(state)
    hooks.clear()
    stepClock()
    await profiler.default.setup(context(root) as SetupContext)
    await new Promise((resolve) => setTimeout(resolve, 0))
    return root
  }

  test("records the host's server beside the stores at setup", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the panel's poll has no address to read — the setup
    // recorded none, and the panel kept a record-derived set in its place. Given a setup run in the
    // environment the probe established — the host's service at `service.json`, its URL and the basic
    // password its client authenticates with — the file lands in the store directory the panel watches,
    // holding the address the host answered at, with the credential the panel's poll sends and the pid
    // `server.info` confirmed.
    const host = await standInHost(7373, "secret")
    const root = await hostRun("answered", JSON.stringify({ id: "svc", version: "2.4.3", url: host.url, pid: 7373, password: "secret" }))
    await host.deployed()
    expect(read(root)).toMatchObject({ url: host.url, pid: 7373, auth: `Basic ${Buffer.from("opencode:secret").toString("base64")}` })
    expect(dirname(addressFile(root))).toBe(join(root, STORE))
  })

  test("records no address a stale state file names", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: a `service.json` a dead host wrote names the URL and pid
    // of a process that has gone, and the panel polls another server's sessions — or an address nothing
    // answers. The host answering at the URL states another pid: no file is written, and the stores
    // stand without an address rather than with a wrong one.
    const host = await standInHost(7373, "secret")
    const root = await hostRun("stale", JSON.stringify({ id: "svc", version: "2.4.3", url: host.url, pid: 1111, password: "secret" }))
    await host.deployed()
    expect(existsSync(addressFile(root))).toBe(false)
  })

  test("records no address in an environment with no host", async () => {
    // `clauses.TEST_PRECONDITION`. The defect: the setup throws, or writes a file naming nothing, where
    // the host's state file is absent — a plugin loaded by a run with no service to read. The file is
    // absent and the capture still takes its hooks.
    const root = await hostRun("hostless", null)
    expect(existsSync(addressFile(root))).toBe(false)
    expect([...hooks.keys()].sort()).toContain("execute.after")
  })
})
