// The shipped `profiler.ts`'s record construction, driven over host-shape inputs, for
// tests/test_devpro_profiler.py.
//
// Usage: bun tests/profiler_contract_runner.ts
// Stdin: JSON {directory}: a directory the run writes its own root under, its store in that root's
// `.devpro-temp/.profiler-opencode/` — a root per run, so a second run re-reads nothing the first wrote.
// The capture's cases write under a root of one name per run each, the resolver's and the reconciliation's
// beside them: a root the capture's store does not stand in, so neither case's scan reads the other's.
// Stdout: JSON {records} — the records the shipped `profiler.ts` wrote through a stub plugin context:
// a completed call, a failed one, a skill call, a subagent dispatch whose result names the child's
// id at its top level, one whose
// top-level id is not a string, one whose bare result string names the child in its prose, and the
// session's idle —
// then a second session's completed call, made with no `model.request` fired for it — then a
// dispatched child's own idle records, its request's agent and model stamped on each, a session whose
// only request is the host's own title request, and one whose primary request names no agent — then a
// follow-up to the first dispatch's child: the resume record its return writes into the child's
// store, no second dispatch beside it, and the resumed run's idle.
//
// The host shapes below are inputs, and the test claims nothing about what the host reports: the
// events are shaped as the three releases' results are said to ride, and each shape's own home is
// the harness-profiler leaf's account of the capture. The plugin context under them is a stub, which
// gets execution to the record's construction and vouches for no host behavior. What is under
// measure is the capture: what its construction writes for these inputs.

import "../opencode_plugin_stub.ts"
import { existsSync, mkdirSync, readFileSync, statSync, utimesSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"

type Callback = (event: unknown) => unknown
type Input = { directory: string }

const input: Input = JSON.parse(await Bun.stdin.text())
const source = new URL("../../devpro/harnesses/resources/opencode/profiler.ts", import.meta.url).pathname
const profiler = await import(source)

// The store this run writes is scoped to it: a root no earlier run's store stands in. `resumed()`
// decides a follow-up on the child's own store file being there, so a store an earlier run left
// reclassifies every dispatch this run acknowledges — a second run over one directory wrote three
// resumes and no dispatch record for its own first four.
const run = join(input.directory, `.profiler-run-${crypto.randomUUID()}`)

// The host's session list, as `session.list` reports it — `{ data: [{ id }] }` of the sessions the host
// still holds. It is the only session read the plugin makes: the live host's `ctx.session` exposes no
// `active`, so this stub carries none, and the list is every case's input, set before the run that reads
// it. A list no case set cannot be read. The startup pass runs over the setup run's own empty store, so
// the list it reads decides nothing. The reconciliation cases fire over a root the capture call writes no
// store under.
let listed: string[] | undefined = []

const hooks = new Map<string, Callback[]>()
const add = (name: string, callback: Callback) => hooks.set(name, [...(hooks.get(name) ?? []), callback])
await profiler.default.setup({
  location: { project: { directory: run } },
  tool: { hook: async (name: string, callback: Callback) => void add(name, callback) },
  session: {
    hook: async (name: string, callback: Callback) => void add(name, callback),
    list: async () => {
      if (listed === undefined) throw new Error("the session list's read failed")
      return { data: listed.map((id) => ({ id })) }
    },
  },
} as never)
const fire = async (name: string, event: unknown) => {
  for (const callback of hooks.get(name) ?? []) await callback(event)
  // The idle hook starts its reconciliation and returns; the run settles it before the next event, so a
  // later read sees the close the idle's array stated.
  await new Promise((resolve) => setTimeout(resolve, 0))
}

// writeText writes a file whole, its directories made: the `Bun` global this runner type-checks against,
// `opencode_entry_runner.ts`'s declaration, carries no `write` or `file`.
function writeText(file: string, text: string): void {
  mkdirSync(dirname(file), { recursive: true })
  writeFileSync(file, text)
}

// readStore is a session's store as its records stand: the observation's read of what a pass wrote.
function readStore(file: string): Record<string, unknown>[] {
  try {
    return readFileSync(file, "utf8")
      .split("\n")
      .filter((line) => line.trim())
      .map((line) => JSON.parse(line))
  } catch {
    return []
  }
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

// The model `ses_capture`'s requests go to, fired before the turn's calls as the host fires it. Its
// `variant` is the host's own refinement of the ref and the record ignores it.
await fire("model.request", {
  sessionID: session,
  agent: "build",
  kind: "primary",
  model: { id: "GLM-5.3-Flash", providerID: "wafer.ai", variant: "reasoning" },
})

await fire("execute.before", call("call_1", "shell", { command: "printf 'hi\\n'" }))
await fire("execute.after", {
  ...call("call_1", "shell", { command: "printf 'hi\\n'" }),
  status: "completed",
  result: { output: "hi\n", content: [{ type: "text", text: "hi\n" }], metadata: { exit: 0 } },
})

// A failed call: the host reports its reason as a `Tool.Error` object rather than a string.
await fire("execute.before", call("call_2", "shell", { command: "rm -rf /" }))
await fire("execute.after", {
  ...call("call_2", "shell", { command: "rm -rf /" }),
  status: "error",
  error: Object.assign(new Error("The user rejected this tool call"), { _tag: "Tool.Error" }),
})

// A skill call, which the host names by its `id`.
await fire("execute.before", call("call_3", "skill", { id: "profiler" }))
await fire("execute.after", {
  ...call("call_3", "skill", { id: "profiler" }),
  status: "completed",
  result: { content: [{ type: "text", text: "loaded" }] },
})

// The one shape the capture's floor reports: the child's id at the result's top level, `output` a
// bare string carrying none.
await fire("execute.before", call("call_4", "subagent", dispatch("devpro-python-coder")))
await fire("execute.after", {
  ...call("call_4", "subagent", dispatch("devpro-python-coder")),
  status: "completed",
  result: { sessionID: "ses_output", status: "running", output: "The subagent is working..." },
})

// A top-level id the host did not report as a string: the guard refuses it, and no read follows —
// a non-string there is no child.
await fire("execute.before", call("call_5", "subagent", dispatch("devpro-typescript-coder")))
await fire("execute.after", {
  ...call("call_5", "subagent", dispatch("devpro-typescript-coder")),
  status: "completed",
  result: { sessionID: 5, output: { sessionID: "ses_guard", status: "running" } },
})

// The background launch acknowledgment: a bare result string naming the child in its prose, no field at
// all — the shape a live background dispatch returned, and the one the capture dropped.
await fire("execute.before", call("call_6", "subagent", dispatch("devpro-go-coder")))
await fire("execute.after", {
  ...call("call_6", "subagent", dispatch("devpro-go-coder")),
  status: "completed",
  result: "The subagent is working in the background (sessionID: ses_background)",
})

await fire("experimental.idle", { sessionID: session, background: [] })

// A second session whose completed call runs with no request fired for it: the record names no model.
const modelless = "ses_modelless"
await fire("execute.before", call("call_8", "shell", { command: "uname -s" }, modelless))
await fire("execute.after", {
  ...call("call_8", "shell", { command: "uname -s" }, modelless),
  status: "completed",
  result: { output: "Darwin\n" },
})

// A dispatched child's own signals, recorded into the child's store as the capture's declared session
// hooks deliver them: the child's `model.request` — the agent and the model its run carries — and then
// its idle with no background work listed, which is the episode's end the render joins the dispatch to.
// The child idles twice: once with a shell still running, which is no episode's end, and once after.

// The worker's title request is the host's own and names no call's model or agent, so it is not the
// one stamped: the session makes one call after it, and that call and its idle name neither field.
await fire("model.request", {
  sessionID: "ses_worker",
  agent: "title",
  kind: "title",
  model: { id: "haiku", providerID: "anthropic" },
})
await fire("execute.before", call("call_9", "shell", { command: "wc -l plan.md" }, "ses_worker"))
await fire("execute.after", {
  ...call("call_9", "shell", { command: "wc -l plan.md" }, "ses_worker"),
  status: "completed",
  result: { output: "42\n" },
})
await fire("experimental.idle", { sessionID: "ses_worker", background: [] })

// A primary request the payload names no agent in: the stamp is `null`, never the text `"undefined"`.
await fire("model.request", {
  sessionID: "ses_anonymous",
  kind: "primary",
  model: { id: "Qwen3.8-Flash-Next", providerID: "reaper" },
})
await fire("execute.before", call("call_10", "shell", { command: "git status" }, "ses_anonymous"))
await fire("execute.after", {
  ...call("call_10", "shell", { command: "git status" }, "ses_anonymous"),
  status: "completed",
  result: { output: "clean\n" },
})
// Its idle names a request carrying no agent: the model stands, the agent is `null`.
await fire("experimental.idle", { sessionID: "ses_anonymous", background: [] })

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

// A follow-up to the child `call_4` dispatched: its store already names the child — the child made
// a call of its own while it ran — so the call's return reopens that dispatch and writes no second
// dispatch record. The follow-up's own idle follows, which is the resumed run's end.
await fire("execute.before", call("call_11", "shell", { command: "make test" }, "ses_output"))
await fire("execute.after", {
  ...call("call_11", "shell", { command: "make test" }, "ses_output"),
  status: "completed",
  result: { output: "ok\n" },
})
await fire("execute.before", call("call_12", "subagent", dispatch("devpro-python-coder")))
await fire("execute.after", {
  ...call("call_12", "subagent", dispatch("devpro-python-coder")),
  status: "completed",
  result: { sessionID: "ses_output", output: "The subagent is working..." },
})
await fire("experimental.idle", { sessionID: "ses_output", background: [] })

// The dispatch note's target, in `ses_plans`' five dispatches: the brief's header line is read on
// the first line holding a non-whitespace character, so `call_40`'s blank line ahead of it is no
// target the capture misses, and the line's word alone is what the record carries — the prose under
// it is read no further. `call_41`'s brief has no header line at all: no `plan_target` and no note,
// the dispatch the form leaves unjoined. `call_42` and `call_43` name `design` and `plan`: no row
// answers to them and no verb runs, so the record carries the word — the whole-document targets live
// only on the record. `call_44` names a package in a line that is not the brief's first non-blank one
// — the header line is that first line alone. `call_40`'s note runs the wrapper beside the file, which
// the source tree does not hold, so its failure is named on stderr: the note's write is driven over a
// real install by `tests/test_opencode_entry.py`.
const plans = "ses_plans"
const brief = (prompt: string) => ({ agent: "devpro-python-coder", description: "target it", prompt })
const planned = (id: string, prompt: string, child: string) => [call(id, "subagent", brief(prompt), plans), {
  ...call(id, "subagent", brief(prompt), plans),
  status: "completed" as const,
  result: { sessionID: child, status: "running", output: "The subagent is working..." },
}]
for (const [id, prompt, child] of [
  ["call_40", "\n \n devpro-dispatch: P3\n\nPort the package.", "ses_plan_a"],
  ["call_41", "Port the package, under P3.", "ses_plan_b"],
  ["call_42", "devpro-dispatch: design\n\nReview the design.", "ses_plan_c"],
  ["call_43", "devpro-dispatch: plan\n\nReview the plan.", "ses_plan_d"],
  ["call_44", "Port it.\ndevpro-dispatch: P3\n", "ses_plan_e"],
] as const) {
  const [started, finished] = planned(id, prompt, child)
  await fire("execute.before", started)
  await fire("execute.after", finished)
}
await fire("experimental.idle", { sessionID: plans, background: [] })

// The reconciliation's cases, over a parent that dispatches five children and then idles. The idle's
// own `background` array omits `ses_ended`, whose store holds a call: the idle writes its `ended` record.
// Its store's last record is not the close — the child made a call after the dispatch — so only the
// array's omission ends it. `ses_unstarted` is omitted and holds no store: a child acknowledged and not
// yet started, and no close is written. `ses_running` is named: a child still working, and no close.
// `ses_idleonly` is omitted and its store's last record is an idle with no background work listed: the
// close-set's last-record rule closes it, and no second close is written. `ses_nameless` is omitted and
// holds a call of its own, with no acknowledgment — no parent acknowledged it, so no parent's idle closes
// it. Only the parent's stores witness the array: the observation's own resolver run holds the parent's
// acknowledgment and nothing else. A second parent's nested array follows the five.
const reconciler = "ses_reconciler"
await fire("execute.before", call("call_20", "subagent", dispatch("devpro-python-coder"), reconciler))
await fire("execute.after", {
  ...call("call_20", "subagent", dispatch("devpro-python-coder"), reconciler),
  status: "completed",
  result: { sessionID: "ses_ended", output: "The subagent is working..." },
})
await fire("execute.before", call("call_21", "subagent", dispatch("devpro-c-coder"), reconciler))
await fire("execute.after", {
  ...call("call_21", "subagent", dispatch("devpro-c-coder"), reconciler),
  status: "completed",
  result: { sessionID: "ses_unstarted", output: "The subagent is working..." },
})
await fire("execute.before", call("call_22", "subagent", dispatch("devpro-go-coder"), reconciler))
await fire("execute.after", {
  ...call("call_22", "subagent", dispatch("devpro-go-coder"), reconciler),
  status: "completed",
  result: { sessionID: "ses_running", output: "The subagent is working..." },
})
await fire("execute.before", call("call_23", "shell", { command: "make" }, "ses_ended"))
await fire("execute.after", {
  ...call("call_23", "shell", { command: "make" }, "ses_ended"),
  status: "completed",
  result: { output: "ok\n" },
})
await fire("execute.before", call("call_24", "shell", { command: "go build" }, "ses_running"))
await fire("execute.after", {
  ...call("call_24", "shell", { command: "go build" }, "ses_running"),
  status: "completed",
  result: { output: "" },
})
await fire("execute.before", call("call_25", "subagent", dispatch("devpro-rust-coder"), reconciler))
await fire("execute.after", {
  ...call("call_25", "subagent", dispatch("devpro-rust-coder"), reconciler),
  status: "completed",
  result: { sessionID: "ses_idleonly", output: "The subagent is working..." },
})
await fire("experimental.idle", { sessionID: "ses_idleonly", background: [] })
await fire("execute.before", call("call_26", "shell", { command: "make" }, "ses_nameless"))
await fire("execute.after", {
  ...call("call_26", "shell", { command: "make" }, "ses_nameless"),
  status: "completed",
  result: { output: "ok\n" },
})
await fire("experimental.idle", {
  sessionID: reconciler,
  background: [
    { kind: "subagent", sessionID: reconciler, childSessionID: "ses_running", agent: "devpro-go-coder", description: "port" },
  ],
})

// The fourth case: the parent idles again with an empty array — every acknowledged child it holds is
// ended. `ses_ended` was closed by the first idle, and no second `ended` record is written for it: the
// close is idempotent across the re-observation.
await fire("experimental.idle", { sessionID: reconciler, background: [] })

// The fifth case, the nested array: a parent idle whose array carries one `subagent` item — its
// `sessionID` the child that runs, its `childSessionID` the grandchild that item's work belongs to.
// The child acknowledged below holds an open dispatch and is named by no item; the grandchild is a
// child of the child, acknowledged by it and by no reach of the parent. What the declaration says of
// such an item — work a descendant owns "is listed for information only" (`session.d.ts:185-189`) —
// leaves the array's nested naming unobserved by every other case here.
const nesting = "ses_nesting"
const nestingChild = "ses_runner"
const nestingGrandchild = "ses_grandchild"
await fire("execute.before", call("call_30", "subagent", dispatch("devpro-go-coder"), nesting))
await fire("execute.after", {
  ...call("call_30", "subagent", dispatch("devpro-go-coder"), nesting),
  status: "completed",
  result: { sessionID: nestingChild, output: "The subagent is working..." },
})
await fire("execute.before", call("call_31", "subagent", dispatch("devpro-python-coder"), nestingChild))
await fire("execute.after", {
  ...call("call_31", "subagent", dispatch("devpro-python-coder"), nestingChild),
  status: "completed",
  result: { sessionID: nestingGrandchild, output: "The subagent is working..." },
})
// Both run: the child holds a call of its own, and the grandchild the one its dispatch wrote, so each
// store is open when the parent idles.
await fire("execute.before", call("call_32", "shell", { command: "make" }, nestingChild))
await fire("execute.after", {
  ...call("call_32", "shell", { command: "make" }, nestingChild),
  status: "completed",
  result: { output: "ok\n" },
})
await fire("execute.before", call("call_33", "shell", { command: "go build" }, nestingGrandchild))
await fire("execute.after", {
  ...call("call_33", "shell", { command: "go build" }, nestingGrandchild),
  status: "completed",
  result: { output: "" },
})
await fire("experimental.idle", {
  sessionID: nesting,
  background: [
    { kind: "subagent", sessionID: nestingChild, childSessionID: nestingGrandchild, agent: "devpro-python-coder", description: "port" },
  ],
})

const records: Record<string, unknown>[] = []
for (const id of [session, modelless, "ses_child", "ses_worker", "ses_anonymous", "ses_output", "ses_reconciler", nesting, plans]) {
  const file = `${run}/.devpro-temp/.profiler-opencode/${id}.jsonl`
  const text = readFileSync(file, "utf8")
  records.push(...text.trim().split("\n").map((line: string) => JSON.parse(line)))
}
// The reconciliation's cases read the run's own stores above; this root holds the cases' subjects alone —
// the parent's stores, the children it acknowledged, the child no parent acknowledged and the nested case's
// two — so the observation's own resolver run re-derives the reconciliation's cases from these.
for (const id of ["ses_reconciler", "ses_ended", "ses_unstarted", "ses_running", "ses_idleonly", "ses_nameless", nestingChild, nestingGrandchild]) {
  const file = `${run}/.devpro-temp/.profiler-opencode/${id}.jsonl`
  if (existsSync(file) && statSync(file).size > 0) {
    const text = readFileSync(file, "utf8")
    records.push(...text.trim().split("\n").map((line: string) => JSON.parse(line)))
  }
}

// The resolver's cases, driven by the shipped export directly — the tick observed, not the timer. The
// stores those calls read are the resolver run's own, under its root's `.devpro-temp/.profiler-opencode/`:
// the host's held list is the whole discriminator, so a candidate the list omits is a zombie and one it
// holds is not. `acknowledged` is the directory's read and not a parent's — `d-c1` … `d-c8` each carry the
// one acknowledgment naming their child — so `c1`, `c2`, `c5`, `c6`, `c7` and `c8` are candidates; `c3`'s
// store holds no record, `c4`'s a call and a close, and `s-dispatcher`'s only an answer's store, so none
// of the three is. The candidate source beside the file scan is the dispatch records themselves: `d-c7` and
// `d-c8` each acknowledge a second child holding no store, `u-stale` past the start grace and `u-fresh`
// inside it. The startup pass below runs over the candidates' calls alone and discovers five, `c1`, `c2`,
// `c5`, `c6` and `c7`: its discoveries are lifted back out, and the scans below open on stores carrying
// a call and nothing else, `u-stale`'s file the empty one the pass found. `c8` is no call when the pass
// runs — its store is empty — and the call its acknowledgment's child makes comes after. Every list below
// omits `s-dispatcher`'s open store and `s-idle`'s idle-only one: no acknowledgment names `s-idle`, and
// the dispatcher's own store is no child's. The resolver is the capture's — its records and the
// resolver's share one plugin.
const resolverRun = join(input.directory, `.resolver-run-${crypto.randomUUID()}`)
const resolverStore = join(resolverRun, ".devpro-temp", ".profiler-opencode")
const shell = (at: string, inSession: string) => ({ v: 5, harness: "opencode", at, session: inSession, tool: "shell", ok: true })
const sink = join(resolverRun, ".devpro-temp", "resolver-debug.jsonl")
const observations: Record<string, unknown> = {}
const candidate = (id: string, n: number) => shell(`2026-01-01T00:00:0${n}.000Z`, id)
const dispatchRecord = (dispatcher: string, child: string) => ({
  ...shell("2026-01-01T00:00:11.000Z", dispatcher),
  tool: "Agent",
  name: "devpro-coder",
  child_agent_id: child,
})
// The spawn that never ran: the dispatch record a launch acknowledgment writes for a child that is
// refused or killed before its first record, its store never created. Its whole input is the
// acknowledgment's `at` — the launch moment the call's return stamps — so the grace is exercised through
// the record and no clock is stubbed: `startedAgo` stands `minutes` behind the tick's own `now()`.
const unstartedRecord = (dispatcher: string, child: string, minutes: number) => ({
  ...shell(new Date(Date.now() - minutes * 60_000).toISOString(), dispatcher),
  tool: "Agent",
  name: "devpro-coder",
  child_agent_id: child,
})
// The candidates a scan may discover, their stores' calls: canonical, since the scans below append here.
const candidates: Record<string, Record<string, unknown>[]> = {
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
// The dispatching stores: `d-<child>` acknowledges that child, and `s-dispatcher` is a session whose own
// store holds an acknowledgment for `c7` and then an idle — no `ended` and no `discovered` in it, so the
// reader's last-record rule, not a close, ends it. Its two records are lifted back out before the scans too.
const dispatchStores: Record<string, Record<string, unknown>[]> = Object.fromEntries(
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
const write = (id: string, lines: Record<string, unknown>[]) =>
  writeText(join(resolverStore, `${id}.jsonl`), lines.map((line) => `${JSON.stringify(line)}\n`).join(""))
for (const [id, lines] of Object.entries({ ...candidates, ...dispatchStores, ...idleStore })) write(id, lines)
const before = existsSync(sink) ? readFileSync(sink, "utf8").trim().split("\n").length : 0
// The startup pass, before the first tick: the run's root is set up a second time over the stores above,
// and the pass runs while that setup runs — no tick fired, no interval awaited. It discovers the five
// candidates whose file its list omits. The pass's own line in the sink is its witness, since the scan's
// digests are the module's.

await profiler.default.setup({
  location: { project: { directory: resolverRun } },
  tool: { hook: async (name: string, callback: Callback) => void add(name, callback) },
  session: {
    hook: async (name: string, callback: Callback) => void add(name, callback),
    list: async () => ({ data: [] }),
  },
} as never)
observations.bootstrap = {
  passes: readStore(sink).slice(before).filter((line) => line.probe === "resolveDiscovered"),
  written: ["c1", "c2", "c5", "c6", "c7"]
    .flatMap((id) => readStore(join(resolverStore, `${id}.jsonl`)))
    .filter((record) => record.event === "discovered")
    .map((record) => record.session),
}
// The pass's discoveries are lifted off every candidate, so each tick below reads the case it sets. Each
// store is rewritten to its own lines, which is a size the pass did not stat — the scan compares
// modification time with size, and the clock's is coarse enough that a rewrite can fall inside the second
// the pass stat at, so the size is what moves. `c3`'s file stays the empty one the pass found, and `d-c7`
// and `d-c8` — dispatching stores no case's records are read from — each take a `pad` beside their
// acknowledgment, so the picks below read `c7` and `c8` afresh, and each gains a second acknowledgment of
// a child holding no store at all: the spawn refused before its first record. `d-c7`'s stands six minutes
// behind the tick's `now()`, past the grace, and `d-c8`'s one, inside it — the boundary's two sides, told
// apart by the record's moment and nothing else. `d-c2` is no candidate and gains none: its own child `c2`
// holds a store, so the file scan decides it, and `c3`, whose store exists and is empty, is the file
// scan's own guard.
for (const id of ["c1", "c2", "c4", "c5", "c6", "c7"]) await write(id, candidates[id])
await write("d-c7", [...dispatchStores["d-c7"], { pad: 1 }, unstartedRecord("d-c7", "u-stale", 6)])
await write("d-c8", [...dispatchStores["d-c8"], { pad: 1 }, unstartedRecord("d-c8", "u-fresh", 1)])

// `c8`'s store is written after the startup pass: the pass read the empty file, and the child its
// acknowledgment names makes a call after it. That is what the pass's own line states — five candidates,
// the five calls — and the call is a candidate of the first tick, which the list that holds `c8` writes
// nothing beside.
await write("c8", [candidate("c8", 13)])

// The host's held list, as `session.list` reports it, and the resolver's whole decision: a child it does
// not hold is discovered post hoc, one it holds is no zombie. The first list holds `c1`, `c6` and `c8` and
// no other candidate, so `c2`'s, `c5`'s and `c7`'s omissions are one class; `c5`'s store stands last
// written with `c2`, which the run's first tick left undecided, and its discovery lands on the turn after.
listed = ["c5", "c1", "c6", "c8"]
const resolver = {
  tool: { hook: async () => {} },
  session: {
    hook: async () => {},
    list: async () => {
      if (listed === undefined) throw new Error("the session list's read failed")
      return { data: listed.map((id) => ({ id })) }
    },
  },
}
const tick = () => profiler.resolveDiscovered(resolver as never, resolverRun)
const readBack = async () => {
  const stores: Record<string, Record<string, unknown>[]> = {}
  for (const id of ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "s-dispatcher", "s-idle", "u-stale", "u-fresh"]) {
    // A store the pass never created — `u-fresh`'s — reads as no record, as an empty one does.
    stores[id] = readStore(join(resolverStore, `${id}.jsonl`))
  }
  return stores
}
const resolverCases: Record<string, unknown> = {}
// The list holds `c1`, `c6` and `c8`, and omits `c5`, `c7` and `c2`: the three omissions are one class, but
// only `c7` and `c2` land on this turn — `c5`'s store the lift left is the scan reaches later, and `c8`'s
// call, held here, is left for the turn that omits it. The store-less children the dispatch records name go
// to the held list with them: `u-stale`, whose acknowledgment stands past the grace, is omitted and
// discovered — the store its id names created by the write — and `u-fresh`, whose stands inside it, is no
// zombie whatever the list does and stays undiscovered through every tick below.
resolverCases.named = { written: await tick(), stores: await readBack() }
// `c6` is the candidate the first list held and this one omits, and no record stands in its store since —
// the pass that held it wrote none — so its digest stands as the lift left it and the tick discovers it.
// `c8` is held by both lists — a child the host still holds — and the call the first tick read stands alone.
// `u-stale` is now a store the pass discovered, so it is no candidate here.
listed = ["c1"]
// `c6` and `c8` are the candidates the first list held and this one omits, and no record stands in either
// store since — the turn that held them wrote none — so both are discovered here. `c5`'s call, read on this
// turn and closed by the same omission, lands beside them.
resolverCases.omitted = { written: await tick(), stores: await readBack() }
// The list holds no candidate, and `c5` and `c2` are each a store a discovery closed: neither is written
// again, and the ghost is resolved once — the close is what ends it. `c1`, which the list held before, is
// still untaken, so this pass reads it afresh and discovers it: a child the host has ended, found on the
// tick after.
listed = []
resolverCases.closed = { written: await tick(), stores: await readBack() }
// The list holds `c1`, `c2` and `c5`: `c1` is a candidate the list holds, and none is written.
listed = ["c1", "c2", "c5"]
resolverCases.naming = { written: await tick(), stores: await readBack() }
// The held list cannot be read while open candidates stand: nothing is written.
listed = undefined
resolverCases.failed = { written: await tick(), stores: await readBack() }
await write("c1", [])
listed = []
const empty = { written: await tick(), stores: await readBack() }
resolverCases.empty = empty
// Every tick above ran with the list omitting `s-dispatcher` and `s-idle` and `u-fresh`: neither store is
// an acknowledgment's, and neither gains a discovery; `u-fresh` holds no store at all, which is the case.
resolverCases.acknowledged = {
  dispatcher: empty.stores["s-dispatcher"],
  idle: empty.stores["s-idle"],
}

// The discovery's schema, pinned off the record the resolver writes: `discovered` at the capture's
// constant, unaltered by the field it carries.
resolverCases.schema = empty.stores["c2"][1].v
resolverCases.bootstrap = observations.bootstrap
// The store-less children, as the last tick left them: `u-stale`'s store is the write's, and `u-fresh`'s
// file never came — the grace's inside kept the pass from creating it. The existence is read off the
// file, not inferred from an empty read back, so a store created and left empty is still a create.
resolverCases.unstarted = {
  stale: "u-stale",
  fresh: "u-fresh",
  freshStore: existsSync(join(resolverStore, "u-fresh.jsonl")),
}

// The resolver's reads, over a root of their own: `d-k` acknowledges `k`, whose store holds a call. Every
// write leaves the file's modification time at one fixed moment, so a rewrite of equal length leaves the
// stat the pass digests unchanged. After the tick that reads both, `d-k`'s bytes are swapped for an
// acknowledgment of `q` — no store, launched long past the grace — at the same length and moment: a pass
// that re-reads an unchanged store decides on `q`, and one that does not decides on `k`. The stand-in's
// list counts its reads, and the last tick has no candidate and no store-less child left to decide.
const rereadRun = join(input.directory, `.reread-run-${crypto.randomUUID()}`)
const rereadStore = join(rereadRun, ".devpro-temp", ".profiler-opencode")
const settled = new Date("2026-01-01T00:00:00.000Z")
const settle = async (id: string, lines: Record<string, unknown>[]) => {
  const file = join(rereadStore, `${id}.jsonl`)
  writeText(file, lines.map((line) => `${JSON.stringify(line)}\n`).join(""))
  utimesSync(file, settled, settled)
}
await settle("d-k", [dispatchRecord("d-k", "k")])
await settle("k", [candidate("k", 1)])
let listReads = 0
const counting = {
  ...resolver,
  session: {
    ...resolver.session,
    list: async () => {
      listReads += 1
      return resolver.session.list()
    },
  },
}
const rereadTick = () => profiler.resolveDiscovered(counting as never, rereadRun)
listed = ["k"]
const heldWritten = await rereadTick()
await settle("d-k", [dispatchRecord("d-k", "q")])
listed = []
const omittedWritten = await rereadTick()
const listedBefore = listReads
const quietWritten = await rereadTick()
resolverCases.reread = {
  held: heldWritten,
  omitted: omittedWritten,
  quiet: quietWritten,
  quietListReads: listReads - listedBefore,
}

// The reconciliation, driven through the idle hook's own callback beside the shipped export, over its own
// stores: the records carry `at`s the replay dates, since a copy of the capture's carries the wall clock.
// An idle is the account of what its session still holds, and these cases read the array alone.
const reconcileRun = join(input.directory, `.reconcile-run-${crypto.randomUUID()}`)
const reconcileStore = join(reconcileRun, ".devpro-temp", ".profiler-opencode")
const reconcileSink = sink
const child = (id: string) => ({ v: 5, harness: "opencode", at: "2026-01-01T00:01:00.000Z", session: id, tool: "shell", name: "make", ok: true })
writeText(
  join(reconcileStore, `${reconciler}.jsonl`),
  [
    ...["ses_ended", "ses_unstarted", "ses_running", "ses_idleonly"].map((id) => ({
      ...child(id),
      session: reconciler,
      tool: "Agent",
      name: "devpro-coder",
      child_agent_id: id,
    })),
    { v: 5, harness: "opencode", session: reconciler, event: "experimental.idle", background: [], at: "2026-01-01T00:02:00.000Z" },
  ]
    .map((record) => `${JSON.stringify(record)}\n`)
    .join(""),
)
writeText(join(reconcileStore, "ses_ended.jsonl"), `${JSON.stringify(child("ses_ended"))}\n`)
writeText(join(reconcileStore, "ses_running.jsonl"), `${JSON.stringify(child("ses_running"))}\n`)
writeText(join(reconcileStore, "ses_nameless.jsonl"), `${JSON.stringify(child("ses_nameless"))}\n`)
writeText(
  join(reconcileStore, "ses_idleonly.jsonl"),
  `${JSON.stringify({ v: 5, harness: "opencode", session: "ses_idleonly", event: "experimental.idle", background: [], at: "2026-01-01T00:01:30.000Z" })}\n`,
)
// `ses_ended`'s position, its call and the close the first idle writes: the case reads the write, not
// the store's length.
const endedIndex = readStore(join(reconcileStore, "ses_ended.jsonl")).length
const reconcileContext = {
  location: { project: { directory: reconcileRun } },
  tool: { hook: async () => {} },
  session: {
    hook: async () => {},
    list: async () => ({ data: [] }),
  },
}
listed = []
const reconcileCases: Record<string, unknown> = { pass: undefined, raise: undefined }
// The array names no child it acknowledged: `ses_ended` is omitted, is no close-set member, and its store
// holds a call, so the idle writes its `ended` record — an event and no tool, its `session` the child's id
// — while `ses_nameless` is no acknowledgment's child, whatever its store holds. The array's own length
// is the record's count, whatever the idle closed.
// The pass's array names `ses_running`, so it is spared while `ses_ended` and `ses_idleonly` close: the
// array's naming is the discrimination the close set computes, witnessed here. The empty array names
// none, so every acknowledged open child is a candidate.
await profiler.reconcileIdle(reconcileContext as never, reconcileRun, { sessionID: reconciler, background: [{ childSessionID: "ses_running" }] } as never)
reconcileCases.ended = {
  record: readStore(join(reconcileStore, "ses_ended.jsonl"))[endedIndex],
  nameless: readStore(join(reconcileStore, "ses_nameless.jsonl")).map((record) => record.event ?? null),
  stamped: readStore(join(reconcileStore, "ses_reconciler.jsonl")).map((record) => record.background ?? null).slice(-1),
}
// An idle carrying no array closes nothing — the array's absence is not its emptiness — and stamps
// `null`: `ses_ended`'s store gains nothing beside its close.
await profiler.reconcileIdle(reconcileContext as never, reconcileRun, { sessionID: reconciler } as never)
reconcileCases.absent = {
  ended: readStore(join(reconcileStore, "ses_ended.jsonl")).length,
  stamped: readStore(join(reconcileStore, "ses_reconciler.jsonl")).map((record) => record.background ?? null).slice(-2),
}
// The reconciliation's sink voice: each pass and any caught failure writes a line to the same sink the
// resolver's passes use, so a silent reconciliation is no longer indistinguishable from one that never ran.
// The pass line — the array's length, the children considered for a close, the closes written. The empty
// array names none, so every acknowledged open child is a candidate; it names `ses_running`, leaving
// `ses_ended` and `ses_idleonly` to close.
const reconcileLines = readStore(reconcileSink).filter((line) => line.probe === "reconcileIdle")
reconcileCases.pass = reconcileLines.find((line) => line.result === "pass")
// The catch line — a reconciliation step that raises, its error carried on the sink line, as the
// resolver's tick catch carries its own. `data` is absent from this context, so the stamp's directive
// read raises and the pass leaves nothing but the line.
await profiler.reconcileIdle({ ...(reconcileContext as object), data: undefined } as never, reconcileRun, { sessionID: reconciler, background: [{ childSessionID: "ses_running" }] } as never)
reconcileCases.raise = reconcileLines.find((line) => line.result === "error")

// The close-set's rule the reader computes, pinned: `read.py`'s `_ended` tests each close against
// resumes alone — no close against another — and a key is ended where any of its closes no later resume
// reopens. Two fixtures the reader runs over, written to a store directory the test reads with the
// reader: an acknowledgment opens the dispatch in the dispatcher's store, the closes stand in the
// child's own store, as the capture writes them.
const closeSetRun = join(input.directory, ".close-set-run")
const closeSetStore = join(closeSetRun, ".devpro-temp", ".profiler-opencode")
const closeSetAt = (n: number) => `2026-02-01T00:00:0${n}.000Z`
const acknowledgeRecord = (parent: string, child: string, at: string) => ({
  v: 5,
  harness: "opencode",
  at,
  session: parent,
  tool: "Agent",
  name: "devpro-coder",
  child_agent_id: child,
})
// A close the reader reads: an event and no tool, its `session` the child's id, `harness` the store's.
const discoveredRecord = (child: string, at: string) => ({
  v: 5,
  harness: "opencode",
  session: child,
  event: "discovered",
  discovery: "post-hoc",
  at,
})
const endedRecord = (child: string, at: string) => ({
  v: 5,
  harness: "opencode",
  session: child,
  event: "ended",
  at,
})
// The reopening the capture writes into the child's store on a follow-up: an event and no tool, its
// `session` the child's id, re-opening the dispatch the acknowledgment named.
const resumeRecord = (child: string, at: string) => ({
  v: 5,
  harness: "opencode",
  at,
  session: child,
  event: "resume",
  trigger: null,
  source: null,
  context_tokens: null,
  transcript: null,
  background: null,
  agent_type: null,
  model: null,
})
// `a-child`: a discovery the resolver wrote, then a resume the capture wrote after it — the reader
// tests the close against the resumes of its dispatch, so the resume reopens the run. `b-child`: a
// discovery then a newer `ended`, no resume — the closes accumulate and the dispatch ends.
const closeSetFiles: Record<string, Record<string, unknown>[]> = {
  "a-parent": [acknowledgeRecord("a-parent", "a-child", closeSetAt(0))],
  "a-child": [discoveredRecord("a-child", closeSetAt(1)), resumeRecord("a-child", closeSetAt(2))],
  "b-parent": [acknowledgeRecord("b-parent", "b-child", closeSetAt(3))],
  "b-child": [discoveredRecord("b-child", closeSetAt(4)), endedRecord("b-child", closeSetAt(5))],
}
for (const [id, lines] of Object.entries(closeSetFiles)) {
  writeText(join(closeSetStore, `${id}.jsonl`), lines.map((line) => `${JSON.stringify(line)}\n`).join(""))
}
const closeSetCases = { directory: closeSetRun }

console.log(JSON.stringify({ records, resolver: resolverCases, reconcile: reconcileCases, closeSet: closeSetCases }))
