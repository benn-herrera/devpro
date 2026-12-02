// The shipped `profiler.ts`'s dispatch gate refusing one brief, for tests/profiler/test_gate.py.
//
// Usage: bun tests/profiler/profiler_gate_runner.ts
// Stdin: JSON {root, brief}: the project root whose status document the gate reads, and the brief.
// Stdout: the refusal's message. A brief the gate passes fails the run.

import "../opencode_plugin_stub.ts"

const input: { root: string; brief: string } = JSON.parse(await Bun.stdin.text())
const source = new URL("../../devpro/harnesses/resources/opencode/profiler.ts", import.meta.url).pathname
// Imported once the stand-in for `@opencode/plugin` is registered: a static import would resolve first.
const { dispatchCheck, DispatchRefusal }: typeof import("../../devpro/harnesses/resources/opencode/profiler.ts") =
  await import(source)
try {
  const target = dispatchCheck(input.root, input.brief)
  throw new Error(`the gate passed the brief, naming ${target}: no refusal to print`)
} catch (error) {
  if (!(error instanceof DispatchRefusal)) throw error
  console.log(error.message)
}
