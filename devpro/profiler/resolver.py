"""The zombie resolver: the stores' second writer class beside the capture, the board's zombie
resolution as a persisted discovery.

It reads the running set the pure reader derives, reads the host's active map, and writes a discovery
event into each child's store the stores hold running and the map omits — a close the reader reads, so
the card is gone and the next cycle discovers nothing. The board server runs it after each read of the
stores; nothing here renders, and the reader stays pure.
"""

import json
import re
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

from .read import Dispatch, read_sessions, running_dispatches
from .values import SCHEMA_VERSION, TRACE_DIR, Json, _iso

# The event this module writes into a child's store, its `at` the comparison's own moment: a close, an
# event and no tool. `read.py`'s `DISCOVERED`.
DISCOVERED = "discovered"

# The host's local server, as the capture's plugin runs inside it: `session.active()`'s operation, read
# over the HTTP API at the port the host serves.
HOST_URL = "http://127.0.0.1:4096"


def resolve(
    directory: Path | str,
    active: Callable[[], set[str] | None],
    *,
    now: Callable[[], datetime] | None = None,
) -> list[str]:
    """Write a discovery event into each running dispatch's store the host's active map omits, and return
    the ids written; nothing where the map names every one, or cannot be read.

    `active` answers the host's active map's session ids, or nothing where the read failed: a read that
    failed discovers nothing, since absence from a map nobody read is no end. A child whose store holds no
    record is no zombie — it was acknowledged and never started, the capture's own guard — and one whose
    harness names no store is read from none. A discovery ends the dispatch at its own moment, so the next
    cycle reads the running set without it."""
    named = active()
    if named is None:
        return []
    sessions = {session["id"]: session for session in read_sessions(directory)}
    moment = _iso(now() if now is not None else datetime.now(timezone.utc))
    written = []
    for dispatch in running_dispatches(directory):
        if dispatch.id in named or not _store_holds(sessions.get(dispatch.id)):
            continue
        with _trace(directory, dispatch).open("a", encoding="utf-8") as store:
            store.write(_line(dispatch, moment) + "\n")
        written.append(dispatch.id)
    return written


def host_active(url: str = HOST_URL, *, timeout: float = 2.0) -> set[str] | None:
    """The host's active map — `GET /session/active`, the `{ <session id>: { type } }` of the sessions the
    host holds running — as the ids it names, or nothing where it cannot be read: the read the capture's
    plugin makes through `session.active()`, over the host's HTTP API."""
    try:
        with urlopen(f"{url}/session/active", timeout=timeout) as answer:
            active = json.loads(answer.read())
    except (OSError, URLError, ValueError):
        return None
    return set(active) if isinstance(active, dict) else None


def _store_holds(session: Json | None) -> bool:
    """Whether the read holds records of the child's id: a child acknowledged and never started holds
    none, and is no zombie. The store is found by the id alone — `read_sessions` reads one session per
    trace, named for it — and a claude dispatch is never a child session, its records the dispatching
    store's."""
    return session is not None and bool(session["records"])


def _trace(directory: Path | str, dispatch: Dispatch) -> Path:
    """The store a dispatch's child writes its records to: the child's own session file in its store, its
    harness's — the store the reader found the child's records in, and never the other harness's."""
    return Path(directory) / TRACE_DIR.parent / f".profiler-{dispatch.harness}" / f"{_safe(dispatch.id)}.jsonl"


def _safe(child: str) -> str:
    """A session id as the capture spells its store's name, `capture.session_file`'s substitution."""
    return re.sub(r"[^\w.-]", "_", str(child))


def _line(dispatch: Dispatch, moment: str) -> str:
    """The discovery event's line: the record's identifying fields alone — `v`, `harness`, `session`, the
    `event` naming the discovery and `at` — and no tool, model, agent type or duration."""
    record: Json = {
        "v": SCHEMA_VERSION,
        "harness": dispatch.harness,
        "session": dispatch.id,
        "event": DISCOVERED,
        "at": moment,
    }
    return json.dumps(record, separators=(",", ":"))
