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
from tests.profiler.test_record_fixtures import CAPTURE_SET_RUNNING

from .conftest import Client, project

# The dispatches `capture/`'s records open and no close ends, the set `test_record_fixtures.py`
# states over the reader: the run a resume keeps open, and a dispatch no store of the set holds.
CAPTURE_RUNNING = CAPTURE_SET_RUNNING

# The opencode store under a project root: `.profiler-opencode`, where the capture writes its records.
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
    assert status == 200, "GET api/board"
    return [card["id"] for card in json.loads(body)["agents"]]


def test_the_capture_s_stores_stand_in_the_served_agents(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. `test_board_payload.py` reads hand-built stores, so the fixture
    set through the SERVED payload is this module's alone: a panel or server change that filters,
    caps or re-keys the served array drops or reorders the real capture's cards and no payload test
    fails.

    `capture/`'s 15 stores served whole: every dispatch the set's opens name, no close ends and no
    child's own last record is an idle stands in `agents` while the board serves, and no other does.
    The idle-only store, the acknowledgment naming no child and the dispatcher that names itself open
    no card. The set's dispatch `ses_output` is excluded by the reader's `child_episodes` end contract
    alone — its resumed run's idle — and `ses_runner` by its own idle the same way;
    `test_record_fixtures.py` reads both, so a board deriving the end it finds no record for ends
    neither."""
    root = _fixture_root(tmp_path, "capture")
    client = serve(root)

    assert sorted(_agents(client)) == sorted(CAPTURE_RUNNING)
    assert sorted(CAPTURE_RUNNING) == [
        "ses_background",
        "ses_ended",
        "ses_grandchild",
        "ses_plan_a",
        "ses_plan_b",
        "ses_plan_c",
        "ses_plan_d",
        "ses_plan_e",
        "ses_runner",
        "ses_running",
        "ses_unstarted",
    ]


def test_the_close_set_s_poll_serves_the_set_s_own_running_child_while_it_serves(tmp_path: Path, serve) -> None:
    """`clauses.TEST_PRECONDITION`. This module alone reads a fixture set's own records — a child's
    discovery, its resume, an `ended` — through the served payload: a second poll that re-derives
    only on change serves the first read again, and the record-level test never reaches it.

    `close-set/`'s four stores served whole, each parent acknowledging the child its store closes: the
    first read serves `a-child`, resumed past the discovery that follows its run and so back in the
    running set, in its place after `b-child`, ended by a close newer than its discovery. The poll after
    it serves the same one: `a-child`'s store holds no acknowledgment, and the close that ended
    `b-child` stands where every read finds it."""
    root = _fixture_root(tmp_path, "close-set")
    client = serve(root)

    reads_ = [_agents(client), _agents(client)]

    assert reads_ == [["a-child"], ["a-child"]]
