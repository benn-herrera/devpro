# The skill

`profiler` ships as a rendered skill definition under `devpro/definitions/`, so it
carries the generated banner and the harness's namespace (`devpro:profiler` under claude) and renders
under every harness. Its `Locate the profiler` block states one wrapper as the writer's knowledge —
the project's committed wrapper where `init` rendered the skill, the installation's own where the
install rendered it — and where that file does not stand the skill says the tool is not installed.
Under a0lite the wrapper stands and the plugin entry records the session itself from its first turn
([the a0lite capture](the-a0lite-capture.md#the-a0lite-capture)): the skill says so, names the store
`.devpro-temp/.profiler-a0lite/`, and serves the trace as under the other harnesses. A
user-level install renders the skill too, and writes its own wrapper below the user harness
directory, not at the path the skill names below the repository root, so there it is the committed
wrapper or the absence. `init` renders the same skill into the repository's `.claude/skills/profiler/SKILL.md`
from the definition.
