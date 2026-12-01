// The shipped `profiler.ts` driven through a stand-in plugin context: the records its capture writes
// for host-shape inputs, its resolver's ticks over stores of its own, and its idle reconciliation.
//
// The host shapes below are inputs, and no case claims anything about what the host reports: the events
// are shaped as the releases' results are said to ride, each shape's own home the harness-profiler
// leaf's account of the capture. The context under them is a stand-in that gets execution to the
// record's construction and vouches for no host behavior.
//
// One scenario runs in this file, in order, before any case reads it: the module's state — the
// resolver's digests, the debug sink the last `setup` named, the per-session stamps — is one instance
// for the file, and every phase reads the state the phase before it left. The capture's stores are the
// record fixture set `tests/fixtures/profiler-records/capture/`, which the Python reader's tests read
// too: the capture runs under a stepped system clock, so what it writes is the fixture byte for byte.

import "../opencode_plugin_stub.ts"
import { afterAll, beforeAll, describe, expect, setSystemTime, test } from "bun:test"
import {
  cpSync,
  existsSync,
  mkdirSync,
  mkdtempSync,
  readdirSync,
  readFileSync,
  rmSync,
  statSync,
  utimesSync,
  writeFileSync,
} from "node:fs"
import { tmpdir } from "node:os"
import { dirname, join } from "node:path"

type Callback = (event: unknown) => unknown
type Records = Record<string, unknown>[]

const source = join(import.meta.dir, "../../devpro/harnesses/resources/opencode/profiler.ts")
const fixtures = join(import.meta.dir, "../fixtures/profiler-records")
const scratch = mkdtempSync(join(tmpdir(), "devpro-"))
const STORE = join(".devpro-temp", ".profiler-opencode")

// writeText writes a file whole, its directories made.
function writeText(file: string, text: string): void {
  mkdirSync(dirname(file), { recursive: true })
  writeFileSync(file, text)
}

function jsonl(lines: Records): string {
  return lines.map((line) => `${JSON.stringify(line)}\n`).join("")
}

// readStore is a session's store as its records stand, none where it holds no file.
function readStore(file: string): Records {
  try {
    return readFileSync(file, "utf8")
      .split("\n")
      .filter((line) => line.trim())
      .map((line) => JSON.parse(line))
  } catch {
    return []
  }
}

// storesIn is every store a directory holds, by session id.
function storesIn(directory: string): Record<string, Records> {
  return Object.fromEntries(
    readdirSync(directory)
      .filter((name) => name.endsWith(".jsonl"))
      .sort()
      .map((name) => [name.slice(0, -".jsonl".length), readStore(join(directory, name))]),
  )
}

// The moment the capture's clock starts from; each event fired steps it one second, so every record's
// `at` and every call's `duration_ms` is the same on every run.
const CLOCK_START = Date.parse("2026-03-01T00:00:00.000Z")
let clockSteps = 0
function stepClock(): void {
  clockSteps += 1
  setSystemTime(new Date(CLOCK_START + clockSteps * 1000))
}

// The host's session list, as `session.list` reports it — `{ data: [{ id }] }` of the sessions the host
// still holds. It is the only session read the plugin makes: the live host's `ctx.session` exposes no
// `active`, so this stand-in carries none, and the list is every case's input, set before the run that
// reads it. `undefined` is a list whose read fails.
let listed: string[] | undefined = []
const heldList = async () => {
  if (listed === undefined) throw new Error("the session list's read failed")
  return { data: listed.map((id) => ({ id })) }
}

const hooks = new Map<string, Callback[]>()
const add = (name: string, callback: Callback) => hooks.set(name, [...(hooks.get(name) ?? []), callback])
const context = (directory: string, list: () => Promise<{ data: { id: string }[] }>) => ({
  location: { project: { directory } },
  tool: { hook: async (name: string, callback: Callback) => void add(name, callback) },
  session: { hook: async (name: string, callback: Callback) => void add(name, callback), list },
})

let profiler: typeof import("../../devpro/harnesses/resources/opencode/profiler.ts")
const fire = async (name: string, event: unknown) => {
  stepClock()
  for (const callback of hooks.get(name) ?? []) await callback(event)
  // The idle hook starts its reconciliation and returns; the run settles it before the next event, so a
  // later read sees the close the idle's array stated.
  await new Promise((resolve) => setTimeout(resolve, 0))
}

const session = "ses_capture"
const call = (id: string, tool: string, callInput: unknown, inSession: string = session) => ({
  tool,
  sessionID: inSession,
  agent: "build",
  ...(inSession === session ? { messageID: "msg_1" } : {}),
  id,
  input: callInput,
})
// A subagent dispatch's input: the host's `agent` is the kind, and the description and prompt are the
// brief the record's `args` carries.
const dispatch = (agent: string) => ({ agent, description: "port it", prompt: "port hp.py" })
const finished = (id: string, tool: string, callInput: unknown, result: unknown, inSession: string = session) => ({
  ...call(id, tool, callInput, inSession),
  status: "completed",
  result,
})
const completed = async (id: string, tool: string, callInput: unknown, result: unknown, inSession?: string) => {
  await fire("execute.before", call(id, tool, callInput, inSession))
  await fire("execute.after", finished(id, tool, callInput, result, inSession))
}
const reconciler = "ses_reconciler"
const nesting = "ses_nesting"
const nestingChild = "ses_runner"
const nestingGrandchild = "ses_grandchild"

// captureRun drives the capture over host-shape inputs into its own root: a completed call, a failed one,
// a skill call, a subagent dispatch whose result names the child's id at its top level, one whose
// top-level id is not a string, one whose bare result string names the child in its prose, and the
// session's idle — then a second session's completed call, made with no `model.request` fired for it —
// then a dispatched child's own idle records, a session whose only request is the host's own title
// request, and one whose primary request names no agent — then a follow-up to the first dispatch's
// child — then the dispatch note's targets — then the reconciliation's parents and their children.
async function captureRun(run: string): Promise<void> {
  stepClock()
  await profiler.default.setup(context(run, heldList) as never)

  // The model `ses_capture`'s requests go to, fired before the turn's calls as the host fires it. Its
  // `variant` is the host's own refinement of the ref and the record ignores it.
  await fire("model.request", {
    sessionID: session,
    agent: "build",
    kind: "primary",
    model: { id: "GLM-5.3-Flash", providerID: "wafer.ai", variant: "reasoning" },
  })
  await completed("call_1", "shell", { command: "printf 'hi\\n'" }, {
    output: "hi\n",
    content: [{ type: "text", text: "hi\n" }],
    metadata: { exit: 0 },
  })
  // A failed call: the host reports its reason as a `Tool.Error` object rather than a string.
  await fire("execute.before", call("call_2", "shell", { command: "rm -rf /" }))
  await fire("execute.after", {
    ...call("call_2", "shell", { command: "rm -rf /" }),
    status: "error",
    error: Object.assign(new Error("The user rejected this tool call"), { _tag: "Tool.Error" }),
  })
  // A skill call, which the host names by its `id`.
  await completed("call_3", "skill", { id: "profiler" }, { content: [{ type: "text", text: "loaded" }] })
  // The one shape the capture's floor reports: the child's id at the result's top level, `output` a
  // bare string carrying none.
  await completed("call_4", "subagent", dispatch("devpro-python-coder"), {
    sessionID: "ses_output",
    status: "running",
    output: "The subagent is working...",
  })
  // A top-level id the host did not report as a string: the guard refuses it, and no read follows.
  await completed("call_5", "subagent", dispatch("devpro-typescript-coder"), {
    sessionID: 5,
    output: { sessionID: "ses_guard", status: "running" },
  })
  // The background launch acknowledgment: a bare result string naming the child in its prose, no field
  // at all — the shape a live background dispatch returned, and the one the capture dropped.
  await completed(
    "call_6",
    "subagent",
    dispatch("devpro-go-coder"),
    "The subagent is working in the background (sessionID: ses_background)",
  )
  await fire("experimental.idle", { sessionID: session, background: [] })

  // A second session whose completed call runs with no request fired for it: the record names no model.
  await completed("call_8", "shell", { command: "uname -s" }, { output: "Darwin\n" }, "ses_modelless")

  // The worker's title request is the host's own and names no call's model or agent, so it is not the
  // one stamped: the session makes one call after it, and that call and its idle name neither field.
  await fire("model.request", {
    sessionID: "ses_worker",
    agent: "title",
    kind: "title",
    model: { id: "haiku", providerID: "anthropic" },
  })
  await completed("call_9", "shell", { command: "wc -l plan.md" }, { output: "42\n" }, "ses_worker")
  await fire("experimental.idle", { sessionID: "ses_worker", background: [] })

  // A primary request the payload names no agent in: the stamp is `null`, never the text `"undefined"`.
  await fire("model.request", {
    sessionID: "ses_anonymous",
    kind: "primary",
    model: { id: "Qwen3.8-Flash-Next", providerID: "reaper" },
  })
  await completed("call_10", "shell", { command: "git status" }, { output: "clean\n" }, "ses_anonymous")
  await fire("experimental.idle", { sessionID: "ses_anonymous", background: [] })

  // A dispatched child's own signals: its `model.request`, then an idle with a shell still running,
  // which is no episode's end, and then its idle with no background work listed.
  await fire("model.request", {
    sessionID: "ses_child",
    agent: "devpro-go-coder",
    kind: "primary",
    model: { id: "Qwen3.8-Flash-Next", providerID: "reaper" },
  })
  await fire("experimental.idle", {
    sessionID: "ses_child",
    background: [{ kind: "shell", sessionID: "ses_child", shellID: "sh_1", command: "make test" }],
  })
  await fire("experimental.idle", { sessionID: "ses_child", background: [] })

  // A follow-up to the child `call_4` dispatched: its store already names the child — the child made a
  // call of its own while it ran — so the call's return reopens that dispatch and writes no second
  // dispatch record. The follow-up's own idle follows, which is the resumed run's end.
  await completed("call_11", "shell", { command: "make test" }, { output: "ok\n" }, "ses_output")
  await completed("call_12", "subagent", dispatch("devpro-python-coder"), {
    sessionID: "ses_output",
    output: "The subagent is working...",
  })
  await fire("experimental.idle", { sessionID: "ses_output", background: [] })

  // The dispatch note's target, in `ses_plans`' five dispatches: the brief's header line is the first
  // line holding a non-whitespace character, and its word alone is what the record carries. `call_41`'s
  // brief has no header line at all. `call_42` and `call_43` name `design` and `plan`, the whole-document
  // targets that live only on the record. `call_44` names a package in a line that is not the brief's
  // first non-blank one. `call_40`'s note runs the wrapper beside the file, which the source tree does
  // not hold, so its failure is named on stderr: the note's write is driven over a real install by
  // `tests/test_opencode_entry.py`.
  const plans = "ses_plans"
  const brief = (prompt: string) => ({ agent: "devpro-python-coder", description: "target it", prompt })
  for (const [id, prompt, child] of [
    ["call_40", "\n \n devpro-dispatch: P3\n\nPort the package.", "ses_plan_a"],
    ["call_41", "Port the package, under P3.", "ses_plan_b"],
    ["call_42", "devpro-dispatch: design\n\nReview the design.", "ses_plan_c"],
    ["call_43", "devpro-dispatch: plan\n\nReview the plan.", "ses_plan_d"],
    ["call_44", "Port it.\ndevpro-dispatch: P3\n", "ses_plan_e"],
  ] as const) {
    await completed(id, "subagent", brief(prompt), { sessionID: child, status: "running", output: "working" }, plans)
  }
  await fire("experimental.idle", { sessionID: plans, background: [] })

  // The reconciliation's cases, over a parent that dispatches children and then idles. The idle's own
  // `background` array omits `ses_ended`, whose store holds a call: the idle writes its `ended` record.
  // `ses_unstarted` is omitted and holds no store: no close is written. `ses_running` is named: no close.
  // `ses_idleonly` is omitted and its store's last record is an idle with no background work listed: the
  // close-set's last-record rule closes it, and no second close is written. `ses_nameless` holds a call
  // of its own and no parent acknowledged it, so no parent's idle closes it.
  const parented = (id: string, agent: string, child: string) =>
    completed(id, "subagent", dispatch(agent), { sessionID: child, output: "working" }, reconciler)
  await parented("call_20", "devpro-python-coder", "ses_ended")
  await parented("call_21", "devpro-c-coder", "ses_unstarted")
  await parented("call_22", "devpro-go-coder", "ses_running")
  await completed("call_23", "shell", { command: "make" }, { output: "ok\n" }, "ses_ended")
  await completed("call_24", "shell", { command: "go build" }, { output: "" }, "ses_running")
  await parented("call_25", "devpro-rust-coder", "ses_idleonly")
  await fire("experimental.idle", { sessionID: "ses_idleonly", background: [] })
  await completed("call_26", "shell", { command: "make" }, { output: "ok\n" }, "ses_nameless")
  await fire("experimental.idle", {
    sessionID: reconciler,
    background: [
      { kind: "subagent", sessionID: reconciler, childSessionID: "ses_running", agent: "devpro-go-coder", description: "port" },
    ],
  })
  // The parent idles again with an empty array: every acknowledged child it holds is ended, and
  // `ses_ended`, closed by the first idle, gains no second `ended` record.
  await fire("experimental.idle", { sessionID: reconciler, background: [] })

  // The nested array: a parent idle whose array carries one `subagent` item — its `sessionID` the child
  // that runs, its `childSessionID` the grandchild that item's work belongs to. What the declaration says
  // of such an item — work a descendant owns "is listed for information only" (`session.d.ts:185-189`) —
  // leaves the array's nested naming unobserved by every other case here. Both stores hold a call when
  // the parent idles.
  await completed("call_30", "subagent", dispatch("devpro-go-coder"), { sessionID: nestingChild, output: "working" }, nesting)
  await completed(
    "call_31",
    "subagent",
    dispatch("devpro-python-coder"),
    { sessionID: nestingGrandchild, output: "working" },
    nestingChild,
  )
  await completed("call_32", "shell", { command: "make" }, { output: "ok\n" }, nestingChild)
  await completed("call_33", "shell", { command: "go build" }, { output: "" }, nestingGrandchild)
  await fire("experimental.idle", {
    sessionID: nesting,
    background: [
      { kind: "subagent", sessionID: nestingChild, childSessionID: nestingGrandchild, agent: "devpro-python-coder", description: "port" },
    ],
  })
}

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
  await profiler.default.setup(context(resolverRoot, async () => ({ data: [] })) as never)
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

  const resolver = { tool: { hook: async () => {} }, session: { hook: async () => {}, list: heldList } }
  // One tick under the held list `held`: the ids it wrote and every store as the tick left it.
  const tick = async (held: string[] | undefined): Promise<Tick> => {
    listed = held
    const written = await profiler.resolveDiscovered(resolver as never, resolverRoot)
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
  const counting = {
    ...resolver,
    session: {
      ...resolver.session,
      list: async () => {
        listReads += 1
        return heldList()
      },
    },
  }
  const rereadTick = () => profiler.resolveDiscovered(counting as never, rereadRoot)
  listed = ["k"]
  const held = await rereadTick()
  settle("d-k", [dispatchRecord("d-k", "q")])
  listed = []
  const omitted = await rereadTick()
  const listedBefore = listReads
  const quiet = await rereadTick()
  const reread = { held, omitted, quiet, quietListReads: listReads - listedBefore }
  return { named, omitted: omittedTick, closed, naming, failed, empty, bootstrap, freshStore, reread }
}

// The reconciliation, driven through the shipped export over its own stores, the records carrying `at`s
// of their own. Its sink is the one the last `setup` named, the resolver's.
type ReconcileCases = {
  ended: { record: Record<string, unknown> | undefined; nameless: unknown[]; stamped: unknown[] }
  absent: { ended: number; stamped: unknown[] }
  pass: Record<string, unknown> | undefined
}

async function reconcileRun(reconcileRoot: string, sink: string): Promise<ReconcileCases> {
  const store = join(reconcileRoot, STORE)
  const child = (id: string) => ({ v: 5, harness: "opencode", at: "2026-01-01T00:01:00.000Z", session: id, tool: "shell", name: "make", ok: true })
  writeText(
    join(store, `${reconciler}.jsonl`),
    jsonl([
      ...["ses_ended", "ses_unstarted", "ses_running", "ses_idleonly"].map((id) => ({
        ...child(id),
        session: reconciler,
        tool: "Agent",
        name: "devpro-coder",
        child_agent_id: id,
      })),
      { v: 5, harness: "opencode", session: reconciler, event: "experimental.idle", background: [], at: "2026-01-01T00:02:00.000Z" },
    ]),
  )
  writeText(join(store, "ses_ended.jsonl"), jsonl([child("ses_ended")]))
  writeText(join(store, "ses_running.jsonl"), jsonl([child("ses_running")]))
  writeText(join(store, "ses_nameless.jsonl"), jsonl([child("ses_nameless")]))
  writeText(
    join(store, "ses_idleonly.jsonl"),
    jsonl([{ v: 5, harness: "opencode", session: "ses_idleonly", event: "experimental.idle", background: [], at: "2026-01-01T00:01:30.000Z" }]),
  )
  const endedIndex = readStore(join(store, "ses_ended.jsonl")).length
  const reconcileContext = {
    location: { project: { directory: reconcileRoot } },
    tool: { hook: async () => {} },
    session: { hook: async () => {}, list: async () => ({ data: [] }) },
  }
  listed = []
  // The array names `ses_running`, so it is spared while `ses_ended` and `ses_idleonly` close.
  await profiler.reconcileIdle(reconcileContext as never, reconcileRoot, {
    sessionID: reconciler,
    background: [{ childSessionID: "ses_running" }],
  } as never)
  const ended = {
    record: readStore(join(store, "ses_ended.jsonl"))[endedIndex],
    nameless: readStore(join(store, "ses_nameless.jsonl")).map((record) => record.event ?? null),
    stamped: readStore(join(store, `${reconciler}.jsonl`)).map((record) => record.background ?? null).slice(-1),
  }
  // An idle carrying no array closes nothing — the array's absence is not its emptiness — and stamps `null`.
  await profiler.reconcileIdle(reconcileContext as never, reconcileRoot, { sessionID: reconciler } as never)
  const absent = {
    ended: readStore(join(store, "ses_ended.jsonl")).length,
    stamped: readStore(join(store, `${reconciler}.jsonl`)).map((record) => record.background ?? null).slice(-2),
  }
  const pass = readStore(sink).find((line) => line.probe === "reconcileIdle" && line.result === "pass")
  return { ended, absent, pass }
}

// The capture's stores as the fixture set holds them, and the order the cases read the sessions in.
const captureFixtures = join(fixtures, "capture")
const SESSIONS = [
  "ses_capture",
  "ses_modelless",
  "ses_child",
  "ses_worker",
  "ses_anonymous",
  "ses_output",
  reconciler,
  nesting,
  "ses_plans",
  "ses_ended",
  "ses_running",
  "ses_idleonly",
  "ses_nameless",
  nestingChild,
  nestingGrandchild,
]
const fixtureStores = storesIn(captureFixtures)
const records: Records = SESSIONS.flatMap((id) => fixtureStores[id] ?? [])

let written: Record<string, Records>
let resolverCases: ResolverCases
let reconcileCases: ReconcileCases
let closeSetWritten: string[]

beforeAll(async () => {
  // Imported once the stand-in for `@opencode/plugin` is registered: a static import would resolve the
  // package before the registration runs.
  profiler = await import(source)
  const captureRoot = join(scratch, "capture")
  await captureRun(captureRoot)
  written = storesIn(join(captureRoot, STORE))
  const resolverRoot = join(scratch, "resolver")
  resolverCases = await resolverRun(resolverRoot)
  reconcileCases = await reconcileRun(join(scratch, "reconcile"), join(resolverRoot, ".devpro-temp", "resolver-debug.jsonl"))
  // The close-set fixtures the Python reader's tests read, through the resolver's scan: a store the scan
  // finds open is a candidate, so the held list's omission writes its discovery.
  const closeSetRoot = join(scratch, "close-set")
  cpSync(join(fixtures, "close-set"), join(closeSetRoot, STORE), { recursive: true })
  listed = []
  closeSetWritten = await profiler.resolveDiscovered(
    { tool: { hook: async () => {} }, session: { hook: async () => {}, list: heldList } } as never,
    closeSetRoot,
  )
  setSystemTime()
})

afterAll(() => {
  setSystemTime()
  rmSync(scratch, { recursive: true, force: true })
})

describe("the capture", () => {
  test("writes the record fixture set", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the capture's output and the records the Python reader's
    // tests read drift apart, each side's tests passing over its own picture of the format. The capture's
    // stores are the fixture files whole, every field and every store.
    expect(written).toEqual(fixtureStores)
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
    // that is not a string is refused; a background result's prose names the child.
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
})

describe("the reconciliation", () => {
  test("closes the child the idle's own array ends", () => {
    // `clauses.TEST_PRECONDITION`. The defect: the reconciliation's close consulted a session map the live
    // host's context never exposed — `ctx.session.active` — so every idle's close was silently dead. The
    // stand-in carries no `active` at all. The acknowledged child the array omits, `ses_ended`, gains its
    // `ended` record — an event and no tool, its `session` the child's id, its `at` the idle's own moment —
    // and the idle stamps its array's own length, 1, with no subtraction for the child it closed. A child
    // no parent acknowledged, `ses_nameless`, keeps its store. An idle carrying no array closes nothing
    // and stamps `null`.
    const record = reconcileCases.ended.record ?? {}
    expect([record.session, record.event, "tool" in record]).toEqual(["ses_ended", "ended", false])
    expect(String(record.at) > "2026-01-01T00:02:00.000Z").toBe(true)
    expect(reconcileCases.ended.nameless).toEqual([null])
    expect(reconcileCases.ended.stamped).toEqual([1])
    expect(reconcileCases.absent).toEqual({ ended: 2, stamped: [1, null] })
    // The capture's own run, through the idle hook: the parent's first idle names `ses_running`, its
    // second, an empty array, closes the rest of its acknowledged children; `ses_runner` is the close of
    // the nested case's parent, `ses_nesting`.
    const idles = records.filter((record) => record.session === reconciler && record.event === "experimental.idle")
    expect(idles.map((record) => record.background)).toEqual([1, 0])
    const ended = records.filter((record) => record.event === "ended").map((record) => record.session)
    expect(ended).toEqual(["ses_ended", "ses_running", "ses_runner"])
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
    expect(reconcileCases.pass).toMatchObject({ background: 1, candidates: ["ses_ended", "ses_running"], closed: ["ses_ended"] })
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
    expect(writtenChildren).toEqual(["c7", "c2"])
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
    expect(resolverCases.named.written).toEqual(["c7", "c2", "u-stale"])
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
