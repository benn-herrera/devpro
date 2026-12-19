"""Where the running package and its checkout sit, the installed wrapper's path inside the plugin's
install directory, and the marks by which devpro recognizes the text it wrote: the one-line banners a
carried file and a harness resource each state their origin in, and the ownership markers a
harness-rendered file carries. Imports nothing from the package, so every module may import it."""

import re
from pathlib import Path


def checkout_root(package_root: Path) -> Path | None:
    """`package_root`'s parent when it holds a `.git` entry — a directory in a clone, a file in a
    worktree — else None. A package installed outside a checkout of this repository, a wheel in
    site-packages, is not in one even where another project's repository encloses it."""
    parent = package_root.parent
    return parent if (parent / ".git").exists() else None


PACKAGE_ROOT = Path(__file__).resolve().parent
"""The directory the running devpro package resolves to: the one source
`devpro.install.install_target.require_outside_package_source` refuses an install into, the
installation's copy an install run from it refuses to replace, and the one `init` refuses a
repository's root being."""
REPO_ROOT = checkout_root(PACKAGE_ROOT)

# Below ROOT: the devpro tools package — the installation's own copy of devpro and the runner snippets
# — and the wrapper that runs that copy, which every installed hook and skill names by its own knowledge.
TOOLS_DIR = "tools"
WRAPPER = f"{TOOLS_DIR}/devpro.sh"
# The mark a carried file's banner opens with: `devpro.install.install.stamped` writes it, and a harness
# resource carries it as its own text on one of its first lines, in whatever comment syntax its format takes.
INSTALLED_MARK = "!INSTALLED!"
# A carried file's installed banner: the mark, a word naming where it came from, and the repository's
# name. A harness resource and a rendered definition's digest (`devpro.profiler.directives`) read it.
INSTALLED_BANNER = re.compile(re.escape(INSTALLED_MARK) + r" .* devpro")
# The mark a rendered definition's banner opens with: `devpro.render.generated_text` writes it ahead of the
# definition's module path, and a rendered definition's digest (`devpro.profiler.directives`) reads it from
# the banner's first lines.
GENERATED_MARK = "!GENERATED! from "
# The ownership markers a harness-rendered file is read as, wherever `{plugin}` stands: each marker's leading
# quoted field, which is what a registry's and every other marker's `{plugin}` slot leaves of it — the
# guardrail registrations' (`no readable script at`), the plugin manifest's (`"name": "`), the `.mcp.json`
# entry's (`"command": "`), the registry's (`"plugin":`). The install's refusal reads a harness file by its
# marker whole, from `devpro.harness`, which binds `{plugin}`; the directives digest cannot load the
# harnesses, so it reads a file's ownership by one of these, the part a marker and its bound forms share.
HARNESS_OWNERSHIP_MARKERS: tuple[str, ...] = ("no readable script at", '"name": "', '"command": "', '"plugin":')
# The agents-file block's marker lines, each as its stripped opening and closing: the agents-file definition
# formats its marker lines from them, and `devpro.install.agents_file` recognizes a marker line by them.
AGENTS_FILE_BEGIN = ("<!-- vvv-devpro", "devpro-vvv -->")
AGENTS_FILE_END = ("<!-- ^^^-devpro", "devpro-^^^ -->")
# The prefix of a redirect file's only line, `@AGENTS.md`: `devpro.install.agents_file` writes it for a
# harness that reads the agents file under another name, and the directives digest
# (`devpro.profiler.directives`) recognizes a redirect by it.
REDIRECT_PREFIX = "@"
