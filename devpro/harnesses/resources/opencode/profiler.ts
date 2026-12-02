// !INSTALLED! from devpro/harnesses/resources/opencode/profiler.ts — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
//
// opencode plugin module (the capture's floor, the observation at lines 11-12 below)
// The activity capture: every tool call of a session, with its duration, arguments, result and
// outcome, and the session's idle marks, appended to the project's
// `.devpro-temp/.profiler-opencode/<session-id>.jsonl` — the store `devpro profiler tree` renders
// beside the claude sessions'. The record's fields and their meanings are `devpro/profiler/capture.py`'s,
// because the same render reads both, and the masking is its masking: this file is that record rebuilt
// against opencode's hook surface, which reports different things than claude's hooks do.
// The floor is behavioral: the child's session id, which the dispatch's tie to its child is read from,
// is the result's top-level `sessionID`, or the id a background result's prose carries — both observed
// live, and read under the host's own string guard and the `ses_`-prefixed token's shape. These reads
// are observed, shipped behavior: the host's
// published declarations are narrower than what its runtime reports, a gap in the opencode doc.
//
// `execute.before` carries no result, so it is where a call's start is taken; `execute.after` is where
// the record is written, and after it the dispatch note. A capture that fails raises nothing out of a
// hook and says nothing, save the store's own repair — an append onto a line a killed process left torn
// cuts that line off the file, truncating to the newline before it, and renames the whole file aside
// where it holds no newline — and the note's write, whose failure is named on stderr.
import { Plugin } from "@opencode/plugin"
import { execFile } from "node:child_process"
import {
  appendFileSync,
  closeSync,
  existsSync,
  fstatSync,
  mkdirSync,
  openSync,
  readdirSync,
  readFileSync,
  readSync,
  renameSync,
  statSync,
  truncateSync,
  writeFileSync,
} from "node:fs"
import { createHash } from "node:crypto"
import { basename, dirname, join } from "node:path"
import { fileURLToPath } from "node:url"
import { promisify } from "node:util"

const here = dirname(fileURLToPath(import.meta.url))
const registryPath = join(here, "registry.json")
// The wrapper the install writes into this file's own directory, which runs the installed devpro.
const WRAPPER = join(here, "tools", "devpro.sh")
// The note's run is awaited inside a hook, and a wrapper that never settles must not hold it.
const NOTE_TIMEOUT_MS = 10_000
const execFileAsync = promisify(execFile)

function log(message: string): void {
  console.error(`devpro: plugin ${basename(here)}: ${message}`)
}

// The plugin context is the host's own, as `index.ts` takes its own, and each hook's event is the
// callback's parameter at that hook's name in the host's declarations: a field the host renames
// fails the check here.
type Context = Parameters<Parameters<typeof Plugin.define>[0]["setup"]>[0]
// Declared, never built: the hook signatures the events below are read from.
declare const host: Context
// The call's pairing key: `execute.before` reports it and `execute.after` repeats it.
type Started = Parameters<Parameters<typeof host.tool.hook<"execute.before">>[1]>[0]
// `execute.before` carries no result and no status; `execute.after` carries one or the other, and
// on a failed call its `error` is the host's `Tool.Error` object rather than a string.
type Finished = Parameters<Parameters<typeof host.tool.hook<"execute.after">>[1]>[0]
// The idle hook's event: the session that idled and the background work the host still held.
type Idle = Parameters<Parameters<typeof host.session.hook<"experimental.idle">>[1]>[0]

// The module's id, as `guardrail.ts` and this file take it: the plugin's, read synchronously from
// `registry.json` because opencode takes an id before `setup` runs, and the install directory's name where
// the registry is unreadable.
function pluginId(): string {
  try {
    return (JSON.parse(readFileSync(registryPath, "utf8")) as { plugin: string }).plugin
  } catch {
    return basename(here)
  }
}

// `devpro/profiler/capture.py`'s limits and spellings, so a record from either harness renders the same way.
const SCHEMA_VERSION = 5
const TRACE_DIR = join(".devpro-temp", ".profiler-opencode")
const DEBUG_FILE = join(".devpro-temp", "resolver-debug.jsonl")

// debugSink is where the resolver's and the reconciliation's diagnostics append, set at setup and never
// cleared: their failing steps are silent by design — a list read that fails discovers nothing, a
// reconciliation that raises closes nothing — and a silence nobody can read is indistinguishable from a
// pass that never ran. It writes per observation: `sessionsHeld`'s null exits and its `ok`, the pass's
// `no-pass` and the ids it decided, the tick's catches, the reconciliation's `pass` and catch, and the
// extraction's miss — `no-id`, `self-naming` or `prose-rescue` — with the result's keys and head.
// Outside the scanned store directory, so the
// scanners never read it.
let debugSink: string | null = null
function debug(payload: Record<string, unknown>): void {
  if (debugSink === null) return
  try {
    mkdirSync(dirname(debugSink), { recursive: true })
    appendFileSync(debugSink, `${JSON.stringify({ at: new Date().toISOString(), ...payload })}\n`)
  } catch {}
}
const NAME_LIMIT = 80
const ARGS_LIMIT = 200
const RESULT_LIMIT = 300
const LINE_LIMIT = 4096
const ELLIPSIS = "…"
const NEWLINE = " ⏎ "
const DEFAULT_AGENT = "general-purpose"
// A start whose `execute.after` never fires — a denied or interrupted call — is dropped once its
// session has gone idle, and at the latest once this many starts are held.
const MAX_STARTED = 1024

// ---------- `devpro/profiler/values.py`'s text helpers ----------

const SECRETS: [RegExp, string][] = [
  [/\b(Bearer|Basic|token)\s+[\p{L}\p{N}_.~+/=-]{8,}/giu, "$1 [redacted]"],
  [
    /\b((?:api[_-]?key|access[_-]?token|token|secret|password|passwd|authorization)["']?\s*[:=]\s*["']?)[^\s"'&]+/giu,
    "$1[redacted]",
  ],
  [/(?<![\p{L}\p{N}_])(?:gh[pousr]_|github_pat_|sk-|xox[abp]-)[\p{L}\p{N}_-]{10,}/gu, "[redacted]"],
]
// `devpro/profiler/values.py` states the same three as `[\w]` with Unicode semantics; JavaScript's `\w` is ASCII, and the
// `\p{L}\p{N}` classes above are what make a credential holding a non-ASCII letter mask alike. The
// lookbehind is that `\w` boundary written for the same classes, since `\b` would not take them.
// `SECRET_KEY` is the Python's too, its alternation the same: `api[_-]?key`, not `api_?key`, which would
// leave an `apikey` key unmasked there and mask it here. `test_devpro_profiler.py` holds the two
// implementations to one sample list.
const SECRET_KEY = /token|secret|password|api[_-]?key|authorization|credential/i
// JSON.stringify escapes the line terminators JSON leaves raw; this does not, so a record carrying
// one stays one line and python reads it back as the same JSON.
const LINE_TERMINATOR: [string, string][] = [
  [String.fromCharCode(0x2028), "\\u2028"],
  [String.fromCharCode(0x2029), "\\u2029"],
]

// compact is a value as JSON: no spaces, and no line break left raw.
function compact(value: unknown): string {
  const text = JSON.stringify(value) ?? "null"
  return LINE_TERMINATOR.reduce((line, [raw, escaped]) => line.split(raw).join(escaped), text)
}

// mask is text with what looks like a credential replaced.
function mask(text: string): string {
  return SECRETS.reduce((masked, [pattern, replacement]) => masked.replace(pattern, replacement), text)
}

// clip is text cut to limit code points, its last one an ellipsis: `devpro/profiler/values.py`'s limit is a count of
// characters, and a UTF-16 index would cut an astral character in half.
function clip(text: string, limit: number): string {
  const points = [...text]
  return points.length <= limit ? text : points.slice(0, Math.max(limit - 1, 0)).join("") + ELLIPSIS
}

// oneLine is text's non-blank lines, trimmed and joined so a record stays on one line.
function oneLine(text: string): string {
  return text
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter(Boolean)
    .join(NEWLINE)
}

function firstLine(text: string): string {
  const line = text.split(/\r?\n/).find((candidate) => candidate.trim())
  return line === undefined ? "" : line.trim()
}

// valueText is a tool's text, whatever the tool sent: input's string, an error's message, else the
// value as JSON.
function valueText(value: unknown): string {
  if (typeof value === "string") return value
  if (typeof value === "number" || typeof value === "boolean" || value === null) return String(value)
  return compact(value)
}

// errorText is a failed call's reason: the host reports a `Tool.Error` object carrying `.message`
// where a string spelling of it would be expected.
function errorText(error: unknown): string {
  if (typeof error === "string") return error
  return isRecord(error) ? textFrom(error.message) : ""
}

// ---------- the record's values ----------

// Remarks the model writes to itself, which opencode reports as tool calls: they carry no result and
// are not activity, so they are not recorded.
const REMARKS = new Set(["todowrite"])
// The tools that start a subagent context, and the tool the devpro profiler records them as: the tree draws claude's
// `Agent` call by default, so opencode's subagent dispatch must carry that name to be drawn at all.
// Both of the host's spellings are here: `task` the name the host used before the rename, `subagent`
// the one the capture's floor names — both carried, so a host still accepting the old name captures too.
const SUBAGENT_TOOLS: Record<string, string> = { task: "Agent", subagent: "Agent" }
const KIND_ARGS: Record<string, string[]> = {
  task: ["subagent_type", "agent"],
  subagent: ["subagent_type", "agent"],
}
// `devpro/profiler/capture.py`'s `Skill`: the name the tree draws by default, its name the host's skill id.
const SKILL = "Skill"

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value)
}

// textFrom is the devpro profiler's `.get()` read: a string value's text, and nothing for any other.
function textFrom(value: unknown): string {
  return typeof value === "string" ? value : ""
}

// nameOf, argsOf and resultOf are `devpro/profiler/capture.py`'s three, over opencode's tools: a skill's name, a subagent's
// kind and brief, a shell command's head and its text. The host names a subagent dispatch by its
// `agent` and a skill call by its `id`; neither is a tool name, so neither falls through to the tool
// itself. Any other tool's name is its own (an MCP tool's being its last `__` segment), its args its
// input as JSON.
function nameOf(tool: string, input: Record<string, unknown>): string | undefined {
  const name =
    tool in SUBAGENT_TOOLS
      ? textFrom(input.agent) || textFrom(input.subagent_type) || DEFAULT_AGENT
      : tool === "bash" || tool === "shell"
        ? firstLine(textFrom(input.command)).replace(/^cd\s+("[^"]*"|'[^']*'|\S+)\s+&&\s+/, "")
        : textFrom(tool === "skill" ? input.id : undefined) || tool.split("__").pop() || tool
  return clip(mask(name), NAME_LIMIT) || undefined
}

function argsOf(tool: string, input: Record<string, unknown>): string | undefined {
  // `devpro/profiler/capture.py`'s `Agent` brief, which is a string even where it is empty.
  if (tool in SUBAGENT_TOOLS) {
    const brief = [textFrom(input.description), firstLine(textFrom(input.prompt))].filter(Boolean).join(": ")
    return clip(mask(oneLine(brief)), ARGS_LIMIT) || undefined
  }
  // A skill call is given nothing: its `id` is its name.
  const given = tool === "bash" || tool === "shell" ? input.command : undefined
  const safe =
    given === undefined || given === null
      ? Object.keys(input).length
        ? compact(
            Object.fromEntries(
              Object.entries(input).map(([key, value]) => [key, SECRET_KEY.test(key) ? "[redacted]" : value]),
            ),
          )
        : ""
      : valueText(given)
  return clip(mask(oneLine(safe)), ARGS_LIMIT) || undefined
}

// resultText is a completed call's text: the devpro profiler's `response_text` unwrapping — the `content` parts'
// text, then a string `output`, then `stdout` and `stderr` — and, where the result carries none of
// those, its `metadata` as JSON. A call the host reports no result for has no text.
function resultText(result: unknown): string {
  if (result === undefined || result === null) return ""
  if (!isRecord(result)) return valueText(result)
  const { content, output } = result
  if (Array.isArray(content)) {
    return content.map((part) => (isRecord(part) ? textFrom(part.text) : "")).join("\n")
  }
  if (typeof output === "string") return output
  const streams = [result.stdout, result.stderr].filter((value) => typeof value === "string")
  if (streams.length) return streams.join("\n")
  return result.metadata === undefined || result.metadata === null ? "" : valueText(result.metadata)
}

// resultOf is what the call returned, or, on a failed call, why: the devpro profiler's result is the error's text
// where the response carries none.
function resultOf(call: Finished): string | undefined {
  const textOf = call.status === "completed" ? resultText(call.result) : errorText(call.error)
  return clip(mask(firstLine(textOf)), RESULT_LIMIT) || undefined
}

// The background result's prose: the host's launch acknowledgment, whose only word of the child is
// `(sessionID: ses_…)`. The id is read by the pattern and held to the `ses_`-prefixed token's shape, so
// prose naming no id yields none.
const BACKGROUND_CHILD = /\(sessionID:\s*(ses_[A-Za-z0-9]+)\)/

// The homes the host reports a dispatched child's session id in, newest first — the floor's read, as the
// convention and the capture leaf state it: `metadata.sessionID`, then `output.sessionID`, then the
// result's top-level `sessionID`. Each is read under the host's own string guard, so a non-string in a
// home is no id there and the read goes on to the next.
const CHILD_HOMES = ["metadata", "output", null] as const

// The child's id in a home, refused where it is the dispatcher's: an id a home names that the call's own
// `sessionID` equals is the dispatcher, naming itself and no child, and the read goes on to the home
// below it. The refusal is a string's, never a non-string's: a home carrying `5` is not a self-naming
// home, so the prose beneath it is still read.
function homeChild(value: unknown, dispatcher: string): string | undefined {
  return typeof value === "string" && value !== dispatcher ? value : undefined
}

// childSessionOf is the session a subagent call dispatched, read down the homes the host reports it in —
// `CHILD_HOMES`' order, newest first — and, where none names one, the id a background result's prose
// carries. Each opencode session owns its own trace file, so this id names the child's page and its row
// in the index, never a context in the parent's file. A home naming the dispatcher itself is read past,
// and the prose's id dropped where it is the dispatcher's. A result whose homes and prose all miss —
// a result with none, an output string naming no id, and a result naming the dispatcher alone — is a
// valid no-child state, and the record keeps `null`; the sink line names which miss it was. A home
// naming the dispatcher *and* prose beneath it naming a real child is the host's shape surprise — one
// result answering in two shapes at once — so the prose's child is returned and the sink line written,
// `prose-rescue`, with the result's head: the rescue is observable, and the record still joins.
function childSessionOf(result: unknown, dispatcher: string): string | undefined {
  const homes = isRecord(result) ? result : {}
  // A home's `sessionID` as the host reported it, and the child it names, the dispatcher's refused.
  const namedAt = (home: (typeof CHILD_HOMES)[number]) => {
    const holder = home === null ? homes : homes[home]
    return isRecord(holder) ? holder.sessionID : undefined
  }
  const selfNaming = CHILD_HOMES.some((home) => namedAt(home) === dispatcher)
  for (const home of CHILD_HOMES) {
    const named = homeChild(namedAt(home), dispatcher)
    if (named !== undefined) return named
  }
  const child = homeChild(BACKGROUND_CHILD.exec(resultText(result))?.[1], dispatcher)
  const why = child !== undefined ? "prose-rescue" : selfNaming ? "self-naming" : "no-id"
  debug({
    probe: "childSessionOf",
    why,
    shape: typeof result,
    keys: isRecord(result) ? Object.keys(result).slice(0, 20) : null,
    head: resultText(result).slice(0, 140),
  })
  return child
}

// sessionsHeld is the sessions the host's own list still holds: the `session.list` read the resolver
// makes, one page of a `SessionsResponse` — `{ data: [{ id }], cursor }` at the pin. A candidate the
// list does not hold is the resolver's zombie, and one it holds is still the host's, left to the idle
// reconciliation; the list's answer is also the only class a discovery carries, the `post-hoc` bracket
// an omitted child was discovered in. The declarations this file is checked against carry the read
// (`client.d.ts:246`), their `SessionDomain` picking `list` (`session.d.ts:214`). A read that fails, or
// a reply that is no record or carries no array of records, answers `null`, and a list that cannot be
// read discovers nothing.
async function sessionsHeld(ctx: Context): Promise<Set<string> | null> {
  const list = (ctx.session as unknown as { list?: () => Promise<unknown> }).list
  if (typeof list !== "function") {
    debug({ probe: "sessionsHeld", result: "null", why: "no-list-on-ctx", keys: Object.keys(ctx.session ?? {}).slice(0, 24) })
    return null
  }
  let reply: unknown
  try {
    reply = await list.call(ctx.session)
  } catch (error) {
    debug({ probe: "sessionsHeld", result: "null", why: "list-threw", error: String(error) })
    return null
  }
  if (!isRecord(reply) || !Array.isArray(reply.data)) {
    debug({ probe: "sessionsHeld", result: "null", why: "reply-no-array", shape: typeof reply })
    return null
  }
  const held = new Set<string>()
  for (const session of reply.data) if (isRecord(session) && typeof session.id === "string") held.add(session.id)
  debug({ probe: "sessionsHeld", result: "ok", held: held.size })
  return held
}

// childAgentTypeOf is the kind of subagent a parent call started, the response's `agentType` first as
// the devpro profiler reads it — where a forked child's `fork` appears — then the call's own input, opencode's `agent`.
// The two places here are the ones the host was observed reporting a kind in. The mirror of
// `childSessionOf`: a kind the host reports elsewhere — beside the child's session id in `output` —
// would record as the call's own input, and no live observation has shown it there.
function childAgentTypeOf(tool: string, input: Record<string, unknown>, result: unknown): string | undefined {
  const { result: response, metadata } = isRecord(result) ? result : {}
  const kind =
    (isRecord(response) ? textFrom(response.agentType) : "") ||
    (isRecord(metadata) ? textFrom(metadata.agentType) : "")
  if (kind) return kind
  for (const arg of KIND_ARGS[tool] ?? []) {
    const value = input[arg]
    if (typeof value === "string" && value) return value
  }
  return undefined
}

// What each session's last reported primary `model.request` named: the model, as `providerID/id`, and the
// agent the request ran as. The agent loop is sequential per session — a request fires before its
// assistant message is built, that message's tool calls run, then the next request — so the last one a
// session reported is the model and the agent that issued the call `execute.after` records. A session's
// entry goes at its idle, below: a new turn's request precedes any call that turn makes, and the map
// holds a live session's entry alone. A child's entry is the one the dispatch record has no other
// source for: the child's own `model.request` names the model and the agent it actually ran.
// Only a `kind` of `"primary"` is kept: the host fires a request of its own for a title, a compaction
// or a generate call, and naming the child's run from one would name an agent it never worked as. A
// field the payload does not carry — a stub's, or a host reporting none — is `null`, never the text
// `"undefined"`.
type Reported = { model: string | null; agent: string | null }
const models = new Map<string, Reported>()

// A call record carries `devpro/profiler/capture.py`'s `build_record` fields, every one present so a
// reader never meets a missing key, save `resumes`: claude marks a follow-up on its `SendMessage`
// record, and opencode's follow-up writes a record of its own instead, `RESUME` below. A field a hook
// supplies no value for takes the
// field's empty rendering: `null` where the devpro profiler leaves the key out, `false` where the tree reads
// truthiness, zero for a duration the tree formats as a number.
//
// The stamp's two fields, `plan` and `directives`, are on every record, `null` where the project gives the
// capture nothing for one, as the signal's fields are.
type Stamp = { plan: string | null; directives: string | null }
type CallRecord = {
  v: number
  harness: string
  at: string
  session: string
  agent_id: string | null
  agent_type: string | null
  tool_use_id: string | null
  tool: string
  name: string | null
  duration_ms: number
  ok: boolean
  child_agent_id: string | null
  child_agent_type: string | null
  background: boolean
  child_spend: null
  tokens: number | null
  context_tokens: null
  model: string | null
  branch: null
  args: string | null
  result: string | null
  plan_target: string | null
  plan: string | null
  directives: string | null
}

function callRecord(call: Finished, start: number, end: number, sessionStamp: Stamp): CallRecord {
  const raw = call.tool
  const input = isRecord(call.input) ? call.input : {}
  // A completed call carries its result; a failed one carries the error instead.
  const result = completedResult(call)
  const subagent = raw in SUBAGENT_TOOLS
  const tool = SUBAGENT_TOOLS[raw] ?? (raw === "skill" ? SKILL : raw)
  return {
    v: SCHEMA_VERSION,
    harness: "opencode",
    at: new Date(end).toISOString(),
    session: call.sessionID,
    // the devpro profiler's `agent_id` keys the subagent context a call ran in, not the agent's name; opencode reports
    // that name in `agent`, and every call it hooks here runs in the session's own context.
    agent_id: null,
    agent_type: null,
    tool_use_id: null,
    tool,
    name: nameOf(raw, input) ?? (subagent ? DEFAULT_AGENT : tool),
    duration_ms: end - start,
    ok: call.status === "completed",
    // A subagent call starts its child's context, and the host names that child's session in the
    // result — `childSessionOf` reads down the homes: the id goes in the slot the render groups
    // children by.
    child_agent_id: subagent ? (childSessionOf(result, call.sessionID) ?? null) : null,
    child_agent_type: subagent ? (childAgentTypeOf(raw, input, result) ?? DEFAULT_AGENT) : null,
    // A subagent call starts its child and returns at once — so from the floor it is a background run,
    // and the render's join reads that field against the child's own signals. Any other call is its
    // own run, in the foreground.
    background: subagent,
    child_spend: null,
    tokens: null,
    context_tokens: null,
    // The model the session's last reported request named: `providerID/id`, as the devpro profiler's
    // claude record takes its own model from the transcript. `null` where the session has run none the
    // hook reported — a host whose plugin surface offers no such hook records none.
    model: models.get(call.sessionID)?.model ?? null,
    // A branch is the checkout's, which the devpro profiler reads beside the capture it runs; the capture here runs
    // in the host's process, and opencode's hooks report no branch.
    branch: null,
    args: argsOf(raw, input) ?? null,
    result: resultOf(call) ?? null,
    // The target a dispatched brief's header line names, `null` on every other call: the dispatch's
    // `input` is the one place it is read from, and the brief's prose is read no further.
    plan_target: subagent ? planTarget(input) : null,
    plan: sessionStamp.plan,
    directives: sessionStamp.directives,
  }
}

// The idle record's signal: the agent and the model the session's last primary `model.request` reported,
// which a dispatch record's child is read through at the join, and the `background` work the host
// listed as still running — an idle with any is no episode's end. Every field is `null` where the host
// reported none: `background` `null` where the idle named no listing at all, which no host has been
// observed omitting — the count it reported stands where it did.
type Signal = { background: number | null; agent_type: string | null; model: string | null }

// eventRecord marks the session's lifecycle, as the devpro profiler's record for a SessionStart does: an event and
// no tool, so the tree draws it as a marker. `transcript` names claude's transcript file, which opencode
// has none of. The record carries the signal's fields on every record, absent ones as `null` — the
// capture's own invariant, one shape for every record a reader meets — and no other does.
function eventRecord(
  session: string,
  event: string,
  at: number,
  signal: Signal,
  sessionStamp: Stamp,
): Record<string, unknown> {
  return {
    v: SCHEMA_VERSION,
    harness: "opencode",
    at: new Date(at).toISOString(),
    session,
    event,
    trigger: null,
    source: null,
    context_tokens: null,
    transcript: null,
    background: signal.background,
    agent_type: signal.agent_type,
    model: signal.model,
    plan: sessionStamp.plan,
    directives: sessionStamp.directives,
  }
}

// `devpro/profiler/capture.py`'s `serialize`: the record's JSON line, `name` then `session` then `result` and `args` giving way
// until it fits. `name` and `session` are clipped first, because they are the fixed fields a record cannot
// drop and a long session id alone could hold the line over LINE_LIMIT with nothing left to shrink.
function serialize(record: Record<string, unknown>): string {
  let line = compact(record)
  const fitted: Record<string, unknown> = { ...record }
  for (const key of ["name", "session", "result", "args"]) {
    while (Buffer.byteLength(line, "utf8") > LINE_LIMIT && fitted[key]) {
      const shorter = Math.floor(String(fitted[key]).length / 2)
      if (shorter < 1) delete fitted[key]
      else fitted[key] = clip(String(fitted[key]), shorter)
      line = compact(fitted)
    }
  }
  return line
}

// sessionFile is the trace for one session, its id made path-safe as `devpro/profiler/capture.py` makes it.
function sessionFile(root: string, session: string): string {
  return join(root, TRACE_DIR, `${session.replace(/[^\w.-]/g, "_")}.jsonl`)
}

// ---------- the operational-context stamp ----------

// The stamp is two fields on every record a session writes, `plan` and `directives`, taken once per
// session from the store the session writes: `devpro/profiler/directives.py` computed and hashed again in
// TypeScript, so the two captures stamp one state alike. The plugin is long-lived in the host's process,
// so a session's stamp stands in `stampOf` from its first record on; the store on disk is the read of
// first resort, which is what a session whose records this process did not write — the host restarted
// mid-session — still answers from, the same read the Python capture makes on every hook.
const stampOf = new Map<string, Stamp>()
// The project harness directories whose installed files are directives, and the project's agents file.
// The set is `devpro/profiler/directives.py`'s, but this module cannot import it: it ships into the host
// and loads no devpro package. All three are walked whatever harness the session runs on, so a project's
// directives are one digest on either capture. opencode's own is `.opencode/`, beside the `.claude/` it
// also loads; mage's is `devpro/`; the agents file is the project root's `AGENTS.md`.
const HARNESS_DIRS = [".claude", ".opencode", "devpro"]
const AGENTS_FILE = "AGENTS.md"
const PLAN_FILE = "ACTIVE_PLAN.md"
const DICED_PLAN_FILE = join("ACTIVE_PLAN", "entry-point.md")
// A rendered definition's banner is written first: `# !GENERATED! from …` in its frontmatter, or inside
// the HTML comment a skill's supporting file opens with, and on the second line behind a frontmatter fence.
const GENERATED_BANNER = "!GENERATED! from "
const GENERATED_BANNER_HEAD = 2
// A carried file's installed banner, on one of the first ten lines: `!INSTALLED!`, a word naming the
// source, and the repository's name. `devpro/install/install_base.py` holds the same pattern as `INSTALLED_BANNER`.
const INSTALLED_BANNER = /!INSTALLED! .* devpro/
const INSTALLED_BANNER_LINES = 10
// A harness-rendered file's ownership marker, the leading quoted field of the marker `devpro/harness.py`
// holds per file and fills with the plugin: `"name": "devpro"` in the plugin manifest, `"command": "kbase"`
// in `.mcp.json`, `"plugin": "<name>"` in the registry, and `no readable script at` in `hooks/hooks.json`.
// `HARNESS_OWNERSHIP_MARKERS` in `devpro/install/install_base.py` is the list, and `profiler_digest_runner.ts` fails
// when the two diverge.
const OWNERSHIP_MARKERS = ["no readable script at", '"name": "', '"command": "', '"plugin":']
// A redirect's only non-blank line opens with this: `@AGENTS.md`, a harness reading the agents file under
// another name. `devpro/agents_file.py` reads one the same way.
const REDIRECT_PREFIX = "@"
// The bytes a store's stamp is read from, and the record lines a window holds: a session's stamp is its
// first record's, and a record is at most `LINE_LIMIT` bytes, so the store's first `STORE_HEAD_RECORDS`
// records lie inside the `STORE_HEAD_BYTES` read, and one window decides both. The count is
// `devpro/profiler/values.py`'s `STAMP_READ_RECORDS`, which the Python capture reads by.
const STORE_HEAD_RECORDS = 64
const STORE_HEAD_BYTES = STORE_HEAD_RECORDS * LINE_LIMIT
// A directory deeper than this is not one an install writes below a harness directory, and is not walked.
const WALK_DEPTH = 8

function sha256(data: string | Uint8Array): string {
  return createHash("sha256").update(data).digest("hex")
}

// relative is a file's path from `root`, its separators the ones a project-relative path takes.
function relative(file: string, root: string): string {
  return file.startsWith(root) ? file.slice(root.length + 1).split("\\").join("/") : file.split("\\").join("/")
}

// filesBelow is every file below a directory, by name order, down to the depth an install writes at. A
// directory link is not entered, so the walk cannot leave the harness directory or cycle; a file link is
// followed, and hashed as the file it points at, as the Python's walk does.
function filesBelow(directory: string): string[] {
  const found: string[] = []
  const walk = (current: string, depth: number): void => {
    if (depth > WALK_DEPTH) return
    let entries
    try {
      entries = readdirSync(current, { withFileTypes: true })
    } catch {
      return
    }
    for (const entry of entries.sort((left, right) => (left.name < right.name ? -1 : left.name > right.name ? 1 : 0))) {
      const path = join(current, entry.name)
      // A directory link is never entered: only a file link is followed, to the file it points at.
      if (entry.isSymbolicLink()) {
        try {
          if (statSync(path).isFile()) found.push(path)
        } catch {
          continue
        }
      } else if (entry.isDirectory()) walk(path, depth + 1)
      else if (entry.isFile()) found.push(path)
    }
  }
  walk(directory, 0)
  return found
}

// isInstalled is the Python's `is_installed`: a rendered definition's banner on one of the file's first
// two lines, the installed banner on one of its first ten, or a harness-rendered file's ownership marker
// anywhere in its content. A file that cannot be read is not installed.
function isInstalled(file: string): boolean {
  let text: string
  try {
    text = readFileSync(file, "utf8")
  } catch {
    return false
  }
  const lines = text.split("\n")
  if (lines.slice(0, GENERATED_BANNER_HEAD).some((line) => line.includes(GENERATED_BANNER))) return true
  if (lines.slice(0, INSTALLED_BANNER_LINES).some((line) => INSTALLED_BANNER.test(line))) return true
  return OWNERSHIP_MARKERS.some((marker) => text.includes(marker))
}

// isRedirect is the Python's `is_redirect`: the file's only non-blank line is `@<path>`, naming another
// file and carrying no directive of its own.
function isRedirect(text: string): boolean {
  const lines = text.split("\n").map((line) => line.trim()).filter(Boolean)
  return lines.length === 1 && lines[0].startsWith(REDIRECT_PREFIX) && lines[0].length > REDIRECT_PREFIX.length
}

function planTitle(root: string): string | null {
  for (const name of [PLAN_FILE, DICED_PLAN_FILE]) {
    let text: string
    try {
      text = readFileSync(join(root, name), "utf8")
    } catch {
      continue
    }
    const heading = text.split("\n").find((line) => line.startsWith("# "))
    if (heading !== undefined) return heading.slice(2).trim() || null
  }
  return null
}

// canonical is the bytes a digest is hashed through: compact JSON, its non-ASCII text as UTF-8 bytes and
// its separators as the two ASCII characters. `JSON.stringify` writes text outside ASCII as it stands and
// escapes the lone surrogate that makes a path no UTF-8 text, as Python's `ensure_ascii=False` does.
function canonical(value: unknown): Uint8Array {
  return new Uint8Array(Buffer.from(compact(value), "utf8"))
}

// readStamp computes the stamp from the directives standing at `root` now, and returns the digest's
// per-file digests beside it, which its manifest records.
function readStamp(root: string): [Stamp, [string, string][]] {
  const pairs: [string, string][] = []
  for (const name of HARNESS_DIRS) {
    for (const file of filesBelow(join(root, name))) {
      if (!isInstalled(file)) continue
      pairs.push([relative(file, root), sha256(readFileSync(file))])
    }
  }
  const agentsFile = join(root, AGENTS_FILE)
  if (existsSync(agentsFile) && statSync(agentsFile).isFile()) {
    const agentsBytes = readFileSync(agentsFile)
    if (!isRedirect(agentsBytes.toString("utf8"))) {
      pairs.push([AGENTS_FILE.split("\\").join("/"), sha256(agentsBytes)])
    }
  }
  const sorted = pairs.sort(([left], [right]) => (left < right ? -1 : left > right ? 1 : 0))
  return [
    { plan: planTitle(root), directives: sorted.length ? sha256(canonical(sorted)) : null },
    sorted,
  ]
}

// storeStamp is the stamp a session's store already holds, read off the record the store's earliest `at`
// names that carries one, as the Python capture reads it: what the process did not write, a session's
// store written before it started, or by a capture this one does not see. The read starts at the store's
// beginning, where its earliest records sit, and holds its first `STORE_HEAD_BYTES`: a window ended with
// no stamped record in it answers `null`, a store written before the stamp and never one to stamp fresh
// beside its records.
function storeStamp(root: string, session: string): Stamp | null {
  let text: string
  try {
    const handle = openSync(sessionFile(root, session), "r")
    try {
      const size = fstatSync(handle).size
      const length = Math.min(size, STORE_HEAD_BYTES)
      const buffer = Buffer.alloc(length)
      readSync(handle, buffer, 0, length, 0)
      text = buffer.toString("utf8")
    } finally {
      closeSync(handle)
    }
  } catch {
    return null
  }
  let earliest: Record<string, unknown> | null = null
  for (const [read, line] of text.split("\n").entries()) {
    if (read >= STORE_HEAD_RECORDS) break
    let record: unknown
    try {
      record = JSON.parse(line)
    } catch {
      continue
    }
    if (!isRecord(record) || typeof record.at !== "string" || !("plan" in record || "directives" in record)) continue
    if (earliest === null || record.at < String(earliest.at)) earliest = record
  }
  if (earliest === null) return null
  return {
    plan: typeof earliest.plan === "string" ? earliest.plan : null,
    directives: typeof earliest.directives === "string" ? earliest.directives : null,
  }
}

// The record a follow-up's return writes: the child's next run's opening, an event and no tool, its
// `session` the child's id, as the idle record is. `devpro/profiler/read.py` matches the name as it
// matches the idle's.
const RESUME = "resume"

// The header line a dispatched brief opens with: the brief's first line holding a non-whitespace
// character, trimmed, reading `devpro-dispatch:`, optional whitespace, and the target as one word with
// nothing after it. `devpro/profiler/capture.py` carries the same pattern.
const DISPATCH_HEADER = /^devpro-dispatch:\s*(\S+)$/
// The word a first line opens with where it was meant as a header line, matched or not.
const HEADER_WORD = "devpro-dispatch"
// The dispatch header line's targets that name no package, so no note is written for them,
// `devpro/profiler/read.py`'s WHOLE_DOCUMENTS mirrored here. The gate passes them as they stand.
const WHOLE_DOCUMENTS = ["design", "plan", "no-doc-or-ticket"]

// planTarget is the target a dispatched brief's header line names — a package id, or `design`, `plan`
// or `no-doc-or-ticket` for a dispatch attending no row — and `null` where the brief's first non-blank
// line is no such line. Every target the line names is recorded, the whole-document ones included:
// no verb runs for those, so the record is their only carrier, and the board derives the Design and
// Drafted column headers' dots from it. The brief is read to that line and no further.
function planTarget(input: Record<string, unknown>): string | null {
  const line = firstLine(textFrom(input.prompt))
  return (line === "" ? undefined : DISPATCH_HEADER.exec(line)?.[1]) ?? null
}

// The gate's trigger is the plan under way, which stands at `PLAN_FILE` or `DICED_PLAN_FILE` — the pair
// the stamp's title already reads, and the same two `devpro/profiler/directives.py`'s PLAN_FILES and
// `devpro/doccheck/planform.py`'s `active_document` name. (The state-table reminder's file-or-directory
// test beside them is looser: it asks whether the plan stands at all, never which file to read.)
// The status document the active plan is read by, `planform.py`'s `plan_status`: `ACTIVE_PLAN_STATUS.md`
// at the root, whether the plan is named or found. It is a file and never a tree.
const STATUS_DOCUMENT = "ACTIVE_PLAN_STATUS.md"

// The cells of a markdown table row, trimmed. A line that is no table row answers none: the status
// document holds prose and headings beside its table.
function cells(line: string): string[] | null {
  const text = line.trim()
  if (!text.startsWith("|") || !text.endsWith("|") || text.length < 2) return null
  return text.slice(1, -1).split("|").map((cell) => cell.trim())
}

// The targets the status document's table names in its first cell, the cell the board reads a package
// by: every row but its header and the dashes under it. A targeted scan, not a table parser — a row's
// remaining cells may be anything, and a line outside the table is none.
function packageIds(status: string): string[] {
  const ids: string[] = []
  for (const line of status.split(/\r?\n/)) {
    const row = cells(line)
    const target = row?.[0]
    // The header row's word and the dashes under it are no package's ID; the table's later rows are.
    if (row === null || target === undefined || target === "" || target === "Package" || /^[-: ]+$/.test(target)) continue
    ids.push(target)
  }
  return ids
}

// The dispatch the gate refused, as the call's own error: what was missing, the accepted form and the
// valid targets — the draft, error check and revise loop the dispatcher works.
export class DispatchRefusal extends Error {}

// dispatchCheck is the gate's judgment of a dispatched brief while the plan under way exists: the first
// non-blank line's target where it names one the plan's table holds or one of the whole documents, and
// the refusal otherwise. It reads the brief to that line and no further. Exported for the capture's bun
// tests, which stage a project root and call it directly; the hook is otherwise its only caller.
export function dispatchCheck(root: string, brief: unknown): string {
  const line = firstLine(textFrom(brief))
  const target = line === "" ? undefined : DISPATCH_HEADER.exec(line)?.[1]
  const status = join(root, STATUS_DOCUMENT)
  let ids: string[] | null = null
  try {
    ids = packageIds(readFileSync(status, "utf8"))
  } catch {
    ids = existsSync(status) ? null : []
  }
  const valid = [...WHOLE_DOCUMENTS, ...(ids ?? [])].join(", ")
  const accepted = `accepted form: \`${HEADER_WORD}: <target>\` as the brief's first non-blank line, \`<target>\` one of ${valid}`
  if (target === undefined) {
    const missing = line.startsWith(HEADER_WORD)
      ? `the brief's first non-blank line opens with the header word but is no header line: ${clip(line, ARGS_LIMIT)}`
      : `the brief carries no header line: its first non-blank line is ${clip(line, ARGS_LIMIT)}`
    throw new DispatchRefusal(`refused: ${missing}. ${accepted}.`)
  }
  if (WHOLE_DOCUMENTS.includes(target) || ids?.includes(target)) return target
  const missing =
    ids === null
      ? `the status document ${status} cannot be read`
      : ids.length === 0 && !existsSync(status)
        ? `the status document ${status} does not exist`
        : `no row of ${STATUS_DOCUMENT} names the target ${target}`
  throw new DispatchRefusal(`refused: ${missing}. ${accepted}.`)
}

// What a dispatch's note is written from: the target and the child the record write read off the call,
// and the brief's first non-blank line, kept to name a header line that did not parse.
type Note = { target: string | null; child: string; line: string }

// writeNote adds the dispatched child's id to the row of the package the brief's header line names,
// through the `edit-plan-ticket` verb, run in the project root as an awaited child process. A refusal or
// a failed run is named on stderr with its reason and raises nothing, the note left absent; a first line
// opening with the header's word that is no header line is named too, the dispatch left unjoined.
async function writeNote(root: string, note: Note): Promise<void> {
  const { target, child, line } = note
  if (target === null) {
    if (line.startsWith(HEADER_WORD)) log(`no header line, so no note for ${child}: ${line}`)
    return
  }
  if (WHOLE_DOCUMENTS.includes(target)) return
  try {
    await execFileAsync("bash", [WRAPPER, "edit-plan-ticket", target, `--add-agent-id=${child}`], {
      cwd: root,
      timeout: NOTE_TIMEOUT_MS,
    })
  } catch (err) {
    const reason = isRecord(err) && typeof err.stderr === "string" ? err.stderr.trim() : ""
    log(`cannot write the note for ${target} ${child}: ${reason || String(err)}`)
  }
}

// The record the capture writes where the idle's own session has a child acknowledged, its store holds
// records, and the idle's `background` array does not name it: the dispatch's close, an event and no
// tool, its `session` the child's id, as the resume record is. `devpro/profiler/read.py` matches the name.
const ENDED = "ended"

// The record the resolver writes into a child's store it finds running while the host's held list omits
// it: a close, an event and no tool, its `at` the comparison's moment — an outer bound on the end and
// never the end itself. `devpro/profiler/read.py` matches the name.
const DISCOVERED = "discovered"

// `discovered`'s `discovery` field, the bracket class the record carries: the true end lies between the
// child's last record and this one, as wide as the child's unrecorded quiet where the host no longer held
// it. The resolver writes only the `post-hoc` bracket; `in-session` is the reconciliation's.
const POST_HOC = "post-hoc"

// The lifecycle record the idle hook writes, and the one the close-set reads as an episode's end.
const IDLE = "experimental.idle"

// How often the resolver scans the stores: the bound on how long a ghost stands on the board.
const RESOLVE_MS = 30_000

// How long a child acknowledged with no store at all stays out of the zombie set: a store's first
// record stands seconds to minutes behind the launch, so a spawn still starting writes none. Past it,
// measured from the acknowledgment's `at`, the child is the resolver's zombie — a spawn refused or
// killed before its first record leaves its card standing with nothing else to close it.
const START_GRACE_MS = 300_000

// What the resolver takes from a store file: the acknowledgments it holds, their `child_agent_id` and
// `at`, and whether its own run is open — taken at the stat digest it was read at, and read again only
// once that digest moves.
type StoreRead = { digest: string; acknowledgments: Record<string, unknown>[]; running: boolean }
let storeReads = new Map<string, StoreRead>()

function storeRead(file: string, digest: string): StoreRead {
  const records = readStore(file)
  return {
    digest,
    acknowledgments: records
      .filter((record) => textFrom(record.child_agent_id) !== "")
      .map((record) => ({ child_agent_id: record.child_agent_id, at: record.at })),
    running: open(records),
  }
}

// now is the moment a record's `at` is stamped at.
const now = (): number => Date.now()

// resolveDiscovers writes a discovery event into every child that is acknowledged and no close ends, and
// whose id the host's held list omits, and answers the ids written — none where the list holds every
// child, or none where it cannot be read: a list nobody read discovers nothing, and names no bracket
// class either. The candidates come from two sources: the stores an acknowledgment record names, read
// from records — a dispatching session's own store is no child's, one already closed writes no second
// close — and, beside the file scan, the `child_agent_id` every store's `Agent` call record names, so
// a child whose store does not exist yet enters the pass too. A store-less child is no candidate while
// it may still be starting — its record's `at` within `START_GRACE_MS` of this tick's `now()` — and is
// one past that: a spawn refused or killed before its first record writes nothing any close could ride
// on, so its discovery creates the store its id names. The scan is stateless — a zombie stays
// discoverable until a close reaches it, whichever process wrote the record — and the candidates are the
// running, acknowledged stores each tick: a discovered store's own close keeps it out, and one whose
// discovery append failed is a candidate again. A store closed since it was last read is re-read —
// its close moved the digest — and `open()` finds it closed. A tick with
// nothing to decide reads no held list. `setup` runs this once before the timer's registration and the
// timer thereafter, its callback being this function: a direct call is one tick observed.
export async function resolveDiscovered(ctx: Context, root: string): Promise<string[]> {
  const store = join(root, TRACE_DIR)
  // The reads the pass decides on, taken together: the stores' files and their records, and the host's
  // held list. A store root with no directory entry to read — no opencode store written under this
  // project yet — still leaves the pass its records' source to read, and a root that does not exist
  // offers none.
  let entries: { isFile(): boolean; name: string }[] = []
  try {
    entries = readdirSync(store, { withFileTypes: true })
  } catch {}
  const reads = new Map<string, StoreRead>()
  for (const entry of entries) {
    if (!entry.isFile() || !entry.name.endsWith(".jsonl")) continue
    const file = join(store, entry.name)
    // An append moves the size or the modification time — and a known file's modification time may be
    // one the file system left where it was, so the size stands beside it. The stat comes before the
    // read: an append between the two then leaves a read newer than its digest, which the next tick
    // reads again, never one older.
    let stat: { mtimeMs: number; size: number }
    try {
      stat = statSync(file)
    } catch {
      continue
    }
    const at = `${stat.mtimeMs}\0${stat.size}`
    const known = storeReads.get(file)
    reads.set(file, known?.digest === at ? known : storeRead(file, at))
  }
  storeReads = reads
  const lines = [...reads.values()].flatMap((read) => read.acknowledgments)
  const candidates = [...reads.keys()].filter(
    (file) => reads.get(file)?.running === true && acknowledged(lines, basename(file, ".jsonl")),
  )
  const at = now()
  const starting = staleDispatches(root, lines, at)
  // Nothing to decide reads no held list.
  if (candidates.length === 0 && starting.length === 0) return []
  // The held list is read once for the pass: it decides both which candidates are zombies and the class
  // each discovery carries, and a list that cannot be read discovers nothing.
  const held = await sessionsHeld(ctx)
  if (held === null) {
    debug({ probe: "resolveDiscovered", result: "no-pass", why: "list-unread" })
    return []
  }
  const zombies = candidates.filter((file) => !held.has(basename(file, ".jsonl")))
  // The ids, not counts: an append that throws silently leaves a discovery in no store, so counts that
  // agree say nothing of which child was decided, and the ids are what a post-install reading reads.
  const childOf = (file: string) => basename(file, ".jsonl")
  const unstarted = starting.filter((child) => !held.has(child))
  if (candidates.length > 0 || unstarted.length > 0) {
    debug({
      probe: "resolveDiscovered",
      result: "pass",
      candidates: candidates.map(childOf),
      zombies: zombies.map(childOf),
      unstarted,
    })
  }
  const written: string[] = []
  for (const file of zombies) {
    const child = basename(file, ".jsonl")
    const record = {
      v: SCHEMA_VERSION,
      harness: "opencode",
      session: child,
      event: DISCOVERED,
      discovery: POST_HOC,
      at: new Date(at).toISOString(),
    }
    silently(() => append(root, child, record))
    written.push(child)
  }
  // The store-less children: the discovery's write creates the store its id names, and its record is
  // the file's first — the store's read finds that close, so the next tick writes no second.
  for (const child of unstarted) {
    const record = {
      v: SCHEMA_VERSION,
      harness: "opencode",
      session: child,
      event: DISCOVERED,
      discovery: POST_HOC,
      at: new Date(at).toISOString(),
    }
    silently(() => append(root, child, record))
    written.push(child)
  }
  return written
}

// staleDispatches is the children the stores' dispatch records name, whose store does not exist and
// whose acknowledgment's `at` stands more than `START_GRACE_MS` behind the tick's `at` — the spawns that
// never ran, refused or killed before their first record, and zombies where the held list omits them. A child the
// dispatch records name and a store file holds is the file scan's candidate, never this one's, so a
// started child is discovered at the scan and the two sources write one close for one child — a
// discovery's store created here is a store file on the next tick. A child whose acknowledgment names
// no moment, or one whose `at` does not read as one, is within a grace it cannot be measured against.
// The order is the stores' and the records' read order, so a pass's ids hold steady.
function staleDispatches(root: string, records: Record<string, unknown>[], at: number): string[] {
  const stale: string[] = []
  for (const [child, record] of dispatchedChildren(records)) {
    if (existsSync(sessionFile(root, child))) continue
    const launched = Date.parse(textFrom(record.at))
    if (!Number.isNaN(launched) && at - launched > START_GRACE_MS) stale.push(child)
  }
  return stale
}

// dispatchedChildren is every child the pass's stores acknowledge, keyed to its acknowledgment: the
// `Agent` call record's `child_agent_id`, as `acknowledged` reads it and `devpro/profiler/read.py` reads
// the dispatch's. A child acknowledged more than once — a follow-up's reopening — keeps its earliest
// `at`, so the grace is measured from the launch that opened the run, and a record naming no moment
// never stands earlier than one that does.
function dispatchedChildren(records: Record<string, unknown>[]): Map<string, Record<string, unknown>> {
  const children = new Map<string, Record<string, unknown>>()
  for (const record of records) {
    const child = typeof record.child_agent_id === "string" ? record.child_agent_id : ""
    if (!child) continue
    const held = children.get(child)
    if (held === undefined || earlier(record.at, held.at)) children.set(child, record)
  }
  return children
}

// earlier is whether one record's `at` stands before another's: a record naming no moment never stands
// earlier, so the first acknowledgment read keeps the child.
function earlier(at: unknown, than: unknown): boolean {
  const moment = Date.parse(textFrom(at))
  const other = Date.parse(textFrom(than))
  return !Number.isNaN(moment) && !Number.isNaN(other) && moment < other
}

// completedResult is the value a call carries: its result where it completed, and nothing where it
// failed — a failed call carries the error instead.
function completedResult(call: Finished): unknown {
  return call.status === "completed" ? call.result : undefined
}

// resumed is the child a call resumed: a subagent call's child whose id already names records in the
// stores. Those records are a store of the child's own, and the check is that file's being there — the
// records are never read. A child's store is written from its first call on, so a child holding one has
// run and a return naming it is a follow-up's, not a new dispatch; a child with no store file is a first
// dispatch, which the stores cannot hold yet.
function resumed(root: string, tool: string, dispatcher: string, result: unknown): string | undefined {
  if (!(tool in SUBAGENT_TOOLS)) return undefined
  const child = childSessionOf(result, dispatcher)
  return child !== undefined && existsSync(sessionFile(root, child)) ? child : undefined
}

// writeManifest is the Python's `write_manifest`: the digest's manifest, holding its per-file digests,
// recomputed from the files as they stand — a manifest written here may postdate the digest it is keyed
// by and name files that have moved since. A digest copied off a store has no file list to recompute.
function writeManifest(root: string, stamp: Stamp, pairs: [string, string][]): void {
  if (stamp.directives === null || pairs.length === 0) return
  const directory = join(root, ".devpro-temp", ".profiler-directives")
  const file = join(directory, `${stamp.directives}.json`)
  mkdirSync(directory, { recursive: true })
  writeFileSync(file, compact(Object.fromEntries(pairs)) + "\n", "utf8")
}

// sessionStamp is the stamp a record for `session` carries: the session's own where this process stamped
// it, else the store's, else the state at `root` now — taken once per session, as the Python capture takes
// it on the session's first record. A store holding records and no stamp was written before the stamp:
// its stamp is the absent rendering, never a fresh one written beside its records. The stamp's manifest is
// written on every path, from the per-file digests recomputed from the files as they stand, so a digest
// copied off a store whose manifest is gone gains one; that manifest may postdate the digest it is keyed
// by. The copy leaves the store's fields as the store stated them; only when the store holds no record is
// the fresh stamp the one taken.
function sessionStamp(root: string, session: string): Stamp {
  const held = stampOf.get(session)
  if (held !== undefined) return held
  const stored = storeStamp(root, session)
  const [fresh, pairs] = readStamp(root)
  writeManifest(root, fresh, pairs)
  let taken: Stamp
  if (stored !== null) {
    taken = stored
  } else if (existsSync(sessionFile(root, session))) {
    taken = UNSTAMPED
  } else {
    taken = fresh
  }
  stampOf.set(session, taken)
  return taken
}

// The stamp of a session whose store holds records and no stamp: each field's absent rendering.
const UNSTAMPED: Stamp = { plan: null, directives: null }

// ---------- the capture ----------

// The start of every call in flight, by its pairing key. One plugin module serves one session's
// hooks per opencode process, but a key is only unique within a call, so the session id joins it.
// A call whose `execute.after` never fires — denied, interrupted, or a plugin's failing before-hook —
// leaves its key behind, so the map is bounded: a session's keys go at its idle, and the oldest goes
// once MAX_STARTED is held.
const started = new Map<string, number>()

function keyOf(call: Started): string {
  return `${String(call.sessionID)}.${String(call.id)}`
}

function boundStarted(): void {
  for (const key of started.keys()) {
    if (started.size <= MAX_STARTED) return
    started.delete(key)
  }
}

// TORN_TAIL_BYTES bounds the read that finds a torn tail: a record is at most LINE_LIMIT bytes, so a
// longer read cannot change what the last line is.
const TORN_TAIL_BYTES = 64 * 1024

// dropTornTail refuses to append onto a line a killed process left unusable, which would fuse two
// records and lose both. The file is read from its tail, not whole: an append happens on every call.
// The torn line moves aside and the file keeps the lines before it, or nothing at all happens where the
// file ends clean. The devpro profiler has no such repair — it tolerates a torn line on read, and nothing repairs a
// claude store on write.
function dropTornTail(file: string): void {
  let handle: number
  try {
    handle = openSync(file, "r")
  } catch {
    return
  }
  try {
    const size = fstatSync(handle).size
    if (size === 0) return
    const length = Math.min(size, TORN_TAIL_BYTES)
    const buffer = Buffer.alloc(length)
    readSync(handle, buffer, 0, length, size - length)
    // The last newline is found in the bytes, not in a decoded string: a character index in a multibyte
    // tail is not a byte offset.
    const last = buffer.lastIndexOf(0x0a)
    const boundary = last >= 0 ? size - length + last + 1 : 0
    if (boundary === size) return
    if (boundary === 0) renameSync(file, `${file}.torn-${Date.now()}`)
    else truncateSync(file, boundary)
  } finally {
    closeSync(handle)
  }
}

// append writes one record as one line: one small append per record keeps concurrent hooks from
// interleaving.
function append(root: string, session: unknown, record: Record<string, unknown>): void {
  if (session === undefined || session === null || session === "") return
  const file = sessionFile(root, String(session))
  mkdirSync(dirname(file), { recursive: true })
  dropTornTail(file)
  appendFileSync(file, serialize(record) + "\n", "utf8")
}

// recordFinished appends a finished call's record and answers the note a dispatch's record calls for:
// none for a call that dispatched no child, or one the capture does not record.
function recordFinished(root: string, call: Finished): Note | undefined {
  if (REMARKS.has(call.tool)) return undefined
  const key = keyOf(call)
  const end = Date.now()
  // A call with no start recorded — one already running when the plugin loaded — is timed as its
  // end alone rather than left out.
  const start = started.get(key) ?? end
  started.delete(key)
  const input = isRecord(call.input) ? call.input : {}
  const line = firstLine(textFrom(input.prompt))
  // A follow-up to a dispatched child reopens that dispatch rather than opening another: the
  // return writes the child's next run's opening, into the store the child's id names, and no
  // dispatch record beside the first.
  const child = resumed(root, call.tool, call.sessionID, completedResult(call))
  if (child !== undefined) {
    append(
      root,
      child,
      eventRecord(
        child,
        RESUME,
        end,
        {
          background: null,
          agent_type: models.get(child)?.agent ?? null,
          model: models.get(child)?.model ?? null,
        },
        sessionStamp(root, child),
      ),
    )
    return { target: planTarget(input), child, line }
  }
  const record = callRecord(call, start, end, sessionStamp(root, String(call.sessionID)))
  append(root, call.sessionID, record)
  return record.child_agent_id === null ? undefined : { target: record.plan_target, child: record.child_agent_id, line }
}

// silently runs a capture step: a capture that fails raises nothing out of the hook it runs in.
function silently(step: () => void): void {
  try {
    step()
  } catch {}
}

export default Plugin.define({
  id: pluginId(),
  async setup(ctx: Context) {
    // The opened directory is not the project root: the store sits at the checkout root.
    const root = ctx.location.project.directory
    debugSink = join(root, DEBUG_FILE)
    // The working example's calibration: the TUI plugin reads `data.session.list` and
    // `data.session.status(id)` — a per-session running verdict — from a client-side context. What
    // the server-side context exposes decides whether the resolver can read the same verdict.
    const domains = Object.keys(ctx ?? {})
    const data = (ctx as unknown as Record<string, unknown>).data
    debug({
      probe: "setup",
      domains,
      dataKeys: data && typeof data === "object" ? Object.keys(data) : null,
      dataSessionKeys:
        data && typeof data === "object" && (data as Record<string, unknown>).session
          ? Object.keys((data as Record<string, unknown>).session as object)
          : null,
    })
    // The zombie resolver: the capture's second writing mechanism, for a child the idle reconciliation
    // never reached. The first pass runs here, unawaited — the host's startup must not block on a scan —
    // and the interval carries it on; the overlap is safe: the first pass writes a `DISCOVERED` close
    // into each store it discovers, and the append moves the store's stat digest, so the first tick
    // re-reads it and `open()` finds the run already closed. A store either pass has closed is no
    // candidate. The
    // timer is unref'd, so the plugin holds no host process open, and a scan that raises drops away as a
    // capture's step does, the next tick reading again.
    void resolveDiscovered(ctx, root).catch((error) => debug({ probe: "tick", error: String(error) }))
    setInterval(() => {
      void resolveDiscovered(ctx, root).catch((error) => debug({ probe: "tick", error: String(error) }))
    }, RESOLVE_MS).unref()
    // The gate's judgment runs bare, outside `silently`'s step: a throw inside that step is swallowed,
    // so a gate left in it would never refuse. A refused call throws before its start is stamped — the
    // call never runs, so no start stands to be paired. The trigger is the plan under way's existence,
    // read here as `directives.py` reads it; where it does not exist, nothing is judged. A pass, or a call
    // that is no dispatch, is then stamped as before, its own step still swallowing its failures.
    await ctx.tool.hook("execute.before", (call) => {
      // A brief the host sent as no object carries no header line, which the gate refuses as any other.
      if (call.tool in SUBAGENT_TOOLS && (existsSync(join(root, PLAN_FILE)) || existsSync(join(root, DICED_PLAN_FILE)))) {
        dispatchCheck(root, isRecord(call.input) ? call.input.prompt : undefined)
      }
      silently(() => {
        if (REMARKS.has(call.tool)) return
        started.set(keyOf(call), Date.now())
        boundStarted()
      })
    })
    // The record is appended before the note's run starts: the verb validates the child by it. The run
    // is awaited outside the record's step, so the host's thread is not held while it runs.
    await ctx.tool.hook("execute.after", async (call) => {
      let note: Note | undefined
      try {
        note = recordFinished(root, call)
      } catch {}
      if (note !== undefined) await writeNote(root, note)
    })
    // The model a request goes to, as the ref's `providerID/id`, and the agent it runs as: the last
    // one a session reports before the calls that turn makes. The hook is not on any surface the
    // capture's floor guarantees, so a host offering none fails this registration, and `silently` keeps
    // it from raising out of `setup`: there the map stays empty and every record names no model.
    silently(() => {
      void ctx.session.hook("model.request", (request) => {
        silently(() => {
          // A title's, a compaction's or a generate call is the host's own: it names no turn's model
          // or agent. The turn's model request — the one the calls after it run on — is `primary`.
          if (request.kind !== "primary") return
          const model = request.model ? clip(`${request.model.providerID}/${request.model.id}`, NAME_LIMIT) : null
          if (model === null) return
          // Bounded as `started` is: a live session's entry is replaced, and the oldest goes once the map
          // holds as many as a start may.
          const oldest = models.keys().next().value
          if (oldest !== undefined && models.size >= MAX_STARTED && !models.has(request.sessionID)) models.delete(oldest)
          const agent = textFrom(request.agent)
          models.set(request.sessionID, { model, agent: agent ? clip(mask(agent), NAME_LIMIT) : null })
        })
      })
    })
    // The idle record is the join's end signal for a dispatch's child: stamped with what the child's
    // last primary request named and with how much work the host still held. An idle that still holds any
    // is no episode's end: it keeps the session's entry, since only the idle with none means the turn's
    // model has stopped issuing requests.
    await ctx.session.hook("experimental.idle", (idle) => {
      silently(() => {
        void reconcileIdle(ctx, root, idle)
      })
    })
  },
})

// reconcileIdle writes the idle record and the closes the idle's array names. The host's idle admission
// awaits the hook's return, and a status read awaited inside it would hold the session's own
// continuation open, so the hook starts this and returns; a failure raises out of neither.
//
// The closes are the session's own children the idle's `background` array does not name. The array is
// the idling session's account of the background work it still holds, each item naming a session — a
// `subagent` item the child session it runs, the others the session that owns it — so a child the
// session acknowledged, whose store holds records and which an `ENDED` record has not closed, has ended
// where the array omits it, and the capture writes the `ENDED` record into the store that id names at
// the idle's own moment. The close set is the session's own acknowledged children: a child of a child
// is outside its reach. A child acknowledged and not yet started holds no store and is never closed
// this way; one already closed is no candidate — a close the close-set's idles count among them — so
// the rule is idempotent across the idles that re-observe it. An idle carrying no `background` array
// closes nothing and stamps `null`; an array's own length is the count stamped, the parent's report of
// its outstanding work.
// Exported for the capture's bun tests, which fire the idle's admission directly: the hook's own
// reconciliation is otherwise unreachable from outside the plugin.
export async function reconcileIdle(ctx: Context, root: string, idle: Idle): Promise<void> {
  try {
    await reconcile(ctx, root, idle)
  } catch (error) {
    // reconcileIdle was the one hook mechanism whose pass and catch both left no testimony; each now
    // writes a sink line, the pass's carrying what it considered and closed, this one the failure it caught.
    debug({ probe: "reconcileIdle", result: "error", error: String(error) })
  }
}

async function reconcile(ctx: Context, root: string, idle: Idle): Promise<void> {
  const session = String(idle.sessionID)
  for (const key of started.keys()) {
    if (key.startsWith(`${session}.`)) started.delete(key)
  }
  const reported = models.get(session)
  const background = Array.isArray(idle.background) ? idle.background : null
  const listed = (background ?? []).map(backgroundSession).filter((child): child is string => child !== undefined)
  if (background?.length === 0) models.delete(session)
  const dispatched = readStore(sessionFile(root, session))
    .map((record) => textFrom(record.child_agent_id))
    .filter((child) => child !== "")
  const candidates = [...new Set(dispatched)].filter((child) => open(readStore(sessionFile(root, child))))
  // An idle carrying no array closes nothing — its absence is not the array's emptiness — and the record
  // it writes stamps `null`.
  const closed = background === null ? [] : candidates.filter((child) => !listed.includes(child))
  const at = Date.now()
  for (const child of closed) {
    append(
      root,
      child,
      eventRecord(child, ENDED, at, { background: null, agent_type: null, model: null }, sessionStamp(root, child)),
    )
  }
  append(
    root,
    idle.sessionID,
    // An array's length is reported; an idle carrying none, as `null` — the field is on the record either
    // way, and the join reads a count's zero and a `null` alike.
    eventRecord(
      idle.sessionID,
      IDLE,
      at,
      {
        background: background?.length ?? null,
        agent_type: reported?.agent ?? null,
        model: reported?.model ?? null,
      },
      sessionStamp(root, session),
    ),
  )
  // The pass's testimony, its own sink line like the resolver's: the children it considered for a close,
  // the closes it wrote, and the array's own length — `null` where the idle carried none.
  debug({ probe: "reconcileIdle", result: "pass", candidates, closed, background: background?.length ?? null })
}

// backgroundSession is the session an item of an idle's `background` array names, as the hook's own
// declaration gives it: the session that owns the job, or — a subagent's — the session it runs.
function backgroundSession(item: unknown): string | undefined {
  if (!isRecord(item)) return undefined
  return textFrom(item.childSessionID) || textFrom(item.sessionID) || undefined
}

// readStore is a session's store as its records stand, a torn line skipped: the reconciliation decides
// on the same lines the file holds, without a second parse of what it wrote.
function readStore(file: string): Record<string, unknown>[] {
  let text: string
  try {
    text = readFileSync(file, "utf8")
  } catch {
    return []
  }
  const records: Record<string, unknown>[] = []
  for (const line of text.split("\n")) {
    try {
      const record: unknown = JSON.parse(line)
      if (isRecord(record)) records.push(record)
    } catch {
      continue
    }
  }
  return records
}

// open is whether a store's records hold a run no close has ended. A child with no records was
// acknowledged and never started — the absence of a session that has written nothing is no end, and the
// resolver's `staleDispatches` is where such a child is decided, past its grace. A close after the
// store's latest resume ends it and no second close is written, so the rule is idempotent across the
// idles that re-observe it; a resume the capture wrote after a close reopens the run, as
// `devpro/profiler/read.py` reads the reopen.
function open(records: Record<string, unknown>[]): boolean {
  const last = records.reduce((at, record, index) => (isClose(record, index, records) ? index : at), -1)
  const resumed = records.reduce((at, record, index) => (record.event === RESUME ? index : at), -1)
  return records.length > 0 && (last === -1 || resumed > last)
}

// acknowledged is whether the root's stores hold an acknowledgment record naming a store's id: the
// children a dispatching session dispatched, read from records as `devpro/profiler/read.py` reads the
// dispatch's — `child_agent_id`, under opencode the child's session id and so its store's name. The
// records are the pass's own read of the root's stores.
function acknowledged(records: Record<string, unknown>[], id: string): boolean {
  return records.some((record) => record.child_agent_id === id)
}

// isClose is the record that closes the run its store holds, as `devpro/profiler/read.py`'s close-set
// reads one: the close this file writes, the resolver's, an idle with no background work listed — the
// episode's end — and a store's last record when it is an idle, which ends the run whatever that idle
// listed. A resume after the close reopens the run, `open`'s rule.
function isClose(record: Record<string, unknown>, index: number, records: Record<string, unknown>[]): boolean {
  // ENDED and DISCOVERED both close the run: an `ENDED` the reconciliation wrote, or a `DISCOVERED`
  // the resolver wrote. A store carrying one is no candidate after — `open` finds the run already
  // ended, so the reconciliation writes no second close over a discovered store, and the resolver
  // re-discovers it no more.
  if (record.event === ENDED || record.event === DISCOVERED) return true
  if (record.event !== IDLE) return false
  return !record.background || index === records.length - 1
}
