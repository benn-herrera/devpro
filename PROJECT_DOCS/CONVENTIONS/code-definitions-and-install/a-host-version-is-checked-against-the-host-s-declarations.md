# A host version is checked against the host's declarations

A shipped resource is type-checked against what its host publishes, at the version the
repository pins: the host's declarations where it ships them, and its own source where it ships
none — never against a devpro-owned stub for a published package. What the host publishes is the
authority on what the resource may call: a stub installed beside the package shadows the
package's own types wherever the check reads the module, so the drift the check exists to catch
passes it silently. a0lite ships no declarations — its wheel holds no `py.typed` and no `.pyi` —
so its plugin entry is checked against a0lite's source, read from the pinned package's own
folder.

The id the capture reads at the result's top level is the host's runtime shape, published in its
source and not in the shipped declarations; the check sees the shapes around it.

The declarations, or the source, reach the check as a dev-time dependency installed before the
checker runs, at the version its pin names — `package.json`'s for opencode's declarations, the
`dev` group's in `pyproject.toml` for a0lite — each pin that version's one home, which a
resource's header never restates (ARCHITECTURE.md, Recipes). `just lint` runs the check, and a
missing tool fails it, naming what is missing, rather than skipping the step.
