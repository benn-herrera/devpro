"""A session's render: its contexts, the text tree, and the self-contained HTML page, standalone or as
the dashboard's profiler view serves it.

The stores' read, the child-end join and the dispatch hierarchy — `Depth` and the chain beneath a
page — are `read.py`'s; this module imports them and renders what they return. The page template
`view.html` is the profiler package's own data, read through `importlib.resources`, so the render
finds it wherever devpro is installed.
"""

import math
import os
import re
from importlib.resources import files
from pathlib import Path
from typing import Any, TypedDict
from urllib.parse import quote

from devpro.errors import UsageError

from ..capture import fill_context_tokens, spent_tokens, transcript_files
from ..read import (
    DISPATCH_HUES,
    SUBAGENT_START,
    Depth,
    Dispatcher,
    call_label,
    depth_children,
    dispatch_hues,
    dispatcher_of,
    dispatches,
    joined_session,
    list_sessions,
    read_sessions,
    rendered_name,
    review_fanouts,
)
from ..values import (
    CONTEXT_WIDTH,
    COPY_AGENT_TYPE,
    DEFAULT_AGENT,
    DUPLICATE_EVENT_MS,
    HANDBACK,
    MAIN,
    PARENT_TOOLS,
    SESSION_WIDTH,
    TRACE_DIR,
    TRACE_STORES,
    TREE_WIDTH,
    Json,
    _epoch_ms,
    _json,
    _round_half_up,
    clip,
    earliest_stamp,
    read_text,
)
from .presentation import (
    AGENT_PREFIX_LINE,
    AGENT_PREFIX_MARK,
    ANSI_COLORS,
    DATA_MARK,
    DECO_MARK,
    LAYER_MARK,
    PAGE_PREFIX,
    PROFILER_PATH,
    SHARED_CSS,
    band_fills,
    clock,
    format_count,
    format_duration,
    models_in,
    project_fills,
    served_page,
    stamp,
    strict_fill,
)

# The standalone page's own layer element: the shared layer's text in a style block of its own,
# placed where the mark stands — before the template's own style block, so the layer's rules cascade
# first and the template's own rules override them. The deco's element is its text in a script block
# of its own, ahead of the page's own script, which reads the one global it publishes.
LAYER_INLINE = "<style>\n" + SHARED_CSS + "\n</style>"
DECO_INLINE = "<script>\n" + (files("devpro.profiler") / "deco.js").read_text(encoding="utf-8") + "\n</script>"


def start_of(record: Json) -> int | float:
    """When the call started: its recorded end less its duration."""
    return (_epoch_ms(record.get("at")) or 0) - (record.get("duration_ms") or 0)


def subagent_stops(records: list[Json]) -> dict[str, Json]:
    """agent id -> its last SubagentStop.

    A background subagent stops each time it has nothing to do and is woken when a child of its own
    reports, so the last stop is the one that ends it."""
    stops: dict[str, Json] = {}
    for record in records:
        if record.get("event") == "SubagentStop" and record.get("agent_id"):
            stops[record["agent_id"]] = {**stops.get(record["agent_id"], {}), **record}
    return stops


# Traces captured before a background skill was told apart from a finished one hold Claude Code's
# launch notice as the call's result.
LAUNCH_NOTICE = re.compile(r"^Running in the background as @")


def with_stop(record: Json, stop: Json | None, handback: str | None) -> Json:
    """A background subagent's call, ended by its stop where one is recorded.

    Its call returns at once and it ends at its SubagentStop; its result is what it handed back. A run
    closed with no stop keeps the launch record as the capture wrote it.

    The `running` mark is not this function's: it sets none and clears none. The mark is the one
    `joined_session` put on the record at the read boundary from the running set the agents column
    reads, under either harness, so a resumed run past its stop and a dead run with none read there
    as the board reads them."""
    call = {**record, "background": True} if LAUNCH_NOTICE.match(record.get("result") or "") else record
    if not stop:
        return call
    merged = {**call, "child_agent_type": call.get("child_agent_type") or stop.get("agent_type")}
    if not call.get("background"):
        return merged
    return {
        **merged,
        "at": stop.get("at"),
        "duration_ms": max(0, (_epoch_ms(stop.get("at")) or 0) - start_of(call)),
        "result": handback or call.get("result") or stop.get("result"),
    }


def started_call(record: Json) -> Json:
    """A claude `SubagentStart` record as its dispatch's call row: an `Agent` call of the record's
    `agent_type`, its child the record's `child_agent_id`, carrying whatever mark `joined_session` put
    on the record. The record's `agent_id` and `agent_type` are the child's own, not a calling
    context's, so the row carries neither: it names no dispatcher, and stands in main's context."""
    row = {key: value for key, value in record.items() if key not in ("agent_id", "agent_type")}
    return {**row, "tool": "Agent", "name": record.get("agent_type"), "child_agent_type": record.get("agent_type")}


def unique_calls(records: list[Json]) -> list[Json]:
    """The calls a trace holds once each: a plugin and a committed hook on one machine record everything
    twice.

    An opencode dispatch's child end is already joined into its record at the read boundary
    (`joined_session`), so nothing extra is read here for it — the child's store is not `records`.

    A claude child that has started while its `Agent` call has not returned stands as a call row read
    from its `SubagentStart` record (`started_call`), until a tool record naming the child stands:
    then the `SubagentStart` record is no row."""
    stops = subagent_stops(records)
    handbacks = {
        record["agent_id"]: record["result"]
        for record in records
        if record.get("tool") == HANDBACK and record.get("agent_id") and record.get("result")
    }
    called = {
        str(record["child_agent_id"]) for record in records if record.get("tool") and record.get("child_agent_id")
    }
    seen: set[str] = set()
    calls = []
    for record in records:
        if record.get("event") == SUBAGENT_START and record.get("child_agent_id"):
            if str(record["child_agent_id"]) in called:
                continue
            called.add(str(record["child_agent_id"]))
            record = started_call(record)
        if not record.get("tool"):
            continue
        if record.get("tool_use_id"):
            if record["tool_use_id"] in seen:
                continue
            seen.add(record["tool_use_id"])
        child = str(record.get("child_agent_id") or "")
        calls.append(with_stop(record, stops.get(child), handbacks.get(child)))
    return calls


def unique_events(records: list[Json]) -> list[Json]:
    """The markers once each: the same event captured twice within a few seconds is one event."""
    kept: list[Json] = []
    for record in records:
        if record.get("tool") or not record.get("event"):
            continue
        at = _epoch_ms(record.get("at")) or 0
        twin = next(
            (
                seen
                for seen in kept
                if seen.get("event") == record.get("event")
                and seen.get("agent_id") == record.get("agent_id")
                and seen.get("trigger") == record.get("trigger")
                and seen.get("source") == record.get("source")
                and abs((_epoch_ms(seen.get("at")) or 0) - at) < DUPLICATE_EVENT_MS
            ),
            None,
        )
        if twin is None:
            kept.append(record)
    return kept


def context_of(record: Json) -> str:
    """The context a call belongs to: the subagent's id, or main's."""
    return record.get("agent_id") or MAIN


def short_id(identifier: str) -> str:
    """An id as a tree line shows it: main's as it stands, a subagent's first few characters."""
    return MAIN if identifier == MAIN else identifier[:CONTEXT_WIDTH]


def moment(record: Json) -> int | float:
    """A record's `at` as the number it was written as."""
    at = record.get("at")
    return float(at) if isinstance(at, (int, float)) else 0.0


def contexts_of(
    records: list[Json],
    *,
    root_label: str = MAIN,
    root_hue: int = 0,
    hues_by_dispatch: dict[str, int],
) -> tuple[list[Json], list[Json]]:
    """The trace's contexts and markers.

    A context is one conversation history: main, or a subagent started by a forked Skill or an Agent
    call. Inline skills and compactions are markers in one. A `fork` subagent starts with a copy of its
    parent's history; every other subagent starts with its prompt only. The root keeps the id `main`,
    and takes the label and hue a child's page names it by — the call that dispatched the session,
    in the color that call's own context wears on its dispatcher's page. A context a dispatching call
    opens wears that dispatch's color, `hues_by_dispatch`'s hue for it — `dispatch_hues`', so the color
    is one on every surface the dispatch shows — and where the map names it nothing, the sequence's.
    An opencode dispatch's child end is already joined into its record at the read boundary."""
    calls = unique_calls(records)
    contexts: list[Json] = [{"id": MAIN, "parent": None, "kind": "root", "label": root_label}]
    known = {MAIN}
    for record in calls:
        child = record.get("child_agent_id")
        if not child or child in known:
            continue
        known.add(child)
        contexts.append(
            {
                "id": child,
                "parent": context_of(record),
                "kind": "copy" if record.get("child_agent_type") == COPY_AGENT_TYPE else "fresh",
                "label": call_label(record.get("tool"), record.get("name")),
                "name": record.get("name"),
                "tool": record.get("tool"),
                "start": start_of(record),
                "end": _epoch_ms(record.get("at")),
            }
        )
    for record in calls:
        identifier = context_of(record)
        if identifier in known:
            continue
        known.add(identifier)
        agent_type = record.get("agent_type") or DEFAULT_AGENT
        contexts.append(
            {
                "id": identifier,
                "parent": None,
                "kind": "fresh",
                "label": call_label("Agent", agent_type),
                "name": agent_type,
                "tool": "Agent",
            }
        )

    # Calls are recorded when they end, so order by start: a caller's lifeline stays left of the
    # contexts it starts. Unrecorded parents go last.
    contexts[1:] = sorted(contexts[1:], key=lambda context: context.get("start", math.inf))

    # Color follows history: a copy keeps its parent's hue, a context a dispatching call opens wears
    # that dispatch's color from the derivation, and a remaining context gets the next sequence hue —
    # never the root's, which a page's root holds whether or not a remaining context counted past it,
    # nor, while the palette has any other, one a dispatch context on the page wears.
    hues: dict[str, int] = {}
    worn = hues_by_dispatch
    avoided = {root_hue} | {worn[context["id"]] for context in contexts[1:] if worn.get(context["id"]) is not None}
    if all(hue in avoided for hue in range(1, DISPATCH_HUES + 1)):
        avoided = {root_hue}
    next_hue = 1
    for context in contexts:
        if context["id"] == MAIN:
            context["hue"] = root_hue
        elif context["kind"] == "copy" and context.get("parent") in hues:
            context["hue"] = hues[context["parent"]]
        elif worn.get(context["id"]) is not None:
            context["hue"] = worn[context["id"]]
        else:
            while (next_hue - 1) % DISPATCH_HUES + 1 in avoided:
                next_hue += 1
            context["hue"] = next_hue
            next_hue += 1
        hues[context["id"]] = context["hue"]

    markers = [
        {"kind": "inline", "ctx": context_of(record), "at": start_of(record), "name": record.get("name")}
        for record in calls
        if record.get("tool") == "Skill" and not record.get("child_agent_id")
    ]
    open_compact: Json | None = None
    for event in unique_events(records):
        at = _epoch_ms(event.get("at")) or 0
        if event.get("event") == "PreCompact":
            open_compact = {"kind": "compact", "ctx": context_of(event), "at": at, "trigger": event.get("trigger")}
            markers.append(open_compact)
        elif event.get("event") == "PostCompact":
            if not open_compact:
                markers.append({"kind": "compact", "ctx": context_of(event), "at": at, "trigger": event.get("trigger")})
            open_compact = None
    markers.sort(key=moment)
    return contexts, markers


def build_forest(records: list[Json], markers: list[Json] | None = None) -> list[Json]:
    """The tree's roots: each call under the call that started its context, in start order."""
    nodes: list[Json] = [
        {"record": record, "index": index, "start": start_of(record), "children": []}
        for index, record in enumerate(unique_calls(records))
    ]
    by_child: dict[Any, Json] = {
        node["record"]["child_agent_id"]: node for node in nodes if node["record"].get("child_agent_id")
    }
    placeholders: dict[str, Json] = {}
    roots: list[Json] = []

    def container(
        agent: str | None, start: int | float, index: int | float, agent_type: str | None = None
    ) -> list[Json]:
        """The list a node goes in: its parent's children, or the roots where nothing started it."""
        if not agent:
            return roots
        parent = by_child.get(agent)
        if parent is None:
            parent = placeholders.get(agent)
            if parent is None:
                parent = {
                    "placeholder": True,
                    "agent": agent,
                    "agent_type": agent_type,
                    "start": start,
                    "index": index,
                    "children": [],
                }
                placeholders[agent] = parent
                roots.append(parent)
            parent["start"] = min(float(parent["start"]), start)
        children: list[Json] = parent["children"]
        return children

    for node in nodes:
        container(
            node["record"].get("agent_id"), node["start"], node["index"], node["record"].get("agent_type")
        ).append(node)
    for marker in markers or ():
        container(None if marker["ctx"] == MAIN else marker["ctx"], marker["at"], math.inf).append(
            {"marker": marker, "start": marker["at"], "index": math.inf, "children": []}
        )
    sort_tree(roots)
    return roots


def sort_tree(nodes: list[Json]) -> None:
    """Order the tree by start, a call that started at the same moment keeping its record order."""
    nodes.sort(key=lambda node: (node["start"], node["index"]))
    for node in nodes:
        sort_tree(node["children"])


def visible(node: Json, *, verbose: bool) -> bool:
    """Whether a node is drawn: everything under `--verbose`, and otherwise the calls that lead to
    other calls, the markers and the placeholders."""
    if verbose or node.get("placeholder") or node.get("marker"):
        return True
    return (node.get("record") or {}).get("tool") in PARENT_TOOLS


def context_words(record: Json, kinds: dict[str, str]) -> str:
    """How the call relates to contexts: `inline` for a skill that ran in its caller's context, `new
    context <id>` for one that started a subagent, plus `copy of <parent>` where that subagent began
    with the caller's history."""
    child = record.get("child_agent_id")
    if child:
        words = [f"new context {short_id(child)}"]
        if kinds.get(child) == "copy":
            words.append(f"copy of {short_id(context_of(record))}")
        if record.get("background"):
            words.append("background")
        return ", ".join(words)
    return "inline" if record.get("tool") == "Skill" else ""


def detail(record: Json, budget: int | None) -> str:
    """The `(args) -> result` tail of a tree line, clipped to `budget` characters."""
    args = record.get("args") if record.get("args") and record.get("args") != record.get("name") else None
    result = record.get("result") if record.get("tool") in PARENT_TOOLS or record.get("ok") is False else None
    if budget is not None:
        if args:
            args = clip(args, budget // 2 if result else budget)
        if result:
            result = clip(result, budget - (len(args) + 3 if args else 0) - 3)
    return " ".join(part for part in (f"({args})" if args else None, f"-> {result}" if result else None) if part)


def paint(text: str, ctx: str | None, colors: dict[str, str] | None) -> str:
    """`text` in its context's color, where the terminal takes one."""
    code = colors.get(ctx, None) if colors and ctx is not None else None
    return f"\x1b[{code}m{text}\x1b[0m" if code else text


BAR_CELLS = 8
# In the duration column of a dispatching call whose dispatch the running set holds.
RUNNING = "running"
BAR_EIGHTHS = ("", "▏", "▎", "▍", "▌", "▋", "▊", "▉")
BAR_STEPS = len(BAR_EIGHTHS)
COLUMNS = (
    ("time", 8, "left"),
    ("duration", 8, "right"),
    ("", BAR_CELLS, "left"),
    ("new", 6, "right"),
    ("cached", 7, "right"),
    ("out", 6, "right"),
)
COLUMN_GAP = "  "


def cell(text: str, column: tuple[str, int, str]) -> str:
    """`text` padded to `column`'s width on the side its alignment names."""
    _, width, align = column
    return text.rjust(width) if align == "right" else text.ljust(width)


def columns(values: list[str]) -> str:
    """The fixed columns a tree line opens with, a missing value left blank."""
    cells = [cell(values[index] if index < len(values) else "", column) for index, column in enumerate(COLUMNS)]
    return " ".join(cells) + COLUMN_GAP


def duration_bar(ms: int | float, longest: int | float) -> str:
    """A square-root scale: the longest call fills the bar, a call a quarter as long fills half and one a
    hundredth as long a tenth, so short calls stay visible without hiding the long ones."""
    if not longest or not ms:
        return ""
    steps = _round_half_up(math.sqrt(min(ms, longest) / longest) * BAR_CELLS * BAR_STEPS)
    return "█" * (steps // BAR_STEPS) + BAR_EIGHTHS[steps % BAR_STEPS]


def tree_header() -> str:
    """The tree's column headings."""
    return columns([name for name, _, _ in COLUMNS]) + "call"


class TreeOptions(TypedDict):
    """`format_line`'s keyword parameters, as `render_tree` builds them once per tree."""

    verbose: bool
    kinds: dict[str, str]
    colors: dict[str, str] | None
    spend: dict[str, Json]
    longest: int | float


def format_line(
    node: Json,
    depth: int,
    *,
    verbose: bool,
    kinds: dict[str, str],
    colors: dict[str, str] | None,
    spend: dict[str, Json],
    longest: int | float,
) -> str:
    """One tree line: its columns, its call with the words that place it, and its tail."""
    indent = "  " * depth
    if node.get("placeholder"):
        label = call_label("Agent", node.get("agent_type") or DEFAULT_AGENT)
        return columns([]) + paint(
            f"{indent}{label} [{short_id(node['agent'])}] parent not recorded", node.get("agent"), colors
        )
    if node.get("marker"):
        marker = node["marker"]
        return columns([clock(marker["at"])]) + paint(
            f"{indent}-- {short_id(marker['ctx'])} compacted ({marker.get('trigger') or 'unknown trigger'})",
            marker["ctx"],
            colors,
        )
    record = node["record"]
    ms = 0 if record.get("running") else record.get("duration_ms") or 0
    spent = spend.get(record["child_agent_id"]) if record.get("child_agent_id") else None
    spent_cells = [format_count(spent[key]) for key in ("new", "cached", "out")] if spent else []
    prefix = columns(
        [
            clock(node["start"]),
            RUNNING if record.get("running") else format_duration(ms),
            duration_bar(ms, longest),
            *spent_cells,
        ]
    )
    words = " ".join(
        part for part in (context_words(record, kinds), "failed" if record.get("ok") is False else "") if part
    )
    head = f"{indent}{call_label(record.get('tool'), record.get('name'))}"
    plain_head = f"{head} {words}" if words else head
    budget = None if verbose else TREE_WIDTH - len(prefix) - len(plain_head) - 2
    shown_words = words
    if words and record.get("child_agent_id"):
        shown_words = re.sub(
            r"^new context \S+", lambda found: paint(found.group(0), record["child_agent_id"], colors), words
        )
    tail = detail(record, budget)
    return prefix + " ".join(part for part in (paint(head, context_of(record), colors), shown_words, tail) if part)


def ansi_colors(contexts: list[Json]) -> dict[str, str]:
    """Each context's terminal color, its hue's own escape. Main keeps the terminal's own, and so does
    a copy of main."""
    return {
        context["id"]: ANSI_COLORS[(context["hue"] - 1) % len(ANSI_COLORS)]
        for context in contexts
        if context["hue"] > 0
    }


def _context_spend(records: list[Json]) -> dict[str, Json]:
    """context id -> {new, cached, out, calls}: from the transcripts while they exist, otherwise what
    capture recorded for each subagent."""
    spend: dict[str, Json] = {}
    for record in unique_calls(records):
        if record.get("child_agent_id") and record.get("child_spend"):
            spend[record["child_agent_id"]] = record["child_spend"]
    for stop in subagent_stops(records).values():
        if stop.get("spend"):
            spend[stop["agent_id"]] = stop["spend"]
    for entry in transcript_files(records):
        text = read_text(entry["file"])
        spent = spent_tokens(text) if text is not None else None
        if spent:
            spend[entry["ctx"]] = spent
    return spend


def render_tree(records: list[Json], *, verbose: bool = False, color: bool = False) -> str:
    """The trace as the text tree. An opencode dispatch's join to its child's end is already in its
    record by the time it reaches here, drawn where the session has one."""
    contexts, markers = contexts_of(records, hues_by_dispatch={})
    options: TreeOptions = {
        "verbose": verbose,
        "kinds": {context["id"]: context["kind"] for context in contexts},
        "colors": ansi_colors(contexts) if color else None,
        "spend": _context_spend(records),
        "longest": 0,
    }
    shown: list[tuple[Json, int]] = []

    def walk(nodes: list[Json], depth: int) -> None:
        for node in nodes:
            if not visible(node, verbose=verbose):
                continue
            shown.append((node, depth))
            walk(node["children"], depth + 1)

    walk(build_forest(records, [marker for marker in markers if marker["kind"] == "compact"]), 0)
    options["longest"] = max([0] + [(node.get("record") or {}).get("duration_ms") or 0 for node, _ in shown])
    return "\n".join([tree_header()] + [format_line(node, depth, **options) for node, depth in shown])


def session_data(
    session: Json,
    *,
    dispatcher: Dispatcher | None = None,
    depth: Depth | None = None,
) -> Json:
    """The page data `view.html` inlines at its data mark: the session's calls as the file flow
    draws them, one source for the standalone render and the served page alike.

    A dispatched session's root context — its id still `main` — is named and colored by the call
    `dispatcher` names, in the hue that call's own context wears on its dispatcher's page. The models
    are the calls' own: the session's, and each context's of the calls it holds, in the order they
    first appear. The calls are the merged list the page draws, which carries the tokens
    `fill_context_tokens` fills at render where the capture left them out.

    An opencode dispatch's child ends in the child's own store, and the join to it is already in the
    session's records by the time they reach here (`joined_session`, at the read boundary). The stamp
    is the session's, read off the same records (`earliest_stamp`), `None` for a session that carries
    none.

    `children` is the depth-2 chain: beneath each dispatch the page draws the agents the child
    dispatched of its own, read from the child's records in `depth`'s sessions. `unreviewed` is this
    session's own verdict — the fan-out it is — the mark the page draws beside the dispatch that
    opened it. A page rendered without a read of the stores (`depth` is `None`) carries no children
    and no mark: the standalone text-less render and a test's own payload."""
    calls = unique_calls(fill_context_tokens(session["records"]))
    contexts, markers = contexts_of(
        session["records"],
        root_label=(rendered_name(dispatcher.name, dispatcher.tool) or MAIN) if dispatcher else MAIN,
        root_hue=dispatcher.hue if dispatcher else 0,
        hues_by_dispatch=depth.dispatch_hues if depth else {},
    )
    spend = _context_spend(session["records"])
    stamp = earliest_stamp(session["records"])
    by_context: dict[str, list[Json]] = {}
    for record in calls:
        by_context.setdefault(context_of(record), []).append(record)
    return {
        "session": session["id"],
        "branch": next((record.get("branch") for record in calls if record.get("branch")), None),
        "models": models_in(calls),
        "plan": stamp.get("plan"),
        "directives": stamp.get("directives"),
        "children": depth_children(depth, session, PAGE_PREFIX) if depth else [],
        "unreviewed": bool(depth and depth.verdicts.get(session["id"])),
        "contexts": [
            {**context, "spent": spend.get(context["id"]), "models": models_in(by_context.get(context["id"], []))}
            for context in contexts
        ],
        "markers": markers,
        "calls": [
            {
                "ctx": context_of(record),
                "tool": record.get("tool"),
                "name": record.get("name"),
                "start": start_of(record),
                "dur": record.get("duration_ms") or 0,
                "ok": record.get("ok") is not False,
                "ctxTokens": record.get("context_tokens"),
                "model": record.get("model"),
                "args": record.get("args"),
                "result": record.get("result"),
                "child": record.get("child_agent_id"),
                # A child's page exists only where the record's harness names a session: claude's
                # `child_agent_id` is an agent id.
                "childPage": (
                    f"/page/{quote(str(record['child_agent_id']))}"
                    if record.get("child_agent_id") and record.get("harness") == "opencode"
                    else None
                ),
                "background": record.get("background"),
                "running": record.get("running"),
            }
            for record in calls
        ],
    }


def _inlined_session_data(
    session: Json,
    *,
    dispatcher: Dispatcher | None,
    depth: Depth | None = None,
) -> str:
    """`session_data` as the JSON a page's script inlines: `<` escaped so tool output cannot close the
    script tag, and `/` escaped so it cannot spell a fill's mark — `/*DATA*/null` among them, which
    the strict fill refuses in a value."""
    data = session_data(session, dispatcher=dispatcher, depth=depth)
    return _json(data).replace("<", "\\u003c").replace("/", "\\/")


def _rendering(
    session: Json,
    *,
    project: str,
    dispatcher: Dispatcher | None,
    return_to: str | None,
    depth: Depth | None = None,
) -> str:
    """The page's one rendering: the template's own text with the session's data, the nav's project
    name, the band's facts and the prefix line filled, the layer's and the deco's marks left standing
    for their carriers' fills — `render_html` inlines both texts, a file being unable to load a
    server's file, and the serve path fills the two links (`served_page`). One rendering, two
    carriers."""
    template = (files("devpro.profiler") / "view.html").read_text(encoding="utf-8")
    return strict_fill(
        template,
        {
            DATA_MARK: _inlined_session_data(session, dispatcher=dispatcher, depth=depth),
            AGENT_PREFIX_MARK: AGENT_PREFIX_LINE,
            **project_fills(project),
            **band_fills(dispatcher=dispatcher, return_to=return_to, legend=True),
        },
    )


def render_html(session: Json, *, project: str, dispatcher: Dispatcher | None, depth: Depth | None = None) -> str:
    """One self-contained page: the package's template with the presentation layer, the deco, the
    how-to-read legend and the trace inlined, the nav opening on the project's name, and the frame
    band's per-page facts the session's stores name — the way back to the list, and the dispatcher
    where one dispatched it — the same facts the served page fills, the layer's and the deco's
    carriage the differences between the carriers: a file links neither, so it carries both texts and
    the page's script finds the one notation they hold. An opencode dispatch's child-end join is
    already in the session's records (`joined_session`, at the read boundary); the depth-2 chain reads
    the child's store through `depth`."""
    return strict_fill(
        _rendering(session, project=project, dispatcher=dispatcher, return_to=PROFILER_PATH, depth=depth),
        {LAYER_MARK: LAYER_INLINE, DECO_MARK: DECO_INLINE},
    )


FORMATS = ("text", "html")
VALUE_FLAGS = ("--branch", "--format")


def parse_tree_args(argv: list[str]) -> Json:
    """`tree`'s options: its session prefix and its flags."""
    options: Json = {"verbose": False, "format": "text"}
    index = 0
    while index < len(argv):
        argument = argv[index]
        if argument in ("--verbose", "-v"):
            options["verbose"] = True
        elif argument in VALUE_FLAGS:
            index += 1
            options[argument[2:]] = argv[index] if index < len(argv) else None
        elif not argument.startswith("-"):
            options["prefix"] = argument
        index += 1
    if options["format"] not in FORMATS:
        raise UsageError(f"Unknown format {options['format']}; use {' or '.join(FORMATS)}.")
    return options


def tree(argv: list[str], directory: Path | str, *, color: bool = False) -> str:
    """The session the arguments choose, as the text tree or as the html page — the page's nav naming
    the project `directory` is in, as the board's title names one served project."""
    options = parse_tree_args(argv)
    sessions = list_sessions(directory)
    if not sessions:
        stores = Path(directory) / TRACE_DIR.parent
        raise UsageError(
            f"No traces in {', '.join(str(stores / name) for name in TRACE_STORES)}. "
            "Run a session with the hook installed first."
        )
    branch = options.get("branch")
    prefix = options.get("prefix")
    if branch:
        chosen = sorted(
            [session for session in sessions if any(record.get("branch") == branch for record in session["records"])],
            key=lambda session: session["first"],
        )
        if not chosen:
            raise UsageError(f"No session recorded on branch {branch}.")
    elif prefix:
        chosen = [session for session in sessions if str(session["id"]).startswith(prefix)]
        if len(chosen) != 1:
            raise UsageError(
                f"Session prefix {prefix} is ambiguous." if chosen else f"No session starts with {prefix}."
            )
    else:
        chosen = [max(sessions, key=lambda session: session["last"])]
    if options["format"] == "html":
        if len(chosen) > 1:
            listing = "\n".join(f"  {session['id'][:SESSION_WIDTH]}  {stamp(session['first'])}" for session in chosen)
            raise UsageError(f"The html page shows one session. Pick one by id prefix:\n{listing}")
        dispatched = dispatches(sessions)
        hues = dispatch_hues(sessions)
        return render_html(
            joined_session(chosen[0], sessions),
            project=os.path.basename(directory),
            dispatcher=dispatcher_of(chosen[0]["id"], sessions, contexts_of=contexts_of, hues=hues),
            depth=Depth(
                sessions=sessions,
                dispatched=dispatched,
                verdicts=review_fanouts(sessions, dispatched),
                dispatch_hues=hues,
            ),
        )
    if not branch:
        return render_tree(joined_session(chosen[0], sessions)["records"], verbose=options["verbose"], color=color)
    blocks = []
    for session in chosen:
        rendered = render_tree(joined_session(session, sessions)["records"], verbose=options["verbose"], color=color)
        blocks.append(f"# session {session['id']} ({stamp(session['first'])})\n{rendered}")
    return "\n\n".join(blocks)


def session_for(path: str, directory: Path | str) -> Json | None:
    """The session recorded at `/page/<session-id>`'s id, or nothing where the path names no page or
    no session: the page's own read, the records the render and the band's facts both draw from."""
    if not path.startswith(PAGE_PREFIX):
        return None
    sessions = read_sessions(directory)
    return next((session for session in sessions if session["id"] == path[len(PAGE_PREFIX) :]), None)


def page_for(
    session: Json,
    *,
    project: str,
    return_to: str | None,
    dispatcher: Dispatcher | None,
    depth: Depth | None = None,
) -> str:
    """A page of the profiler view as the dashboard serves it: the view's own text — the nav opening
    on the project's name, the frame band with its legend, the decoration's script, the presentation
    layer linked — the band's per-page facts the dashboard's own lookup names, one legend on the page
    and the script once. The layer's carriage is the serve path's own fill (`served_page`), where the
    render inlined the layer's text. An opencode dispatch's child-end join is already in the session's
    records (`joined_session`, at the read boundary), and the depth-2 chain reads the child's store
    through `depth` beside it."""
    return served_page(_rendering(session, project=project, dispatcher=dispatcher, return_to=return_to, depth=depth))
