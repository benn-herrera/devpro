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
"""

AGENTS_FILE_HARNESSES = ("claude", "opencode", "mage")


class SharedRenders(NamedTuple):
    """Each slot's output root by slot name, and each harness's rendered agents file by harness name."""

    slots: Mapping[str, Path]
    agents_files: Mapping[str, Path]


def _slot_argvs(settings: Path) -> dict[str, list[str]]:
    """The `dev-render` argv tail of each slot, after `--out <dir>`."""
    claude = ["--harness=claude", "--components=kbase", f"--config-file={settings}"]
    return {
        "claude": claude,
        "claude-no-kbase": ["--harness=claude", f"--config-file={settings}"],
        "claude-gemma-4": [*claude, "--family=gemma-4"],
        "opencode": [*claude, "--harness=opencode"],
        "mage": [*claude, "--harness=mage"],
    }


@pytest.fixture(scope="module")
def shared_renders(tmp_path_factory: pytest.TempPathFactory) -> SharedRenders:
    """Every slot rendered once, under a scratch `HOME`, its own `DEVPRO_LOG` and `DEVPRO_DEV=1`. Its
    setup fails on an exit status other than 0, or on any warning-or-above record."""
    base = tmp_path_factory.mktemp("renders")
    settings = base / "devpro.toml"
    settings.write_text(SETTINGS_TEXT, encoding="utf-8")
    argvs: list[list[str]] = []
    slots: dict[str, Path] = {}
    for slot, tail in _slot_argvs(settings).items():
        slots[slot] = base / slot
        slots[slot].mkdir()
        argvs.append(["dev-render", "--out", str(slots[slot]), *tail])
    agents_files: dict[str, Path] = {}
    for harness in AGENTS_FILE_HARNESSES:
        directory = base / f"agents-file-{harness}"
        directory.mkdir()
        agents_files[harness] = directory / "agents-file.md"
        argvs.append(["render-agents-file", "--components=kbase", harness, str(agents_files[harness])])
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
