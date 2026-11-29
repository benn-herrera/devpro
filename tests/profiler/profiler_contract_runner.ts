// The shipped `profiler.ts`'s record construction, driven over host-shape inputs, for
// tests/test_devpro_profiler.py.
//
// Usage: bun tests/profiler_contract_runner.ts
// Stdin: JSON {directory}: a directory the run writes its own root under, its store in that root's
// `.devpro-temp/.profiler-opencode/` — a root per run, so a second run re-reads nothing the first wrote.
// Stdout: JSON {records} — the records the shipped `profiler.ts` wrote through a stub plugin context:
// a completed call, a failed one, a skill call, a subagent dispatch whose result names the child's
// id at its top level — the one home the capture's floor reports — one whose
// top-level id is not a string, and the session's idle —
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
import { join } from "node:path"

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

const hooks = new Map<string, Callback[]>()
const add = (name: string, callback: Callback) => hooks.set(name, [...(hooks.get(name) ?? []), callback])
// The host's session status, as `session.active` reports it: `{ [id]: { type } }` of the sessions the
// host holds running. `active` stands for the map a run's idles read, and each case sets it before the
// idle that reads it.
let active: Record<string, { type: string }> = {}
await profiler.default.setup({
  location: { project: { directory: run } },
  tool: { hook: async (name: string, callback: Callback) => void add(name, callback) },
  session: {
    hook: async (name: string, callback: Callback) => void add(name, callback),
    active: async () => active,
  },
} as never)
const fire = async (name: string, event: unknown) => {
  for (const callback of hooks.get(name) ?? []) await callback(event)
  // The idle hook starts its reconciliation and returns; the run settles it before the next event, so a
  // later read sees the close the status stated.
  await new Promise((resolve) => setTimeout(resolve, 0))
}

const session = "ses_capture"
const call = (id: string, tool: string, callInput: unknown, inSession: string = session) => ({
  tool,
  sessionID: inSession,
  agent: "build",
  messageID: "msg_1",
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
// the floor reports one home, and a non-string there is no child.
await fire("execute.before", call("call_5", "subagent", dispatch("devpro-typescript-coder")))
await fire("execute.after", {
  ...call("call_5", "subagent", dispatch("devpro-typescript-coder")),
  status: "completed",
  result: { sessionID: 5, output: { sessionID: "ses_guard", status: "running" } },
})

await fire("experimental.idle", { sessionID: session, background: [] })

// A second session whose completed call runs with no request fired for it: the record names no model.
// Each session has a store file of its own, so the read below walks both.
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

// The reconciliation's cases, over a parent that dispatches four children and then idles. `ses_ended`
// is absent from the active map and its store holds a call: the idle writes its `ended` record. Its
// store's last record is not the close — the child made a call after the dispatch — so only the status
// read ends it. `ses_unstarted` is absent and holds no store: a child acknowledged and not yet started,
// and no close is written. `ses_running` is present: a child still working, and no close.
// `ses_idleonly` is absent and its store's last record is an idle with no background work listed: the
// close-set's last-record rule closes it, and no second close is written.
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
active = { ses_running: { type: "running" } }
await fire("experimental.idle", {
  sessionID: reconciler,
  background: [
    { kind: "subagent", sessionID: reconciler, childSessionID: "ses_ended", agent: "devpro-python-coder", description: "port" },
    { kind: "subagent", sessionID: reconciler, childSessionID: "ses_running", agent: "devpro-go-coder", description: "port" },
  ],
})

// The fourth case: the parent idles again after the close stands. `ses_ended` is still absent, and no
// second `ended` record is written for it — the close is idempotent across the re-observation.
await fire("experimental.idle", { sessionID: reconciler, background: [] })

const records: Record<string, unknown>[] = []
for (const id of [session, modelless, "ses_child", "ses_worker", "ses_anonymous", "ses_output", "ses_reconciler"]) {
  const file = `${run}/.devpro-temp/.profiler-opencode/${id}.jsonl`
  const text = await Bun.file(file).text()
  records.push(...text.trim().split("\n").map((line: string) => JSON.parse(line)))
}
// The children the reconciliation read, whose stores may hold none — `ses_unstarted`'s.
for (const id of ["ses_ended", "ses_unstarted", "ses_running", "ses_idleonly"]) {
  const file = `${run}/.devpro-temp/.profiler-opencode/${id}.jsonl`
  if (Bun.file(file).size > 0) {
    const text = await Bun.file(file).text()
    records.push(...text.trim().split("\n").map((line: string) => JSON.parse(line)))
  }
}

// The resolver's cases, driven by the shipped export directly — the tick observed, not the timer. The
// stores those calls read are the resolver run's own, under its root's `.devpro-temp/.profiler-opencode/`:
// `c1` and `c5` are acknowledged and hold a call, and the first map omits both; `c2` is the same and the
// map names it; `c3` holds no store and `c4`'s store holds a call and a close, so neither is a candidate —
// the started-store guard's two sides, a closed store included. The second map names every candidate and
// the third's read fails: neither discovers anything. The parent's close precedes its acknowledgments, so
// it opens no dispatch and is no candidate either. `c6` is acknowledged and holds a call, and the map
// names it while `c5` and `c2` are discovered: nothing is written to it. The map then omits it with no
// append of its own in between, and the tick discovers it. Every map omits `s-dispatcher`'s open store
// and `s-idle`'s idle-only one: no acknowledgment names `s-idle`, and the dispatcher's own store is no
// child's. The resolver is the capture's — its records and the resolver's share one plugin.
const resolverRun = join(input.directory, `.resolver-run-${crypto.randomUUID()}`)
const resolverStore = join(resolverRun, ".devpro-temp", ".profiler-opencode")
const shell = (at: string, inSession: string) => ({ v: 5, harness: "opencode", at, session: inSession, tool: "shell", ok: true })
const put = async (inSession: string, ...lines: unknown[]) =>
  Bun.write(
    join(resolverStore, `${inSession}.jsonl`),
    lines.map((line) => `${JSON.stringify(line)}\n`).join(""),
  )
await put(
  "s-parent",
  ...["c1", "c2", "c3", "c4", "c5", "c6"].map((child, n) => ({
    ...shell(`2026-01-01T00:00:0${n}.000Z`, "s-parent"),
    tool: "Agent",
    name: "devpro-coder",
    child_agent_id: child,
  })),
  // A close stands in the parent's own store: no tick reads it as a candidate, and the discovery each
  // other store's case asserts is not the parent's.
  { ...shell("2026-01-01T00:00:40.000Z", "s-parent"), event: "experimental.idle", background: 0 },
  { v: 5, harness: "opencode", session: "s-parent", event: "discovered", at: "2026-01-01T00:00:50.000Z" },
)
await put("c1", shell("2026-01-01T00:00:06.000Z", "c1"))
await put("c2", shell("2026-01-01T00:00:07.000Z", "c2"))
await put("c3")
await put(
  "c4",
  { ...shell("2026-01-01T00:00:08.000Z", "c4"), event: "experimental.idle", background: 0 },
  { v: 5, harness: "opencode", session: "c4", event: "discovered", at: "2026-01-01T00:00:08.500Z" },
)
await put("c5", shell("2026-01-01T00:00:09.000Z", "c5"))
await put("c6", shell("2026-01-01T00:00:10.000Z", "c6"))
// A dispatching session's own store, and no `ended` and no `discovered` in it: an acknowledgment naming
// `c7` and the store's last record an idle with no background work listed, so the scan reads the store
// open. The reader's last-record rule closes the session it names.
await put(
  "s-dispatcher",
  { ...shell("2026-01-01T00:00:11.000Z", "s-dispatcher"), tool: "Agent", name: "devpro-coder", child_agent_id: "c7" },
  { v: 5, harness: "opencode", session: "s-dispatcher", event: "experimental.idle", background: 0, at: "2026-01-01T00:00:12.000Z" },
)
await put("c7", shell("2026-01-01T00:00:13.000Z", "c7"))
// A store no acknowledgment names, whose only record is an idle with no background work listed.
await put("s-idle", { v: 5, harness: "opencode", session: "s-idle", event: "experimental.idle", background: 0, at: "2026-01-01T00:00:14.000Z" })
let map: Record<string, { type: string }> | undefined = { c1: { type: "running" }, c6: { type: "running" } }
// The host's own session list, as `session.list` reports it — `{ data: [{ id }] }` of the sessions the
// host still holds — and the resolver's bracket discriminator: a child it names was discovered in the
// host's session, one it does not post hoc. The first list holds `c5` and no other candidate, so the
// map's omissions split.
let listed: string[] | undefined = ["c5"]
const resolver = {
  tool: { hook: async () => {} },
  session: {
    hook: async () => {},
    active: async () => {
      if (map === undefined) throw new Error("the active map's read failed")
      return map
    },
    list: async () => {
      if (listed === undefined) throw new Error("the session list's read failed")
      return { data: listed.map((id) => ({ id })) }
    },
  },
}
const tick = () => profiler.resolveDiscovered(resolver as never, resolverRun)
const readBack = async () => {
  const stores: Record<string, unknown[]> = {}
  for (const id of ["c1", "c2", "c3", "c4", "c5", "c6", "c7", "s-dispatcher", "s-idle"]) {
    const text = await Bun.file(join(resolverStore, `${id}.jsonl`)).text()
    stores[id] = text.trim() ? text.trim().split("\n").map((line: string) => JSON.parse(line)) : []
  }
  return stores
}
const resolverCases: Record<string, unknown> = {}
// The map names `c1` and `c6`, and omits `c5` and `c2`: two discoveries, for the two omissions.
resolverCases.named = { written: await tick(), stores: await readBack() }
// `c6` is the candidate the first map named and this one omits, and no record stands in its store since
// — the pass that named it wrote none — so the digest stands as the map left it: one discovery, for the
// omission.
map = { c1: { type: "running" } }
resolverCases.omitted = { written: await tick(), stores: await readBack() }
// The map omits `c5` and `c2`, each a store a discovery closed: neither is written again, and the ghost
// is resolved once — the close is what ends it. `c1` the first map named is still untaken, so this pass
// reads it afresh and discovers it: a child the host has ended, found on the tick after.
map = {}
resolverCases.closed = { written: await tick(), stores: await readBack() }
// The map names `c1`, `c2` and `c5`: `c1` is a candidate the map names, and none is written.
map = { c1: { type: "running" }, c2: { type: "running" }, c5: { type: "running" } }
resolverCases.naming = { written: await tick(), stores: await readBack() }
map = undefined
resolverCases.failed = { written: await tick(), stores: await readBack() }
// The session list cannot be read, and `c5` is open and omitted by the map: a discrimination nobody
// could make writes no discovery, as the map's own failed read writes none.
listed = undefined
map = {}
resolverCases.unlisted = { written: await tick(), stores: await readBack() }
await put("c1")
map = {}
resolverCases.empty = { written: await tick(), stores: await readBack() }
// Every tick above ran with the map omitting `s-dispatcher` and `s-idle`: neither store is an
// acknowledgment's, and neither gains a discovery.
resolverCases.acknowledged = {
  dispatcher: resolverCases.empty.stores["s-dispatcher"],
  idle: resolverCases.empty.stores["s-idle"],
}

// The discovery's schema, pinned off the record the resolver writes: `discovered` at the capture's
// constant, unaltered by the field it carries.
resolverCases.schema = resolverCases.empty.stores["c2"][1].v

console.log(JSON.stringify({ records, resolver: resolverCases }))
