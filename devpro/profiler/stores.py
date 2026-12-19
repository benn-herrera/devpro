"""The profiler's stores: the move an install and an `init` make from the store
naming before the rename. Imports the store facts alone, so the install, which renames on every run, pays for
no other module of the package.
"""

from dataclasses import dataclass
from pathlib import Path

from .values import NEW_STORE_PREFIX, TRACE_DIR

OLD_STORE_SUFFIX = "-profiler"
# The old-pattern store names an install and an `init` rename, each to its `.profiler-*` name: the
# claude and opencode captures' stores, and nothing else a project's `.devpro-temp/` holds. An
# operator's own directory can carry the suffix — Claude Code's convention is to — and a rename
# matching the shape alone takes it.
OLD_STORES = ("claude", "opencode")


def old_store_name(store: str) -> str | None:
    """The `.profiler-*` name the old-pattern store `store` takes, or nothing where it is no old-pattern
    store's name, nor a name of the new pattern either."""
    if store.endswith(OLD_STORE_SUFFIX) and store[: -len(OLD_STORE_SUFFIX)] in OLD_STORES:
        return NEW_STORE_PREFIX + store[: -len(OLD_STORE_SUFFIX)]
    return None


@dataclass(frozen=True)
class StoreRenamed:
    """An old-pattern store moved to its new name."""

    old: Path
    new: Path

    @property
    def line(self) -> str:
        return f"renamed {self.old} → {self.new}"


@dataclass(frozen=True)
class StoreLeftInPlace:
    """An old-pattern store left as it stands because its new name is already taken."""

    old: Path
    new: Path

    @property
    def line(self) -> str:
        return (
            f"left {self.old} in place: {self.new} already exists, so its traces were not merged — "
            "merge or delete the old store yourself"
        )


StoreMove = StoreRenamed | StoreLeftInPlace


def _old_stores(directory: Path | str) -> list[tuple[Path, Path]]:
    """Each old-pattern store under `directory`'s `.devpro-temp/`, beside the path of its new name, in
    walk order."""
    stores = Path(directory) / TRACE_DIR.parent
    pairs: list[tuple[Path, Path]] = []
    for old in sorted(stores.glob(f"*{OLD_STORE_SUFFIX}")) if stores.is_dir() else []:
        new = old_store_name(old.name)
        if new is not None and old.is_dir():
            pairs.append((old, stores / new))
    return pairs


def stores_left_in_place(directory: Path | str) -> list[StoreLeftInPlace]:
    """The old-pattern stores under `directory`'s `.devpro-temp/` that `rename_stores` leaves in place,
    their new names already taken, in walk order. A read: nothing is renamed."""
    return [StoreLeftInPlace(old, new) for old, new in _old_stores(directory) if new.exists()]


def rename_stores(directory: Path | str) -> list[StoreMove]:
    """Rename the project's old-pattern stores under `directory`'s `.devpro-temp/`, each to its
    `.profiler-*` name, and return what became of each old store, in the order the stores are walked.

    A rename is returned as `StoreRenamed`. A store whose new name is already taken is left as it
    stands and returned as `StoreLeftInPlace`: the stores' contents are never merged, and merging or
    deleting the old store is the operator's call, not this call's. Any other name is left alone, the
    new pattern's own included, so a second run touches nothing."""
    moves: list[StoreMove] = []
    for old, new in _old_stores(directory):
        if new.exists():
            moves.append(StoreLeftInPlace(old, new))
            continue
        old.rename(new)
        moves.append(StoreRenamed(old, new))
    return moves
