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
from dataclasses import dataclass, replace
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote

from ..doccheck.planform import dispatch_ids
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
    """The records a trace holds: a torn line is skipped."""
    records = []
    for line in (read_text(file) or "").split("\n"):
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except ValueError:
            continue
    return records


IDLE = "experimental.idle"
# The event a follow-up writes into the child's store when it reopens the child's run: the child's
# next episode's opening. It is no closing record, and it reopens the dispatch its `session` names.
RESUME = "resume"
# The event the opencode capture used to write into the child's store where the idling session's
# `background` array did not name a child it acknowledged: a close, and no tool. The write retired —
# the capture injects no synthetic end — and stores written before it keep the record, which the
# close-set goes on reading. `profiler.ts` carried the name as `ENDED`.
ENDED = "ended"
# The event the plugin's zombie resolver used to write into a child's store it found running while the
# host's held list omitted it: a close, and no tool, its `at` the moment of the comparison — an outer
# bound on the end, never the end itself. Both the resolver and its write retired; stores written
# before them keep the record, read as the close it recorded. The later notes here name that resolver
# as the `RESOLVE_MS` one.
DISCOVERED = "discovered"
# The claude event the capture writes as a child begins, a resumed child's next run included: it opens
# the dispatch its `child_agent_id` names, and reopens one a close already ended.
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

    A close (`CLOSES`) is no episode: it closes a dispatch and fills nothing here, so the joins that
    read this map read the child's idles alone — neither a close's nulls nor its `at` stands as the
    child's end — and a store holding no idle at all names none, the run standing as the
    acknowledgment wrote it."""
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
    """A session with each opencode dispatch row joined to its child's end, and every dispatching
    record marked by the running set.

    The join: the child's agent, model and end read from the child's own store rather than the
    dispatch's acknowledgment, the fill `with_stop` once performed for the episode. `child_episodes`
    is built here, once, over every store `sessions` holds — the read boundary — so the map is computed
    at the read and threaded through no render signature, and its key carries the harness with the id
    so a cross-store join rides on neither alone. A dispatch whose child's end never came keeps the
    acknowledgment as it was written.

    The mark: each record carrying a `child_agent_id` whose dispatch `_running` holds over `sessions`
    carries `running: True`, under either harness — the derivation the agents column reads, so the
    page marks running exactly the dispatches the board shows. No other rule marks a page's row."""
    episodes = child_episodes(sessions)
    running = {(dispatch.harness, dispatch.id) for dispatch in _running(sessions, _history(sessions))}
    records = []
    for record in session["records"]:
        child = record.get("child_agent_id")
        episode = episodes.get((record.get("harness"), str(child)), None) if child else None
        if episode is not None:
            record = {
                **record,
                "child_agent_type": episode.get("agent_type") or record.get("child_agent_type"),
                "model": episode.get("model") or record.get("model"),
                "duration_ms": max(0, (_epoch_ms(episode.get("at")) or 0) - (_epoch_ms(record.get("at")) or 0)),
            }
        if child and (record.get("harness"), str(child)) in running:
            record = {**record, "running": True}
        records.append(record)
    return {**session, "records": records}


# The hue a running dispatch is colored with, by its place in the palette. A hue names the site's own
# color (`board.css`'s `--c0`…`--c15`, `view.html`'s `hueColor`), so nothing restyles the board to draw
# one: the board's dots, the sequence diagram's contexts and the pages' dispatch hues wear the same
# palette, this module's derivation the dispatch color's one home.
DISPATCH_HUES = 16


# The dispatch header line's targets that name no package, so no note is written for them.
WHOLE_DOCUMENTS = ("design", "plan", "no-doc-or-ticket")


@dataclass
class Dispatch:
    """A running dispatch, as the board's agents column draws it, the identifier the plan's status
    table's Dispatch cell names it by, and the target its brief's header line declares."""

    id: str  # the dispatch's identifier: the child session's id under opencode, `child_agent_id`'s under claude
    name: str | None  # the agent its idle record stamps, else the opening record's name
    model: str | None  # the model its own latest call names, and none where its records name none
    session: str  # the session that dispatched it
    page: str  # the page the card links: the child's under opencode, the dispatching session's under claude
    at: str  # the opening record's `at`
    hue: int  # its color: its open-order rank over the store's dispatch history, modulo the palette
    harness: str | None = None  # its store's harness: half its key in the close-set, and its store's name
    plan_target: str | None = None  # its brief's header line's target; see `plan_target`


def plan_target(target: object) -> str | None:
    """The plan target a record carries where the header line of a dispatched brief or a resuming
    follow-up named one: any
    non-empty text without spaces — `design`, `plan` or a package ID, which `edit-plan-ticket` judges,
    refusing a target no row holds — and None for anything else. `edit-plan-ticket` uses the word for
    a row's Dispatch cell. The capture that recognizes the header line and writes the field is each
    harness's hook's."""
    if not isinstance(target, str) or not target or any(character.isspace() for character in target):
        return None
    return target


def running_dispatches(directory: Path | str) -> list[Dispatch]:
    """The running dispatches the stores under directory hold, in the order they opened, each with its
    color.

    The derivation reads records alone — no subprocess, no clock, and a change in the stores reaches it
    as `read_sessions` reads them again. Under opencode the dispatch is the acknowledgment `execute.after`
    wrote, its `child_agent_id` the child's session; the child's idle with an empty `background`
    (`child_episodes`' end contract) closes it. Under claude the child's `SubagentStart` record opens
    the dispatch as the child begins, and so does the `Agent` tool call whose `child_agent_id` names
    the child, the collapse joining the two; the `SubagentStop` event record closes it, its own
    `agent_id` the child's id — the key the session page's stop join reads — so each stop ends the
    dispatch it names, and so does the dispatching session's later `Stop` whose `background_agents`
    omits it, the run that ended with no stop of its own. Under either harness a resume after a close
    reopens the dispatch (`_ended`). A dispatch with no close is running; the set is `_running`'s, the
    one derivation the session page's mark reads too (`joined_session`).

    The color is a function of the dispatch alone: its rank in the store's full dispatch history —
    every dispatch the records open, closed ones included — ordered by the opening record's `at`,
    modulo the palette, so it is the same color at every read, holds while the dispatch runs, and is
    distinct among the concurrently running up to the palette's size. The history's order by `at`
    colors a batch of records written in one moment in that rather than its store's order, and two
    records of one moment keep the read's order among the ties. No map is carried across reads and
    nothing is pruned. A store that cannot be read raises out of this, as it does from
    `read_sessions`."""
    sessions = read_sessions(directory)
    history = _history(sessions)
    hues = _hues(history)
    return [replace(dispatch, hue=hues[dispatch.id]) for dispatch in _running(sessions, history)]


def _running(sessions: list[Json], history: list[Dispatch]) -> list[Dispatch]:
    """The dispatches of `history`, the sessions' `_history`, that no close ends, in open order,
    uncolored: the running set `running_dispatches` colors and `joined_session` marks a page's rows
    by."""
    ended = _ended(sessions, history)
    return [dispatch for dispatch in history if (dispatch.harness, dispatch.id) not in ended]


def _history(sessions: list[Json]) -> list[Dispatch]:
    """Every dispatch the sessions' records open, closed ones included, in the open order the hue and
    the running set read: the collapse's ties keep the read's order, and the sort orders by the
    opening record's `at` — the order `running_dispatches` returns and `dispatch_hues` ranks."""
    history = _opened(sessions, child_episodes(sessions), _plan_targets(sessions))
    history.sort(key=lambda dispatch: (_epoch_ms(dispatch.at) or 0))
    return history


def dispatch_hues(sessions: list[Json]) -> dict[str, int]:
    """Every dispatch's hue, keyed by the id the capture records for it: the dispatch color's
    derivation, the one home — the open-order rank over every dispatch the stores' records open,
    closed ones included, modulo the palette's size. The board's dots read it through
    `running_dispatches`, and the pages' contexts a dispatching call opens read it through `Depth`,
    the dispatch's color one hue on every surface it shows. A store that cannot be read raises out of
    this, as it does from `read_sessions`."""
    return _hues(_history(sessions))


def _hues(history: list[Dispatch]) -> dict[str, int]:
    """`dispatch_hues` over a `_history` already built."""
    return {dispatch.id: rank % DISPATCH_HUES + 1 for rank, dispatch in enumerate(history)}


# The events a store's record carries where it is a close — the retired reconciliation's `ENDED` record
# and the retired `RESOLVE_MS` resolver's `DISCOVERED` one, a close and never an episode
# (`child_episodes`). Neither is written any more; a store written before their retirement keeps them,
# and the set reads them as it always has.
CLOSES = (ENDED, DISCOVERED)


def _opened(
    sessions: list[Json],
    episodes: dict[tuple[str | None, str], Json],
    targets: dict[tuple[str | None, str], str | None],
) -> list[Dispatch]:
    """Every dispatch the sessions' records open, in the order their opening records stand in the read,
    each read against the child's own records through `_children` and `episodes` — the read boundary's
    one build of each map — and its plan target through targets.

    One dispatch per key: a child the capture acknowledged twice — a follow-up's second acknowledgment
    standing in a store written before the resume-record capture — is one dispatch, and its `at` the
    earliest acknowledgment's, ties kept in the read's order. The collapse is keyed on the harness with
    the child id, as `_children` and `episodes` key theirs."""
    children = _children(sessions)
    opened: dict[tuple[str | None, str], Dispatch] = {}
    for session in sessions:
        for record in session["records"]:
            dispatch = _dispatched(record, children, episodes, targets)
            if dispatch is None:
                continue
            key = (record.get("harness"), dispatch.id)
            held = opened.get(key)
            if held is None or _earlier(dispatch.at, held.at):
                opened[key] = dispatch
    return list(opened.values())


def _earlier(at: str, than: str) -> bool:
    """Whether one record's `at` stands before another's, a record whose `at` does not read as a moment
    never standing earlier — the ties keep the read's order, and the first acknowledgment read wins."""
    moment, other = _epoch_ms(at), _epoch_ms(than)
    return moment is not None and other is not None and moment < other


def _children(sessions: list[Json]) -> dict[tuple[str | None, str], list[Json]]:
    """A child's own records, keyed on the store's harness with its id as `child_episodes` keys its
    map, so the join across stores rides on neither alone.

    Under opencode a child is a session the stores hold — its id the trace's file name (`session_of`) —
    and its records its session's. Under claude the child's calls are written into the dispatching
    session's own records, each naming the child in `agent_id`, the id the child's context calls carry.
    A child no record names carries none, the record that dispatched it included: that record's model
    is the dispatching session's, and never a model of its own. Every child is registered before any
    record is read, a child itself dispatched being no exception."""
    children: dict[tuple[str | None, str], list[Json]] = {}
    for session in sessions:
        for record in session["records"]:
            child = record.get("child_agent_id")
            if child:
                children.setdefault((record.get("harness"), str(child)), [])
    held: dict[tuple[str | None, str], list[Json]] = {
        (session_harness(session), session["id"]): session["records"] for session in sessions
    }
    for session in sessions:
        for record in session["records"]:
            key = (record.get("harness"), str(record.get("agent_id")))
            if record.get("agent_id") and key in children:
                children[key] = session["records"]
    return {key: held.get(key, records) for key, records in children.items()}


def self_naming(record: Json) -> bool:
    """Whether a record's `child_agent_id` names the record's own `session`: no dispatch, under either
    harness — a session is not its own child, and a mis-joined acknowledgment carries exactly that id.
    The one predicate `dispatches`, `_dispatched` and `dispatcher_of` read, so the sites agree on a
    record's self-naming whatever its harness: an acknowledgment whose child is the dispatching
    session opens no dispatch, and a session's own record names no parent for it — a claude record's
    `child_agent_id` is an agent id, and a self-naming one is no agent either."""
    child = record.get("child_agent_id")
    return bool(child) and str(child) == record.get("session")


def _dispatched(
    record: Json,
    children: dict[tuple[str | None, str], list[Json]],
    episodes: dict[tuple[str | None, str], Json],
    targets: dict[tuple[str | None, str], str | None],
) -> Dispatch | None:
    """The dispatch a record opens, as it stands in the store, or nothing where it opens none.

    The model and the agent are what the child's own records name: the model of the child's latest
    call that names one, as `pages.presentation.models_in` reads a session's models, and its idle's agent where
    it stamps one, else the opening record's name. A child whose records name no model names none:
    the opening record's is the dispatching session's, the step-down scheme's to run, and never the
    child's. A child no record names carries no model for the same reason.

    Under claude two records open a dispatch: the `Agent` call's, and the child's `SubagentStart`,
    whose `agent_type` is the child's and names the dispatch.

    A session's own records are not an agent: a record whose `child_agent_id` names its own
    `session` opens nothing, the id a mis-joined acknowledgment carries like the session page's
    `dispatch_child` refuses — under either harness, `self_naming`."""
    child = record.get("child_agent_id")
    if not child or not isinstance(record.get("at"), str) or self_naming(record):
        return None
    name = record.get("name")
    if record.get("harness") == "opencode":
        page = quote(str(child))
    elif record.get("harness") == "claude" and record.get("tool") == "Agent":
        page = quote(str(record.get("session")))
    elif record.get("harness") == "claude" and record.get("event") == SUBAGENT_START:
        page = quote(str(record.get("session")))
        name = record.get("agent_type")
    else:
        return None
    calls = children.get((record.get("harness"), str(child)), [])
    model = next((call.get("model") for call in reversed(calls) if call.get("model")), None)
    episode = episodes.get((record.get("harness"), str(child)), {})
    return Dispatch(
        id=str(child),
        name=episode.get("agent_type") or name,
        model=model,
        session=str(record.get("session")),
        page=page,
        at=record["at"],
        hue=0,
        harness=record.get("harness"),
        plan_target=targets.get((record.get("harness"), str(child))),
    )


def _plan_targets(sessions: list[Json]) -> dict[tuple[str | None, str], str | None]:
    """Each dispatch's plan target, keyed on the store's harness with its id as `child_episodes` keys
    its map: the target its latest record carrying one names, by the record's `at`, an equal `at`
    settled by the later line of a store file and then by the file whose name sorts later — the
    stores' listing order settles nothing. Under claude a `SendMessage` record whose `resumes` names
    the child is one of its records. A record carrying no target — a follow-up whose message has no
    header line, a claude `SubagentStart` whose lookup missed or that resumed the child — is passed
    over, so it leaves the target an earlier record named, and a child with no target in any record
    names none. So is a record whose `at` does not parse, as `session_of` passes it over: it has no
    place in the order."""
    found: list[tuple[tuple[int, str, int], tuple[str | None, str], str]] = []
    for session in sessions:
        for line, record in enumerate(session["records"]):
            harness = record.get("harness")
            child = record.get("child_agent_id") or (record.get("resumes") if harness == "claude" else None)
            target = plan_target(record.get("plan_target"))
            at = _epoch_ms(record.get("at"))
            if child and at is not None and target is not None:
                found.append(((at, session["path"].name, line), (harness, str(child)), target))
    return {key: target for _, key, target in sorted(found, key=lambda item: item[0])}


def _ended(sessions: list[Json], history: list[Dispatch]) -> set[tuple[str | None, str]]:
    """The dispatches a closing record ends, keyed as the episode map and the collapse are: opencode's
    child idled with an empty `background` or with its store's last record that idle, the `ENDED`
    record the retired reconciliation wrote for a child the idling session's own `background` array did
    not name, the retired `RESOLVE_MS` resolver's `DISCOVERED` record — a close of its own, never an
    episode — claude's `SubagentStop`, its `agent_id` the child's id — the opening records'
    `child_agent_id`, the key the session page's stop join reads — so each stop ends the dispatch it
    names, and claude's `Stop` of the dispatching session, later than the dispatch's opening in
    `history`, whose `background_agents` omits the child: the run that ended with no stop of its own.
    A `Stop` carrying no `background_agents` closes nothing.

    A resume reopens the dispatch it names (`_reopened`), under either harness: a closing record older
    than a resume is no end of the run the resume opened, so the dispatch runs again until a closing
    record follows the latest resume — or stays running where none does, since no second dispatch
    record stands. The dispatch's opening `at` stays its first opening's, so the reopen re-ranks
    nothing."""
    episodes = child_episodes(sessions)
    ended: set[tuple[str | None, str]] = set()
    records = [record for session in sessions for record in session["records"]]
    closes = (
        [
            ((record.get("harness"), str(record["session"])), _epoch_ms(record.get("at")) or 0)
            for record in records
            if record.get("event") in CLOSES and record.get("session")
        ]
        + [(key, _epoch_ms(episode.get("at")) or 0) for key, episode in episodes.items()]
        + [
            ((record.get("harness"), str(record["agent_id"])), _epoch_ms(record.get("at")) or 0)
            for record in records
            if record.get("event") == "SubagentStop" and record.get("session") and record.get("agent_id")
        ]
        + _stop_closes(records, history)
    )
    reopenings = {key: _reopened(records, *key) for key in {key for key, _ in closes}}
    for key, at in closes:
        reopened = reopenings[key]
        if reopened is not None and reopened > at:
            continue
        ended.add(key)
    return ended


def _stop_closes(records: list[Json], history: list[Dispatch]) -> list[tuple[tuple[str | None, str], int]]:
    """The closes claude's `Stop` records make: each claude dispatch of the `Stop`'s session opened
    before it, at its moment, where its `background_agents` — the session's in-flight subagents —
    omits the dispatch."""
    closes: list[tuple[tuple[str | None, str], int]] = []
    for record in records:
        listed = record.get("background_agents")
        stopped = _epoch_ms(record.get("at"))
        if record.get("event") != "Stop" or not isinstance(listed, list) or stopped is None:
            continue
        for dispatch in history:
            opened = _epoch_ms(dispatch.at)
            if (
                dispatch.harness == "claude"
                and record.get("harness") == "claude"
                and dispatch.session == record.get("session")
                and opened is not None
                and opened < stopped
                and dispatch.id not in listed
            ):
                closes.append(((dispatch.harness, dispatch.id), stopped))
    return closes


def _reopened(records: list[Json], harness: str | None, child: str) -> int | None:
    """The moment of the latest resume the records hold for a child, or nothing where none reopened it.

    Under opencode a resume is the resume record — its `session` the child's id, as the idle record's
    is. Under claude it is either of two records, each on its own: the child's `SubagentStart` — the
    host's report that the child began, again where a close already ended it — and the `SendMessage`
    call record whose `resumes` names the child. Each is matched in its store's `harness`."""
    resumed = [
        _epoch_ms(record.get("at")) or 0
        for record in records
        if record.get("harness") == harness
        and (
            (record.get("event") == RESUME and record.get("session") == child)
            or (harness == "claude" and record.get("event") == SUBAGENT_START and record.get("child_agent_id") == child)
            or (harness == "claude" and record.get("resumes") == child)
        )
    ]
    return max(resumed, default=None)


@dataclass
class DispatchNote:
    """A running dispatch joined to a package's row, as its card's dot draws it."""

    hue: int  # the dispatch's color, `Dispatch.hue`
    name: str | None  # the dispatch's agent as recorded, `Dispatch.name`


def dispatch_notes(package: str, notes: list[str], running: list[Dispatch]) -> list[DispatchNote]:
    """The hue and agent name, in the running set's order, of each running dispatch joined to one
    package's row: its target is the package, and the row's Dispatch cell names it.

    A cell names the dispatches its row is under by the identifiers it carries, read as the plan's
    reader reads them, each compared exactly to a dispatch's identifier, so an identifier inside a
    longer word names nothing. A cell keeps the identifier of a dispatch resumed to another target,
    so the target settles which row it joins."""
    named = {token for note in notes for token in dispatch_ids(note)}
    return [
        DispatchNote(dispatch.hue, dispatch.name)
        for dispatch in running
        if dispatch.id in named and dispatch.plan_target == package
    ]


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
    captures write, `values.TRACE_STORES` — so both harnesses' sessions reach one tree, and a session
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

    Only an opencode record names a session: its `child_agent_id` is a session id. A claude record's
    is an agent id, and claude records its subagents' calls in the parent's own file, so no claude
    session is ever a child here. A child two sessions name keeps the first in list order, and a
    record naming its own session is no child (`self_naming`). The tool is the call's: a page
    rendering the dispatcher's name drops the set's prefix on an Agent call and on no other."""
    found: dict[str, tuple[str, str, str | None]] = {}
    for session in sessions:
        for record in session["records"]:
            child = dispatch_child(record)
            if child is not None:
                found.setdefault(child, (session["id"], str(record.get("name") or ""), record.get("tool")))
    return found


def dispatch_child(record: Json) -> str | None:
    """The session a record dispatched, where it is one `dispatches` makes a child of: an opencode
    record naming a session, and never the session naming itself (`self_naming`). A claude record's
    `child_agent_id` is an agent id."""
    child = record.get("child_agent_id")
    if record.get("harness") != "opencode" or not child or self_naming(record):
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
        {"name": record.get("name"), "tool": record.get("tool"), "childPage": _child_page(record, page_prefix)}
        for record in records
        if dispatch_child(record) is not None
    ]


def _child_page(record: Json, page_prefix: str) -> str | None:
    """A record's child as a link to its page, where `dispatch_child` names a session — an opencode
    record's, never claude's agent id."""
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
    contexts_of: Callable[..., tuple[list[Json], list[Json]]],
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
    that dispatched it up the chain — 0 where nothing did, and 0 at the session where the walk meets
    one it has already visited. Nothing is written at capture: the chain is walked at each read.

    `contexts_of` is the page's derivation of that page's contexts, which the read does not build: it
    is the caller's, so `pages` — which renders the dispatcher's page — passes it and the read stays
    below the render. `hues` is `dispatch_hues` over `sessions`, built once by the caller and passed
    beside the root's, so the context the dispatching call opened wears the dispatch's color here as
    on every other surface. A self-naming key — the record's `child_agent_id` the session it was
    dispatched by, `self_naming`'s — reads no hue: the context that carries it is the dispatcher's
    root, never a call's."""
    found = dispatches([x for x in sessions if x["id"] != session]).get(session)
    if not found or found[0] == session:
        return None
    parent, name, tool = found
    root_hue, upstream, visited = 0, parent, {session}
    while upstream not in visited:
        visited.add(upstream)
        up = dispatcher_of(upstream, sessions, contexts_of=contexts_of, hues=hues)
        if up is None:
            break
        root_hue, upstream = up.hue, up.session
    contexts, _ = contexts_of(
        next(x["records"] for x in sessions if x["id"] == parent),
        root_hue=root_hue,
        hues_by_dispatch=hues,
    )
    return Dispatcher(parent, name, tool, next(context["hue"] for context in contexts if context["id"] == session))
