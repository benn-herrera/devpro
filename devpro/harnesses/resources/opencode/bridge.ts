// !INSTALLED! from devpro/harnesses/resources/opencode/bridge.ts — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
//
// opencode plugin module: the opencode bridge beside the capture's `profiler.ts`, reporting the
// session's running dispatches to the dashboard's board panel from the hooks the capture already
// registers. The payloads it posts, and the rules it holds, are the agents-column leaf's section
// (`PROJECT_DOCS/ARCHITECTURE/harness-profiler/the-agents-column.md`, *The opencode bridge*).
//
// A bridge that fails raises nothing out of a hook and puts nothing on stdout: every failure is named
// on stderr by the plugin's own log and dropped, never retried or queued.
import { readFileSync, realpathSync } from "node:fs"
import { join } from "node:path"

import { Plugin } from "@opencode/plugin"

// The address and the post path have one home in Python, `devpro/profiler/address.py`, which the
// dashboard's server, the claude bridge and the a0lite bridge import: `ADDRESS_FILE`, `loopback(url)` and
// `SNAPSHOT_PATH` are restated here as the plugin's own, each naming that home. The two sides'
// agreement is verified by a throwaway probe under `.devpro-temp/`, not by a tracked test.
// `address.py`'s `ADDRESS_FILE`: the address file, under the project root the dashboard serves.
const ADDRESS_FILE = join(".devpro-temp", ".dashboard.url")
// `address.py`'s `loopback(url)`: `http://127.0.0.1:<port>/` and nothing else.
const LOOPBACK = /^http:\/\/127\.0\.0\.1:\d+\/$/
// `address.py`'s `SNAPSHOT_PATH`, which the board panel's `POST` route matches.
const SNAPSHOT_PATH = "/api/agent-state"
// `address.py`'s `POST_TIMEOUT_S`: a report held open must not hold the session's continuation.
const POST_TIMEOUT_MS = 1_000
// The plugin's namespace, `devpro-` or `devpro:`, dropped from an agent's name.
const AGENT_PREFIX = /^devpro[-:]/
// The `source.harness` this bridge reports under: the one resource directory it ships in.
const HARNESS = "opencode"
// What each child's pairing is: the reporting session's child, and the target its brief names.
type Pairing = { target: string }

// The plugin context is the host's own, as the capture takes it, and each hook's event is the
// callback's parameter at that hook's name in the host's declarations: a field the host renames fails
// the check here.
type Context = Parameters<Parameters<typeof Plugin.define>[0]["setup"]>[0]
// Declared, never built: the idle hook's event, the session that idled and the background work the
// host still listed.
declare const host: Context
type Idle = Parameters<Parameters<typeof host.session.hook<"experimental.idle">>[1]>[0]
// The child a pairing is for, as `profiler.ts`'s `Note` carries it.
type Note = { child: string; target: string | null }
// The capture's one accumulation of `model.request`, passed in, never duplicated: the model as
// `providerID/id` and the agent, each `null` where the host named none.
type Reported = { model: string | null; agent: string | null }

// The bridge's two calls, as the capture's hooks fire them, and no other.
type Bridge = {
  pairing(reporting: string, note: Note): void
  report(idle: Idle): Promise<void>
}

function log(message: string): void {
  console.error(`devpro: plugin bridge: ${message}`)
}

function errorText(error: unknown): string {
  return error instanceof Error ? error.message : String(error)
}

// realRoot is the project root as the panel resolves it, `os.path.realpath`'s answer: the panel
// compares the reported `project` with its own root by that resolution alone.
function realRoot(directory: string): string {
  try {
    return realpathSync(directory)
  } catch {
    return directory
  }
}

// address is the URL a report posts to: the dashboard's, from the address file under the root, held to
// `loopback`'s form, with `SNAPSHOT_PATH` joined to it as `urljoin` would.
function address(root: string): URL {
  const file = join(root, ADDRESS_FILE)
  let url: string
  try {
    url = readFileSync(file, "utf8").trim()
  } catch (error) {
    throw new Error(`no dashboard address at ${file}: ${errorText(error)}`)
  }
  if (!LOOPBACK.test(url)) {
    throw new Error(`${file} names ${JSON.stringify(url)}, not a dashboard's loopback URL`)
  }
  return new URL(SNAPSHOT_PATH.slice(1), url)
}

// AgentState is the body one agent state carries, as the panel reads it: its `project`, harness,
// session and pid, the moment taken and the agents. A field an entry does not name is absent.
type AgentState = {
  project: string
  source: { harness: string; session: string; pid: number }
  taken_at: string
  agents: Record<string, unknown>[]
}

// create is the bridge, made once at the capture's setup: it resolves the project root from the `ctx`
// the capture received, takes the capture's `model.request` map and never registers a hook, and
// answers the capture's two calls.
export function create(ctx: Context, models: Map<string, Reported>): Bridge {
  const root = realRoot(ctx.location.project.directory)
  // The pairings, by reporting session then child, and the model last reported for an agent that left
  // its set: both in process only, and both bounded as the capture's own maps are.
  const pairings = new Map<string, Map<string, Pairing>>()
  const lastModels = new Map<string, string>()
  const MAX_PAIRINGS = 1024

  // The capture fires this call inside its `silently`: that step is the throw-guard the call relies
  // on.
  function pairing(reporting: string, note: Note): void {
    // A target the brief's line does not name for a row — a whole document's, or an unparsed line's —
    // is no target, and a follow-up's own line naming none leaves the held one where it stands.
    if (note.target === null) return
    let held = pairings.get(reporting)
    if (held === undefined) {
      // Bounded as `started` is: the oldest reporting session's pairings go once the map is full.
      const oldest = pairings.keys().next().value
      if (oldest !== undefined && pairings.size >= MAX_PAIRINGS) pairings.delete(oldest)
      held = new Map()
      pairings.set(reporting, held)
    }
    held.set(note.child, { target: note.target })
  }

  // state is one session's running set, read off the idle as it stands, or `undefined` where the idle
  // names no listing at all — no array, changing nothing held. The model is the map's where it still
  // names the child and the memory's where it does not, so the read stands in no order against the
  // capture's own clearing; an agent that leaves the set loses its remembered model.
  function state(idle: Idle): AgentState | undefined {
    if (!Array.isArray(idle.background)) return undefined
    const reporting = String(idle.sessionID)
    const held = pairings.get(reporting)
    const running = new Set<string>()
    const agents: Record<string, unknown>[] = []
    for (const entry of idle.background) {
      if (!isRecord(entry) || entry.kind !== "subagent") continue
      const id = textFrom(entry.childSessionID)
      if (id === "") continue
      const agent: Record<string, unknown> = { id }
      const name = textFrom(entry.agent).replace(AGENT_PREFIX, "")
      if (name !== "") agent.name = name
      const target = held?.get(id)?.target
      if (target !== undefined) agent.target = target
      const model = models.get(id)?.model ?? lastModels.get(id) ?? null
      if (model !== null) {
        lastModels.set(id, model)
        agent.model = model
      }
      running.add(id)
      agents.push(agent)
    }
    // The memory clears when the agent leaves a reported set: its child can be gone from the map and
    // from every pairing at once.
    for (const id of lastModels.keys()) {
      if (!running.has(id)) lastModels.delete(id)
    }
    if (held !== undefined) {
      for (const id of held.keys()) {
        if (!running.has(id)) held.delete(id)
      }
      if (held.size === 0) pairings.delete(reporting)
    }
    return {
      project: root,
      source: { harness: HARNESS, session: reporting, pid: process.pid },
      taken_at: new Date().toISOString(),
      agents,
    }
  }

  async function post(idle: Idle): Promise<void> {
    const body = state(idle)
    if (body === undefined) return
    const url = address(root)
    // Fired once and bounded: the host's idle admission awaits the hook, so the post is never retried
    // or queued, and an answer that is not a success is a refusal like any other.
    const response = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(POST_TIMEOUT_MS),
    })
    await response.body?.cancel()
    if (!response.ok) throw new Error(`the dashboard at ${url.origin} took no agent state: HTTP ${response.status}`)
  }

  return {
    pairing,
    // The report never rejects, its failure named and dropped: nothing is left for the host to
    // swallow, and nothing raises out of the hook.
    report(idle: Idle): Promise<void> {
      return post(idle).catch((error: unknown) => {
        log(errorText(error))
      })
    },
  }
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value)
}

function textFrom(value: unknown): string {
  return typeof value === "string" ? value : ""
}
