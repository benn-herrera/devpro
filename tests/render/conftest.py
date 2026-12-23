"""The render suite's shared renders: each slot the read-only tests read, rendered once for the module
through the maintainer verbs, under the suite's own settings file."""

from collections.abc import Mapping
from pathlib import Path
from typing import NamedTuple

import pytest

from devpro import log
from tests.conftest import cli_status
from tests.logcheck import Logged, reconcile

SETTINGS_TEXT = """\
[claude.model-map]
"*" = "sonnet"

[claude.agent-pins]
"*-coder" = "haiku"
"python-coder" = { step-down = "fable" }

[mage.model-map]
"*" = "inherit"
"stem-mechanical" = "haiku"

[a0lite.model-map]
"*" = "inherit"

[a0lite.agent-pins]
"python-coder" = { primary = "inherit", step-down = "inherit" }
"""


class Slot(NamedTuple):
    """A shared render's harness, its optional components (`""` for none) and its `--family`, where it
    passes one."""

    harness: str
    components: str
    family: str | None = None


SLOTS = {
    "claude": Slot("claude", "kbase"),
    "claude-no-kbase": Slot("claude", ""),
    "claude-gemma-4": Slot("claude", "kbase", "gemma-4"),
    "opencode": Slot("opencode", "kbase"),
    "mage": Slot("mage", "kbase"),
    "a0lite": Slot("a0lite", ""),
}


class SharedRenders(NamedTuple):
    """Each slot's output root, and each slot's agents file, rendered for the slot's harness and with its
    components as its install would write it, both by slot name."""

    slots: Mapping[str, Path]
    agents_files: Mapping[str, Path]


def _slot_argvs(slot: Slot, *, out: Path, agents_file: Path, settings: Path) -> tuple[list[str], list[str]]:
    """The slot's `dev-render` argv and its `render-agents-file` argv."""
    components = [f"--components={slot.components}"] if slot.components else []
    family = [f"--family={slot.family}"] if slot.family else []
    harness = f"--harness={slot.harness}"
    render_argv = ["dev-render", "--out", str(out), harness, *components, *family, f"--config-file={settings}"]
    return render_argv, ["render-agents-file", *components, slot.harness, str(agents_file)]


@pytest.fixture(scope="module")
def shared_renders(tmp_path_factory: pytest.TempPathFactory) -> SharedRenders:
    """Every slot rendered once, under a scratch `HOME`, its own `DEVPRO_LOG` and `DEVPRO_DEV=1`. Its
    setup fails on an exit status other than 0, or on any warning-or-above record."""
    base = tmp_path_factory.mktemp("renders")
    settings = base / "devpro.toml"
    settings.write_text(SETTINGS_TEXT, encoding="utf-8")
    argvs: list[list[str]] = []
    slots: dict[str, Path] = {}
    agents_files: dict[str, Path] = {}
    for name, slot in SLOTS.items():
        slots[name] = base / name
        slots[name].mkdir()
        directory = base / f"agents-file-{name}"
        directory.mkdir()
        agents_files[name] = directory / "agents-file.md"
        argvs.extend(_slot_argvs(slot, out=slots[name], agents_file=agents_files[name], settings=settings))
    home = tmp_path_factory.mktemp("renders-home")
    log_path = tmp_path_factory.mktemp("renders-log") / "devpro.log"
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("HOME", str(home))
        patch.setenv(log.LOG_PATH_VARIABLE, str(log_path))
        patch.setenv("DEVPRO_DEV", "1")
        for argv in argvs:
            status = cli_status(argv)
            if status != 0:
                pytest.fail(f"the shared render {argv} exited {status}", pytrace=False)
    unconsumed, _ = reconcile(Logged(log_path).records(), [])
    if unconsumed:
        pytest.fail(f"the shared renders logged {unconsumed}", pytrace=False)
    return SharedRenders(slots, agents_files)
