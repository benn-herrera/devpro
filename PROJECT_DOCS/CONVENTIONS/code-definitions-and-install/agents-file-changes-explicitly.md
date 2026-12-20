# Agents file changes explicitly

The agents file's content changes by explicit act: publishing is a manual edit, never generated.
Publish by hand: edit `devpro/definitions/harness_agents_file.py`, then commit. Adopt with
`just agents`, the project install of this repository from its built wheel
([Installing this repository](../../ARCHITECTURE/install/installing-this-repository.md)), which
replaces only the block between the `devpro` marker lines. Machine-local sections (an auth sandbox, host-specific paths) live outside the agents-file block
in the live file and are never published.
