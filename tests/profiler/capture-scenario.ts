// The capture scenario: the shipped `profiler.ts` driven through a stand-in plugin context over
// host-shape inputs, under a stepped system clock. `opencode-capture.test.ts` runs it and holds what it
// writes to the record fixture set `tests/fixtures/profiler-records/`, and
// `regenerate-capture-fixtures.ts` runs it to write that set, so the fixture is what the test runs.
//
// The host shapes below are inputs, and no case claims anything about what the host reports: the events
// are shaped as the releases' results are said to ride, each shape's own home the harness-profiler
// leaf's account of the capture. The context under them is a stand-in that gets execution to the
// record's construction and vouches for no host behavior.
//
// The module's state — the resolver's digests, the debug sink the last `setup` named, the per-session
// stamps, the clock's steps — is one instance per process, so a caller runs `captureRun` and then
// `closeSetRun`, in that order, for the stores to be the fixture's.

import "../opencode_plugin_stub.ts"
import { setSystemTime } from "bun:test"
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"

type Callback = (event: never) => Promise<void> | void
export type Records = Record<string, unknown>[]

const source = join(import.meta.dir, "../../devpro/harnesses/resources/opencode/profiler.ts")
// Imported once the stand-in for `@opencode/plugin` is registered: a static import would resolve the
// package before the registration runs.
export const profiler: typeof import("../../devpro/harnesses/resources/opencode/profiler.ts") = await import(source)
export const STORE = join(".devpro-temp", ".profiler-opencode")

// The host's types for what the stand-ins below take the place of, read off the shipped functions: the
// module exports neither its `Context` nor its `Idle`.
export type SetupContext = Parameters<typeof profiler.default.setup>[0]
export type ResolverContext = Parameters<typeof profiler.resolveDiscovered>[0]
export type ReconcileContext = Parameters<typeof profiler.reconcileIdle>[0]
export type ReconcileIdle = Parameters<typeof profiler.reconcileIdle>[2]

// Every `setup` starts the resolver's interval and keeps no handle to it, so the run records each
// interval started while this module is loaded, and `clearIntervals` stops them and restores the global.
const originalSetInterval = globalThis.setInterval
const intervals: ReturnType<typeof setInterval>[] = []
globalThis.setInterval = Object.assign(
  (...args: Parameters<typeof originalSetInterval>) => {
    const id = originalSetInterval(...args)
    intervals.push(id)
    return id
  },
  originalSetInterval,
)
export function clearIntervals(): void {
  for (const id of intervals.splice(0)) clearInterval(id)
  globalThis.setInterval = originalSetInterval
}

// writeText writes a file whole, its directories made.
export function writeText(file: string, text: string): void {
  mkdirSync(dirname(file), { recursive: true })
  writeFileSync(file, text)
}

export function jsonl(lines: Records): string {
  return lines.map((line) => `${JSON.stringify(line)}\n`).join("")
}

// readStore is a session's store as its records stand, none where it holds no file; any other failed
// read, or a line that does not parse, raises.
export function readStore(file: string): Records {
  let text: string
  try {
    text = readFileSync(file, "utf8")
  } catch (error) {
    if (error instanceof Error && "code" in error && error.code === "ENOENT") return []
    throw error
  }
  return text
    .split("\n")
    .filter((line) => line.trim())
    .map((line) => JSON.parse(line))
}

// storesIn is every store a directory holds, by session id.
export function storesIn(directory: string): Record<string, Records> {
  return Object.fromEntries(
    readdirSync(directory)
      .filter((name) => name.endsWith(".jsonl"))
      .sort()
      .map((name) => [name.slice(0, -".jsonl".length), readStore(join(directory, name))]),
  )
}

// The moment the capture's clock starts from; each event fired steps it one second, so every record's
// `at` and every call's `duration_ms` is the same on every run.
export const CLOCK_START = Date.parse("2026-03-01T00:00:00.000Z")
export let clockSteps = 0
export function stepClock(): void {
  clockSteps += 1
  setSystemTime(new Date(CLOCK_START + clockSteps * 1000))
}

// The host's session list, as `session.list` reports it — `{ data: [{ id }] }` of the sessions the host
// still holds. It is the only session read the plugin makes: the live host's `ctx.session` exposes no
// `active`, so this stand-in carries none, and the list is every case's input, set before the run that
// reads it. `ids` undefined is a list whose read fails.
export const listed: { ids: string[] | undefined } = { ids: [] }
export const heldList = async () => {
  if (listed.ids === undefined) throw new Error("the session list's read failed")
  return { data: listed.ids.map((id) => ({ id })) }
}

// The stand-in's surface, each field the host's own declaration of it: a field the host renames or drops
// fails the type check here.
type HostList = SetupContext["session"]["list"]
type Registration = Awaited<ReturnType<SetupContext["tool"]["hook"]>>
export type StandIn = {
  readonly location: { readonly project: Pick<SetupContext["location"]["project"], "directory"> }
  readonly tool: Pick<SetupContext["tool"], "hook">
  readonly session: Pick<SetupContext["session"], "hook" | "list">
}
// The context the resolver's and the reconciliation's direct calls take: they read the list and register
// nothing.
export type Unhooked = Pick<StandIn, "tool" | "session">

const registration: Registration = { dispose: async () => {} }
export const unhooked = async (): Promise<Registration> => registration

// The list's reply is `client.d.ts:246`'s `SessionListOutput`, which the plugin reads as `unknown` and
// narrows to `data[].id` alone, so the stand-in's reply carries only those ids.
export const standInList = (list: () => Promise<{ data: { id: string }[] }>): HostList => list as HostList

// Every hook a `setup` registers, by name. Each run clears it before its `setup`, so an earlier run's
// hooks never fire into a later run's root.
export const hooks = new Map<string, Callback[]>()
export const add = (name: string, callback: Callback): Registration => {
  hooks.set(name, [...(hooks.get(name) ?? []), callback])
  return registration
}
// The `AbsolutePath` brand the host's `directory` carries is a schema's, which a path string does not hold.
export const context = (directory: string, list: () => Promise<{ data: { id: string }[] }>): StandIn => ({
  location: { project: { directory: directory as StandIn["location"]["project"]["directory"] } },
  tool: { hook: async (name: string, callback: Callback) => add(name, callback) },
  session: { hook: async (name: string, callback: Callback) => add(name, callback), list: standInList(list) },
})

export const fire = async (name: string, event: unknown) => {
  stepClock()
  // The events are the host-shape inputs this scenario chooses, some outside what the declarations admit
  // — a failed call's error object, an idle's partial array item — so each is handed over unchecked.
  for (const callback of hooks.get(name) ?? []) await callback(event as never)
  // The idle hook starts its reconciliation and returns; the run settles it before the next event, so a
  // later read sees the close the idle's array stated.
  await new Promise((resolve) => setTimeout(resolve, 0))
}

export const session = "ses_capture"
export const call = (id: string, tool: string, callInput: unknown, inSession: string = session) => ({
  tool,
  sessionID: inSession,
  agent: "build",
  ...(inSession === session ? { messageID: "msg_1" } : {}),
  id,
  input: callInput,
})
// A subagent dispatch's input: the host's `agent` is the kind, and the description and prompt are the
// brief the record's `args` carries.
export const dispatch = (agent: string) => ({ agent, description: "port it", prompt: "port hp.py" })
export const finished = (id: string, tool: string, callInput: unknown, result: unknown, inSession: string = session) => ({
  ...call(id, tool, callInput, inSession),
  status: "completed",
  result,
})
export const completed = async (id: string, tool: string, callInput: unknown, result: unknown, inSession?: string) => {
  await fire("execute.before", call(id, tool, callInput, inSession))
  await fire("execute.after", finished(id, tool, callInput, result, inSession))
}
export const reconciler = "ses_reconciler"
export const nesting = "ses_nesting"
export const nestingChild = "ses_runner"
export const nestingGrandchild = "ses_grandchild"

// captureRun drives the capture over host-shape inputs into its own root: a completed call, a failed one,
// a skill call, a subagent dispatch whose result names the child's id at its top level, one whose
// top-level id is not a string, one whose bare result string names the child in its prose, and the
// session's idle — then a second session's completed call, made with no `model.request` fired for it —
// then a dispatched child's own idle records, a session whose only request is the host's own title
// request, and one whose primary request names no agent — then a follow-up to the first dispatch's
// child — then the dispatch note's targets — then the reconciliation's parents and their children.
export async function captureRun(run: string): Promise<void> {
  hooks.clear()
  stepClock()
  await profiler.default.setup(context(run, heldList) as SetupContext)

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
  // A top-level id the host did not report as a string: the guard refuses that home, and the read goes on
  // to the homes below it, which name none.
  await completed("call_5", "subagent", dispatch("devpro-typescript-coder"), {
    sessionID: 5,
    status: "running",
    output: { sessionID: 5, status: "running" },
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

// closeSetRun builds the close-set stores into its own root: the closes and resumes both close-set
// readers decide on. `a-parent` dispatches `a-child` and `b-parent` dispatches `b-child`, and each child
// makes a call. The resolver's tick then finds both open under a held list omitting them and discovers
// both. While that tick's list read is in flight, `b-parent` idles with no background work listed, and
// the reconciliation ends `b-child`: the tick's moment was taken before the read, so `b-child`'s `ended`
// is newer than its discovery though the store holds it first — the two writers each decide on the
// store as it stood open, and no sequence of whole steps lands both closes. Then `a-parent`'s follow-up
// to `a-child` writes the resume that reopens it. `a-child` is a discovery and then a later resume;
// `b-child` a discovery and then a newer `ended`, with no resume.
export async function closeSetRun(run: string): Promise<void> {
  hooks.clear()
  stepClock()
  await profiler.default.setup(context(run, heldList) as SetupContext)
  await completed("call_60", "subagent", dispatch("devpro-python-coder"), { sessionID: "a-child", output: "working" }, "a-parent")
  await completed("call_61", "subagent", dispatch("devpro-go-coder"), { sessionID: "b-child", output: "working" }, "b-parent")
  await completed("call_62", "shell", { command: "make" }, { output: "ok\n" }, "a-child")
  await completed("call_63", "shell", { command: "go build" }, { output: "" }, "b-child")
  const racing: Unhooked = {
    tool: { hook: unhooked },
    session: {
      hook: unhooked,
      list: standInList(async () => {
        await fire("experimental.idle", { sessionID: "b-parent", background: [] })
        return { data: [] }
      }),
    },
  }
  await profiler.resolveDiscovered(racing as ResolverContext, run)
  await completed("call_64", "subagent", dispatch("devpro-python-coder"), { sessionID: "a-child", output: "working" }, "a-parent")
}
