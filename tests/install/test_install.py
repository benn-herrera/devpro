import logging
import shutil
from collections.abc import Callable, Sequence
from pathlib import Path

import pytest

from devpro.errors import InputError
from devpro.install.install import SHIPPED_PACKAGES
from devpro.install.runner_file import install_include_lines
from devpro.preflight import preflight
from tests.install.conftest import STORE_LINE, SharedInstall, expect_left_store, expect_one, snapshot
from tests.logcheck import Logged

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


def test_two_harness_install_reports_a_left_store_once_per_run(
    shared_install: SharedInstall,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    copy = _copied(shared_install, tmp_path)
    (copy / ".opencode").mkdir()
    monkeypatch.setenv("HOME", str(shared_install.home))
    stores = copy / ".devpro-temp"
    left_store = (str(stores / "claude-profiler"), str(stores / ".profiler-claude"))
    # Each opencode run also declines to write its include line beside claude's, once.
    include_declined = ("no include line written", str(copy / "Makefile"))

    def warnings_naming(values: tuple[str, ...]) -> list[str]:
        return [
            str(record["message"])
            for record in logged.records()
            if record["level"] == "warning" and all(value in str(record["message"]) for value in values)
        ]

    # A dry run where claude is up to date and opencode would change, the install, then a rerun where
    # both are up to date.
    for extra in (["--dry-run"], [], []):
        before = len(warnings_naming(left_store))

        status, _, _ = run_verb([*_argv_for(shared_install, copy), *extra])

        assert status == 0
        messages = warnings_naming(left_store)
        assert len(messages) == before + 1, f"run {extra}: {messages[before:]}"
        logged.expect("warning", messages[-1])
        logged.expect("warning", warnings_naming(include_declined))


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


def _missing_target(tmp_path: Path) -> tuple[list[str], tuple[str, ...]]:
    target = tmp_path / "missing"
    return ["install", str(target)], (str(target),)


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


@pytest.mark.parametrize(
    "case",
    [_missing_target, _unexpanded_home, _subdir_outside, _two_harnesses, _no_harness, _linked_install_directory],
    ids=["missing-target", "unexpanded-home", "subdir-outside", "two-harnesses", "no-harness", "linked-install-dir"],
)
def test_install_refusals_write_nothing(
    case: Callable[[Path], tuple[list[str], tuple[str, ...]]],
    tmp_path: Path,
    scratch_home: Path,
    monkeypatch: pytest.MonkeyPatch,
    run_verb: RunVerb,
    logged: Logged,
) -> None:
    monkeypatch.chdir(tmp_path)
    argv, named = case(tmp_path)
    before, home_before = snapshot(tmp_path), snapshot(scratch_home)

    status, _, _ = run_verb(argv)

    assert status == 2
    expect_one(logged, "error", *named)
    assert snapshot(tmp_path) == before
    assert snapshot(scratch_home) == home_before


def test_user_level_install_writes_nothing_beside_the_plugin(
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
    assert [path.name for path in (scratch_home / ".claude").iterdir()] == ["skills"]
    expect_one(logged, "warning", str(plugin))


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


def test_mage_install_keeps_the_agents_file_and_removes_a_stray(tmp_path: Path, run_verb: RunVerb) -> None:
    skills = tmp_path / "Mage" / "Skills"
    plugin = skills / "devpro"
    plugin.mkdir(parents=True)
    operator = "# The operator's own notes\n\nKept as written.\n"
    (plugin / "CLAUDE.md").write_text(operator, encoding="utf-8", newline="")
    (plugin / "stray.md").write_text("a file no install writes\n", encoding="utf-8")

    status, _, _ = run_verb(["install", str(skills)])

    assert status == 0
    assert not (plugin / "stray.md").exists()
    agents = (plugin / "CLAUDE.md").read_bytes()
    assert agents.startswith(operator.encode("utf-8"))
    _assert_one_block(agents.decode("utf-8"))
    for name in ("Makefile", "justfile", ".gitignore", ".devpro-temp"):
        assert not (skills / name).exists()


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
