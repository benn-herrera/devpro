"""The dashboard's address: the file a serving dashboard writes its URL to, the URL form it prints, and
the one post either side of that address makes. The dashboard's server and the harness bridges both
import it, and it loads neither the server nor the board, so a hook-run bridge pays for neither.

The a0lite plugin entry imports this module by relative path, from the plugin's installed copy, where
no `devpro.*` import resolves. So the module imports the standard library alone, and an absolute
`devpro.*` import in it fails the entry's import, and with it every hook the entry registers."""

import http.client
import json
import re
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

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


def post_agent_state(root: Path | str, body: dict[str, Any]) -> None:
    """Post body, an agent state, once to the dashboard the address file under root names. Raises
    `FileNotFoundError` where that file does not stand, an `OSError` where it cannot be read, where
    its URL is not of the loopback form, or where the post fails; each message is the reason."""
    file = address_file(root)
    try:
        url = file.read_text(encoding="utf-8").strip()
    except FileNotFoundError as error:
        raise FileNotFoundError(f"no dashboard address at {file}: {error.strerror or error}") from error
    except OSError as error:
        raise OSError(f"no dashboard address at {file}: {error.strerror or error}") from error
    if not loopback(url):
        raise OSError(f"{file} names {url!r}, not a dashboard's loopback URL: nothing reported")
    try:
        post_json(urljoin(url, SNAPSHOT_PATH), body)
    except OSError as error:
        raise OSError(f"the dashboard at {url} took no agent state: {error}") from error
