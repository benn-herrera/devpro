"""The claude bridge: one hook payload in, one agent state of the session's running dispatches posted to
the dashboard's board panel.

The claude hook runs this on `Stop` and `SubagentStop` through the installation's wrapper
(`<wrapper> profiler report claude --pid "$PPID"`). The running set is claude's own account, the
payload's `background_tasks`, read as it stands: no transcript, registry file or socket is read, and
nothing is written. A report that cannot be made or does not reach the dashboard is named on stderr
and dropped, never retried or queued; `cli`'s report path keeps stdout silent and exits 0 on every
path.
"""

import json
import os
from typing import TextIO
from urllib.parse import urljoin

from .address import SNAPSHOT_PATH, address_file, loopback, post_json
from .capture import DESCRIPTION_TARGET
from .read import rendered_name
from .values import Json, project_dir

HARNESS = "claude"
SUBAGENT_STOP = "SubagentStop"


def report(argv: list[str], text: str, *, stderr: TextIO, taken_at: str) -> None:
    """Post one agent state of the claude session the hook payload `text` names, stamped `taken_at`, to the
    dashboard the project's address file names: the payload's `background_tasks` entries of `type` `subagent`,
    less the stopping agent's own, with `source.pid` from argv's `--pid`. Post nothing, naming the
    reason on stderr, where argv names no pid, the payload is no JSON object or carries no
    `background_tasks` list, or the address file names no loopback URL."""
    pid = _pid(argv)
    if pid is None:
        print(f"report: expected `{HARNESS} --pid <pid>`, got {argv!r}: nothing reported", file=stderr)
        return
    payload = json.loads(text)
    if not isinstance(payload, dict):
        print("report: the payload is not a JSON object: nothing reported", file=stderr)
        return
    body = agent_state(payload, pid=pid, taken_at=taken_at)
    if body is None:
        return
    file = address_file(body["project"])
    try:
        url = file.read_text(encoding="utf-8").strip()
    except OSError as error:
        print(f"report: no dashboard address at {file}: {error.strerror or error}", file=stderr)
        return
    if not loopback(url):
        print(f"report: {file} names {url!r}, not a dashboard's loopback URL: nothing reported", file=stderr)
        return
    try:
        post_json(urljoin(url, SNAPSHOT_PATH), body)
    except OSError as error:
        print(f"report: the dashboard at {url} took no agent state: {error}", file=stderr)


def agent_state(payload: Json, *, pid: int, taken_at: str) -> Json | None:
    """The agent state a claude hook payload reports for the claude process pid, stamped `taken_at`; None where the payload
    carries no `background_tasks` list or names no session. Each agent is a `subagent` entry of the
    list — less, on `SubagentStop`, the stopping agent's own — with its id, its `agent_type` without
    the plugin's namespace as `name`, and the target its description's opening bracket holds; claude's
    account names no model and no parent, so none is reported."""
    tasks = payload.get("background_tasks")
    session = payload.get("session_id")
    if not isinstance(tasks, list) or not isinstance(session, str) or not session:
        return None
    stopping = payload.get("agent_id") if payload.get("hook_event_name") == SUBAGENT_STOP else None
    agents = [
        _agent(task)
        for task in tasks
        if isinstance(task, dict)
        and task.get("type") == "subagent"
        and isinstance(task.get("id"), str)
        and task["id"]
        and task["id"] != stopping
    ]
    return {
        "project": str(project_dir(payload.get("cwd") or os.getcwd())),
        "source": {"harness": HARNESS, "session": session, "pid": pid},
        "taken_at": taken_at,
        "agents": agents,
    }


def _agent(task: Json) -> Json:
    """One `subagent` entry of `background_tasks` as the agent state's agent: a field the entry does not
    name is absent."""
    agent: Json = {"id": task["id"]}
    agent_type = task.get("agent_type")
    if isinstance(agent_type, str) and agent_type:
        agent["name"] = rendered_name(agent_type, "Agent")
    description = task.get("description")
    target = DESCRIPTION_TARGET.match(description) if isinstance(description, str) else None
    if target:
        agent["target"] = target.group(1)
    return agent


def _pid(argv: list[str]) -> int | None:
    """The pid `claude --pid <pid>` names; None for any other argv, or a value that is not a pid."""
    if len(argv) != 3 or argv[0] != HARNESS or argv[1] != "--pid" or not argv[2].isdecimal():
        return None
    pid = int(argv[2])
    return pid if pid > 0 else None
