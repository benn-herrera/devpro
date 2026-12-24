import json
import logging
import re
import shutil
import subprocess
from collections.abc import Callable, Sequence
from pathlib import Path

import pytest

from devpro import __version__
from devpro.errors import InputError
from devpro.harnesses.a0lite import HARNESS as A0LITE
from devpro.harnesses.opencode import HARNESS as OPENCODE
from devpro.identity import INSTALLED_BANNER, PACKAGE_ROOT
from devpro.install.install import HARNESS_RESOURCES_SOURCE, SHIPPED_PACKAGES, harness_resource_copies
from devpro.install.runner_file import install_include_lines
from devpro.preflight import preflight
from tests.install.conftest import STORE_LINE, SharedInstall, expect_left_store, snapshot
from tests.logcheck import Logged, expect_one

RunVerb = Callable[[list[str]], tuple[int, str, str]]

# The line forms SPEC.md gives: Write Safety's up-to-date line, and the Agents File's marker lines'
# fixed ends.
UP_TO_DATE = "up to date: {harness_dir} — nothing written"
BEGIN_MARKER = ("<!-- vvv-devpro", "devpro-vvv -->")
END_MARKER = ("<!-- ^^^-devpro", "devpro-^^^ -->")
DRY_RUN_GROUPS = ("created:", "changed:", "removed:")


def _copied(shared: SharedInstall, tmp_path: Path) -> Path:
    """The shared project copied to `tmp_path / "project"`, links kept as links."""
    copy = tmp_path / "project"
    shutil.copytree(shared.project, copy, symlinks=True)
    return copy


def _argv_for(shared: SharedInstall, target: Path) -> list[str]:
    """The shared install's argv with `target` in place of its project."""
    return [shared.argv[0], str(target), *shared.argv[2:]]


def _group(out: str, header: str) -> list[str]:
    """The stripped lines a dry run prints under `header`, up to the next group line."""
    lines = [line.strip() for line in out.splitlines()]
    assert header in lines, f"no {header} line in {out!r}"
    following = lines[lines.index(header) + 1 :]
    ends = [index for index, line in enumerate(following) if line in DRY_RUN_GROUPS]
    return following[: ends[0]] if ends else following


def _marker_lines(text: str, ends: tuple[str, str]) -> list[int]:
    """The indexes of `text`'s lines that, stripped, open with `ends[0]` and end with `ends[1]`: a marker
    line is recognized by its fixed ends alone."""
    opening, closing = ends
    stripped = [line.strip() for line in text.splitlines()]
    return [index for index, line in enumerate(stripped) if line.startswith(opening) and line.endswith(closing)]


def _assert_one_block(text: str) -> None:
    begins, finishes = _marker_lines(text, BEGIN_MARKER), _marker_lines(text, END_MARKER)
    assert len(begins) == 1
    assert len(finishes) == 1
    assert begins[0] < finishes[0]


def test_rerun_is_up_to_date_and_touches_nothing(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    copy = _copied(shared_install, tmp_path)
    (copy / ".devpro-temp" / ".gitignore").write_text("*\n!notes/\n", encoding="utf-8")
    monkeypatch.setenv("HOME", str(shared_install.home))
    before = snapshot(copy)

    status, out, _ = run_verb(_argv_for(shared_install, copy))

    assert status == 0
    assert UP_TO_DATE.format(harness_dir=copy / ".claude") in out.splitlines()
    assert snapshot(copy) == before
    expect_left_store(logged, copy)


def test_two_harness_dry_run_reports_a_left_store_once(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    copy = _copied(shared_install, tmp_path)
    (copy / ".opencode").mkdir()
    monkeypatch.setenv("HOME", str(shared_install.home))

    # Claude is up to date and opencode would change: both harnesses' scratch calls run.
    status, _, _ = run_verb([*_argv_for(shared_install, copy), "--dry-run"])

    assert status == 0
    expect_left_store(logged, copy)
    # Opencode's run declines to write its include line beside claude's, once.
    expect_one(logged, "warning", "no include line written", str(copy / "Makefile"), "for harness 'claude'")


def test_dry_run_lists_stray_files_as_removed_and_writes_nothing(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
) -> None:
    copy = _copied(shared_install, tmp_path)
    plugin = copy / ".claude" / "skills" / "devpro"
    (plugin / "notes.md").write_text("notes of the test's own\n", encoding="utf-8")
    (plugin / "agents" / "stale.md").write_text("a stale agent of the test's own\n", encoding="utf-8")
    shutil.rmtree(copy / ".devpro-temp")
    monkeypatch.setenv("HOME", str(shared_install.home))
    before = snapshot(copy)

    status, out, _ = run_verb([*_argv_for(shared_install, copy), "--dry-run"])

    assert status == 0
    assert not any(line.startswith("up to date:") for line in out.splitlines())
    assert ".devpro-temp/.gitignore" in _group(out, "created:")
    removed = _group(out, "removed:")
    assert ".claude/skills/devpro/notes.md" in removed
    assert ".claude/skills/devpro/agents/stale.md" in removed
    assert snapshot(copy) == before


def test_install_renames_an_old_store_and_leaves_a_taken_name_alone(shared_install: SharedInstall) -> None:
    stores = shared_install.project / ".devpro-temp"
    assert (stores / ".profiler-opencode" / "session.jsonl").read_text(encoding="utf-8") == STORE_LINE
    assert not (stores / "opencode-profiler").exists()
    assert (stores / "claude-profiler" / "session.jsonl").read_text(encoding="utf-8") == STORE_LINE
    assert (stores / ".profiler-claude").is_dir()
    assert list((stores / ".profiler-claude").iterdir()) == []


def test_project_install_prepares_a_self_ignoring_scratch_directory(shared_install: SharedInstall) -> None:
    project = shared_install.project
    assert (project / ".devpro-temp" / ".gitignore").read_text(encoding="utf-8").splitlines() == ["*"]
    assert not (project / ".gitignore").exists()


def test_claude_project_install_registers_the_hook_scripts_it_ships(shared_install: SharedInstall) -> None:
    plugin = shared_install.project / ".claude" / "skills" / "devpro"
    registration = json.loads((plugin / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
    commands = [hook["command"] for groups in registration.values() for group in groups for hook in group["hooks"]]
    named = {path for command in commands for path in re.findall(r'\$\{CLAUDE_PLUGIN_ROOT\}/([^"]+)', command)}
    assert not {path for path in named if not (plugin / path).is_file()}
    hook_files = {path.relative_to(plugin).as_posix() for path in (plugin / "hooks").rglob("*") if path.is_file()}
    assert hook_files - {"hooks/hooks.json"} <= named
    assert [group["matcher"] for group in registration["PreToolUse"]] == ["Agent"]
    assert "hooks/state-table-reminder.sh" in named
    assert "no readable script at" in (plugin / "hooks" / "hooks.json").read_text(encoding="utf-8")


def _missing_target(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    target = tmp_path / "missing"
    return ["install", str(target)], (str(target),)


def _relative_missing_target(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    return ["install", "sub/../missing"], (str(Path.cwd() / "missing"),)


def _package_source(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    return ["install", str(PACKAGE_ROOT)], (str(PACKAGE_ROOT),)


def _unexpanded_home(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    return ["install", "~/missing-project"], ("expand",)


def _subdir_outside(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    project = tmp_path / "project"
    (project / ".claude").mkdir(parents=True)
    return ["install", str(project), "--subdir=../outside"], ("../outside",)


def _two_harnesses(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    project = tmp_path / "project"
    (project / ".claude").mkdir(parents=True)
    (project / ".opencode").mkdir()
    return ["install", str(project)], ("--harness",)


def _no_harness(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    project = tmp_path / "project"
    project.mkdir()
    return ["install", str(project)], ("--harness",)


def _linked_install_directory(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    project = tmp_path / "project"
    (project / ".claude" / "skills").mkdir(parents=True)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "kept.md").write_text("a file the link's target holds\n", encoding="utf-8")
    link = project / ".claude" / "skills" / "devpro"
    link.symlink_to(elsewhere, target_is_directory=True)
    return ["install", str(project)], (str(link),)


def _hand_written_claude_md(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    project = tmp_path / "project"
    (project / ".claude").mkdir(parents=True)
    claude_md = project / "CLAUDE.md"
    claude_md.write_text("@notes.md\n", encoding="utf-8")
    return ["install", str(project)], (str(claude_md),)


def _a0lite_config_dir() -> Path:
    """The scratch `HOME`'s a0lite instance configuration directory, holding a0lite's user harness
    directory."""
    config = Path.home() / ".a0lite" / "config"
    (config / ".a0lite").mkdir(parents=True)
    return config


def _a0lite_home(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    _a0lite_config_dir()
    return ["install", str(Path.home()), "--harness=a0lite"], ("a0lite",)


def _a0lite_instance_home_itself(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    _a0lite_config_dir()
    return ["install", str(Path.home() / ".a0lite"), "--harness=a0lite"], ("a0lite",)


def _a0lite_instance_home(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    return ["install", str(_a0lite_config_dir()), "--harness=a0lite"], ("a0lite",)


def _a0lite_instance_home_via_link(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    link = tmp_path / "link"
    link.symlink_to(_a0lite_config_dir(), target_is_directory=True)
    return ["install", str(link), "--harness=a0lite"], ("a0lite",)


REFUSAL_CASES = {
    "missing-target": _missing_target,
    "relative-missing-target": _relative_missing_target,
    "unexpanded-home": _unexpanded_home,
    "subdir-outside": _subdir_outside,
    "two-harnesses": _two_harnesses,
    "no-harness": _no_harness,
    "linked-install-dir": _linked_install_directory,
    "hand-written-claude-md": _hand_written_claude_md,
    "a0lite-home": _a0lite_home,
    "a0lite-instance-home-itself": _a0lite_instance_home_itself,
    "a0lite-instance-home": _a0lite_instance_home,
    "a0lite-instance-home-via-link": _a0lite_instance_home_via_link,
}
# The package-source case runs under `uninstall` alone: an install there that its refusal failed to stop
# would write into the package source the suite runs from.
UNINSTALL_REFUSAL_CASES = {
    **{
        name: REFUSAL_CASES[name]
        for name in (
            "missing-target",
            "relative-missing-target",
            "unexpanded-home",
            "subdir-outside",
            "linked-install-dir",
        )
    },
    "package-source": _package_source,
}
# The one uninstall refusal whose message names no verb.
VERBLESS_REFUSALS = ("subdir-outside",)


@pytest.mark.parametrize(
    ("verb", "case", "names_uninstall"),
    [
        *(pytest.param("install", case, False, id=name) for name, case in REFUSAL_CASES.items()),
        *(
            pytest.param("uninstall", case, name not in VERBLESS_REFUSALS, id=f"uninstall-{name}")
            for name, case in UNINSTALL_REFUSAL_CASES.items()
        ),
    ],
)
def test_install_and_uninstall_refusals_write_nothing(
    verb: str,
    case: Callable[[Path], tuple[list[str], tuple[str, ...]]],
    names_uninstall: bool,
    tmp_path: Path,
    scratch_home: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    monkeypatch.chdir(tmp_path)
    argv, named = case(tmp_path)
    before, home_before = snapshot(tmp_path), snapshot(scratch_home)

    status, _, _ = run_verb([verb, *argv[1:]])

    assert status == 2
    message = expect_one(logged, "error", *named)
    if names_uninstall:
        assert "uninstall" in message
        assert not re.search(r"\binstall target\b", message)
        assert "re-install" not in message
    assert snapshot(tmp_path) == before
    assert snapshot(scratch_home) == home_before


def test_user_level_install_writes_the_agents_file_beside_the_plugin(
    scratch_home: Path, run_verb: RunVerb, logged: Logged
) -> None:
    (scratch_home / ".claude").mkdir()

    status, _, _ = run_verb(["install", str(scratch_home)])

    assert status == 0
    plugin = scratch_home / ".claude" / "skills" / "devpro"
    assert (plugin / "tools" / "devpro.sh").is_file()
    assert not (plugin / "hooks").exists()
    assert not (plugin / "skills" / "development" / "scripts").exists()
    assert [path.name for path in scratch_home.iterdir()] == [".claude"]
    assert sorted(path.name for path in (scratch_home / ".claude").iterdir()) == ["CLAUDE.md", "skills"]
    agents_file = (scratch_home / ".claude" / "CLAUDE.md").read_text(encoding="utf-8")
    _assert_one_block(agents_file)
    assert "Global" in agents_file.splitlines()[0]
    shadowing = expect_one(logged, "warning", str(plugin))
    after_first = snapshot(scratch_home)

    status, out, _ = run_verb(["install", str(scratch_home)])

    assert status == 0
    assert UP_TO_DATE.format(harness_dir=scratch_home / ".claude") in out.splitlines()
    assert snapshot(scratch_home) == after_first
    logged.expect("warning", shadowing)


# Each harness's user harness directory and its user-level plugin directory, below HOME, and its
# project harness directory, below the project.
USER_HARNESS_DIRS = {"claude": ".claude", "opencode": ".config/opencode"}
USER_PLUGIN_DIRS = {"claude": ".claude/skills/devpro", "opencode": ".config/opencode/plugins/devpro"}
PROJECT_HARNESS_DIRS = {"claude": ".claude", "opencode": ".opencode"}


def test_opencode_user_level_install_copies_its_entry_alone(scratch_home: Path, run_verb: RunVerb) -> None:
    (scratch_home / USER_HARNESS_DIRS["opencode"]).mkdir(parents=True)

    status, _, _ = run_verb(["install", str(scratch_home), "--harness=opencode"])

    assert status == 0
    resources = PACKAGE_ROOT / HARNESS_RESOURCES_SOURCE / "opencode"
    plugin = scratch_home / USER_PLUGIN_DIRS["opencode"]
    candidates = {path.relative_to(resources).as_posix() for path in resources.rglob("*") if path.is_file()}
    copied = {name for name in candidates if (plugin / name).is_file()}
    assert copied == {OPENCODE.entry_resource}


@pytest.mark.parametrize(
    ("user_harness", "project_harness", "components", "refused"),
    [
        ("claude", "claude", ["--components=kbase"], True),
        ("opencode", "opencode", [], True),
        ("claude", "opencode", [], False),
    ],
    ids=["claude-kbase", "opencode", "other-harness"],
)
def test_project_install_is_refused_beside_a_user_level_plugin(
    user_harness: str,
    project_harness: str,
    components: list[str],
    refused: bool,
    tmp_path: Path,
    scratch_home: Path,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    (scratch_home / USER_HARNESS_DIRS[user_harness]).mkdir(parents=True)
    status, _, _ = run_verb(["install", str(scratch_home), f"--harness={user_harness}"])
    assert status == 0
    user_plugin = scratch_home / USER_PLUGIN_DIRS[user_harness]
    if user_harness == "claude":
        expect_one(logged, "warning", str(user_plugin))
    project = tmp_path / "project"
    (project / PROJECT_HARNESS_DIRS[project_harness]).mkdir(parents=True)
    before, home_before = snapshot(project), snapshot(scratch_home)
    argv = ["install", str(project), f"--harness={project_harness}", *components]

    if not refused:
        status, _, _ = run_verb(argv)
        assert status == 0
        return

    status, _, _ = run_verb([*argv, "--dry-run"])

    assert status == 2
    refusal = expect_one(logged, "error", str(user_plugin))
    assert snapshot(project) == before
    assert snapshot(scratch_home) == home_before

    status, _, _ = run_verb(argv)

    assert status == 2
    logged.expect("error", refusal)
    assert snapshot(project) == before
    assert snapshot(scratch_home) == home_before


def test_settings_file_installs_only_the_harness_the_target_holds(shared_install: SharedInstall) -> None:
    project = shared_install.project
    assert (project / ".claude" / "skills" / "devpro").is_dir()
    assert not (project / ".opencode").exists()


def test_settings_file_naming_no_harness_installs_nothing(
    tmp_path: Path, scratch_home: Path, run_verb: RunVerb, logged: Logged
) -> None:
    project = tmp_path / "project"
    (project / ".claude").mkdir(parents=True)
    settings = tmp_path / "devpro.toml"
    settings.write_text("", encoding="utf-8")
    before, home_before = snapshot(project), snapshot(scratch_home)

    status, _, _ = run_verb(["install", str(project), f"--config-file={settings}"])

    assert status == 0
    assert snapshot(project) == before
    assert snapshot(scratch_home) == home_before
    expect_one(logged, "warning", str(settings))


def test_a_home_target_detects_no_a0lite(scratch_home: Path, run_verb: RunVerb, logged: Logged) -> None:
    (scratch_home / ".claude").mkdir()
    (scratch_home / ".a0lite" / "config" / ".a0lite").mkdir(parents=True)
    a0lite_before = snapshot(scratch_home / ".a0lite")

    status, _, _ = run_verb(["install", str(scratch_home)])

    assert status == 0
    user_plugin = scratch_home / ".claude" / "skills" / "devpro"
    assert user_plugin.is_dir()
    assert snapshot(scratch_home / ".a0lite") == a0lite_before
    expect_one(logged, "warning", str(user_plugin))


@pytest.mark.parametrize("a0lite_setting", ["always", "never"])
def test_settings_file_passes_over_a0lite_at_home(
    a0lite_setting: str, tmp_path: Path, scratch_home: Path, run_verb: RunVerb, logged: Logged
) -> None:
    (scratch_home / ".claude").mkdir()
    settings = tmp_path / "devpro.toml"
    settings.write_text(f'[a0lite]\ninstall = "{a0lite_setting}"\n\n[claude]\ninstall = "always"\n', encoding="utf-8")

    status, _, _ = run_verb(["install", str(scratch_home), f"--config-file={settings}"])

    assert status == 0
    user_plugin = scratch_home / ".claude" / "skills" / "devpro"
    assert user_plugin.is_dir()
    assert not (scratch_home / ".a0lite").exists()
    if a0lite_setting == "always":
        expect_one(logged, "warning", "a0lite")
    expect_one(logged, "warning", str(user_plugin))


def test_settings_file_passes_over_a0lite_under_its_home(
    tmp_path: Path, scratch_home: Path, run_verb: RunVerb, logged: Logged
) -> None:
    project = scratch_home / ".a0lite" / "work" / "project"
    (project / ".claude").mkdir(parents=True)
    settings = tmp_path / "devpro.toml"
    settings.write_text('[a0lite]\ninstall = "always"\n\n[claude]\ninstall = "always"\n', encoding="utf-8")

    status, _, _ = run_verb(["install", str(project), f"--config-file={settings}"])

    assert status == 0
    assert (project / ".claude" / "skills" / "devpro").is_dir()
    assert not (project / ".a0lite").exists()
    # The project's own path holds `.a0lite`, so the record is matched on the quoted harness name.
    expect_one(logged, "warning", "'a0lite'")


def test_opencode_install_includes_its_snippets_in_the_justfile(tmp_path: Path, run_verb: RunVerb) -> None:
    project = tmp_path / "project"
    (project / ".opencode").mkdir(parents=True)
    justfile = project / "justfile"
    prior = (
        "own-recipe:\n"
        "    echo the project's own recipe\n"
        "\n"
        "import? '.claude/skills/devpro/tools/docdicer-tools/runner-snippets/docdicer.just'\n"
    )
    justfile.write_text(prior, encoding="utf-8")
    gitignore = project / ".gitignore"
    gitignore.write_text(".devpro-temp/\nnode_modules/\n", encoding="utf-8")
    gitignore_bytes = gitignore.read_bytes()

    status, _, _ = run_verb(["install", str(project)])

    assert status == 0
    text = justfile.read_text(encoding="utf-8")
    assert text.startswith(prior)
    include = "import? '.opencode/plugins/devpro/tools/runner-snippets/devpro.just'"
    assert text.splitlines().count(include) == 1
    assert (project / include.removeprefix("import? '").removesuffix("'")).is_file()
    assert not (project / "Makefile").exists()
    assert gitignore.read_bytes() == gitignore_bytes
    assert (project / ".devpro-temp" / ".gitignore").read_text(encoding="utf-8").splitlines() == ["*"]


def test_a0lite_project_install_writes_its_plugin_folder(tmp_path: Path, run_verb: RunVerb) -> None:
    project = tmp_path / "project"
    (project / ".a0lite").mkdir(parents=True)
    justfile = project / "justfile"
    justfile.write_text("own-recipe:\n    echo the project's own recipe\n", encoding="utf-8")
    agents_file = project / "AGENTS.md"
    operator_text = "# The operator's own text\n\nKeep it.\n"
    agents_file.write_text(operator_text, encoding="utf-8")

    status, out, _ = run_verb(["install", str(project)])

    assert status == 0
    plugin_folder = project / ".a0lite" / "plugins" / "devpro" / "devpro"
    manifest = json.loads((plugin_folder / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "devpro/devpro"
    assert manifest["version"] == __version__
    shipped = PACKAGE_ROOT / HARNESS_RESOURCES_SOURCE / "a0lite" / "extensions" / "devpro.py"
    assert (plugin_folder / "extensions" / "devpro.py").read_bytes() == shipped.read_bytes()
    assert not (plugin_folder / "hooks").exists()
    resources = PACKAGE_ROOT / HARNESS_RESOURCES_SOURCE
    other_harnesses = [directory for directory in resources.iterdir() if directory.name != A0LITE.name]
    candidates = {
        path.relative_to(directory).as_posix()
        for directory in other_harnesses
        for path in directory.rglob("*")
        if path.is_file()
    }
    assert not {name for name in candidates if (plugin_folder / name).is_file()}
    installed_text = agents_file.read_text(encoding="utf-8")
    _assert_one_block(installed_text)
    include = "import? '.a0lite/plugins/devpro/devpro/tools/runner-snippets/devpro.just'"
    assert justfile.read_text(encoding="utf-8").splitlines().count(include) == 1
    assert A0LITE.reload_rule in out

    status, _, _ = run_verb(["uninstall", str(project)])

    assert status == 0
    assert not plugin_folder.exists()
    assert (project / ".a0lite").is_dir()
    remaining = agents_file.read_text(encoding="utf-8")
    assert remaining == _without_block(installed_text)
    assert operator_text in remaining


def test_every_harness_resource_carries_its_installed_banner() -> None:
    harness_directories = [path for path in (PACKAGE_ROOT / HARNESS_RESOURCES_SOURCE).iterdir() if path.is_dir()]
    sources = [
        source
        for directory in harness_directories
        for source, _ in harness_resource_copies(Path("unused-root"), harness=directory.name)
    ]
    assert sources
    for source in sources:
        expected_path = source.relative_to(PACKAGE_ROOT.parent).as_posix()
        first_lines = source.read_text(encoding="utf-8").splitlines()[:10]
        assert any(INSTALLED_BANNER.search(line) and expected_path in line for line in first_lines), expected_path


def test_include_lines_report_only_a_line_naming_another_tree(tmp_path: Path, logged: Logged) -> None:
    runner_snippets = next(package for package in SHIPPED_PACKAGES if package.source == "runner-snippets")
    snippet_set = runner_snippets.installed_snippets()
    assert snippet_set is not None
    canonical = "-include .claude/skills/devpro/tools/runner-snippets/devpro.mk"
    own = "# the project's own line\n"
    makefiles: dict[str, tuple[Path, bytes]] = {}
    for name, line in (
        ("canonical", canonical),
        ("other-tree", "-include .opencode/plugins/devpro/tools/runner-snippets/devpro.mk"),
        ("stale", "-include .claude/old/runner-snippets/devpro.mk"),
    ):
        project = tmp_path / name
        project.mkdir()
        makefile = project / "Makefile"
        makefile.write_text(f"{own}{line}\n", encoding="utf-8")
        makefiles[name] = (makefile, makefile.read_bytes())

    for makefile, _ in makefiles.values():
        install_include_lines(makefile.parent, [snippet_set], harness_relpath=".claude/skills/devpro")

    for name in ("canonical", "other-tree"):
        makefile, prior = makefiles[name]
        assert makefile.read_bytes() == prior
    stale = makefiles["stale"][0]
    assert stale.read_text(encoding="utf-8") == f"{own}{canonical}\n"
    expect_one(logged, "warning", str(makefiles["other-tree"][0]))


def test_project_agents_file_holds_one_block_read_through_a_redirect(shared_install: SharedInstall) -> None:
    project = shared_install.project
    _assert_one_block((project / "AGENTS.md").read_text(encoding="utf-8"))
    assert (project / "CLAUDE.md").read_text(encoding="utf-8").strip() == "@AGENTS.md"


def test_mage_install_keeps_the_agents_file_and_removes_a_stray(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb
) -> None:
    skills = tmp_path / "Mage" / "Skills"
    plugin = skills / "devpro"
    plugin.mkdir(parents=True)
    operator = "# The operator's own notes\n\nKept as written.\n"
    (plugin / "CLAUDE.md").write_text(operator, encoding="utf-8", newline="")
    (plugin / "stray.md").write_text("a file no install writes\n", encoding="utf-8")
    # Mage's user harness directory is `.`: run from the plugin, it names the plugin itself.
    monkeypatch.chdir(plugin)

    status, _, _ = run_verb(["install", str(skills), "--components=kbase"])

    assert status == 0
    assert not (plugin / "stray.md").exists()
    assert not (plugin / "skills" / "development" / "scripts").exists()
    assert (plugin / "skills" / "kbase" / "kb-tools" / "runner-snippets" / "kb.just").is_file()
    agents = (plugin / "CLAUDE.md").read_bytes()
    assert agents.startswith(operator.encode("utf-8"))
    _assert_one_block(agents.decode("utf-8"))
    for name in ("Makefile", "justfile", ".gitignore", ".devpro-temp"):
        assert not (skills / name).exists()

    status, _, _ = run_verb(["install", str(skills), "--components=kbase"])

    assert status == 0


# The shared project's claude install directory, relative to the project.
PROJECT_PLUGIN = ".claude/skills/devpro"


def _without_block(text: str) -> str:
    """`text` with the lines from its one begin marker line through its one end marker line removed."""
    (begin,), (end,) = _marker_lines(text, BEGIN_MARKER), _marker_lines(text, END_MARKER)
    lines = text.splitlines(keepends=True)
    return "".join([*lines[:begin], *lines[end + 1 :]])


def test_project_uninstall_removes_the_plugin_and_the_block(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
) -> None:
    copy = _copied(shared_install, tmp_path)
    monkeypatch.setenv("HOME", str(shared_install.home))
    agents = copy / "AGENTS.md"
    agents.write_text(
        "# The operator's own notes\n\nKept as written.\n\n" + agents.read_text(encoding="utf-8"), encoding="utf-8"
    )
    prior_text = agents.read_text(encoding="utf-8")
    before = snapshot(copy)

    status, out, _ = run_verb(["uninstall", str(copy), "--dry-run"])

    assert status == 0
    assert snapshot(copy) == before
    assert f"{PROJECT_PLUGIN}/tools/devpro.sh" in _group(out, "removed:")
    assert "AGENTS.md" in _group(out, "changed:")

    status, _, _ = run_verb(["uninstall", str(copy)])

    assert status == 0
    assert not (copy / PROJECT_PLUGIN).exists()
    assert (copy / ".claude").is_dir()
    assert agents.read_text(encoding="utf-8") == _without_block(prior_text)
    assert (copy / "backup.AGENTS.md").read_bytes() == before["AGENTS.md"][1]
    after = snapshot(copy)
    # A directory an entry left reads as changed by its mtime, so a directory is held to standing.
    for path, entry in before.items():
        if path == "AGENTS.md" or path == PROJECT_PLUGIN or path.startswith(f"{PROJECT_PLUGIN}/"):
            continue
        assert path in after if entry[0] == "directory" else after.get(path) == entry, path

    status, out, _ = run_verb(["uninstall", str(copy)])

    assert status == 0
    assert f"not installed: {copy} — nothing removed" in out.splitlines()
    assert snapshot(copy) == after


def test_user_level_uninstall_follows_a_project_uninstall_beside_it(
    shared_install: SharedInstall,
    tmp_path: Path,
    scratch_home: Path,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    global_file = scratch_home / ".claude" / "CLAUDE.md"
    global_file.parent.mkdir()
    global_file.write_text("# The operator's own global notes\n\nKept as written.\n", encoding="utf-8")
    status, _, _ = run_verb(["install", str(scratch_home)])
    assert status == 0
    user_plugin = scratch_home / ".claude" / "skills" / "devpro"
    expect_one(logged, "warning", str(user_plugin))
    installed_text = global_file.read_text(encoding="utf-8")
    copy = _copied(shared_install, tmp_path)
    home_before = snapshot(scratch_home)

    status, _, _ = run_verb(["uninstall", str(copy)])

    assert status == 0
    assert not (copy / PROJECT_PLUGIN).exists()
    assert snapshot(scratch_home) == home_before

    status, _, _ = run_verb(["uninstall", str(scratch_home)])

    assert status == 0
    assert not user_plugin.exists()
    assert global_file.read_text(encoding="utf-8") == _without_block(installed_text)


def test_a_home_uninstall_passes_over_a0lite(scratch_home: Path, run_verb: RunVerb, logged: Logged) -> None:
    (scratch_home / ".claude").mkdir()
    status, _, _ = run_verb(["install", str(scratch_home), "--harness=claude"])
    assert status == 0
    user_plugin = scratch_home / ".claude" / "skills" / "devpro"
    expect_one(logged, "warning", str(user_plugin))
    marked = scratch_home / ".a0lite" / "plugins" / "devpro" / "devpro" / "plugin.json"
    marked.parent.mkdir(parents=True)
    marked.write_text('{\n  "name": "devpro/devpro"\n}\n', encoding="utf-8")
    a0lite_before = snapshot(scratch_home / ".a0lite")

    status, _, _ = run_verb(["uninstall", str(scratch_home)])

    assert status == 0
    assert not user_plugin.exists()
    home_after = snapshot(scratch_home)

    status, out, _ = run_verb(["uninstall", str(scratch_home), "--harness=a0lite"])

    assert status == 0
    assert f"not installed: {scratch_home} — nothing removed" in out.splitlines()
    assert snapshot(scratch_home) == home_after
    assert snapshot(scratch_home / ".a0lite") == a0lite_before


def test_an_uninstall_under_the_a0lite_home_runs_the_other_harness(scratch_home: Path, run_verb: RunVerb) -> None:
    project = scratch_home / ".a0lite" / "work" / "project"
    project.mkdir(parents=True)
    status, _, _ = run_verb(["install", str(project), "--harness=claude"])
    assert status == 0

    status, _, _ = run_verb(["uninstall", str(project)])

    assert status == 0
    assert not (project / PROJECT_PLUGIN).exists()


def test_mage_uninstall_keeps_the_agents_file_inside_the_plugin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, run_verb: RunVerb
) -> None:
    skills = tmp_path / "Mage" / "Skills"
    plugin = skills / "devpro"
    plugin.mkdir(parents=True)
    operator = "# The operator's own notes\n\nKept as written.\n"
    (plugin / "CLAUDE.md").write_text(operator, encoding="utf-8", newline="")
    # Mage's user harness directory is `.`: run from the plugin, it names the plugin itself.
    monkeypatch.chdir(plugin)
    status, _, _ = run_verb(["install", str(skills)])
    assert status == 0
    installed_text = (plugin / "CLAUDE.md").read_text(encoding="utf-8")

    status, _, _ = run_verb(["uninstall", str(skills)])

    assert status == 0
    assert (plugin / "CLAUDE.md").read_text(encoding="utf-8") == _without_block(installed_text)
    assert sorted(path.name for path in plugin.iterdir()) == ["CLAUDE.md", "backup.CLAUDE.md"]


def test_uninstall_refuses_a_malformed_agents_file_and_removes_nothing(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    copy = _copied(shared_install, tmp_path)
    monkeypatch.setenv("HOME", str(shared_install.home))
    agents = copy / "AGENTS.md"
    text = agents.read_text(encoding="utf-8")
    begin_line = text.splitlines()[_marker_lines(text, BEGIN_MARKER)[0]]
    agents.write_text(f"{text}{begin_line}\n", encoding="utf-8")
    before = snapshot(copy)

    status, _, _ = run_verb(["uninstall", str(copy)])

    assert status == 2
    expect_one(logged, "error", str(agents))
    assert snapshot(copy) == before


def test_uninstall_from_the_installations_own_copy_is_refused(
    shared_install: SharedInstall, tmp_path: Path, logged: Logged
) -> None:
    copy = _copied(shared_install, tmp_path)
    before = snapshot(copy)

    result = subprocess.run(
        ["bash", str(copy / PROJECT_PLUGIN / "tools" / "devpro.sh"), "uninstall", str(copy)],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=60,
    )

    assert result.returncode == 2
    assert "PATH" in result.stderr
    expect_one(logged, "error", "PATH")
    assert snapshot(copy) == before


def test_uninstall_removes_every_installed_tree_and_narrows_to_one_harness(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    copy = _copied(shared_install, tmp_path)
    monkeypatch.setenv("HOME", str(shared_install.home))
    (copy / ".opencode").mkdir()
    opencode_install = ["install", str(copy), "--harness=opencode"]
    claude_plugin, opencode_plugin = copy / PROJECT_PLUGIN, copy / ".opencode" / "plugins" / "devpro"
    agents = copy / "AGENTS.md"
    status, _, _ = run_verb(opencode_install)
    assert status == 0
    declined = expect_one(logged, "warning", "no include line written", str(copy / "Makefile"), "for harness 'claude'")
    left_store = expect_left_store(logged, copy)
    agents_before, claude_before = agents.read_bytes(), snapshot(claude_plugin)

    status, _, _ = run_verb(["uninstall", str(copy), "--harness=opencode"])

    assert status == 0
    assert not opencode_plugin.exists()
    assert snapshot(claude_plugin) == claude_before
    assert agents.read_bytes() == agents_before

    status, _, _ = run_verb(opencode_install)
    assert status == 0
    logged.expect("warning", declined)
    logged.expect("warning", left_store)
    prior_text = agents.read_text(encoding="utf-8")

    status, _, _ = run_verb(["uninstall", str(copy)])

    assert status == 0
    assert not claude_plugin.exists()
    assert not opencode_plugin.exists()
    assert (copy / ".claude").is_dir()
    assert (copy / ".opencode").is_dir()
    assert agents.read_text(encoding="utf-8") == _without_block(prior_text)
    after = snapshot(copy)

    status, out, _ = run_verb(["uninstall", str(copy), "--harness=opencode"])

    assert status == 0
    assert f"not installed: {copy / '.opencode'} — nothing removed" in out.splitlines()
    assert snapshot(copy) == after

    status, _, _ = run_verb(_argv_for(shared_install, copy))
    assert status == 0
    logged.expect("warning", declined)
    logged.expect("warning", left_store)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "kept.md").write_text("a file the link's target holds\n", encoding="utf-8")
    shutil.rmtree(opencode_plugin)
    opencode_plugin.symlink_to(elsewhere, target_is_directory=True)

    status, _, _ = run_verb(["uninstall", str(copy)])

    assert status == 2
    expect_one(logged, "error", str(opencode_plugin))
    assert not claude_plugin.exists()
    assert opencode_plugin.is_symlink()
    assert (elsewhere / "kept.md").is_file()


@pytest.mark.parametrize(
    "naming",
    [
        pytest.param(lambda copy, harness_dir: [str(copy / harness_dir)], id="harness-dir"),
        pytest.param(lambda copy, harness_dir: [str(copy), f"--subdir={harness_dir}"], id="subdir"),
    ],
)
def test_uninstall_through_a_harness_directory_keeps_the_shared_block(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
    naming: Callable[[Path, str], list[str]],
) -> None:
    copy = _copied(shared_install, tmp_path)
    monkeypatch.setenv("HOME", str(shared_install.home))
    (copy / ".opencode").mkdir()
    status, _, _ = run_verb(["install", str(copy), "--harness=opencode"])
    assert status == 0
    expect_one(logged, "warning", "no include line written", str(copy / "Makefile"), "for harness 'claude'")
    expect_left_store(logged, copy)
    claude_plugin, opencode_plugin = copy / PROJECT_PLUGIN, copy / ".opencode" / "plugins" / "devpro"
    agents, backup = copy / "AGENTS.md", copy / "backup.AGENTS.md"
    agents_before, backup_existed = agents.read_bytes(), backup.exists()
    prior_text = agents.read_text(encoding="utf-8")
    before = snapshot(copy)

    status, out, _ = run_verb(["uninstall", *naming(copy, ".claude"), "--dry-run"])

    assert status == 0
    assert snapshot(copy) == before
    assert not [line for line in out.splitlines() if "AGENTS.md" in line]

    status, _, _ = run_verb(["uninstall", *naming(copy, ".claude")])

    assert status == 0
    assert not claude_plugin.exists()
    assert opencode_plugin.is_dir()
    assert agents.read_bytes() == agents_before
    assert backup.exists() == backup_existed

    status, _, _ = run_verb(["uninstall", *naming(copy, ".opencode")])

    assert status == 0
    assert not opencode_plugin.exists()
    assert agents.read_text(encoding="utf-8") == _without_block(prior_text)


def test_uninstall_with_subdir_removes_the_tree_there(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
) -> None:
    copy = _copied(shared_install, tmp_path)
    monkeypatch.setenv("HOME", str(shared_install.home))
    (copy / ".claude").rename(copy / "alt")
    agents = copy / "AGENTS.md"
    prior_text = agents.read_text(encoding="utf-8")

    status, _, _ = run_verb(["uninstall", str(copy), "--subdir=alt"])

    assert status == 0
    assert not (copy / "alt" / "skills" / "devpro").exists()
    assert (copy / "alt").is_dir()
    assert agents.read_text(encoding="utf-8") == _without_block(prior_text)


@pytest.mark.parametrize(
    ("ending", "expected"),
    [
        (None, None),
        (InputError("refused"), InputError),
        (RuntimeError("boom"), RuntimeError),
    ],
    ids=["returns", "raises-input-error", "raises-other"],
)
def test_held_records_are_logged_again_under_their_source(
    tmp_path: Path, logged: Logged, ending: Exception | None, expected: type[Exception] | None
) -> None:
    target = tmp_path / "target"
    target.mkdir()

    def install(bases: Sequence[Path]) -> None:
        logging.getLogger("devpro.test").warning("left alone: x")
        if ending is not None:
            raise ending

    if expected is None:
        preflight([(target, [])], install=install)
    else:
        with pytest.raises(expected):
            preflight([(target, [])], install=install)

    records = logged.records()
    assert len(records) == 1
    assert records[0]["message"] == "left alone: x"
    assert records[0]["level"] == "debug"
    assert records[0]["source"] == "devpro.test"
