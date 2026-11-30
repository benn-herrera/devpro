// !INSTALLED! from devpro/harnesses/resources/opencode/index.ts — do not edit here: request changes from the devpro project; local needs belong in your CONVENTIONS.md.
//
// It is written for opencode: the entry of one plugin the devpro project ships, the
// directory holding this file. Registers the plugin's agents, commands, skills and MCP servers from
// registry.json and the Markdown bodies it lists, re-reads them whenever anything in this directory
// changes, runs the guardrail beside it where one is installed, reminds a parent session to update
// the active plan's status table when it dispatches a subagent and when that subagent's session
// finishes, and re-activates the development skill on the next prompt of a session the host has
// compacted where that session's context held it.
//
// It needs the declarations `package.json` pins: `subagent` returns at once, so `execute.after`'s
// return is the dispatch moment, and the session hooks `prompt` and `compaction` are declared. The
// entry has been observed working from those, and below or above them it may work, your mileage may
// vary.

import { Plugin } from "@opencode/plugin"
import type { SessionRequestMessage } from "@opencode/plugin/promise/session"
import { existsSync, readFileSync, statSync, watch } from "node:fs"
import { readFile } from "node:fs/promises"
import { homedir } from "node:os"
import { basename, dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

// registry.json as devpro's opencode harness renders it. Only that renderer writes it, so it is read
// as this shape without validation.
type Effect = "allow" | "deny"
type Entry = { id: string; file: string; description?: string }
type AgentEntry = Entry & {
  mode: "subagent"
  hidden?: boolean
  model?: { providerID: string; id: string }
  color?: string
  permission?: Record<string, Effect>
}
type Registry = {
  plugin: string
  agents: AgentEntry[]
  commands: Entry[]
  skills: Entry[]
  mcp: Record<string, unknown>
}

// What a registry entry becomes once its body is read: the entry, and the text `readBody` returned.
type Bodied<E extends Entry> = { entry: E; body: string }

const here = dirname(fileURLToPath(import.meta.url))
const registryPath = join(here, "registry.json")
const guardrailPath = join(here, "guardrail.ts")
const profilerPath = join(here, "profiler.ts")
// The wrapper every project install writes, relative to the project root: `Harness.project_wrapper`
// under each harness's plugin directory, `.opencode/plugins/devpro/tools/devpro.sh` for opencode.
// The user-level install's, the same wrapper under the user's opencode directory, is tried where the
// project's is absent.
const WRAPPER = join("tools", "devpro.sh")
const PROJECT_WRAPPER = join(".opencode", "plugins", "devpro", WRAPPER)
const USER_WRAPPER = join(homedir(), ".config", "opencode", "plugins", "devpro", WRAPPER)
// The subprocess's bound: a capture's step runs inside a hook, and a wrapper that never settles must
// not hold it.
const NOTE_TIMEOUT_MS = 10_000

function log(message: string, err?: unknown): void {
  if (err === undefined) {
    console.error(`devpro: plugin ${basename(here)}: ${message}`)
    return
  }
  console.error(`devpro: plugin ${basename(here)}: ${message}:`, err)
}

// stripBanner removes a body's leading comment lines and the blank line after them.
function stripBanner(text: string): string {
  return text.replace(/^(?:<!--.*-->\n)+\n?/, "")
}

// planStanding reports whether the project root holds a plan — the `ACTIVE_PLAN.md` file, or where
// the plan was diced, the `ACTIVE_PLAN/` tree — the reminder's gate. Each is the kind claude's gate
// reads it as: the `.md` name a file, not a directory of that name, the tree a directory.
function planStanding(root: string): boolean {
  const file = join(root, "ACTIVE_PLAN.md")
  const tree = join(root, "ACTIVE_PLAN")
  return (existsSync(file) && statSync(file).isFile()) || (existsSync(tree) && statSync(tree).isDirectory())
}

// Whether a value is a record with string keys: a hook's `input` and `result` are `unknown` in the
// host's declarations.
function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value)
}

const skillName = "devpro-development"

// Whether a compaction request's context still holds a skill's activation. The host records an
// activation as a `SessionMessage.Skill` whose body is a plain `text` field
// (`@opencode/schema/dist/session-message.d.ts:540-554`, no `content` part), but the messages a
// compaction's hook gets are already provider request messages, and no skill message survives into
// them as that kind: the activation arrives as a `skill` tool call and its
// `tool-result`, whose `<skill_content name="…">` header carries the skill's name
// (`.devpro-temp/b2-probe/README.md`).
function holdsInvocation(text: string): boolean {
  return text.includes(skillName)
}

// The texts a compaction request's message holds: each part's `text`, and a tool result's own text
// value, which is where an executed tool's output — the skill's body among them — is carried.
function textOf(message: SessionRequestMessage): string[] {
  return message.content.flatMap((part) => {
    const texts: string[] = []
    if ("text" in part && typeof part.text === "string") texts.push(part.text)
    if ("result" in part) {
      const result = part.result as { type?: unknown; value?: unknown }
      if (result.type === "text" && typeof result.value === "string") texts.push(result.value)
    }
    return texts
  })
}

// The reminder's sentence, byte for byte what claude's state-table-reminder.sh emits, and the gate
// that opens it — the plan file or the diced tree, not a design or nothing — are both held to the
// recorded injections in tests/test_opencode_entry.py. A synthetic message is context, as a hook's
// additionalContext is, so it states the reminder as what it is.
const reminder =
  "Automated reminder: keep the ACTIVE_PLAN state table up to date."

// The header line a dispatched brief opens with, `devpro-dispatch: <target>` on the brief's first line
// holding a non-whitespace character, as [the development skill's Plan status
// section](../../../../../PROJECT_DOCS/SPEC/plan-status-form.md#plan-status-form) states it and as
// `devpro/profiler/capture.py` reads it: a literal on both covers, so `tests/profiler/test_dispatch_note.py`
// holds the two to one text. The capture owns what a target is; this module only asks whether the
// line is there.
const DISPATCH_HEADER = /^devpro-dispatch:\s*(\S+)$/

// headerTarget is the target a brief's header line names, "" where the brief's first non-blank line
// is no such line. The brief is read to that line and no further.
function headerTarget(brief: string): string {
  const line = brief
    .split(/\r?\n/)
    .map((held) => held.trim())
    .find(Boolean)
  return (line === undefined ? undefined : DISPATCH_HEADER.exec(line)?.[1]) ?? ""
}

// The runtime's own subprocess launch, read off the global: the host runs the plugin on bun, a local
// plugin resolves no module but `@opencode/plugin`, and nothing here adds a dependency for a type
// `@types/bun` declares — the shape read is the `spawnSync` the plugin runs under.
const spawn = (globalThis as unknown as {
  Bun: {
    spawnSync(
      command: string[],
      options: { cwd: string; stdin: "ignore"; stdout: "ignore"; stderr: "pipe"; timeout: number },
    ): { exitCode: number; stderr: Uint8Array }
  }
}).Bun

// writeNote adds the dispatched child's identifier to the row of the package the brief's header line
// names, through the `edit-plan-ticket` verb, after the record stands. The wrapper is the project
// install's, else the user-level install's; a project holding neither writes no note. The verb's run
// is a subprocess of the hook: a refusal or a failed run is logged with its reason, raises nothing,
// and leaves the note unwritten — absent, never guessed.
async function writeNote(call: Call, root: string): Promise<void> {
  if (!call.completed) return
  const input: unknown = call.input
  if (!isRecord(input)) return
  const packageId = headerTarget(typeof input.prompt === "string" ? input.prompt : "")
  const child: unknown = call.result
  const id = isRecord(child) && typeof child.sessionID === "string" ? child.sessionID : ""
  // No row answers to `design` or `plan`: they name the whole-document targets, which the capture
  // records and the board reads from the record.
  if (!packageId || packageId === "design" || packageId === "plan" || !id) return
  const wrapper = [join(root, PROJECT_WRAPPER), USER_WRAPPER].find((file) => existsSync(file))
  if (wrapper === undefined) {
    log(`no devpro wrapper to write the note with: ${packageId} ${id}`)
    return
  }
  try {
    // Typed as the run's own: `@types/bun` is not among the `package.json`'s dependencies, and the
    // runner that drives this module is checked against that pin.
    const run = spawn.spawnSync(["bash", wrapper, "edit-plan-ticket", packageId, `--add-agent-id=${id}`], {
      cwd: root,
      stdin: "ignore",
      stdout: "ignore",
      stderr: "pipe",
      timeout: NOTE_TIMEOUT_MS,
    })
    if (run.exitCode !== 0) {
      const reason = new TextDecoder().decode(run.stderr).trim()
      log(`cannot write the note for ${packageId} ${id}: ${reason || `exit ${run.exitCode}`}`)
    }
  } catch (err) {
    log(`cannot write the note for ${packageId} ${id}`, err)
  }
}

async function readRegistry(): Promise<Registry | undefined> {
  try {
    return JSON.parse(await readFile(registryPath, "utf8"))
  } catch (err) {
    log(`cannot read ${registryPath}`, err)
    return undefined
  }
}

function pluginId(): string {
  try {
    return (JSON.parse(readFileSync(registryPath, "utf8")) as Registry).plugin
  } catch {
    return basename(here)
  }
}

async function readBody(file: string): Promise<string | undefined> {
  try {
    return stripBanner(await readFile(join(here, file), "utf8"))
  } catch (err) {
    log(`cannot read ${file}`, err)
    return undefined
  }
}

type Held = {
  agents: Bodied<AgentEntry>[]
  commands: Entry[]
  skills: Bodied<Entry>[]
  mcp: [string, unknown][]
}

// readBodies reads every entry's body, keeping the entries whose body could be read.
const readBodies = async <E extends Entry>(entries: E[]): Promise<Bodied<E>[]> => {
  const read = await Promise.all(entries.map(async (entry) => ({ entry, body: await readBody(entry.file) })))
  return read.filter((bodied): bodied is Bodied<E> => bodied.body !== undefined)
}

// readPlugin reads the registry and the body of every agent and skill it lists, keeping what it could
// read. A command's body is read when the command runs.
async function readPlugin(): Promise<Held> {
  const registry = await readRegistry()
  if (!registry) return { agents: [], commands: [], skills: [], mcp: [] }
  return {
    agents: await readBodies(registry.agents),
    commands: registry.commands,
    skills: await readBodies(registry.skills),
    mcp: Object.entries(registry.mcp),
  }
}

// The plugin context is the host's own, so every use below is checked against the host's published
// declarations, installed at `package.json`'s pin. The opened directory is not the project root: the
// plan stands at the checkout root, which is `project.directory`. A command's body is read when the
// command runs, so
// its invocations and prompts are the host's too.
type Context = Parameters<Parameters<typeof Plugin.define>[0]["setup"]>[0]

// The fields of a hook's event this entry reads: the call's own inputs and the result the child's id
// is read from. `input` is `unknown` in the host's declarations, and `result` is the completed arm's;
// each is narrowed where it is read.
type Call = { tool: string; completed: boolean; sessionID: string; input: unknown; result: unknown }

export default Plugin.define({
  // opencode takes the id before setup runs, so it is read synchronously; setup's read logs a failure.
  id: pluginId(),
  async setup(ctx: Context) {
    // The guardrail stands beside the entry at user level as in a project, and the entry runs it where
    // it is there.
    if (existsSync(guardrailPath)) await (await import(guardrailPath)).default.setup(ctx)
    // Nor does it ship the capture, which writes its records into the project's `.devpro-temp/`.
    if (existsSync(profilerPath)) await (await import(profilerPath)).default.setup(ctx)

    // The reminder is registered on every install: the gate paths at the project root are read when
    // a hook fires, and a project holding none of them pays nothing. An injection is one model call.
    const injectReminder = async (sessionID: string) => {
      if (!planStanding(ctx.location.project.directory)) return
      try {
        await ctx.session.synthetic({
          sessionID,
          text: reminder,
          // A synthetic message steers by default: passed here because the reminder belongs to the
          // execution that just ran, which is where the parent reads it.
          delivery: "steer",
        })
      } catch (err) {
        log(`cannot remind the session ${sessionID}`, err)
      }
    }
    // A subagent call returns as soon as its child session starts — always, from the capture's floor — so a
    // completed one is the dispatch moment, and the call's session is the parent that holds the
    // work; a failed or denied call dispatched nothing.
    await ctx.tool.hook("execute.after", async (call) => {
      if (call.tool !== "subagent" || call.status !== "completed") return
      // This registration runs beside the capture's, which records before either settles, so a note's
      // write awaits its run: the record the verb validates the child by stands ahead of it. The
      // call's fields are read out because the capture's `<"execute.after">` is the declaration's own.
      const { input, result } = call
      await writeNote(
        { tool: call.tool, completed: true, sessionID: call.sessionID, input, result },
        ctx.location.project.directory,
      )
      await injectReminder(call.sessionID)
    })
    // A session that has gone idle is a subagent's completion, and its parent is the one to remind —
    // unless work still runs on it: a shell or a grandchild it launched wakes it and fires this hook
    // again, and that later idle is the completion.
    await ctx.session.hook("experimental.idle", async (idle) => {
      if (idle.background.length > 0) return
      const session = await ctx.session.get({ sessionID: idle.sessionID }).catch((err: unknown) => {
        log(`cannot read the session ${idle.sessionID}`, err)
        return undefined
      })
      if (session?.parentID === undefined) return
      await injectReminder(session.parentID)
    })

    // The development skill's reload. A compaction records the session where the context it is about
    // to replace held the skill, and sets no `result`, so the host still authors the summary. The
    // session's next prompt then carries the skill among its `skills`, the host's own attachment
    // path, so the host activates it with that exchange, its text in the same request. The marker is
    // spent by that prompt, and a second compaction records the session again, so a session compacted
    // twice is reloaded twice.
    const reloaded = new Set<string>()
    await ctx.session.hook("prompt", async (prompt) => {
      if (!reloaded.delete(prompt.sessionID)) return
      // The skill's id is read from the domain as the prompt comes in, never assumed: the domain is
      // where the transform above put the skill, and its entry is the one the host activates.
      const listed = (await ctx.skill.list()).data.find((skill) => String(skill.name) === skillName)
      if (listed === undefined) {
        log(`no skill the plugin lists is named ${skillName}: nothing to activate`)
        return
      }
      // The prompt's own list is kept. The brands the host puts on a skill's id are made from its
      // strings, and no maker stands in the published declarations this file is checked against, so the
      // id the attachment carries is the string the domain lists for the skill.
      const id = String(listed.id)
      const attached = prompt.prompt.skills ?? []
      if (attached.some((skill) => String(skill.id) === id)) return
      prompt.prompt.skills = [...attached, { id } as { id: NonNullable<typeof attached[number]>["id"] }]
    })
    await ctx.session.hook("compaction", (compaction) => {
      if (!compaction.messages.some((message) => textOf(message).some(holdsInvocation))) return
      reloaded.add(compaction.sessionID)
    })

    // Every callback reads `held`, which only setup and the watcher replace: a callback that threw
    // would disable this plugin module's whole registration group.
    let held = await readPlugin()
    await ctx.agent.transform((editor) => {
      for (const { entry, body } of held.agents) {
        editor.update(entry.id, (agent) => {
          agent.system = body
          if (entry.description !== undefined) agent.description = entry.description
          agent.mode = entry.mode
          if (entry.hidden !== undefined) agent.hidden = entry.hidden
          if (entry.model !== undefined) agent.model = entry.model as NonNullable<typeof agent.model>
          if (entry.color !== undefined) agent.color = entry.color
          for (const [key, effect] of Object.entries(entry.permission ?? {})) {
            agent.permissions.push({ action: key, resource: "*", effect })
          }
        })
      }
    })
    await ctx.skill.transform((editor) => {
      for (const { entry, body } of held.skills) {
        // The host brands a skill's id, name and path, and its published declarations export no maker
        // for those brands: the strings handed over are the registry's own.
        editor.add({
          id: entry.id,
          name: entry.id,
          ...(entry.description === undefined ? {} : { description: entry.description }),
          path: join(here, entry.file),
          content: body,
        } as Parameters<typeof editor.add>[0])
      }
    })
    await ctx.command.transform((editor) => {
      for (const entry of held.commands) {
        editor.add({
          name: entry.id,
          ...(entry.description === undefined ? {} : { description: entry.description }),
          async execute(input) {
            const raw = await readFile(join(here, entry.file), "utf8").catch((cause: unknown) => {
              throw new Error(`cannot read ${entry.file}`, { cause })
            })
            const body = stripBanner(raw).trimEnd()
            const text = input.prompt.text.trim()
            await ctx.session.prompt({
              ...input.prompt,
              sessionID: input.sessionID,
              text: text ? `${body}\n\n${text}` : body,
              delivery: input.delivery,
            })
          },
        })
      }
    })
    await ctx.mcp.transform((editor) => {
      for (const [name, config] of held.mcp) {
        // The registry holds each server's config as JSON the harness rendered; the host names the
        // shape a server's config takes, which JSON cannot state.
        editor.set(name, config as Parameters<typeof editor.set>[1])
      }
    })

    // A second transform would register beside the first, so a change re-reads the files and asks
    // opencode to re-run the transforms above. Refreshes run one at a time, so an older read never
    // replaces a newer one.
    let refreshing = Promise.resolve()
    let pending: ReturnType<typeof setTimeout> | undefined
    const refresh = () => {
      refreshing = refreshing
        .then(async () => {
          held = await readPlugin()
          await Promise.all([ctx.agent.reload(), ctx.skill.reload(), ctx.command.reload(), ctx.mcp.reload()])
        })
        .catch((err: unknown) => log("reload failed", err))
    }
    const watcher = watch(here, { recursive: true }, () => {
      clearTimeout(pending)
      pending = setTimeout(refresh, 100)
    })
    watcher.on("error", (err) => log("watch failed", err))

    return async () => {
      clearTimeout(pending)
      watcher.close()
      await refreshing
    }
  },
})
