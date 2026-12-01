"""The test fixtures read from disk, under the directory each runner takes by name.

A fixture is a file a test reads, never one that drove a run: a file that vouches for the world its
producing runner copied is the removed stand-ins' shape, and a fixture stands in its place only where
what it holds is the input a shipped function is measured over.

`profiler-records/` is the opencode record format's one fixture set, written by
`just regenerate-profiler-fixtures` from the scenario in `tests/profiler/capture-scenario.ts`. `capture/`
holds the stores the shipped `profiler.ts` writes over that scenario's host-shape inputs, which
`tests/profiler/opencode-capture.test.ts` holds the capture to as file text, so a field the capture gains,
renames or drops fails there until the files are regenerated. `close-set/` holds the closes and resumes
both close-set readers decide on: the capture's resumes and ends, and the resolver's discoveries. The
Python reader's tests, `tests/profiler/test_record_fixtures.py`, read both.
"""

from pathlib import Path

FIXTURES = Path(__file__).parent


def fixture_file(name: str) -> Path:
    """The fixture written under `name` in this directory."""
    return FIXTURES / name
