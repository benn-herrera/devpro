"""What every rendering of the profiler's pages shares: the template marks, the presentation layer,
the legend, the hues, the formats, the strict fill, and the band and serve fills both pages use.

The stylesheet the page and the index carry is the board's own, `devpro.kanban.assets/board.css`: the
presented interface's one presentation layer, carried by the two flows each its own way. The
standalone render inlines the layer — `SHARED_CSS`, that file's text — because the standalone page
must load nothing, so its palette is the board's from the identical file; the dashboard serves the
pages with the layer linked to the same file the board panel serves.
"""

import html
import re
from importlib.resources import files
from urllib.parse import quote

from ..read import AGENT_PREFIX, Dispatcher, rendered_name
from ..values import Json, _local, _round_half_up


class UsageError(Exception):
    """A command line or an environment this tool cannot act on."""


DATA_MARK = "/*DATA*/null"
# The shared layer's carriage, the one thing the standalone page and the served page hold differently:
# the render fills it with the layer's text, the serve path with the link to the board panel's own file.
LAYER_MARK = "<!--LAYER-->"
LAYER_LINK = '<link rel="stylesheet" href="/board/board.css">'
# The deco's carriage, the second thing the two carriers hold differently: the serve path names the
# script by file, and the render — a page opened from disk — carries its text inline.
DECO_MARK = "<!--DECO-->"
DECO_LINK = '<script src="/profiler/deco.js"></script>'

# The how-to-read legend, once for the whole presented interface. Its one home, filled by the strict
# fill into the frame band both profiler templates carry — the standalone render's and the served
# page's alike — so the template carries no second copy.
LEGEND = (
    '<details class="intro"><summary>How to read this</summary><p>A sequence diagram of the session. '
    "Each vertical bar is one <b>context</b>: a conversation history the model reads. A Skill or Agent "
    "call that opens a new context is a message to a new bar, and the dashed message back carries its "
    "result. A new context starts with its prompt only and gets a color of its own; one that starts "
    "with a copy of its parent's history says so and keeps the parent's color. Rows are in time order, "
    "not to scale. To save width, a column holds one context at a time: when a context ends, a later "
    "one can reuse its column, so five runs of the same skill one after another sit in one column as "
    "five bars. Such a column's header is an outline with one chip per context, in time order and in "
    "the color of its bar; a chip without a name repeats the name before it. Next to the top of a "
    "context's bar are the tokens it spent over all its model calls, each of which sends the whole "
    "history again: new input, input read from the prompt cache (far cheaper), and output. Hover for "
    "the exact numbers. Click a message to see the call's arguments and result.</p>\n"
    '<div class="symbols" style="margin-top:8px">\n'
    '  <span><svg width="34" height="12"><line x1="0" x2="26" y1="6" y2="6" stroke="var(--accent)" '
    'stroke-width="2"/><path d="M24 1 L34 6 L24 11 z" fill="var(--accent)"/></svg>call that starts a '
    "context</span>\n"
    '  <span><svg width="34" height="12"><line x1="0" x2="32" y1="6" y2="6" stroke="var(--accent)" '
    'stroke-width="2"/><path d="M24 1 L34 6 L24 11" fill="none" stroke="var(--accent)" stroke-width="2"/>'
    "</svg>one that runs in the background</span>\n"
    '  <span><svg width="34" height="12"><line x1="0" x2="30" y1="6" y2="6" stroke="var(--muted)" '
    'stroke-width="1.5" stroke-dasharray="5 4"/><path d="M26 1 L34 6 L26 11" fill="none" '
    'stroke="var(--muted)" stroke-width="1.5"/></svg>return with the result</span>\n'
    '  <span><svg width="14" height="14"><path d="M7 1 l6 6 l-6 6 l-6 -6 z" fill="var(--accent)"/>'
    "</svg>skill loaded inline: its text joins this context; several in a row share one diamond, click "
    "it to list them</span>\n"
    '  <span><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" fill="none" '
    'stroke="var(--fg)" stroke-width="1.5"/></svg>compacted: history replaced by a summary</span>\n'
    '  <span><svg width="10" height="16"><rect x="0" y="0" width="10" height="16" rx="2" '
    'fill="var(--accent)" fill-opacity=".85"/></svg>context at work</span>\n'
    "</div></details>"
)
# The frame band's way-back control label, and the dispatcher line's lead — the band's own text.
RETURN_LABEL = "Return to list"


def shared_css() -> str:
    """The presentation layer's text: the board's own stylesheet, read where devpro ships it."""
    return (files("devpro.kanban") / "assets" / "board.css").read_text(encoding="utf-8")


SHARED_CSS = shared_css()
# The terminal tree's color for each palette hue: the layer's dark-mode `--c0`…`--c15` as truecolor
# foreground escapes, the dark mode's hues being the ones made to read on a dark ground, the ground
# most terminals show.
[_DARK_ROOT] = re.findall(r"prefers-color-scheme: dark\)\s*\{\s*:root\s*\{([^}]*)\}", SHARED_CSS)
ANSI_COLORS = tuple(
    "38;2;" + ";".join(str(int(value[i : i + 2], 16)) for i in (0, 2, 4))
    for _, value in sorted(
        (int(index), value) for index, value in re.findall(r"--c(\d+):\s*#([0-9a-fA-F]{6})", _DARK_ROOT)
    )
)


def strict_fill(text: str, fills: dict[str, str]) -> str:
    """One strict fill every fill the profiler's assembly makes runs through. Each key is a literal
    mark — text inert in its host language, `<!--NAME-->` in HTML or `/*NAME*/` in CSS or JS, as it
    stands in the text — and every place it stands is replaced by its value, in one pass that never
    reads a value for a mark. A mark the text does not carry raises, and so does a value carrying any
    mark of the same fill, its own included, which would otherwise stand in the output or be read as
    the mark it carries."""
    for mark, value in fills.items():
        if mark not in text:
            raise KeyError(mark)
        if carried := next((other for other in fills if other in value), None):
            raise KeyError(carried)
    if not fills:
        return text
    # Longest first, so a mark that contains another is matched whole.
    pattern = "|".join(re.escape(mark) for mark in sorted(fills, key=len, reverse=True))
    return re.sub(pattern, lambda match: fills[match.group()], text)


def format_duration(ms: int | float) -> str:
    """A duration as a tree column shows it."""
    if ms < 1000:
        return f"{ms} ms"
    tenths = _round_half_up(ms / 100) / 10
    return f"{tenths:.1f} s" if tenths < 10 else f"{_round_half_up(ms / 1000)} s"


def format_count(n: int | float) -> str:
    """A token count as a tree column shows it."""
    if n >= 1e6:
        return f"{n / 1e6:.1f}M"
    if n >= 1e3:
        return f"{n / 1e3:.1f}k"
    return f"{n}"


def clock(ms: int | float) -> str:
    """Epoch milliseconds as the tree's time column: local, to the second."""
    return _local(ms).strftime("%H:%M:%S")


def stamp(ms: int | float) -> str:
    """A moment's date and clock, local, to the second."""
    return _local(ms).strftime("%Y-%m-%d %H:%M:%S")


# Where the index script's prefix line stands in the template, `index_html` replacing it with the line
# below: a mark a carrier has filled is no unfilled one, so the strict fill lets neither stand.
AGENT_PREFIX_MARK = "/*AGENT_PREFIX*/"
# The one line of JavaScript both pages' scripts get the prefix from, beside the template scripts that
# read it: a rendering fills their `AGENT_PREFIX` mark with this text, so the four spellings — the
# prefix pattern, the index's row strip and `view.html`'s `shownName` — are one line the lane checks.
AGENT_PREFIX_LINE = f"const AGENT_PREFIX = /{AGENT_PREFIX.pattern}/;"
# The project's name in the page's title, escaped as text, and the nav's opening slot on every page
# the templates render — the name `project_fill` puts in the span the layer's `.project-name`
# rule styles. Every fill hands both a name: the serve path the served project's, the standalone
# render the project it renders for, so no page carries either mark standing.
PROJECT_TITLE_MARK = "<!--PROJECT_TITLE-->"
PROJECT_MARK = "<!--PROJECT-->"


def project_fill(project: str) -> str:
    """The nav's opening slot as a page carries it: the span the layer's `.project-name` rule styles —
    bold, in the foreground color — holding the project's name, escaped. It always takes the name raw:
    `project_fills` hands it the same unescaped value it escapes for the title."""
    return f'<span class="project-name">{html.escape(project)}</span>'


def project_fills(project: str) -> dict[str, str]:
    """Both the templates' project marks, filled from one raw name: the title's the name as text, the
    nav's the span."""
    return {PROJECT_TITLE_MARK: html.escape(project), PROJECT_MARK: project_fill(project)}


def models_in(records: list[Json]) -> list[str]:
    """The distinct models calls name, in the order they first appear, and none where no call names one.
    An event record is no call, so a marker naming a model states none."""
    models: list[str] = []
    for record in records:
        model = record.get("model")
        if record.get("tool") and isinstance(model, str) and model and model not in models:
            models.append(model)
    return models


def served_page(text: str) -> str:
    """A page as the dashboard serves it: the presentation layer **linked** at its carriage mark — the
    dashboard's Content-Security-Policy refuses an inline stylesheet, and the one source is the board
    panel's own file, which the board page and the profiler's pages link alike — and the deco linked
    at its own. The render's carrier is the inline — a standalone page being self-contained — so the
    serve path fills the page's two carriage marks with the two links where the render filled their
    texts, and a mark left standing refuses."""
    return strict_fill(text, {LAYER_MARK: LAYER_LINK, DECO_MARK: DECO_LINK})


def _link(href: str, text: str) -> str:
    """`text`, as a link to `href`."""
    return f'<a href="{html.escape(href)}">{html.escape(text)}</a>'


def _session_link(identifier: str) -> str:
    """A session id, as a link to its page."""
    return _link(PAGE_PREFIX + quote(identifier), identifier)


def dispatcher_html(dispatcher: Dispatcher) -> str:
    """The frame band's dispatch line: the session that dispatched this page, linked to its page, and
    the call that dispatched it — an Agent call, its record's tool gating the prefix's drop."""
    return (
        f'<span class="dispatched"><strong>Dispatched by</strong> {_session_link(dispatcher.session)} — '
        f"{html.escape(rendered_name(dispatcher.name, dispatcher.tool) or '')}</span>"
    )


def band_fills(*, dispatcher: Dispatcher | None, return_to: str | None, legend: bool) -> dict[str, str]:
    """The frame band's per-page fills for the strict fill: the legend from its one home `LEGEND`
    where the page carries one, the dispatch line, and the way back. A fact this page carries none of
    fills its mark empty — the legend on the index, the dispatcher where none dispatched it, and the
    way back on the index, which is the list itself — and the strict fill does not raise on an empty
    value, so a page carrying none of them carries the band bare."""
    return {
        BAND_LEGEND: LEGEND if legend else "",
        DISPATCHED_MARK: dispatcher_html(dispatcher) if dispatcher else "",
        RETURN_MARK: f'<a class="return" href="{return_to}">{RETURN_LABEL}</a>' if return_to else "",
    }


PAGE_PREFIX = "/page/"
# The profiler view's own path: the way back the frame band's return control names, on a session's
# page, whatever carrier wrote it — the dump's page and the served page's alike.
PROFILER_PATH = "/profiler/"
# The frame band's fills, in the order the band reads them — the how-to-read legend from its one home
# `LEGEND`, then the dispatch line, then the way back — as marks the strict fill replaces. They sit
# inside the band both profiler templates carry as their own text, so one fill assembles the deco
# the dashboard once spliced; a mark the fill is told to leave empty comes out empty, not standing.
BAND_LEGEND = "<!--LEGEND-->"
DISPATCHED_MARK = "<!--DISPATCHED-->"
RETURN_MARK = "<!--RETURN-->"
