"""The TEST_SURFACE_MAP's shape: most specific first, first match wins, every test file routed.

The map's resolution is first match: a path takes its surfaces from the first row whose
prefix matches it, and the rows stand most specific first by design — a file named by a specific
row runs under that row's surface, and the broader rows below catch what no specific row names.
The defects this suite pins: a row standing below a broader one never runs, so the surface it
names goes untested for every path it was written for; and a test file no row routes, or one
routed only to a surface that never collects it. Which surfaces exist and which paths each one
runs is `test.sh --list`'s single answer, built once from the map and the runner's explicit cases
and read here — a reader that re-derived the rule instead could disagree with the runner that
applies it.
"""

import functools
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEST_SH = ROOT / "devtools/scripts/test.sh"


def _rows() -> list[list[str]]:
    justfile = (ROOT / "justfile").read_text(encoding="utf-8")
    block = re.search(r'TEST_SURFACE_MAP := "\n(.*?)"\n', justfile, re.S)
    assert block is not None, "the justfile carries no TEST_SURFACE_MAP block"
    return [line.split() for line in block.group(1).strip().splitlines()]


@functools.lru_cache(maxsize=1)
def _listing() -> dict[str, list[str]]:
    """The runner's surface-to-path listing: every surface it can run mapped to the run paths it
    passes pytest, a surface with no path mapped to an empty list (`test.sh --list`)."""
    printed = subprocess.run(
        [str(TEST_SH), "--list"],
        cwd=ROOT,
        env={
            **os.environ,
            "PROJECT_ROOT": str(ROOT),
            "JUST": "just",
            "JUSTFILE": str(ROOT / "justfile"),
            "VENV_PYTHON": "python3",
        },
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    listing: dict[str, list[str]] = {}
    for line in printed.splitlines():
        name, *paths = line.split()
        listing[name] = paths
    return listing


def _explicit() -> list[str]:
    match = re.search(r"^explicit_surfaces=\((.*?)\)$", TEST_SH.read_text(encoding="utf-8"), re.M)
    assert match is not None, "test.sh carries no explicit_surfaces line"
    return match.group(1).split()


def _row_of(path: str, rows: list[list[str]]) -> list[str]:
    """The surfaces the map's first row matching `path` names, the resolution `test-changed.sh`
    walks: an exact row names its path, a `/` row everything under it, a `*` glob a top-level
    name."""
    for prefix, *surfaces in rows:
        if path == prefix or (prefix.endswith("/") and path.startswith(prefix)):
            return surfaces
        if prefix.startswith("*") and "/" not in path and Path(path).match(prefix):
            return surfaces
    return []


def test_a_broader_row_never_shadows_a_specific_one() -> None:
    rows = _rows()
    for i, (prefix, *_) in enumerate(rows):
        for earlier, *_ in rows[:i]:
            shadowed = (earlier.endswith("/") and prefix.startswith(earlier)) or prefix == earlier
            assert not shadowed, (
                f"row '{prefix}' is shadowed by the earlier row '{earlier}': its surface "
                "never runs — order rows most specific first"
            )


def test_every_surface_field_names_known_surfaces() -> None:
    # ALL is the wildcard, not a surface a path routes to, and the listing prints it because the
    # control rows carry it: the rows' real surface fields are what must be known.
    known = set(_listing())
    for prefix, *surfaces in _rows():
        assert surfaces, f"row '{prefix}' names no surface"
        unknown = {name for name in surfaces if name != "ALL"} - known
        assert not unknown, f"row '{prefix}' names unknown surface(s): {sorted(unknown)}"


def test_every_explicit_surface_opens_a_case_arm() -> None:
    """Every name `explicit_surfaces` carries is a case arm `test.sh` opens. The defect: a name
    kept after its arm is deleted prints in every unknown-surface error, offering a surface no
    run can reach."""
    arms = set(re.findall(r"^\s{4}([\w-]+)\)", TEST_SH.read_text(encoding="utf-8"), re.M))
    for name in _explicit():
        assert name in arms, (
            f"explicit_surfaces names '{name}', which opens no case arm: the unknown-surface "
            "error would offer a surface no run can reach"
        )


def test_every_surface_the_rows_and_cases_name_is_in_the_listing() -> None:
    """Every surface the map's rows and `explicit_surfaces` name is one the runner can run, so the
    listing prints it. The defect: a name that is neither derived nor an explicit case, offered
    to a caller by the map or the line while no run reaches it."""
    listing = set(_listing())
    for prefix, *surfaces in _rows():
        for name in surfaces:
            assert name in listing, f"row '{prefix}' names '{name}', which the listing omits"
    for name in _explicit():
        assert name in listing, f"explicit_surfaces names '{name}', which the listing omits"


def test_a_test_file_routes_to_a_surface_that_runs_it() -> None:
    """Under the shadowing design every test file routes: the first row matching it names at least
    one surface, and that surface's run paths include the file — the specific surface runs a
    change, the broader rows catch what no specific row names. The defects: a test file no row
    matches is unrouted, and a file routed to a surface whose paths never collect it is a change
    that re-runs nothing."""
    rows = _rows()
    listing = _listing()
    for tree in ("devpro", "devtools", "tests"):
        for path in sorted((ROOT / tree).rglob("*.py")):
            if not (path.name.startswith("test_") or path.name.endswith("_test.py")):
                continue
            test_file = path.relative_to(ROOT).as_posix()
            routed = {name for name in _row_of(test_file, rows) if name != "ALL"}
            assert routed, f"'{test_file}' matches no map row: a change to it routes to no surface"
            runs_it = {
                name
                for name in routed
                if any(test_file == run or test_file.startswith(run) for run in listing.get(name, []))
            }
            assert runs_it, (
                f"'{test_file}' routes to {sorted(routed)}, none of which runs it: their run paths "
                "never collect the file, so a change to it re-runs nothing"
            )
