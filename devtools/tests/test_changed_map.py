"""The TEST_SURFACE_MAP's shape: most specific first, first match wins.

The map's resolution is first match: a path takes its surfaces from the first row whose
prefix matches it, and a broader row standing below a specific one is shadowed — dead text.
The defect this suite pins: an unordered row never runs, so the surface it names goes
untested for every path it was written for. test.sh derives its pytest surfaces' run paths from
the map, so a surface is a name a row routes to; the surfaces test.sh still runs as explicit cases
— not path routing — are the ones its `explicit_surfaces` line names, and this suite holds the
map's rows to both sets: a row naming any name neither defines is a surface the runner cannot run.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _surfaces() -> set[str]:
    """The surface names test.sh can run: every map row's surface whose path the derivation passes
    to pytest — a trailing `/`, a path that is a directory, or a `.py` file, `derived_dirs`' rule —
    plus the explicit cases test.sh's `explicit_surfaces` line names and the map's ALL keyword. A
    row naming a surface no such row and no explicit case defines is one test.sh refuses."""
    test_sh = (ROOT / "devtools/scripts/test.sh").read_text(encoding="utf-8")
    explicit = re.search(r"^explicit_surfaces=\((.*?)\)$", test_sh, re.M)
    assert explicit is not None, "test.sh carries no explicit_surfaces line"
    derived = {
        name
        for prefix, *surfaces in _rows()
        for name in surfaces
        if prefix.endswith("/") or prefix.endswith(".py") or (ROOT / prefix).is_dir()
    }
    return derived | set(explicit.group(1).split())


def _rows() -> list[list[str]]:
    justfile = (ROOT / "justfile").read_text(encoding="utf-8")
    block = re.search(r'TEST_SURFACE_MAP := "\n(.*?)"\n', justfile, re.S)
    assert block is not None, "the justfile carries no TEST_SURFACE_MAP block"
    return [line.split() for line in block.group(1).strip().splitlines()]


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
    known = _surfaces()
    for prefix, *surfaces in _rows():
        assert surfaces, f"row '{prefix}' names no surface"
        unknown = set(surfaces) - known
        assert not unknown, f"row '{prefix}' names unknown surface(s): {sorted(unknown)}"
