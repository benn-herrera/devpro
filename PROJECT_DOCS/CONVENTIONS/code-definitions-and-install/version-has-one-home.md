# Version has one home

The version lives in `__version__` in `devpro/__init__.py` alone, and `just tag` cuts `v<version>`
from it. A bump is `just bump-version M|m|p`, which edits that one constant in that one file and
nothing else, committed before the tag, since `just tag` refuses while `devpro/` is uncommitted.
`pyproject.toml` reads it and holds no copy. Four rendered
files carry the version, all filled from that constant: the plugin manifest's `version` in
`.claude-plugin/plugin.json` (claude and mage), the agents file's begin marker line (every harness),
the `version` in opencode's `registry.json`, and the `version` in a0lite's
`plugin.json`. So after a bump, `just render-diff` shows the manifest line in the claude and mage slots, the
marker line in every slot, the registry's version line in every opencode slot, the `plugin.json`
version line in every a0lite slot, and nothing else. A recipe or script reads the version from
`python3 -m devpro --version` and a harness's values through `devtools/scripts/_harness-value.sh`,
and writes neither down.

A release cycle bumps the version once. A release is a tag `just tag` cuts, and the cycle has
bumped where `__version__` is above the latest `v<version>` tag. The first plan that lands shipped
work after a release bumps the patch; later plans in the same cycle do not bump again, except to
raise the cycle's bump from patch to minor or major.
