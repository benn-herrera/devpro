"""The read boundary: the stores' sessions, the record joins, the dispatch hierarchy and the fan-out
detector, and the depth-2 chain `Depth` threads to the render.

Every read of a store is here; nothing in this module renders. `pages/` renders the sessions these
functions return, and the dashboard's server calls `dispatches`, `review_fanouts` and `Depth` directly,
reading the stores once per request.
"""

import json
import math
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote

from .values import (
    NAME_LIMIT,
    TRACE_DIR,
    TRACE_STORES,
    Json,
    _epoch_ms,
    clip,
    mask,
    read_text,
)


def read_trace(file: Path) -> list[Json]:
    """The records a trace holds: each line that parses to a dict is kept whatever it carries; a line
    that does not, or parses to a non-dict, is skipped — the store's only writer appends objects, so
    either is a malformed write."""
    records = []
    for line in (read_text(file) or "").split("\n"):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            records.append(record)
    return records


IDLE = "experimental.idle"
# The claude event the capture writes as a child begins, a resumed child's next run included: a
# launch record of the dispatch its `child_agent_id` names.
SUBAGENT_START = "SubagentStart"


def child_episodes(sessions: list[Json]) -> dict[tuple[str | None, str], Json]:
    """A child session id -> its latest idle with no background work running: where that session's run
    ended, keyed on the store's harness with the id so a join across stores rides on neither alone.

    The episode-end contract, as `the-opencode-capture` leaf states it and the join reads it. An
    opencode session idles each time an episode closes — the agent loop finished and nothing is
    queued — and a wake that follows its own background work, or a dispatcher's follow-up, opens
    another episode whose idle is later. An idle seen with background work listed is no episode's end,
    so it is not kept — unless the store holds no record after it: a session whose last record is an
    idle has ended, the background it listed never woke, and that idle ends the child whatever it
    listed. The `background` field is the capture's own: claude stamps a bool and opencode a count, and
    both read as none held where falsy — `0`, `False` and a record naming neither alike.

    Only an idle fills this map."""
    episodes: dict[tuple[str | None, str], Json] = {}
    for session in sessions:
        for record in session["records"]:
            if record.get("event") == IDLE and record.get("session") and not record.get("background"):
                episodes[(record.get("harness"), str(record["session"]))] = record
    for session in sessions:
        records = session["records"]
        if records:
            last = records[-1]
            if last.get("event") == IDLE and last.get("session"):
                episodes[(last.get("harness"), str(last["session"]))] = last
    return episodes


def joined_session(session: Json, sessions: list[Json]) -> Json:
    """A session with each opencode dispatch row joined to its child's end.

    The join: the child's agent, model and end read from the child's own store rather than the
    dispatch's acknowledgment, the fill `with_stop` once performed for the episode. The end is the
    child's episode (`child_episodes`), and where no episode stands, the last call record its store
    holds. Both maps are built here, once, over every store `sessions` holds — the read boundary — so
    they are computed at the read and threaded through no render signature, and their key carries the
    harness with the id so a cross-store join rides on neither alone. A dispatch whose child recorded
    neither keeps the acknowledgment as it was written."""
    return _joined(session, episodes=child_episodes(sessions), last_calls=_last_calls(sessions))


def joined_sessions(sessions: list[Json]) -> list[Json]:
    """Every session `sessions` holds, in its order, each joined as `joined_session` joins one, the
    join's maps built once for all of them rather than once per session."""
    episodes = child_episodes(sessions)
    last_calls = _last_calls(sessions)
    return [_joined(session, episodes=episodes, last_calls=last_calls) for session in sessions]


def _joined(
    session: Json,
    *,
    episodes: dict[tuple[str | None, str], Json],
    last_calls: dict[tuple[str | None, str], Json],
) -> Json:
    """`session` with each opencode dispatch row joined to its child's end, read off the two maps."""
    records = []
    for record in session["records"]:
        child = record.get("child_agent_id") if record.get("harness") == "opencode" else None
        key = (record.get("harness"), str(child))
        end = (episodes.get(key) or last_calls.get(key)) if child else None
        if end is not None:
            record = {
                **record,
                "child_agent_type": end.get("agent_type") or record.get("child_agent_type"),
                "model": end.get("model") or record.get("model"),
                "duration_ms": max(0, (_epoch_ms(end.get("at")) or 0) - (_epoch_ms(record.get("at")) or 0)),
            }
        records.append(record)
    return {**session, "records": records}


def _last_calls(sessions: list[Json]) -> dict[tuple[str | None, str], Json]:
    """A session id -> the last call record its store holds, keyed as `child_episodes` keys its map."""
    lasts: dict[tuple[str | None, str], Json] = {}
    for session in sessions:
        for record in session["records"]:
            if record.get("tool"):
                lasts[(record.get("harness"), session["id"])] = record
    return lasts


# The palette's size. A hue names the site's own color (`board.css`'s `--c0`…`--c15`, `view.html`'s
# `hueColor`), so nothing restyles the board to draw one: the board's dots, the sequence diagram's
# contexts and the pages' dispatch hues wear the same palette.
DISPATCH_HUES = 16


@dataclass
class Dispatch:
    """A dispatch as `dispatch_hues` ranks it: its identifier, its launch record's `at` and its store's
    harness."""

    id: str  # the dispatch's identifier: the child session's id under opencode and under a0lite, `child_agent_id`'s under claude
    at: str  # the launch record's `at`
    harness: str | None  # its store's harness, half its key in the collapse


def dispatch_hues(sessions: list[Json]) -> dict[str, int]:
    """Every dispatch's hue, keyed by the id the capture records for it: one plus its rank, modulo the
    palette's size, in the order of each dispatch's launch record's `at` over every dispatch the stores
    hold (`_history`). The pages' contexts a dispatching call opens read it through `Depth`, so the
    dispatch wears one hue on every page it shows. A store that cannot be read raises out of this, as
    it does from `read_sessions`."""
    return {dispatch.id: rank % DISPATCH_HUES + 1 for rank, dispatch in enumerate(_history(sessions))}


def _history(sessions: list[Json]) -> list[Dispatch]:
    """Every dispatch the sessions' records launch, ordered by the launch record's `at`: a batch of
    records written in one moment is ranked in that order rather than its store's, and two records of
    one moment keep the read's order among the ties.

    One dispatch per key: a child two records launch — under claude the `Agent` call and the child's
    `SubagentStart`, under opencode a follow-up's second acknowledgment standing in a store written
    before the resume-record capture — is one dispatch, its `at` the earliest launch's, ties kept in
    the read's order. The collapse is keyed on the harness with the child id."""
    opened: dict[tuple[str | None, str], Dispatch] = {}
    for session in sessions:
        for record in session["records"]:
            dispatch = _dispatched(record)
            if dispatch is None:
                continue
            key = (dispatch.harness, dispatch.id)
            held = opened.get(key)
            if held is None or _earlier(dispatch.at, held.at):
                opened[key] = dispatch
    return sorted(opened.values(), key=lambda dispatch: _epoch_ms(dispatch.at) or 0)


def _earlier(at: str, than: str) -> bool:
    """Whether one record's `at` stands before another's, a record whose `at` does not read as a moment
    never standing earlier — the ties keep the read's order, and the first acknowledgment read wins."""
    moment, other = _epoch_ms(at), _epoch_ms(than)
    return moment is not None and other is not None and moment < other


def self_naming(record: Json) -> bool:
    """Whether a record's `child_agent_id` names the record's own `session`: no dispatch, under either
    harness — a session is not its own child, and a mis-joined acknowledgment carries exactly that id.
    The one predicate `dispatches`, `_dispatched` and `dispatcher_of` read, so the sites agree on a
    record's self-naming whatever its harness: an acknowledgment whose child is the dispatching
    session opens no dispatch, and a session's own record names no parent for it — a claude record's
    `child_agent_id` is an agent id, and a self-naming one is no agent either."""
    child = record.get("child_agent_id")
    return bool(child) and str(child) == record.get("session")


def _dispatched(record: Json) -> Dispatch | None:
    """The dispatch a record launches, or nothing where it launches none: under opencode the
    acknowledgment, under claude the `Agent` call naming the child or the child's `SubagentStart`, and
    under a0lite the plugin entry's `Agent` launch record.

    A session's own records are not an agent: a record whose `child_agent_id` names its own
    `session` launches nothing, the id a mis-joined acknowledgment carries like the session page's
    `dispatch_child` refuses — under either harness, `self_naming`."""
    child = record.get("child_agent_id")
    harness = record.get("harness")
    if not child or not isinstance(record.get("at"), str) or self_naming(record):
        return None
    if (
        harness == "opencode"
        or (harness in ("claude", "a0lite") and record.get("tool") == "Agent")
        or (harness == "claude" and record.get("event") == SUBAGENT_START)
    ):
        return Dispatch(id=str(child), at=record["at"], harness=harness)
    return None


TOOL_WORDS = {"Skill": "skill", "Agent": "agent"}

# The plugin's namespace an agent set's names carry, dropped where a page renders one: the stored
# records and the feed keep the name as recorded. Both spellings the harnesses' reference prefixes give
# it — opencode's `devpro-`, claude's `devpro:` — over the install's one name, `components.NAME`; this
# module spells the name rather than importing a module the capture path may not pay for, and the lane
# test pins the spelling to `components.NAME`. The pattern is also the pages' scripts' own
# (`pages.presentation.AGENT_PREFIX_LINE`), so it stays one both regex engines read alike.
AGENT_PLUGIN = "devpro"
AGENT_PREFIX = re.compile(f"^{AGENT_PLUGIN}[-:]")


def rendered_name(name: str | None, tool: str | None) -> str | None:
    """An Agent call's name as a page renders it: the plugin's namespace dropped. Every other call's
    name is as recorded — a Bash command's `devpro-check-plan` is that command, not the namespace."""
    return AGENT_PREFIX.sub("", name, count=1) if name and tool == "Agent" else name


def bare_agent_name(record: Json) -> str | None:
    """An opencode agent dispatch's agent by its bare name — the name the detector compares against
    `REVIEW_SEAT`: the plugin's namespace dropped, as `rendered_name` drops it at the render. The host
    may report the name either way; the record's `harness` is the tool here, an opencode agent call's
    `name` being the agent it loaded (`profiler.ts`'s `callRecord`)."""
    name = record.get("name")
    return rendered_name(str(name), "Agent") if name else None


def call_label(tool: str | None, name: str | None) -> str:
    """The name leads and the kind follows: `review (skill)`, `counter (agent)`, `wc -l a (Bash)`."""
    word = TOOL_WORDS.get(tool or "", tool or "")
    rendered = rendered_name(name, tool)
    return f"{rendered} ({word})" if rendered else word


# The review seat the fan-out detector names: an agent set's post-plan reviewer, the development
# skill's own definition of it. `bare_agent_name` reads a dispatch record's `name` — the agent an
# opencode agent call loaded (`profiler.ts`'s `callRecord`) — down to the bare name this holds.
REVIEW_SEAT = "prompt-engineer"


class Dispatcher(NamedTuple):
    """A session's dispatcher, as the band and the page's root context read it: the session that
    dispatched this one, the call that did, the tool it ran as, and the hue that call's context wears
    on its dispatcher's page."""

    session: str
    name: str
    tool: str | None
    hue: int


class Depth(NamedTuple):
    """What a page's depth-2 chain reads, built once at the read boundary: the sessions
    `read_sessions` read, `dispatches`' map of their hierarchy, and `review_fanouts`' verdicts.
    Threading them as one value keeps the render signatures to the session and its dispatcher, and
    the reads stay the caller's — the chain rebuilds no store path and parses no store the read did
    not, nothing being rebuilt per render. `dispatch_hues` is the dispatch color derivation's map,
    `dispatch_hues`'s, the hues the page's contexts a dispatching call opens wear."""

    sessions: list[Json]
    dispatched: dict[str, tuple[str, str, str | None]]
    verdicts: dict[str, bool]
    dispatch_hues: dict[str, int]


def session_of(path: Path) -> Json:
    """One trace as `list_sessions` shapes it: its records and its first and last moments.

    It reads the store path the listing found, its id the file's name, so nothing derives a store's
    path from a session id: a page's dispatcher and its depth-2 chains read the sessions a read
    returned."""
    records = read_trace(path)
    starts: list[int] = []
    ends: list[int] = []
    for record in records:
        end = _epoch_ms(record.get("at"))
        if end is None:
            continue
        ends.append(end)
        starts.append(end - (record.get("duration_ms") or 0))
    return {
        "id": path.name[: -len(".jsonl")],
        "path": path,
        "records": records,
        "first": min(starts, default=math.inf),
        "last": max(ends, default=-math.inf),
    }


def list_sessions(directory: Path | str) -> list[Json]:
    """Every session trace under `directory`, with its records and its first and last moments.

    Every store under `.devpro-temp/` is read — the directories named exactly for a harness the
    captures write, `values.TRACE_STORES` — so every harness's sessions reach one tree, and a session
    id is unique across them."""
    traces: list[Path] = []
    stores = Path(directory) / TRACE_DIR.parent
    for store in sorted(stores / name for name in TRACE_STORES if (stores / name).is_dir()):
        traces.extend(path for path in store.iterdir() if path.name.endswith(".jsonl"))
    return [session for session in (session_of(path) for path in traces) if session["records"]]


def store_directories(directory: Path | str) -> list[Path]:
    """The stores under the project's scratch directory — each named exactly for a harness the captures
    write — in the order they are read."""
    stores = Path(directory) / TRACE_DIR.parent
    return sorted(stores / name for name in TRACE_STORES if (stores / name).is_dir())


def read_sessions(directory: Path | str) -> list[Json]:
    """`list_sessions`'s sessions, the index's and the pages' one read: each store the exact names
    find, walked a session at a time so a store's own listing is the one read that fails where it
    does. A store that cannot be read raises out of it."""
    sessions: list[Json] = []
    for store in store_directories(directory):
        traces = [path for path in store.iterdir() if path.name.endswith(".jsonl")]
        sessions.extend(session_of(path) for path in traces)
    return [session for session in sessions if session["records"]]


def session_harness(session: Json) -> str:
    """The harness's name, as the session's own records carry it, masked and clipped like any field."""
    harness = next((record.get("harness") for record in session["records"] if record.get("harness")), "")
    return clip(mask(str(harness)), NAME_LIMIT)


def dispatches(sessions: list[Json]) -> dict[str, tuple[str, str, str | None]]:
    """child session id -> the session that dispatched it, that call's name and the tool it ran as.

    Only an opencode record or an a0lite `Agent` record names a session: its `child_agent_id` is a
    session id. A claude record's is an agent id, and claude records its subagents' calls in the
    parent's own file, so no claude session is ever a child here. A child two sessions name keeps the
    first in list order, and a record naming its own session is no child (`self_naming`). The tool is
    the call's: a page rendering the dispatcher's name drops the set's prefix on an Agent call and on
    no other."""
    found: dict[str, tuple[str, str, str | None]] = {}
    for session in sessions:
        for record in session["records"]:
            child = dispatch_child(record)
            if child is not None:
                found.setdefault(child, (session["id"], str(record.get("name") or ""), record.get("tool")))
    return found


def dispatch_child(record: Json) -> str | None:
    """The session a record dispatched, where it is one `dispatches` makes a child of: an opencode
    record or an a0lite `Agent` record naming a session, and never the session naming itself
    (`self_naming`). A claude record's `child_agent_id` is an agent id."""
    child = record.get("child_agent_id")
    named = record.get("harness") == "opencode" or (record.get("harness") == "a0lite" and record.get("tool") == "Agent")
    if not named or not child or self_naming(record):
        return None
    return str(child)


def review_fanouts(sessions: list[Json], dispatched: dict[str, tuple[str, str, str | None]]) -> dict[str, bool]:
    """session id -> whether the fan-out detector marks it unreviewed, for every dispatched session
    that dispatched agents of its own. `dispatched` is `dispatches`' map, the caller's one read of
    the stores' hierarchy — the page and the feed each hold it already, so the detector derives no
    second. Its selection is that map's, so a claude session is in no answer: it names no session,
    and its subagents stand on its page already.

    A dispatched session whose records dispatch further agents is a fan-out, and it is unreviewed
    where the records standing at or before its first dispatch name no dispatch of the review seat
    (`REVIEW_SEAT`). The name read is the record's `name`, the set's prefix dropped where it carries
    one (`bare_agent_name`): on an opencode agent call it is the agent the call loaded,
    `child_agent_id` the context it opened. A fan-out with a review, and a dispatched session that
    fans out nothing, are left out — their rows carry no mark."""
    verdicts: dict[str, bool] = {}
    for session in sessions:
        if session["id"] not in dispatched:
            continue
        records = session["records"]
        first = next((index for index, record in enumerate(records) if dispatch_child(record) is not None), None)
        if first is not None:
            reviewed = any(bare_agent_name(record) == REVIEW_SEAT for record in records[: first + 1])
            verdicts[session["id"]] = not reviewed
    return verdicts


def child_dispatches(records: list[Json], page_prefix: str) -> list[Json]:
    """The agents a dispatched session dispatched of its own, read from its records in the sessions
    `read_sessions` already read — one level deeper and no deeper.

    Each is the call that dispatched it: its name and tool, and the child session's page where its
    record names one, at `page_prefix` — the serve path's own, which the read takes rather than
    spells. A record naming a child and no session — claude's — is no agent here, its calls drawn as
    contexts on the session's page already. The stored record, for an opencode call, carries
    `agent_id: null` and the agent in `name`."""
    return [
        {"name": record.get("name"), "tool": record.get("tool"), "childPage": child_page(record, page_prefix)}
        for record in records
        if dispatch_child(record) is not None
    ]


def child_page(record: Json, page_prefix: str) -> str | None:
    """A record's child as a link to its page, where `dispatch_child` names a session — an opencode
    or a0lite record's, never claude's agent id."""
    return page_prefix + quote(str(record["child_agent_id"])) if dispatch_child(record) is not None else None


def depth_children(depth: Depth, session: Json, page_prefix: str) -> list[Json]:
    """A session's children as its page draws them beneath its dispatches: each child's own
    dispatched agents, read from the child's records `depth`'s sessions hold. `depth` is the read
    boundary's one build of the sessions, the stores' hierarchy and the verdicts; a child's verdict is
    the row's own (`session_data`'s `unreviewed`), never the child's entry — the mark stands beside the
    dispatch that opened the fan-out.

    Every child the session dispatched is here, a child of no agents carrying none; the agents are
    one level deeper and no deeper, the child's own records and never its children's. A dispatch
    whose child the read holds no session for is absent from the draw: the store a child's id names
    is never guessed from the id."""
    sessions = {session["id"]: session["records"] for session in depth.sessions}
    return [
        {
            "id": child,
            "name": name,
            "tool": tool,
            "agents": child_dispatches(sessions.get(child, []), page_prefix),
        }
        for child, (parent, name, tool) in sorted(depth.dispatched.items())
        if parent == session["id"]
    ]


def dispatcher_of(
    session: str,
    sessions: list[Json],
    *,
    contexts_of: Callable[..., list[Json]],
    dispatched: dict[str, tuple[str, str, str | None]],
    hues: dict[str, int],
) -> Dispatcher | None:
    """The session that dispatched `session`, the call that did, the tool it ran as and the hue that
    call opened its context in — named by the stores' other sessions. The band's per-page fact and
    the page's root context both read it: the one lookup whoever fills either runs, so the dump's
    page and the served page name the same dispatcher, and the child's root wears the color the
    dispatcher's own page draws that context in.

    The child's records name no parent, so the hue is read off the dispatcher's records: they are the
    ones `contexts_of` draws the dispatcher's page from, so the child's record is the context whose id
    is the child's session id. That page's root hue is the dispatcher's own, read from the session
    that dispatched it up the chain — 0 where nothing did, and the step's own hue where the walk meets
    one it has already visited — the walk's initial 0 where that meeting is the first step. Nothing is
    written at capture: the chain is walked at each read, one pass over `dispatched`, `dispatches`' map,
    which the caller builds once, so no step rebuilds the hierarchy and a cycle ends at its first revisited session.

    `contexts_of` is the page's derivation of that page's contexts, which the read does not build: it
    is the caller's, so `pages` — which renders the dispatcher's page — passes it and the read stays
    below the render. `hues` is `dispatch_hues` over `sessions`, built once by the caller and passed
    beside the root's, so the context the dispatching call opened wears the dispatch's color here as
    on every other surface. A self-naming key — the record's `child_agent_id` the session it was
    dispatched by, `self_naming`'s — reads no hue: the context that carries it is the dispatcher's
    root, never a call's."""
    found = dispatched.get(session)
    if not found or found[0] == session:
        return None
    parent, name, tool = found
    root_hue, upstream, visited = 0, parent, {session}
    while upstream not in visited:
        visited.add(upstream)
        up = dispatched.get(upstream)
        if not up or up[0] == upstream:
            break
        if up[0] in visited:
            # A cycle: the step is taken and the pass ends, so the root hue is the step's own.
            break
        root_hue, upstream = hues.get(upstream, 0), up[0]
    contexts = contexts_of(
        next(x["records"] for x in sessions if x["id"] == parent),
        root_hue=root_hue,
        hues_by_dispatch=hues,
    )
    return Dispatcher(parent, name, tool, next(context["hue"] for context in contexts if context["id"] == session))
