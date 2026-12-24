# Installing this repository

`just agents` builds the wheel, unpacks it beside it into `dist/` and installs this repository's
own `.claude/` and `.opencode/` with the plain `install` verb run from the unpacked package —
`PYTHONPATH` pointed at it — as the devpro plugin, naming this repository as TARGET, the
harnesses left to the install's own resolution. The unpacked copy stands in the build product's own
directory, there to inspect, and an install run from it stages from wheel content (Renders and
copies).

opencode, mage and a0lite need no category map: their `default_category_spec` values leave every
model unpinned, and under a0lite a category map member or an agent pin, in either slot, other than
`inherit` is refused (SPEC.md, Rendering). Each install also keeps the agents-file block current in this repository's `AGENTS.md`. Under claude the install lands
in the plugin, `.claude/skills/devpro/`, and under opencode in `.opencode/plugins/devpro/`.
`install_include_lines` writes this repository's include lines as it writes any project's. None are
written for a harness-directory plugin (mage, whose `project_harness_dir` is `devpro` and whose
`user_harness_dir` is `.`): the install skips that call there, so a mage install writes no include
line and creates no `Makefile`.
