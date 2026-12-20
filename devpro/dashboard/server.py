"""The dashboard: the project's board and the profiler's records, one server on 127.0.0.1.

Neither panel's rendering is this module's. The board panel is `devpro.kanban.server`'s serve
surface — its page, files, payload, moves and served documents, answered by the `KanbanServer` built
over the dashboard's root — and the profiler view is `devpro.profiler.pages`' index and session pages, read
from the stores as they stand. This module adds the routes that hold them apart and the state
endpoint every view's deco reads; the view's deco — the top nav and the frame band — is the
templates' own text, this module adding only the band's per-page facts, the way back and the
dispatcher its lookup names.

Endpoints:

- `GET /`: a `302` to `/board/`'s absolute URL. The board is the landing surface, and it serves from
  `/board/` so its page's assets, its payload and its served documents stay under that path; the
  redirect is the one answer the root owes.
- `GET /profiler/`: the profiler view's static index — `pages.index.index_html` — with the nav and the band,
  the shared layer linked at `/board/board.css` and the decoration's script linked at
  `/profiler/deco.js`; its rows are rendered client-side from the feed below.
- `GET /api/traces`: the index's feed — `pages.index.traces_feed` — one JSON entry per recorded session, the
  rows' one schema. A feed that cannot be assembled answers a `500` naming the exception's text, and
  the index's notice renders it: a store the exact names find and cannot read fails the feed, rather
  than standing in it as an entry of its own.
- `GET /page/<session-id>`: that session's page, with the nav, the band's legend and its return to the
  list, and the dispatcher its lookup names where one dispatched it.
- `GET /board/` and `GET /board/<file>`: the board page and its files, the file resolved beside the
  page, so the page's relative asset names reach them.
- `GET /<path>.md`: a served document, as the board panel serves it.
- `GET /api/state`: `{"state": "live"}`, answered while the server serves, which is the answer the
  shared deco's indicator reads.
- `GET /api/board`, `POST /api/to-design`, `POST /api/to-roadmap`, `POST /api/stop`: the board's
  payload, moves and stop, at the root paths its page and the deco call.
- `POST /api/agent-state`: a session's running dispatches, as the harness bridges post them to the
  address the server writes to the project's `.devpro-temp/.dashboard.url`.
"""

import json
import logging
import os
import signal
import sys
import threading
import time
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
from types import FrameType
from typing import Any
from urllib.parse import unquote, urljoin, urlsplit

from devpro import __version__
from devpro.profiler.address import STOP_PATH, address_file, loopback, post_json
from devpro.profiler.pages.index import index_html, traces_feed
from devpro.profiler.pages.presentation import PAGE_PREFIX, PROFILER_PATH, served_page
from devpro.profiler.pages.session import dispatcher_and_depth, page_for
from devpro.profiler.read import Depth, Dispatcher, joined_sessions, read_sessions
from devpro.profiler.values import Json, git_root

from ..errors import InputError
from ..kanban.server import HOST, KanbanServer

_logger = logging.getLogger(__name__)

BOARD_PATH = "/board/"
# How long a takeover waits for the stopped dashboard's port to come free, and how often it tries.
TAKEOVER_SECONDS = 1.0
TAKEOVER_RETRY_SECONDS = 0.05
STATE_PATH = "/api/state"
TRACES_PATH = "/api/traces"
# The decoration's script: its one source is the shipped file, which the server answers at the
# profiler path the pages name (`/profiler/deco.js`, a link the templates carry) — the board page's
# script names it too. The one policy both panels' pages are served under, so a page cannot load from
# elsewhere and no page frames either.
DECO_SCRIPT = (files("devpro.profiler") / "deco.js").read_text(encoding="utf-8")
# The profiler path's name for that script: one file, served from the one path.
DECO_SCRIPT_PATH = "deco.js"
# The templates' own style and script blocks are inline, and the served pages carry them: the
# pages are first-party, and the render escapes every record field at source (`html.escape`, quoted
# ids, the payload's `<` script-escaped), so 'unsafe-inline' admits them while 'self' keeps
# everything else same-origin.
CONTENT_SECURITY_POLICY = (
    "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; frame-ancestors 'none'"
)
_REFUSED_HOST = '{"error": "requests must name the host the dashboard is served on"}'
_NO_SUCH_PAGE = "No such page"


def profiler_page(
    session: Json,
    *,
    project: str,
    return_to: str | None,
    dispatcher: Dispatcher | None,
    depth: Depth | None = None,
) -> str:
    """A page of the profiler view as the dashboard serves it: the view's own text — the nav opening
    on the project's name, the frame band, the decoration's script, the shared layer linked —
    assembled by `page_for`, this module adding the band's per-page facts, the way back and the
    dispatcher its lookup names. A page's dispatch rows join to their child's end at the read
    boundary, already in the session's records, and its depth-2 chain reads the child's store through
    `depth` beside that join."""
    return page_for(session, project=project, return_to=return_to, dispatcher=dispatcher, depth=depth)


def _take_over(root: str) -> int | None:
    """Ask the dashboard the project's address file names to stop, ignoring the outcome, and return
    the port it named; None where the file names no loopback URL. Nothing is copied from that server
    and no process is ended."""
    try:
        url = address_file(root).read_text(encoding="utf-8").strip()
    except OSError:
        return None
    if not loopback(url):
        return None
    try:
        post_json(urljoin(url, STOP_PATH), {})
    except OSError:
        pass  # the outcome is ignored: a server that did not stop serves on, and the file leaves it
    return urlsplit(url).port


def dashboard_root(directory: str | None = None) -> str:
    """The project the dashboard serves: the directory the command names, or where it names none,
    the directory the command runs in, either up to the nearest directory at or above it holding a
    `.git` entry, which is itself where there is none."""
    start = os.getcwd() if directory is None else os.path.abspath(directory)
    return str(git_root(start) or start)


class DashboardServer(ThreadingHTTPServer):
    """The dashboard serving the project at root — its stores and its board — on HOST at port, 0
    being an ephemeral one.

    `root` is explicit: the project whose profiler stores and git root the profiler view reads,
    and whose files the board panel reads. The command takes it from the directory it names, or
    where it names none, from the directory it runs in; a test names it. The board panel is a
    `KanbanServer` over the same root, which reads the board on construction, so a board file that
    cannot be read refuses the server as InputError naming the file — `error: cannot read: <file>`.
    `start` begins the board's polling of its files, until server_close ends it and closes the
    socket.

    **The takeover.** Before it binds, the server asks the dashboard the project's address file names
    to stop; with port 0 it binds the port that file named where it comes free within
    `TAKEOVER_SECONDS`, else the system's free one. `start` writes its own URL to the file, and
    server_close removes the file where it still names that URL."""

    daemon_threads = True

    def __init__(self, root: str, *, port: int = 0) -> None:
        self.root = root
        self._closed = threading.Event()
        self._published = False
        super().__init__((HOST, port), _Handler, bind_and_activate=False)
        try:
            self._bind(port, previous=_take_over(root))
        except OSError as e:
            self.server_close()
            raise InputError(f"cannot listen: {e.strerror or e}") from e
        try:
            self.board = KanbanServer(root, after=self)
        except OSError as e:
            self.server_close()
            raise InputError(f"cannot read: {e.filename if e.filename is not None else root}") from e

    def _bind(self, port: int, *, previous: int | None) -> None:
        """Bind and listen at port; with port 0 and previous the port a stopped dashboard held, at
        previous where it comes free within `TAKEOVER_SECONDS` — the stopped server releases it only
        once its loop has ended — else at the system's free port. Raises OSError where port cannot be
        bound."""
        if port == 0 and previous is not None:
            deadline = time.monotonic() + TAKEOVER_SECONDS
            while True:
                try:
                    self._listen(previous)
                    return
                except OSError:
                    if time.monotonic() >= deadline:
                        break
                    time.sleep(TAKEOVER_RETRY_SECONDS)
        self._listen(port)

    def _listen(self, port: int) -> None:
        self.server_address = (HOST, port)
        self.server_bind()
        self.server_activate()

    # The one guard and the one reply write each answer a request gets, the board panel's answers
    # included: its `_Handler` takes both from here, once this module is loaded (`KanbanServer`'s
    # `__init__`). It names a handler class, bound below.
    handler: type[BaseHTTPRequestHandler] | None = None

    @property
    def url(self) -> str:
        return f"http://{HOST}:{self.server_address[1]}/"

    @property
    def port(self) -> int:
        return self.server_address[1]

    def profiler_index(self) -> str:
        """The profiler view's static index, as the dashboard serves it: the page's own text under
        the nav and the band, the nav opening on the served project's name — the board's title names
        the same directory — the band carrying no legend — a session's page carries the how-to-read
        one — and its rows rendered by its script from `traces`.

        `CLAUDE_PROJECT_DIR` is not followed — it names the outermost claude session's launch
        directory, which for a terminal-launched server is another project."""
        return served_page(index_html(os.path.basename(self.root)))

    def traces(self) -> bytes:
        """The index's feed as the JSON answer `/api/traces` serves: `traces_feed`'s entries,
        read per request so a session recorded a moment ago is in the next answer."""
        return json.dumps(traces_feed(self.root)).encode("utf-8")

    def page(self, session: str) -> str | None:
        """The page at `/page/<session>`, or nothing where it names no recorded session: the view's
        own text — the nav opening on the served project's name, the band, the shared layer linked —
        with the band's per-page facts, whose return control leads back to the list and whose heading
        names the session that dispatched it, where one did.

        The store read is the page's own; the session is looked up in that one read, and the dispatcher
        its band names beside it, once, as the depth-2 chain's measurements are — one `dispatches` over
        the sessions this read holds, the detector's verdicts off it, and the same sessions threaded to
        the render as `Depth`, so no chain re-reads or rebuilds a child's store. The page of the
        session that named this one is a second render, never a second index."""
        sessions = read_sessions(self.root)
        index = next((index for index, held in enumerate(sessions) if held["id"] == session), None)
        if index is None:
            return None
        dispatcher, depth = dispatcher_and_depth(session, sessions)
        return profiler_page(
            joined_sessions(sessions)[index],
            project=os.path.basename(self.root),
            return_to=PROFILER_PATH,
            dispatcher=dispatcher,
            depth=depth,
        )

    def start(self) -> None:
        """Begin polling the board's files, and write the server's URL to the project's address file,
        where the bridges find it. Called once the server is serving, inside the try whose finally
        closes it, so a construction that fails half-way owns no running thread. A file that cannot
        be written is named on stderr, and the server serves on, no bridge reaching it."""
        self.board.start()
        file = address_file(self.root)
        try:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(self.url + "\n", encoding="utf-8")
        except OSError:
            _logger.error("cannot write: %s", file)
            return
        self._published = True

    def _withdraw(self) -> None:
        """Remove the address file where it still names this server: a later server's is its own."""
        file = address_file(self.root)
        try:
            if file.read_text(encoding="utf-8").strip() == self.url:
                file.unlink()
        except FileNotFoundError:
            pass  # removed already: nothing names this server
        except OSError:
            _logger.error("cannot remove: %s", file)

    def handle_error(self, request: Any, client_address: Any) -> None:
        """A client gone mid-request (a page reloaded during a long poll) is not an error; anything
        else is logged at ERROR as `request failed: <type>: <text>`, with no traceback, never written
        to a stream directly."""
        error = sys.exc_info()[1]
        if not isinstance(error, ConnectionError):
            _logger.error("request failed: %s: %s", type(error).__name__, error)

    def server_close(self) -> None:
        """Close the board panel and the socket, once each, and withdraw the address the server
        published: a bind that failed half-way closes a server whose panel was never composed."""
        if self._closed.is_set():
            return
        self._closed.set()
        if hasattr(self, "board"):
            self.board.server_close()
        if self._published:
            self._withdraw()
        super().server_close()


class _Handler(BaseHTTPRequestHandler):
    server: DashboardServer

    def log_message(self, format: str, *args: Any) -> None:
        """Each request line is logged at DEBUG."""
        _logger.debug(format, *args)

    def do_GET(self) -> None:
        if not self._local_host():
            return
        try:
            self._answer()
        except Exception as e:  # an exception no route anticipates: answered, not a closed connection
            self._fail(e)

    def _answer(self) -> None:
        url = urlsplit(self.path)
        path = unquote(url.path)
        if path in ("", "/"):
            self._redirect(f"http://{HOST}:{self.server.port}{BOARD_PATH}")
        elif path == STATE_PATH:
            self._send(
                HTTPStatus.OK,
                json.dumps({"state": "live", "version": __version__}).encode("utf-8"),
                "application/json",
            )
        elif path == PROFILER_PATH:
            self._send(
                HTTPStatus.OK, self.server.profiler_index().encode("utf-8"), "text/html; charset=utf-8", page=True
            )
        elif path == TRACES_PATH:
            self._send(HTTPStatus.OK, self.server.traces(), "application/json", page=True)
        elif path == PROFILER_PATH + DECO_SCRIPT_PATH:
            self._send(HTTPStatus.OK, DECO_SCRIPT.encode("utf-8"), "text/javascript")
        elif path.startswith(BOARD_PATH):
            self._board(self.path[len(BOARD_PATH) - 1 :])
        elif path.startswith(PAGE_PREFIX):
            page = self.server.page(path[len(PAGE_PREFIX) :])
            if page is None:
                self.send_error(HTTPStatus.NOT_FOUND, _NO_SUCH_PAGE)
            else:
                self._send(HTTPStatus.OK, page.encode("utf-8"), "text/html; charset=utf-8", page=True)
        else:
            self._board(self.path)

    def do_POST(self) -> None:
        if self._local_host():
            self._board(urlsplit(self.path).path, method="POST")

    def _board(self, path: str, *, method: str = "GET") -> None:
        """Answer a request the board panel owns, with the panel's own handler over this request and
        onto this connection: the board's host guard and its Content-Security-Policy travel with it,
        and its routes are reached at the paths its page calls — `/board/` hands the page's assets
        over as their bare names, which resolve beside the page. path is the request's own path with
        the board prefix taken off, its query kept where it has one: the payload's `since` is the
        query, and a panel handed the path alone answers every long poll at once."""
        handler = self.server.board.panel_handler(self.request, self.client_address)
        handler.path = path
        handler.command = self.command
        handler.headers = self.headers
        handler.rfile = self.rfile
        handler.requestline = self.requestline
        handler.request_version = self.request_version
        handler.wfile = self.wfile
        (handler.do_POST if method == "POST" else handler.do_GET)()

    def _local_host(self) -> bool:
        """Refuse a request naming a host or port other than the dashboard's own (DNS rebinding)."""
        port = getattr(self.server, "dashboard", self.server).port
        if self.headers.get("Host") in (f"{HOST}:{port}", f"localhost:{port}"):
            return True
        self._send(HTTPStatus.FORBIDDEN, _REFUSED_HOST.encode("ascii"), "application/json")
        return False

    def _send(self, status: int, body: bytes, content_type: str, *, page: bool = False) -> None:
        """Send one response; page marks an answer a browser could load as a page, the dashboard's
        own and the board panel's, which carry the policy, framed or loaded from elsewhere."""
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if page:
            self.send_header("Content-Security-Policy", CONTENT_SECURITY_POLICY)
        self.end_headers()
        self.wfile.write(body)

    def _fail(self, error: Exception) -> None:
        """Answer a request no route anticipated, the exception's text for the operator: the dashboard
        serves `127.0.0.1` and the operator could read the server log, so the answer says what went
        wrong rather than closing the connection on a traceback nobody sees."""
        self._send(
            HTTPStatus.INTERNAL_SERVER_ERROR,
            json.dumps({"error": str(error)}).encode("utf-8"),
            "application/json",
        )

    def _redirect(self, location: str) -> None:
        """Answer with a redirect to location, under the policy a page is served under: it is an
        answer a browser follows into a page, so it carries the page's headers as the pages do."""
        self.send_response(HTTPStatus.FOUND)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", CONTENT_SECURITY_POLICY)
        self.end_headers()


# The board panel's handler takes its guard and its reply from here (`KanbanServer`'s `__init__`).
DashboardServer.handler = _Handler


def _interrupt(signum: int, frame: FrameType | None) -> None:
    """End the server as Ctrl-C does. It never calls `server.shutdown()`: the handler runs on the
    thread `serve_forever` loops on, and `shutdown` waits for that loop to end."""
    raise KeyboardInterrupt


def serve(directory: str | None, port: int) -> None:
    """Serve the dashboard of the project directory is in, or with None the project the current
    directory is in, until interrupted or stopped, the URL printed once on stdout. A port that
    cannot be bound and a board file that cannot be read refuse as InputError, before the URL."""
    server = DashboardServer(dashboard_root(directory), port=port)
    try:
        signal.signal(signal.SIGTERM, _interrupt)
        if hasattr(signal, "SIGHUP"):  # native Windows defines no SIGHUP
            signal.signal(signal.SIGHUP, _interrupt)
        _logger.info("%s", server.url)
        server.start()
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
