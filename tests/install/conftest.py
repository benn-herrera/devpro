"""Fixtures and helpers the install suite shares: the scratch `HOME` every test installs under, the one
shared claude project install, the find of a record by the values its message names, and the snapshot
that shows a run wrote nothing."""

import os
import stat
from collections.abc import Iterator
from pathlib import Path
from typing import NamedTuple

import pytest

from devpro import cli, log
from tests.logcheck import Logged, reconcile

STORE_LINE = '{"seeded": "by the install suite"}\n'


class SharedInstall(NamedTuple):
    """The shared claude project after its one install: the project, the argv that installed it, and
    the scratch `HOME` it ran under."""

    project: Path
    argv: list[str]
    home: Path


@pytest.fixture(autouse=True)
def scratch_home(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> Path:
    """`HOME` pointed at an empty directory of the test's own: the install compares its target with the
    home directory, and takes the global agents file, the user-level plugin and the default settings
    file from it."""
    home = tmp_path_factory.mktemp("home")
    monkeypatch.setenv("HOME", str(home))
    return home


def expect_one(logged: Logged, level: str, *values: str) -> str:
    """Find the one `level` record whose message contains each of `values`, expect it, and return its
    message."""
    messages = [
        str(record["message"])
        for record in logged.records()
        if record["level"] == level and all(value in str(record["message"]) for value in values)
    ]
    assert len(messages) == 1, f"one {level} record naming {values}, found {messages}"
    logged.expect(level, messages[0])
    return messages[0]


def expect_left_store(logged: Logged, project: Path) -> str:
    """Expect the warning naming the claude store left in place under `project`, beside its taken name."""
    stores = project / ".devpro-temp"
    return expect_one(logged, "warning", str(stores / "claude-profiler"), str(stores / ".profiler-claude"))


Snapshot = dict[str, tuple[object, ...]]


def snapshot(root: Path) -> Snapshot:
    """Every path below `root`, never following a link: a file's bytes, mode and `st_mtime_ns`, a
    directory's mode and `st_mtime_ns`, and a link's target and `st_mtime_ns`."""
    taken: Snapshot = {}
    for directory, subdirs, names in os.walk(root):
        for name in [*subdirs, *names]:
            path = Path(directory, name)
            info = path.lstat()
            relative = path.relative_to(root).as_posix()
            if stat.S_ISLNK(info.st_mode):
                taken[relative] = ("link", os.readlink(path), info.st_mtime_ns)
            elif stat.S_ISDIR(info.st_mode):
                taken[relative] = ("directory", info.st_mode, info.st_mtime_ns)
            else:
                taken[relative] = ("file", path.read_bytes(), info.st_mode, info.st_mtime_ns)
    return taken


@pytest.fixture(scope="module")
def shared_install(tmp_path_factory: pytest.TempPathFactory) -> Iterator[SharedInstall]:
    """A claude project installed once, for the tests that read it or copy it: an empty `.claude/`, an
    old-pattern claude store beside its taken new name, an old-pattern opencode store alone, and no
    `.gitignore` anywhere, with a settings file beside it naming `[claude]` and `[opencode]`. Its
    setup fails on an exit status other than 0, or on a warning-or-above record beyond the left-store
    warning."""
    base = tmp_path_factory.mktemp("shared")
    project = base / "project"
    (project / ".claude").mkdir(parents=True)
    stores = project / ".devpro-temp"
    for store in ("claude-profiler", "opencode-profiler"):
        (stores / store).mkdir(parents=True)
        (stores / store / "session.jsonl").write_text(STORE_LINE, encoding="utf-8")
    (stores / ".profiler-claude").mkdir()
    settings = base / "devpro.toml"
    settings.write_text("[claude]\n\n[opencode]\n", encoding="utf-8")
    argv = ["install", str(project), f"--config-file={settings}"]
    home = tmp_path_factory.mktemp("shared-home")
    log_path = tmp_path_factory.mktemp("shared-log") / "devpro.log"
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("HOME", str(home))
        patch.setenv(log.LOG_PATH_VARIABLE, str(log_path))
        try:
            cli.main(argv)
            status = 0
        except SystemExit as exit_info:
            status = exit_info.code
    if status != 0:
        pytest.fail(f"the shared install exited {status}", pytrace=False)
    logged = Logged(log_path)
    expect_left_store(logged, project)
    unconsumed, unmet = reconcile(logged.records(), logged.expectations)
    if unconsumed or unmet:
        pytest.fail(f"the shared install logged {unconsumed}; expectations not met: {unmet}", pytrace=False)
    yield SharedInstall(project, argv, home)
