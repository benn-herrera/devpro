"""The preflight `install` and `install-agents-file` run before writing anything: the unchanged install,
run into a scratch copy of the paths it manages, and that copy compared with the target. The result
decides the run: the target is up to date and untouched, or `--dry-run` prints what would change, or
the real install runs. The install itself decides what is written, run where its writes cannot reach
the target; `install._install_managed_paths` names where it may write."""

import filecmp
import logging
import os
import shutil
import stat
import tempfile
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

from devpro import log
from devpro.errors import InputError

_logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Difference:
    """What an install would do to its target, each path a real one: the files it would create and the
    directories, those files whose bytes or mode it would change, the files and directories it would
    remove, and the `WARNING`-and-above records it would log — what it would leave alone or skip — each
    as its level and its message naming the real target. `created` and `removed` hold every path,
    `created_directories` and `removed_directories` the ones that are directories, which the dry run
    prints with a trailing `/`."""

    created: tuple[Path, ...]
    changed: tuple[Path, ...]
    removed: tuple[Path, ...]
    reports: tuple[tuple[int, str], ...]
    created_directories: tuple[Path, ...] = ()
    removed_directories: tuple[Path, ...] = ()

    def is_empty(self) -> bool:
        return not (self.created or self.changed or self.removed)


def _scratch_bases(bases: Sequence[Path], *, scratch: Path) -> tuple[list[Path], list[int]]:
    """Each real base's counterpart under `scratch`, in order, and the indexes of the outermost bases. A
    base inside an earlier one, both made absolute and normalized, sits at the same position below that
    one's counterpart, so the relation between them holds in the copy; any other base is outermost and
    sits at `scratch/<index>/<its own name>`."""
    normalized = [Path(os.path.normpath(base.absolute())) for base in bases]
    placed: list[Path] = []
    outermost: list[int] = []
    for index, base in enumerate(bases):
        nesting = next(
            (
                (earlier, normalized[index].relative_to(normalized[earlier]))
                for earlier in range(index)
                if normalized[index].is_relative_to(normalized[earlier])
            ),
            None,
        )
        if nesting is None:
            placed.append(scratch / str(index) / base.name)
            outermost.append(index)
        else:
            earlier, relative = nesting
            placed.append(placed[earlier] / relative)
    return placed, outermost


def _copy_managed(managed: Sequence[tuple[Path, Sequence[str]]], *, scratch_bases: Sequence[Path]) -> None:
    """Copy each managed path that exists to the same position below its base's counterpart: a directory
    as its tree, a file as its bytes, and a symlink as the link it is, pointing where it pointed. A
    directory a managed path sits in is
    created where the real one exists, since an install's checks read whether it does; where a regular
    file stands in its place instead, or in a base's, the outermost such file is copied, so the install
    meets the same obstacle. A directory the real tree does not hold is never created: the run makes
    it, and that is what the comparison reads."""
    for (base, paths), scratch_base in zip(managed, scratch_bases):
        if base.is_dir():
            scratch_base.mkdir(parents=True, exist_ok=True)
        elif base.is_file():
            scratch_base.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(base, scratch_base)
            continue
        for relative in paths:
            real, copy = base / relative, scratch_base / relative
            if real.parent.is_dir():
                (scratch_base / real.parent.relative_to(base)).mkdir(parents=True, exist_ok=True)
            else:
                obstacle = _outermost_file_in_place_of_a_parent(base, relative)
                if obstacle is not None:
                    (scratch_base / obstacle).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(base / obstacle, scratch_base / obstacle)
            if real.is_symlink():
                copy.symlink_to(os.readlink(real))
            elif real.is_dir():
                shutil.copytree(real, copy, symlinks=True, dirs_exist_ok=True)
            elif real.is_file():
                shutil.copy2(real, copy)


def _outermost_file_in_place_of_a_parent(base: Path, relative: str) -> Path | None:
    """The outermost parent directory of `relative`, below `base`, where something other than a
    directory stands instead, when that is a regular file; otherwise None."""
    obstacle = next(
        (
            parent
            for parent in reversed(tuple(Path(relative).parents)[:-1])
            if (base / parent).exists() and not (base / parent).is_dir()
        ),
        None,
    )
    return obstacle if obstacle is not None and (base / obstacle).is_file() else None


def _tree(base: Path) -> tuple[set[Path], set[Path]]:
    """Every file and every directory below `base`, relative to it, `base` read as it resolves so a
    spelling that reaches the tree through a symlink reads the same one. A symlink below `base` is named
    as the file it is and never followed: what it points at, inside `base` or out, is what the run
    leaves as it found it. `base` itself is not followed: a base that is a symlink — an install
    directory about to be refused for holding the devpro-copy link — reads as the empty tree, so the
    preflight raises the run's own refusal rather than writing through the link into the copy."""
    files: set[Path] = set()
    directories: set[Path] = set()
    if base.is_symlink():
        return files, directories
    for directory, subdirs, names in os.walk(base):
        links = [name for name in subdirs if Path(directory, name).is_symlink()]
        for name in [*links, *names]:
            files.add(Path(directory, name).relative_to(base))
        subdirs[:] = [name for name in subdirs if name not in links]
        directories.update(Path(directory, name).relative_to(base) for name in subdirs)
    return files, directories


def _differs(copy: Path, real: Path) -> bool:
    """Whether `copy` and `real` differ in bytes or in permission bits."""
    if not (copy.exists() and real.exists()):
        return copy.exists() != real.exists()
    if not filecmp.cmp(copy, real, shallow=False):
        return True
    return stat.S_IMODE(copy.stat().st_mode) != stat.S_IMODE(real.stat().st_mode)


def _in_real_terms(message: str, *, scratch_bases: Sequence[Path], bases: Sequence[Path]) -> str:
    """`message` with every scratch base replaced by the real base it stands for, the longest first so
    a base nested in another is replaced whole."""
    for scratch_base, base in sorted(zip(scratch_bases, bases), key=lambda pair: len(str(pair[0])), reverse=True):
        message = message.replace(str(scratch_base), str(base))
    return message


def preflight(
    managed: Sequence[tuple[Path, Sequence[str]]], *, install: Callable[[Sequence[Path]], None]
) -> Difference:
    """The difference `install` would make to the files `managed` names, found by running it into a
    scratch copy of them and comparing. `managed` is (base, paths relative to it) per real directory the
    install writes under, outermost first; `install` takes the bases it is to write under, in the same
    order. The run is held (`log.held()`): none of its records reaches the console, each is logged again
    at `DEBUG` as it stands, under its own source, whether the run returns or raises, and its `WARNING`-and-above records are kept as the difference's reports. An
    `InputError` it raises, or an `OSError` the copy or the run raises, is raised as an `InputError`;
    each names the real bases. The copy is removed before this returns."""
    bases = [base for base, _ in managed]
    with tempfile.TemporaryDirectory() as temp:
        # Resolved here, before anything takes a scratch name: a base spelled through a symlink still
        # reaches the real tree, and every path the install is handed must be below the scratch copy.
        bases = [base.resolve() for base in bases]
        managed = [(base, paths) for base, (_, paths) in zip(bases, managed)]
        scratch = Path(temp).resolve()
        scratch_bases, outermost = _scratch_bases(bases, scratch=scratch)
        # A nested base's files are found through the base that holds it.
        outer = [(bases[index], scratch_bases[index]) for index in outermost]
        held: list[logging.LogRecord] = []
        try:
            _copy_managed(managed, scratch_bases=scratch_bases)
            before = [_tree(scratch_base) for _, scratch_base in outer]
            with log.held() as held:
                install(scratch_bases)
        except (InputError, OSError) as exc:
            raise InputError(_in_real_terms(str(exc), scratch_bases=scratch_bases, bases=bases)) from exc
        finally:
            for record in held:
                logging.getLogger(record.name).debug("%s", record.getMessage())
        reports = tuple(
            (record.levelno, _in_real_terms(record.getMessage(), scratch_bases=scratch_bases, bases=bases))
            for record in held
            if record.levelno >= logging.WARNING
        )
        parts = [
            _base_difference(base, scratch_base=scratch_base, before=entry)
            for (base, scratch_base), entry in zip(outer, before)
        ]
    return Difference(
        created=tuple(path for part in parts for path in part.created),
        changed=tuple(path for part in parts for path in part.changed),
        removed=tuple(path for part in parts for path in part.removed),
        reports=reports,
        created_directories=tuple(path for part in parts for path in part.created_directories),
        removed_directories=tuple(path for part in parts for path in part.removed_directories),
    )


def _base_difference(base: Path, *, scratch_base: Path, before: tuple[set[Path], set[Path]]) -> Difference:
    """What the run did below one outermost base: `scratch_base` as the run left it compared with `base`,
    `before` the files and directories the copy held before the run. Its reports are empty: they are the
    whole run's, not one base's."""
    prior, prior_directories = before
    after, after_directories = _tree(scratch_base)
    # A directory the install moved reads as the old directory removed and each of its files created
    # under the new name, rather than each old file also listed as removed.
    moves = _moves(
        base,
        prior=prior,
        prior_directories=prior_directories,
        after=after | after_directories,
        scratch_base=scratch_base,
    )
    # Named so a moved store's files do not read as a second set of removals beside the directory that
    # held them.
    moved_away = set(moves) | {path for old in moves for path in prior if path.is_relative_to(old)}
    # What the run wrote: each file under its own name, and each directory it made and left
    # holding nothing — the scratch directory among them — which is the install's own write.
    # A directory made to hold a file the run wrote is that file's, and the dry run names the
    # file, as it always has.
    made = after_directories - prior_directories
    left_empty = {
        relative
        for relative in made - set(moves.values())
        if not any(other != relative and other.is_relative_to(relative) for other in after | after_directories)
    }
    removed_at = (prior - after - moved_away) | (prior_directories - after_directories)
    return Difference(
        created=tuple(base / relative for relative in sorted(after - prior - set(moves.values()) | left_empty)),
        changed=tuple(
            base / relative for relative in sorted(after & prior) if _differs(scratch_base / relative, base / relative)
        ),
        removed=tuple(base / relative for relative in sorted(removed_at)),
        reports=(),
        created_directories=tuple(base / relative for relative in sorted(left_empty)),
        # A path the run no longer holds as a directory reads as one where it stood as a directory:
        # a directory link is a file to the comparison — never followed — and the directory it was
        # to the operator, which a created one reads as too.
        removed_directories=tuple(
            base / relative
            for relative in sorted(removed_at)
            if relative in prior_directories or (base / relative).is_symlink() and relative not in moved_away
        ),
    )


def _moves(
    base: Path,
    *,
    prior: set[Path],
    prior_directories: set[Path],
    after: set[Path],
    scratch_base: Path,
) -> dict[Path, Path]:
    """Each directory the run removed, paired with the directory it created in its place with the same
    files: a store the install renamed.

    The removed directory is gone from the copy, so its files are read from `base`, the real tree the
    preflight has not touched; the created one is read from the copy, and the two must hold the same files
    byte for byte. Only a directory beside the removed one, under the removed one's parent, is a
    candidate."""
    removed = sorted(prior_directories - after)
    appeared = [path for path in sorted(after - prior) if (scratch_base / path).is_dir()]
    moves: dict[Path, Path] = {}
    for old in removed:
        files = sorted(path for path in prior if path.is_relative_to(old) and path != old)
        for match in appeared:
            if old.parent == match.parent and _same_files(base, old, files, scratch_base / match):
                moves[old] = match
                break
    return moves


def _same_files(base: Path, old: Path, files: Sequence[Path], copy: Path) -> bool:
    """Whether `copy` holds the files the departed directory `old` held, `files` its snapshot paths
    relative to `base`, each under the same relative name and byte for byte."""
    held, _ = _tree(copy)
    names = {Path(path).relative_to(old) for path in files}
    return held == names and all(not _differs(base / old / name, copy / name) for name in names)


def _shown(path: Path, *, report_root: Path, directory: bool = False) -> str:
    """`path` relative to `report_root` where it sits below it, else whole, with the trailing `/` a
    directory reads with. Which paths are directories is the difference's to say, never the path on disk:
    a created directory is not there yet, and a removed one is gone. A removed directory link is one of
    them, named by the difference — reading it back would follow it to whatever stands at its target."""
    shown = str(path.relative_to(report_root)) if path.is_relative_to(report_root) else str(path)
    return f"{shown}/" if directory else shown


def run_preflighted(
    managed: Sequence[tuple[Path, Sequence[str]]],
    *,
    install: Callable[[Sequence[Path]], None],
    dry_run: bool,
    target: Path,
    report_root: Path,
    prepared_directories: Sequence[Path] = (),
) -> None:
    """Run `install` into the real bases only where `preflight` finds it would change something. Where
    it would change nothing, report `target` up to date and write nothing — where `prepared_directories`
    name real paths the install creates when missing, not even then: the run would make them. With
    `dry_run`, print what
    would be created, changed and removed, each path relative to `report_root`, and write nothing.
    The preflight's run is held, not printed. Where nothing is written, what the install would have
    left alone or skipped is logged at its own level; the real install logs its own."""
    difference = preflight(managed, install=install)
    if difference.is_empty() and not prepared_directories:
        _logger.info("up to date: %s — nothing written", target)
        _print_reports(difference)
        return
    if not dry_run:
        install([base for base, _ in managed])
        return
    _logger.info("dry run, nothing written — the install would change these files under %s:", report_root)
    created_directories = [*prepared_directories, *difference.created_directories]
    for group, paths, is_directory in (
        ("created", difference.created, created_directories),
        ("changed", difference.changed, ()),
        ("removed", difference.removed, difference.removed_directories),
    ):
        if paths:
            _logger.info("%s:", group)
            for path in paths:
                _logger.info("  %s", _shown(path, report_root=report_root, directory=path in is_directory))
    _print_reports(difference)


def _print_reports(difference: Difference) -> None:
    for level, message in difference.reports:
        _logger.log(level, "%s", message)
