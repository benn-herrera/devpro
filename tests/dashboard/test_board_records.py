"""The board reads the capture's record fixtures: `tests/fixtures/profiler-records/`, the stores the
shipped `profiler.ts` writes, held to it by `tests/profiler/opencode-capture.test.ts` and read by
`devpro/profiler/read.py` (`tests/profiler/test_record_fixtures.py`).

The dashboard's other tests derive their running set from stores `tests/dashboard/conftest.py`'s
`store` writes by hand: acknowledgment records naming a child, and nothing else the capture writes.
Here the stores are the fixture sets' own files, copied whole into the store directory the capture
writes, and read through the board the dashboard serves — the `agents` the board page's script draws
its cards from — twice, the second read after the server read the stores again. The board page's
rendering is not asserted here: the page drawing its cards from this payload is the drive's live
half, judged on this repository's own dashboard."""

import json
import shutil
from pathlib import Path

from devpro.profiler.values import NEW_STORE_PREFIX
from tests.fixtures import fixture_file

from .conftest import Client, project

# The dispatches `capture/`'s records open and no close ends, as `read.py` reads the set: the run a
# resume keeps open, and a dispatch no store of the set holds.
CAPTURE_RUNNING = [
    "ses_background",
    "ses_plan_a",
    "ses_plan_b",
    "ses_plan_c",
    "ses_plan_d",
    "ses_plan_e",
    "ses_unstarted",
    "ses_grandchild",
]

# The store the capture writes for opencode, `profiler.ts`'s `TRACE_DIR` from the project root.
STORE = Path(".devpro-temp") / f"{NEW_STORE_PREFIX}opencode"


def _fixture_root(tmp_path: Path, fixture_set: str) -> Path:
    """A project root whose opencode store holds the fixture set `fixture_set`'s files, written the
    way `tests/profiler/test_record_fixtures.py`'s `_root` writes them."""
    root = project(tmp_path / "proj", {})
    shutil.copytree(fixture_file("profiler-records") / fixture_set, root / STORE)
    return root


def _agents(client: Client) -> list[str]:
    """The ids of the running set the board serves, in the payload's order."""
    status, _, body = client.get("api/board")
    assert status == 200
    return [card["id"] for card in json.loads(body)["agents"]]


def test_the_capture_s_stores_stand_in_the_served_agents(tmp_path: Path, serve) -> None:
    """A dashboard test reads the hand-built stores alone (`conftest.py`'s `store`: acknowledgments
    naming children, and nothing else the capture writes), so a record shape the real capture writes —
    an acknowledgment's fields, an idle-only store, a discovery's record — standing in or dropping out
    of the board's `agents` against the leaf fails no dashboard test.

    `capture/`'s fourteen stores served whole: every dispatch the set's opens name and no close ends
    stands in `agents` while the board serves, and no other does. The idle-only store, the
    acknowledgment naming no child, the dispatcher that names itself and a child whose incomplete run
    its own idle ends open no card."""
    root = _fixture_root(tmp_path, "capture")
    client = serve(root)

    assert sorted(_agents(client)) == sorted(CAPTURE_RUNNING)


def test_the_close_set_s_poll_serves_the_set_s_own_running_child_while_it_serves(tmp_path: Path, serve) -> None:
    """A dashboard test reading hand-built stores alone never reaches a fixture set's own record — a
    child's discovery, its resume, an `ended` — as the board reads it.

    `close-set/`'s four stores served whole, each parent acknowledging the child its store closes: the
    first read serves `a-child`, resumed past the discovery that follows its run and so back in the
    running set, in its place after `b-child`, ended by a close newer than its discovery. The poll after
    it serves the same one: `a-child`'s store holds no acknowledgment, and the close that ended
    `b-child` stands where every read finds it."""
    root = _fixture_root(tmp_path, "close-set")
    client = serve(root)

    reads_ = [_agents(client), _agents(client)]

    assert reads_ == [["a-child"], ["a-child"]]
