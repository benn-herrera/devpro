"""`devpro uninstall TARGET [--harness=NAME] [--subdir=DIR] [--dry-run]`: each installed tree standing at
TARGET removed — its install directory, whole, and the agents-file block its install wrote — one harness
at a time, each behind the install's preflight. The directories, and which agents file an install
writes, are decided by the install's own resolution and predicates, so the two verbs agree on every
one."""

import logging
from collections.abc import Sequence
from pathlib import Path

from devpro.components import NAME
from devpro.context import harness_named, harnesses
from devpro.errors import InputError
from devpro.harness import Harness
from devpro.preflight import run_preflighted

from .agents_file import agents_file_destination, checked_block_removal, write_block_removal
from .install import (
    agents_file_directory,
    every_entry_below,
    holds_installed_plugin,
    is_the_running_copy,
    refuse_symlinked_install_directory,
    replaced,
)
from .install_target import (
    InstallTarget,
    is_home,
    is_user_dir,
    require_existing_target,
    require_outside_package_source,
    require_subdir_inside,
    resolve_install_target,
)

_logger = logging.getLogger(__name__)


def _bound(resolved: InstallTarget) -> Harness:
    return harness_named(resolved.harness).bound(NAME)


def _install_directory(resolved: InstallTarget) -> Path:
    return resolved.harness_dir / _bound(resolved).plugin_dir


def _agents_file(resolved: InstallTarget) -> tuple[Path, Path] | None:
    """The agents file an install at `resolved` writes, and the directory holding it; None where that
    install writes none."""
    harness, harness_dir = _bound(resolved), resolved.harness_dir
    directory = agents_file_directory(
        harness_dir, harness, project=resolved.project_root, user_level=is_user_dir(harness, harness_dir)
    )
    if directory is None:
        return None
    return agents_file_destination(directory, harness), directory


def _has_installed_tree(resolved: InstallTarget) -> bool:
    """Whether an installed tree stands at `resolved`: its install directory holds each harness-rendered
    file every install of the plugin writes, carrying its marker, or is a symlink."""
    root = _install_directory(resolved)
    return root.is_symlink() or holds_installed_plugin(root, _bound(resolved))


def _installed_trees(target: Path, *, subdir: str | None) -> list[InstallTarget]:
    """Each harness resolved as an install into `target` with `subdir` resolves it, in harness name order,
    where an installed tree stands there. In the home directory a harness that takes no user-level install
    has no tree, and is not resolved."""
    at_home = is_home(target)
    resolved = (
        resolve_install_target(target, harness=name, plugin=NAME, subdir=subdir, verb="uninstall")
        for name, harness in sorted(harnesses().items())
        if harness.user_level or not at_home
    )
    return [tree for tree in resolved if _has_installed_tree(tree)]


def uninstall_target(target: Path, *, harness: str | None, subdir: str | None, dry_run: bool) -> None:
    """Uninstall every installed tree at `target`, or `harness`'s alone, in harness name order, each as
    its own uninstall: a refusal stops the run, naming its harness, and earlier uninstalls stand. Where
    none stands, report it and write nothing."""
    require_existing_target(target, verb="uninstall")
    require_outside_package_source(target, verb="uninstall")
    if subdir is not None:
        require_subdir_inside(subdir)

    trees = _installed_trees(target, subdir=subdir)
    run = trees if harness is None else [tree for tree in trees if tree.harness == harness]
    if not run:
        where = target
        if harness is not None and (harness_named(harness).user_level or not is_home(target)):
            where = resolve_install_target(
                target, harness=harness, plugin=NAME, subdir=subdir, verb="uninstall"
            ).harness_dir
        _logger.info("not installed: %s — nothing removed", where)
        return
    for index, tree in enumerate(run):
        # The trees at this one's project root that stand once it is gone. A dry run removes nothing, so
        # those this run reaches up to and including this one are dropped here, not found missing.
        removed = run[: index + 1]
        standing = [other for other in _installed_trees(tree.project_root, subdir=None) if other not in removed]
        try:
            uninstall_for_harness(tree, standing=standing, dry_run=dry_run)
        except InputError as exc:
            raise InputError(f"harness '{tree.harness}': {exc}") from exc


def uninstall_for_harness(resolved: InstallTarget, *, standing: Sequence[InstallTarget], dry_run: bool) -> None:
    """Uninstall the tree at `resolved` behind the preflight: its install directory removed whole, and the
    agents-file block its install wrote removed unless a tree in `standing` keeps its block in that same
    file. With `dry_run`, print what would change and write nothing."""
    harness_dir, project = resolved.harness_dir, resolved.project_root
    root = _install_directory(resolved)
    block = _agents_file(resolved)
    if block is not None and any(_agents_file(other) == block for other in standing):
        block = None
    under_project: list[str] = []
    under_harness_dir: list[str] = []
    if block is not None:
        destination, directory = block
        under = under_project if directory == project else under_harness_dir
        removal = checked_block_removal(destination)
        under += [path.relative_to(directory).as_posix() for path in removal.paths]
    managed = [
        (project, under_project),
        (harness_dir, under_harness_dir),
        (root, every_entry_below(root)),
    ]
    real = [base for base, _ in managed]
    run_preflighted(
        managed,
        install=lambda bases: _uninstalled(bases, real=real, block=block),
        dry_run=dry_run,
        target=harness_dir,
        report_root=project,
        verb="uninstall",
    )


def _uninstalled(bases: Sequence[Path], *, real: Sequence[Path], block: tuple[Path, Path] | None) -> None:
    """Remove the installed tree from the install directory `bases[2]`, below the project root `bases[0]`
    and the harness directory `bases[1]`; `real` are the bases the run is for, where `bases` are a scratch
    copy of them. `block` is the real agents file whose block goes, and the real base directory holding
    it, or None where none goes. Every check runs before the first removal; the agents file's paths stand
    where they lie inside the install directory."""
    root, real_root = bases[2], real[2]
    refuse_symlinked_install_directory(real_root, verb="uninstall")
    if is_the_running_copy(real_root):
        raise InputError(
            f"uninstall refuses '{real_root}': devpro is running from this installation's own copy, which the "
            "uninstall would remove — run the `devpro` command on PATH instead; nothing written"
        )
    removal = None
    if block is not None:
        destination, directory = block
        scratch_directory = bases[list(real).index(directory)]
        removal = checked_block_removal(scratch_directory / destination.relative_to(directory))
    keep = frozenset(
        ()
        if removal is None
        else (path.relative_to(root).as_posix() for path in removal.paths if path.is_relative_to(root))
    )
    replaced(root, keep=keep)
    if root.is_dir() and not any(root.iterdir()):
        root.rmdir()
        _logger.info("removed %s", root)
    else:
        _logger.info("removed everything below %s but its agents file", root)
    if removal is not None:
        write_block_removal(removal)
