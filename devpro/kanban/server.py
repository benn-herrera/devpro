"""The kanban server: the board of one project, kept live by polling the files it reads, with the moves
between Roadmap and Design, and the agents column read from the sessions' agent states of their running
dispatches, held in memory alone. It keeps no UI state, and it binds no socket: the dashboard serves it
as its board panel, and answers the routes below onto the dashboard's connection.

Endpoints, each answering JSON but the page's files and the served documents:

- `GET /` and `GET /<file>`: the page's files, from the package's `assets/` directory.
- `GET /<path>.md`: a file `board.served_files` names — its docstring gives the set — as
  `text/markdown`, read-only; any other path is 404.
- `GET /api/board?since=<version>`: the board payload — `version`, the board as `board`'s model reads
  it, the `plan_columns` its page draws, the `mode` the board is in, the running dispatches as
  `agents`, each package card's `dispatch_colors`, the `project`'s name, and `devpro_version`, the
  version its connection indicator names; where `since` is the version the server
  holds, the answer waits until the board changes or `LONG_POLL_SECONDS` pass.
- `GET` or `POST /api/stop`: answers `{}`, then stops the server serving the panel. Any method or
  body asks it; the page's `POST` with `{}` is its own choice, not the endpoint's requirement.
- `POST /api/to-design` `{"card": <a roadmap or parked card as served>}`: move the card's ticket into
  the active design (for a parked card, the link ticket written for it).
- `POST /api/to-roadmap` `{"card": <a design card as served>, "target": <the Roadmap separator
  nearest above the drop, as served, or null>}`: move the card's ticket out of the design into
  `ROADMAP.md`.

  Both answer the board payload with `written`, the files written relative to the project root in
  the order written; 409 with `{"error": ...}` where refused, writing nothing; 500 with `{"error":
  "cannot write: <file>", "written": [...]}` where a write fails, and with `{"error": "cannot read:
  <file>"}` where a file the move reads cannot be read.
- `POST /api/agent-state`: one session's running dispatches, as a harness bridge reports them, of the
  shape `_AGENT_STATE_FIELDS` holds — a row for each field and nested field, its key, whether the
  body must carry it, its check and the 400 text a failing value is answered with; answers `{}` where
  held or dropped as older than the one held, 400 with `{"error": ...}` naming the field where the
  body is not of that shape, and 409 where its `project` is not the board's.
"""

import json
import logging
import os
import threading
from collections.abc import Callable
from dataclasses import asdict, dataclass, replace
from datetime import datetime
from http.server import BaseHTTPRequestHandler
from importlib.resources import files
from typing import Any, ClassVar
from urllib.parse import parse_qs, unquote, urlsplit

from .. import __version__
from ..dicing.textfile import read_text
from ..doccheck.planform import Plan
from ..profiler.address import SNAPSHOT_PATH, STOP_PATH
from ..profiler.read import DISPATCH_HUES
from .board import (
    DispatchDot,
    MoveRefused,
    MoveWriteFailed,
    board_mode,
    move_to_design,
    move_to_roadmap,
    plan_columns,
    read_board,
    root_relative,
    served_files,
    sha256,
    watched_files,
)

_logger = logging.getLogger(__name__)

HOST = "127.0.0.1"
POLL_SECONDS = 0.25
LONG_POLL_SECONDS = 25.0
_CONTENT_TYPES = {".html": "text/html", ".js": "text/javascript", ".css": "text/css"}
_UNREADABLE = "unreadable"


def _file_digests(root: str) -> dict[str, str | None]:
    """Each watched file's content digest; None where it is not a file, `_UNREADABLE` where it is
    one that cannot be read."""
    digests: dict[str, str | None] = {}
    for path in watched_files(root):
        if not os.path.isfile(path):
            digests[path] = None
            continue
        try:
            digests[path] = sha256(read_text(path))
        except OSError:
            digests[path] = _UNREADABLE
    return digests


class BadRequest(Exception):
    """A request the server cannot act on; the message says why."""


class AgentStateRefused(Exception):
    """An agent state of the right shape the board does not hold: another project's."""


@dataclass
class _Report:
    """One session's agent state as the board holds it."""

    pid: int  # the harness process the session runs in; the agent state is dropped once it is gone
    taken_at: datetime  # when the bridge read the harness's account; a later one held drops this
    agents: list[dict[str, str]]  # each running dispatch's reported fields, `id` always among them


@dataclass(frozen=True)
class _Field:
    """One field of the agent state's shape: its dotted key, whether the body must carry it, the check
    its value must pass — `None` where any JSON value does — and the 400 text a check fails with."""

    key: str
    required: bool
    check: Callable[[Any], bool] | None = None
    refusal: str = ""


def _is_text(value: Any) -> bool:
    """Whether value is non-empty text."""
    return isinstance(value, str) and bool(value)


def _is_object(value: Any) -> bool:
    """Whether value is a JSON object."""
    return isinstance(value, dict)


def _is_array(value: Any) -> bool:
    """Whether value is a JSON array."""
    return isinstance(value, list)


def _is_pid(value: Any) -> bool:
    """Whether value is a positive integer, a bool not being one."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def _is_moment(value: Any) -> bool:
    """Whether value reads as an ISO 8601 moment carrying its offset."""
    try:
        return isinstance(value, str) and datetime.fromisoformat(value).tzinfo is not None
    except ValueError:
        return False


# The agent state's shape, `the-agents-column.md`'s: its fields, the nesting's objects above the fields
# nested in them, and an `agents[]` row's fields standing in `_AGENT_FIELDS` alone. `_report_of` applies
# the table in row order, each row's value read from the object its dotted key nests it in — the object
# of the key standing before it — and each refusal the 400 text it raises.
_AGENT_FIELDS = ("id", "name", "model", "target")
_AGENT_STATE_FIELDS = (
    _Field("project", True, _is_text, "project must be non-empty text"),
    _Field("source", True, _is_object, "source must be a dict"),
    _Field("source.harness", True, _is_text, "source.harness must be non-empty text"),
    _Field("source.session", True, _is_text, "source.session must be non-empty text"),
    _Field("source.pid", True, _is_pid, "source.pid must be a positive integer"),
    _Field("taken_at", True, _is_moment, "taken_at must be an ISO 8601 moment with its offset"),
    _Field("agents", True, _is_array, "agents must be a list"),
    *(
        _Field(f"agents[].{name}", name == "id", _is_text, f"agents[].{name} must be non-empty text")
        for name in _AGENT_FIELDS
    ),
)


def _report_of(body: dict[str, Any]) -> tuple[str, str, str, _Report]:
    """The project, harness and session an agent state body names, and the report it holds. Raises
    BadRequest naming the field where the body is not of `_AGENT_STATE_FIELDS`' shape — a row's
    required field absent, or a value its check refuses — and an `agents` list holding anything but
    objects, which names no row of the row's own fields' shape."""
    found = body.get("agents")
    if isinstance(found, list) and not all(isinstance(agent, dict) for agent in found):
        raise BadRequest("agents must hold objects")
    read: dict[str, Any] = {}
    for field in _AGENT_STATE_FIELDS:
        parent, _, name = field.key.rpartition(".")
        if not parent:
            holder = body
        elif parent.endswith("[]"):
            rows = read[parent[: -len("[]")]]
            if not rows:
                continue  # no row to check, and an empty `agents` is a session running none
            holder = next((row for row in rows if name in row), rows[0])
        else:
            holder = read[parent]
        if name not in holder:
            if field.required:
                raise BadRequest(f"{field.key} is required")
            continue
        if field.check is not None and not field.check(holder[name]):
            raise BadRequest(field.refusal)
        read[field.key] = holder[name]
    project, source, taken_at = read["project"], read["source"], datetime.fromisoformat(read["taken_at"])
    return project, source["harness"], source["session"], _Report(source["pid"], taken_at, read["agents"])


def _alive(pid: int) -> bool:
    """Whether pid names a live process: signal 0 finds it, or is refused permission to signal it,
    which only a live process refuses."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _unreadable(e: OSError, reading: str) -> str:
    """The file an OSError names, else reading, the path being read."""
    return e.filename if e.filename is not None else reading


class KanbanServer:
    """The board of the project at root, as the dashboard's board panel. Reads the board on
    construction, raising OSError where a file it reads cannot be read; `start` begins polling the
    files, and sweeping out the held agent states of sessions whose process has ended, every
    POLL_SECONDS, until server_close.

    The panel binds no socket of its own: its answers are written onto the dashboard's. The dashboard
    takes a handler over the request it has read, `panel_handler`, and answers with the panel's routes
    the paths its page calls. Its own `GET` or `POST /api/stop` stops the dashboard serving it."""

    def __init__(self, root: str, *, after: Any) -> None:
        """after is the dashboard server the panel answers onto, whose address it reports, which its
        `POST /api/stop` asks to stop, which this panel's handler sends its replies through, and whose
        guard stands before either panel's routes."""
        self.root = root
        self._lock = threading.Condition()
        self._stop = threading.Event()
        self._poller = threading.Thread(target=self._poll, name="kanban-poll", daemon=True)
        self._reported: str | None = None  # the unreadable file last named on stderr
        self._digests = _file_digests(root)
        self._version = 1
        # The sessions' agent states, by harness and session, in the order each session first reported.
        self._held: dict[tuple[str, str], _Report] = {}
        # Each running agent's hue, by harness and agent id, in the order each first appeared.
        self._hues: dict[tuple[str, str], int] = {}
        self._appeared = 0  # the agents that have appeared since the board started
        self._agents: list[dict[str, Any]] = []  # the agents column's cards, in `_hues`' order
        self._read_board()
        self.dashboard = after
        _Handler._local_host = type(after).handler._local_host
        _Handler._send = type(after).handler._send

    def panel_handler(self, request: Any, client_address: Any) -> "_Handler":
        """A handler over a request the dashboard has read, the board's own `do_` answering it."""
        return _Handler(request, client_address, self, read_request=False)

    def start(self) -> None:
        """Begin polling the watched files. Called once the server is serving, inside the try whose
        finally closes it, so a construction that fails half-way owns no running thread."""
        self._poller.start()

    @property
    def url(self) -> str:
        """The board's URL at the dashboard serving it."""
        return f"http://{HOST}:{self.dashboard.server_address[1]}/"

    def shutdown(self) -> None:
        """Stop the server this board's answers are written by: the dashboard's."""
        self.dashboard.shutdown()

    def server_close(self) -> None:
        """End the polling. A panel binds no socket and runs no loop of its own: there is nothing
        here to close."""
        self._stop.set()
        if self._poller.is_alive():
            self._poller.join()
        with self._lock:
            self._lock.notify_all()

    def payload(self, since: str | None) -> dict[str, Any]:
        """The board payload, once its version differs from since; at most LONG_POLL_SECONDS late."""
        with self._lock:
            if since is not None:
                self._lock.wait_for(lambda: str(self._version) != since or self._stop.is_set(), LONG_POLL_SECONDS)
            return self._payload()

    def to_design(self, body: dict[str, Any]) -> dict[str, Any]:
        card = _field(body, "card", dict)
        with self._lock:
            return self._moved(lambda: move_to_design(self.root, card, read=self._board.sha256))

    def to_roadmap(self, body: dict[str, Any]) -> dict[str, Any]:
        card = _field(body, "card", dict)
        target = body.get("target")
        if target is not None and not isinstance(target, dict):
            raise BadRequest("target must be a dict or null")
        with self._lock:
            return self._moved(lambda: move_to_roadmap(self.root, card, target=target, read=self._board.sha256))

    def agent_state(self, body: dict[str, Any]) -> dict[str, Any]:
        """Hold body, one session's agent state, in the place of the one held for its harness and
        session, unless that one was taken later, when body is dropped. The column is read again only
        where body's agents differ from the replaced one's. Raises BadRequest where body is not of the
        agent state's shape, AgentStateRefused where its project, resolved, is not the board's root
        resolved; neither changes anything held."""
        project, harness, session, report = _report_of(body)
        if os.path.realpath(project) != os.path.realpath(self.root):
            raise AgentStateRefused(f"the agent state is of {project}, not of the project this board serves")
        with self._lock:
            held = self._held.get((harness, session))
            if held is None or held.taken_at <= report.taken_at:
                self._held[(harness, session)] = report
                if report.agents != (held.agents if held else []):
                    self._held_changed()
        return {}

    def _moved(self, move: Callable[[], list[str]]) -> dict[str, Any]:
        """Make move, then read the board again; the payload with the files written. A write that
        fails still reads the board again, as the files written have changed. A board read that fails
        in either case is named on stderr and leaves the move's result as it is."""
        try:
            written = move()
        except MoveWriteFailed:
            self._refresh_or_report()
            raise
        self._refresh_or_report()
        return {**self._payload(), "written": written}

    def _payload(self) -> dict[str, Any]:
        mode = board_mode(self._plan)
        columns = plan_columns(mode)
        packages = [
            replace(pkg, dispatch_colors=_dots(pkg.id, self._agents) if pkg.state in columns else [])
            for pkg in self._board.packages
        ]
        board = asdict(self._board)
        board.pop("plan")
        board["packages"] = [asdict(package) for package in packages]
        return {
            "version": self._version,
            "board": board,
            "plan_columns": list(columns),
            "mode": mode,
            "agents": self._agents,
            "project": os.path.basename(self.root),
            "devpro_version": __version__,
        }

    def _poll(self) -> None:
        while not self._stop.wait(POLL_SECONDS):
            with self._lock:
                self._refresh_or_report()
                self._sweep()

    def _sweep(self) -> None:
        """Drop every held agent state whose session's process is gone."""
        gone = [key for key, report in self._held.items() if not _alive(report.pid)]
        for key in gone:
            del self._held[key]
        if gone:
            self._held_changed()

    def _held_changed(self) -> None:
        """Read the agents column again from what is held, and wake the open pages. An agent new to the
        column takes the lowest hue no agent in it wears, else, every hue worn, the hue its count of
        earlier appearances gives; it keeps that hue while it stays, and an agent that leaves frees
        its hue and is forgotten."""
        running: dict[tuple[str, str], dict[str, Any]] = {}
        for (harness, session), report in self._held.items():
            for agent in report.agents:
                running.setdefault((harness, agent["id"]), _card(agent, session=session))
        for key in [key for key in self._hues if key not in running]:
            del self._hues[key]
        for key in running:
            if key not in self._hues:
                worn = set(self._hues.values())
                free = next((hue for hue in range(1, DISPATCH_HUES + 1) if hue not in worn), None)
                self._hues[key] = free if free is not None else self._appeared % DISPATCH_HUES + 1
                self._appeared += 1
        self._agents = [{**running[key], "hue": hue} for key, hue in self._hues.items()]
        self._version += 1
        self._lock.notify_all()

    def _refresh_or_report(self) -> None:
        try:
            self._refresh()
        except OSError as e:
            self._report(_unreadable(e, self.root))

    def _refresh(self) -> None:
        """Read the board again where a watched file changed. Raises OSError where a file cannot be
        read, keeping the last good board and the last digests, so the next refresh reads again."""
        digests = _file_digests(self.root)
        if digests == self._digests:
            return
        self._read_board()
        self._digests = digests
        self._reported = None
        self._version += 1
        self._lock.notify_all()

    def _read_board(self) -> None:
        """Read the board, whose model carries the plan its mode is read from — the one the board read
        once, and None where the project has no active plan."""
        self._board = read_board(self.root)
        self._plan: Plan | None = self._board.plan

    def _report(self, path: str) -> None:
        if path != self._reported:
            _logger.error("cannot read: %s", path)
            self._reported = path


def _card(agent: dict[str, str], *, session: str) -> dict[str, Any]:
    """An agent state's agent as the agents column draws it, hue apart: its id, name, model and target as
    reported, None where not, and the session that reported it, whose page the card links."""
    return {
        "id": agent["id"],
        "name": agent.get("name"),
        "model": agent.get("model"),
        "session": session,
        "plan_target": agent.get("target"),
    }


def _dots(package: str, agents: list[dict[str, Any]]) -> list[DispatchDot]:
    """A package card's dots: the running agents whose target is the package, in the column's order."""
    return [DispatchDot(agent["hue"], agent["name"]) for agent in agents if agent["plan_target"] == package]


def _field(body: dict[str, Any], name: str, kind: type) -> Any:
    value = body.get(name)
    if not isinstance(value, kind):
        raise BadRequest(f"{name} must be a {kind.__name__}")
    return value


def _asset(name: str) -> tuple[bytes, str] | None:
    """The page file name, as served, and its content type; None where the page has no such file."""
    content_type = _CONTENT_TYPES.get(os.path.splitext(name)[1])
    if content_type is None:
        return None
    for entry in (files(__package__) / "assets").iterdir():
        if entry.name == name and entry.is_file():
            return entry.read_text(encoding="utf-8").encode("utf-8"), f"{content_type}; charset=utf-8"
    return None


def _document(root: str, url_path: str) -> tuple[bytes, str] | None:
    """The served file url_path, percent-decoded (a byte that is not UTF-8 decoded as a name holds
    it), names, and its content type; None where it names none or that file cannot be read. The file
    read is the one `served_files` names, an absolute path this function never derives from
    url_path."""
    try:
        wanted = unquote(url_path[1:], errors="surrogateescape")
        path = next((p for p in served_files(root) if root_relative(root, p) == wanted), None)
        if path is None:
            return None
        text = read_text(path)
    except OSError:
        return None
    return text.encode("utf-8", "surrogateescape"), "text/markdown; charset=utf-8"


class _Handler(BaseHTTPRequestHandler):
    server: KanbanServer  # type: ignore[assignment]  # stdlib's `BaseServer`; this handler answers only its own
    # The dashboard's guard and reply write one answer per request, its own ask answering every route
    # of either panel before either panel's handler runs; the dashboard imports this module, so it
    # binds these here once it is loaded (`KanbanServer`'s `__init__`). Each is a method bound to
    # this class, so `self` is its first argument.
    _local_host: ClassVar[Callable[[Any], bool]]
    _send: ClassVar[Callable[..., None]]

    def __init__(self, *args: Any, read_request: bool = True, **kwargs: Any) -> None:
        """A handler over a request the dashboard has already read when read_request is false: its
        `do_` answers onto that server's connection, and this one reads no request line again."""
        self._read_request = read_request
        super().__init__(*args, **kwargs)

    def handle_one_request(self) -> None:
        if not self._read_request:
            self.close_connection = True
            return
        super().handle_one_request()

    _ACTIONS = {
        "/api/to-design": KanbanServer.to_design,
        "/api/to-roadmap": KanbanServer.to_roadmap,
        SNAPSHOT_PATH: KanbanServer.agent_state,
    }
    _STOP = STOP_PATH

    def log_message(self, format: str, *args: Any) -> None:
        """Each request line is logged at DEBUG."""
        _logger.debug(format, *args)

    def do_GET(self) -> None:
        if not self._local_host():
            return
        url = urlsplit(self.path)
        if url.path == self._STOP:
            self._stop()
            return
        if url.path == "/api/board":
            since = parse_qs(url.query).get("since")
            self._send_json(200, self.server.payload(since[0] if since else None))
            return
        asset = _asset("index.html" if url.path == "/" else url.path[1:]) or _document(self.server.root, url.path)
        if asset is None:
            self._send_json(404, {"error": f"no such file: {url.path}"}, page=True)
            return
        self._send(200, *asset, page=True)

    def do_POST(self) -> None:
        if not self._local_host():
            return
        path = urlsplit(self.path).path
        if path == self._STOP:
            self._stop()
            return
        action = self._ACTIONS.get(path)
        if action is None:
            self._send_json(404, {"error": f"no such endpoint: {self.path}"})
            return
        if self.headers.get_content_type() != "application/json":
            self._send_json(415, {"error": "the body must be application/json"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if length < 0:
                raise BadRequest("Content-Length must not be negative")
            body = json.loads(self.rfile.read(length))
            if not isinstance(body, dict):
                raise BadRequest("the body must be a JSON object")
            self._send_json(200, action(self.server, body))
        except (ValueError, BadRequest) as e:
            self._send_json(400, {"error": str(e)})
        except (MoveRefused, AgentStateRefused) as e:
            self._send_json(409, {"error": str(e)})
        except MoveWriteFailed as e:
            self._send_json(500, {"error": str(e), "written": e.written})
        except OSError as e:
            root = self.server.root
            self._send_json(500, {"error": f"cannot read: {root_relative(root, _unreadable(e, root))}"})

    def _stop(self) -> None:
        """Answer `{}` to a stop and shut the server this panel answers onto: the answer is written
        before the shutdown, whose call returns only once the serve_forever has ended. Any method or
        body asks the stop — the page's own `{}` JSON body is its choice, not the endpoint's."""
        self._send_json(200, {})
        self.server.shutdown()

    def _send_json(self, status: int, payload: dict[str, Any], *, page: bool = False) -> None:
        self._send(status, json.dumps(payload).encode("ascii"), "application/json", page=page)
