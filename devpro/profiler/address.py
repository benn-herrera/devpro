"""The dashboard's address: the file a serving dashboard writes its URL to, the URL form it prints, and
the one post either side of that address makes. The dashboard's server and the harness bridges both
import it, and it loads neither the server nor the board, so a hook-run bridge pays for neither."""

import http.client
import json
import re
import urllib.request
from pathlib import Path
from typing import Any

# The address file, under the project root the dashboard serves.
ADDRESS_FILE = Path(".devpro-temp") / ".dashboard.url"
POST_TIMEOUT_S = 1.0
# The board panel's routes a bridge or a takeover posts to, each matched against a request's path.
SNAPSHOT_PATH = "/api/agent-state"
STOP_PATH = "/api/stop"


def address_file(root: Path | str) -> Path:
    """The address file of the project at root."""
    return Path(root) / ADDRESS_FILE


def loopback(url: str) -> bool:
    """Whether url is the URL the dashboard prints: `http://127.0.0.1:<port>/`."""
    return re.fullmatch(r"http://127\.0\.0\.1:\d+/", url) is not None


def post_json(url: str, body: dict[str, Any]) -> None:
    """Post body as JSON to url, once, waiting `POST_TIMEOUT_S` at most. Raises OSError where nothing
    answers or the answer is not a success: `URLError`, `HTTPError` and a timeout are all OSErrors, and a
    listener that answers no HTTP is raised as one too."""
    request = urllib.request.Request(
        url, json.dumps(body).encode("utf-8"), {"Content-Type": "application/json"}, method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=POST_TIMEOUT_S) as response:
            response.read()
    except http.client.HTTPException as error:
        raise OSError(f"not an HTTP answer: {error!r}") from error
